import STCORE as c
from STCOMB import ncr
def probability(total,targets,draws,k):
 return c.ratio(ncr(targets,k)*ncr(total-targets,draws-k),ncr(total,draws))
def moments(total,targets,draws):
 import math
 mean=c.ratio(draws*targets,total)
 variance=c.ratio(draws*targets* (total-targets)* (total-draws),total*total* (total-1))if total>1 else (0,1)
 return (mean,variance,math.sqrt(c.number(variance)))
def show_distribution(total,targets,draws,summary=False):
 low=max(0,draws- (total-targets))
 count=min(draws,targets)-low+1
 def row(i):
  if i==count:
   return ('E(X)',c.ratio(draws*targets,total))
  k=low+i
  p=probability(total,targets,draws,k)
  return ('P(X='+str(k)+')',p)
 work= ['C(K,k)*C(N-K,n-k)/C(N,n)','N='+str(total)+' K='+str(targets)+' n='+str(draws),'E(X)=n*K/N','WITHOUT REPLACEMENT']
 if draws==2:
  work+= ['EXACTLY ONE IN TWO:','D THEN G + G THEN D',str(targets)+'/'+str(total)+' * '+str(total-targets)+'/'+str(total-1)+' + '+str(total-targets)+'/'+str(total)+' * '+str(targets)+'/'+str(total-1)]
 c.paged_results('WITHOUT REPLACEMENT TABLE',count+ (1 if summary else 0),row,work,drawing=c.call('STSAMP1','bars',low,low+count-1),graph=('STGBARS','show',(('hyper',total,targets,draws),None,'HYPERGEOMETRIC')))
def event_probability(total,targets,draws,event):
 return c.call('STHGMATH','event_probability',total,targets,draws,event)
def hyper_distribution(npop,targets,draws):
 low=max(0,draws- (npop-targets))
 high=min(draws,targets)
 if high-low+1>c.MAX_ROWS:
  raise ValueError('MAX '+str(c.MAX_ROWS)+' DISTRIBUTION ROWS')
 denom=ncr(npop,draws)
 return [((k,1),c.ratio(ncr(targets,k)*ncr(npop-targets,draws-k),denom))for k in range(low,high+1)]
def bars(low,high,event=None):
 return c.call('STCLTX0','bars',low,high,event)
def venn(total,a,b,both):
 lines= ['RECTANGLE TOTAL='+str(total),'OVERLAP='+str(both),'A ONLY='+str(a-both),'B ONLY='+str(b-both),'OUTSIDE BOTH='+str(total-a-b+both)]
 return c.call('STGLINES','attach',lines,'STGDIAG','venn',(total,a,b,both))
def show(key,total,targets,draws,word):
 if key=='2':
  mean,var,sd=c.call('STSAMP1','moments',total,targets,draws)
  c.results('WITHOUT REPLACEMENT: STATS',[('mu',mean),('VAR',var),('sigma',sd)],['mu=n*K/N','VAR=n*(K/N)*(1-K/N)*(N-n)/(N-1)','SD=SQRT(VAR)'],drawing=c.call('STSAMP1','bars',max(0,draws- (total-targets)),min(draws,targets)),graph=('STGBARS','show',(('hyper',total,targets,draws),None,'HYPERGEOMETRIC')))
 else:
  if word:
   event=c.call('STBW2','read_event',word)
   word=None
  else:
   event= ('>=',1,0)if key=='3'else c.event_input()
  if event is None:
   return
  p=c.call('STSAMP1','event_probability',total,targets,draws,event)
  if key=='4':
   cutoff=c.as_ratio(input('UNUSUAL CUTOFF (ENTER=.05): ').strip()or'.05')
   c.results('WITHOUT REPLACEMENT: UNUSUAL',[('P(EVENT)',p),('UNUSUAL','YES'if c.compare_exact(p,cutoff)<=0 else'NO')],['UNUSUAL IF P<=CUTOFF','CUTOFF='+c.exact_text(cutoff),'USE LOWER TAIL FOR FEW','UPPER TAIL FOR MANY','EVIDENCE UNDER THE MODEL','NOT PROOF OF A CAUSE'])
  else:
   c.results('WITHOUT REPLACEMENT: EVENT',[('P',p)],['WITHOUT REPLACEMENT; HYPERGEOMETRIC','N=%d K=%d n=%d'% (total,targets,draws),'P=SUM(C(K,k)*C(N-K,n-k))/C(N,n)','EVENT: X '+event[0]+' '+c.exact_text(event[1])+ (' TO '+c.exact_text(event[2])if event[0]in ('[]','()','[)','(]')else''),'ADD MATCHING EXACT PROBABILITIES'],drawing=c.call('STSAMP1','bars',max(0,draws- (total-targets)),min(draws,targets),event),graph=('STGBARS','show',(('hyper',total,targets,draws),event,'HYPERGEOMETRIC')))
def sample_tasks(total,targets,draws,word=None):
 while True:
  key='1'if word else c.menu('HYPERGEOMETRIC / SAME DATA',[('1','EVENT PROBABILITY'),('2','MEAN / VAR / SD'),('3','AT LEAST ONE'),('4','UNUSUAL EVENT'),('5','SHOW DISTRIBUTION'),('6','BINOMIAL CONDITIONS'),('7','CHANGE DATA'),('9','BAR HEIGHTS / DRAWING STEPS'),('10','TABLE / CDF / WORK / CUTOFF')])
  if key=='0':
   return
  if key=='7':
   total,targets,draws=c.call('STVENN','read_parameters')
  elif key=='6':
   c.call('STBEXTRA','binomial_conditions')
  elif key in ('5','9'):
   c.call('STSAMP1','show_distribution',total,targets,draws)
   if key=='9':
    c.view('DRAW HISTOGRAM',['x=NUMBER OF TARGETS','BAR HEIGHT=P(X)'])
  elif key=='10':
   low=max(0,draws-total+targets)
   c.call('STDICE2','discrete_tools',min(draws,targets)-low+1,lambda i: ((low+i,1),c.call('STSAMP1','probability',total,targets,draws,low+i)),'HYPERGEOMETRIC')
  else:
   word=c.call('STSAMP1','show',key,total,targets,draws,word)
