import STCORE as c
def choose():
 key=c.menu('PROB > RANDOM EXPERIMENT', [('1','ONE / MULTIPLE DICE'), ('2','DIE + COIN'), ('3','COIN FLIPS'), ('4','52 CARDS'), ('5','ROULETTE'), ('6','SPINNER')],page_size=6)
 if key=='0':
  return
 if key=='1':
  route= ('STDCMENU','dice_session',None)
 elif key=='3':
  route= ('STBEXTRA','wording_session',None,None, (1,2))
 else:
  route= ('STEXPER','experiment_session', {'2':'coin','4':'cards','5':'roulette','6':'spinner'}[key],None)
 return ('solve',route[0],route[1],route[2:])
import STCORE
def binomial_conditions():
 conditions= [('IS THE NUMBER OF TRIALS FIXED?','FIXED NUMBER OF TRIALS NEEDED'), ('IS EACH RESULT SUCCESS OR NOT?','NEED TWO RESULT CATEGORIES'), ('IS THE CHANCE THE SAME EACH TIME?','SUCCESS CHANCE MUST STAY SAME'), ('ARE TRIALS INDEPENDENT OR APPROX SO?','DEPENDENT TRIALS NOT BINOMIAL')]
 for prompt,reason in conditions:
  answer=STCORE.menu(prompt, [('1','YES'), ('2','NO'), ('3','UNSURE')], ('Y','N'))
  if answer in ('0','3'):
   return None
  if answer in ('2','N'):
   STCORE.results('B01', [('BINOMIAL','NO')], [reason,'SMALL BOX: DRAW WITHOUT REPLACEMENT'])
   return False
 STCORE.results('B01', [('BINOMIAL','YES')], ['X=NUMBER OF SUCCESSES','n=TRIALS; p=CHANCE EACH','REPLACED + SHUFFLED: INDEPENDENT','LARGE POP, SMALL SAMPLE:','MAY BE APPROX INDEPENDENT','FINITE N,n CHECK: BINOMIAL PAGE2 OPTION7'])
 return True
WORDS= {'=':'EXACTLY','<=':'AT MOST','>=':'AT LEAST','<':'LESS THAN','>':'MORE THAN','[]':'BETWEEN','()':'BETWEEN','[)':'BETWEEN','(]':'BETWEEN','!=':'NOT EQUAL'}
def read_parameters():
 return (c.read_int('TRIALS n: '),c.read_exact('CHANCE p (DECIMAL OR %): '))
def wording_session(first=None,n=None,p=None):
 style,places= ('D',4)
 threshold= (1,20)
 cache= {}
 while True:
  op=first or c.choice_pages('BINOMIAL > QUESTION WORDS',c.call('STBW2','pages'))
  first=None
  if op is None:
   return
  if op=='conditions':
   eligible=c.call('STBEXTRA','binomial_conditions')
   if eligible is None:
    continue
   key=c.menu('MODEL CHECK > NEXT', [('1','CONTINUE BINOMIAL')]if eligible else [('2','EXACT WITHOUT REPLACEMENT')])
   if key=='1':
    first='='
   elif key=='2':
    c.call('STVENN','sample_session')
   continue
  if op=='cheat':
   c.call('STBHELP','cheat_sheet')
   continue
  if op=='finite':
   total,draws,replaced,small=c.call('STFINITE','finite_check')
   items= [('1','EXACT WITHOUT REPLACEMENT')]if not replaced else []
   if replaced or small:
    items.append(('2','CONTINUE BINOMIAL'))
   key=c.menu('FINITE MODEL > NEXT',items)
   if key=='1':
    targets=c.read_int('EXACT TARGET COUNT K: ')
    c.call('STSAMP1','sample_tasks',total,targets,draws)
   elif key=='2':
    n=draws
    p=c.read_exact('CHANCE EACH TRIAL p: ')
    cache= {}
    first='='
   continue
  if op=='sample':
   c.call('STVENN','sample_session')
   continue
  if n is None:
   if p is None:
    n,p=read_parameters()
   else:
    n=c.read_int('TRIALS n: ')
  if op=='tables':
   c.call('STBHELP','tables',n,p)
   continue
  if op in ('stats','usual','shape','model','full'):
   c.call('STBHELP','parameter_results',op,n,p)
   continue
  n,p,style,places,threshold,done=c.call('STBWEVT','event_session',n,p,op,style,places,threshold,cache)
  if done:
   return
