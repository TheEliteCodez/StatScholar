import STCORE as c
def prepare(find_probability=False):
 from STCLTIN import _sample_check,_population_check
 context=input('EVENT / GROUP (ENTER=SKIP): ').strip()
 exact_p=c.read_exact('POPULATION PROPORTION p: ')
 p=c.number(exact_p)
 n=c.read_int('SAMPLE SIZE n: ')
 if not 0<=p<=1 or n<1:
  raise ValueError('USE 0 <= p <= 1 AND SAMPLE SIZE POSITIVE')
 random=_sample_check()
 if random is None:
  return
 details= []
 population_check,population_correction=_population_check(n,details)
 success=n*p
 failure=n* (1-p)
 normal=success>=10 and failure>=10
 base_se=c.call('STCLTM','proportion_standard_error',p,n)
 se=base_se*population_correction
 shape='PASS: np=%.2f AND n(1-p)=%.2f >= 10'% (success,failure)if normal else'FAIL: np=%.2f; n(1-p)=%.2f; NEED BOTH >= 10'% (success,failure)
 distribution='APPROXIMATELY NORMAL'if normal else'NORMAL APPROXIMATION NOT JUSTIFIED'
 return ('CLT > SAMPLE PROPORTION','p-hat',p,se,n, ['RANDOM / INDEPENDENT: '+random,'5% POPULATION CONDITION: '+population_check,'SUCCESS / FAILURE: '+shape,'SE=sqrt(p(1-p)/n)=sqrt(%.4f*%.4f/%d)=%.4f'% (p,1-p,n,base_se)]+ (['FINITE POPULATION CORRECTION APPLIED: %.4f'%population_correction]if population_correction!=1 else []),distribution,context,normal and random!='FAIL'and (population_correction==1),find_probability,'p',None, ('STCLTXP','proportion_fallback',exact_p,n,random,details[0]))
from STCLTX0 import read_event,design,show,bars
def proportion_fallback(p,n,random,population,defer=False):
 model=design(random,population)
 if model=='0':
  return
 if model=='3':
  c.view('EXACT METHOD NEEDS A MODEL', ['DEPENDENT OUTCOMES NEED THEIR JOINT DISTRIBUTION.'])
  return
 if model=='2':
  population=population or c.read_int('POPULATION SIZE N: ')
  inferred=c.rmul(p, (population,1))
  targets=inferred[0]if inferred[1]==1 else c.read_int('EXACT POPULATION SUCCESS COUNT K: ')
  if not 1<=n<=population or not 0<=targets<=population:
   raise ValueError('REQUIRE 0<=K<=N AND 1<=n<=N')
  model_lines= ['EXACT HYPERGEOMETRIC; WITHOUT REPLACEMENT.','N=%d; K=%d; n=%d'% (population,targets,n)]
 else:
  model_lines= ['EXACT BINOMIAL; INDEPENDENT TRIALS.','n=%d; p=%s'% (n,c.exact_text(p))]
 c.view('SWITCH TO EXACT PROPORTION',model_lines+ ['p-hat=X/n; USE PROPORTION CUTOFFS.'])
 event=read_event()
 if event is None:
  return
 op,a,b=event
 counts= (op,c.rmul(a, (n,1)),c.rmul(b, (n,1)))
 if model=='2':
  probability=c.call('STHGMATH','event_probability',population,targets,n,counts)
  low,high= (max(0,n-population+targets),min(n,targets))
 else:
  probability=c.call('STBHELP','binomial_exact_event',n,p,counts)
  low,high= (0,n)
 return show('EXACT SAMPLE PROPORTION',probability,event,model_lines+bars(low,high,counts)+ ['COUNT AXIS X; p-hat=X/n.'], ('STGBARS','show', (('hyper',population,targets,n)if model=='2'else ('binomial',n,p),counts,'EXACT SAMPLE PROPORTION',False,n)),defer)
