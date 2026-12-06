import STCORE as c
def choose():
 key=c.menu('PROB: WHAT DOES IT ASK?', [('1','CARDS'), ('2','DICE'), ('3','DEFECTIVE ITEMS / BOX'), ('4','OTHER RANDOM EXPERIMENTS'), ('5','DISCRETE DISTR: x / P(x)'), ('6','AVERAGE WIN / LOSS / PAYOUT'), ('7','IS THIS PROBABILITY VALID?'), ('8','COUNTS IN ROWS AND COLUMNS'), ('9','FILL IN A MISSING CHANCE'), ('10','TOTAL, GROUP A, B AND BOTH'), ('11','ALL SELECTED ARE IN A GROUP'), ('12','GIVEN / AND / OR / NOT (A,B)'), ('13','HOW MANY OUT OF THE TOTAL?'), ('14','GIVEN P(A), P(B), P(BOTH)'), ('15','AT LEAST ONE OCCURS')])
 if key=='0':
  return
 if key in ('4','6'):
  return ('branch','experiments'if key=='4'else'money')
 route= {'1': ('STEXPER1','experiment_session','cards',None),'2': ('STDCMENU','dice_session',None),'3': ('STVENN','box_session'),'5': ('STCOUNT3','distribution_session'),'7': ('STPROB','valid_probability'),'8': ('STPROB3','two_way_session'),'9': ('STCOUNT4','missing_probability'),'10': ('STVENN2','venn_session'),'11': ('STVENN','selection_question'),'12': ('STPROB1','solver_conditional'),'13': ('STPROB3','solver_basic_prob'),'14': ('STPROB','supplied_session'),'15': ('STPROB3','solver_at_least_one')}[key]
 return ('solve',route[0],route[1],route[2:])
def sample_session():
 c.heading('R07 WITHOUT REPLACEMENT')
 total=c.read_int('TOTAL OBJECTS IN BOX: ')
 targets=c.read_int('DEFECTIVE/TARGET OBJECTS: ')
 draws=c.read_int('HOW MANY SELECTED: ')
 sample_tasks(total,targets,draws)
def read_parameters():
 return (c.read_int('TOTAL OBJECTS N: '),c.read_int('TARGET OBJECTS K: '),c.read_int('NUMBER SELECTED n: '))
def sample_tasks(total,targets,draws,word=None):
 return c.call('STSAMP1','sample_tasks',total,targets,draws,word)
def box_session():
 key=c.menu('DEFECTIVE ITEMS / BOX', [('1','NO REPLACE / HYPERGEOMETRIC'), ('2','REPLACE AFTER EACH DRAW'), ('3','ALREADY GIVEN X / P TABLE')])
 if key=='1':
  sample_session()
 elif key=='2':
  total=c.read_int('TOTAL IN BOX: ')
  targets=c.read_int('DEFECTIVE IN BOX: ')
  draws=c.read_int('NUMBER DRAWN: ')
  c.call('STBEXTRA','wording_session',None,draws,c.ratio(targets,total))
 elif key=='3':
  c.call('STCOUNT3','distribution_session')
def all_probability(total,good,n,replaced):
 if total<1 or good<0 or good>total or (n<0)or (not replaced and n>total):
  raise ValueError('CHECK POPULATION / GROUP / DRAW COUNTS')
 answer= (1,1)
 for i in range(n):
  if not replaced and i>=good:
   return (0,1)
  answer=c.rmul(answer,c.ratio(good if replaced else good-i,total if replaced else total-i))
 return answer
def selection_session(total=None,good=None,model=None):
 if total is None:
  total=c.read_int('POPULATION TOTAL: ')
  good=c.read_int('NUMBER IN TARGET GROUP: ')
 while True:
  n=c.read_int('HOW MANY SELECTED: ')
  answers= []
  if model in (None,'2','3'):
   answers.append(('WITHOUT REPLACEMENT',all_probability(total,good,n,False)if n<=total else'NOT APPLICABLE: n>N'))
  if model in (None,'1','3'):
   answers.append(('WITH REPLACEMENT',all_probability(total,good,n,True)))
  answers+= [('SAMPLE FRACTION',c.ratio(n,total)), ('WITHIN 5% GUIDELINE','YES'if 20*n<=total else'NO')]
  c.results('ALL SELECTED IN GROUP',answers, ['WITHOUT: MULTIPLY (K-i)/(N-i), i=0..n-1','WITH: (K/N)^n','N='+str(total)+' K='+str(good)+' n='+str(n),'5% CHECK: n/N <= .05'])
  key=c.menu('SAME POPULATION / GROUP', [('1','CHANGE NUMBER SELECTED'), ('2','CHANGE POPULATION / GROUP')])
  if key=='0':
   return
  if key=='2':
   total=c.read_int('POPULATION TOTAL: ')
   good=c.read_int('NUMBER IN TARGET GROUP: ')
def selection_question():
 key=c.menu('ALL SELECTED: REPLACEMENT?', [('1','WITH REPLACEMENT'), ('2','WITHOUT REPLACEMENT'), ('3','COMPARE BOTH METHODS')])
 if key!='0':
  selection_session(model=key)
def regions(total,a,b,both):
 return c.call('STVENN2','regions',total,a,b,both)
def venn_session():
 return c.call('STVENN2','venn_session')
