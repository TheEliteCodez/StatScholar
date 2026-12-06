import STCORE as c
def cheat_sheet():
 c.view('BINOMIAL > CHEAT SHEET',['EXACTLY r: X=r; PDF(r)','binompdf(n,p,r)','AT MOST r: X<=r; CDF(r)','binomcdf(n,p,r); r INCLUDED','LESS/FEWER r: X<r','binomcdf(n,p,r-1)','AT LEAST r: X>=r','1-binomcdf(n,p,r-1)','MORE THAN r: X>r','1-binomcdf(n,p,r)','a THROUGH b INCLUSIVE:','CDF(b)-CDF(a-1)','AT LEAST ONE: 1-P(0)','1-(1-p)^n FOR INDEPENDENT TRIALS','FOUR BINOMIAL REQUIREMENTS:','FIXED n; TWO OUTCOMES','SAME p; INDEPENDENT TRIALS','SUCCESS=OUTCOME BEING COUNTED','IT CAN BE A DEFECT OR FAILURE'])
def parameter_results(kind,n,p):
 import math
 mean=c.rmul((n,1),p)
 variance=c.rmul(mean,c.radd((1,1),(-p[0],p[1])))
 if kind=='tables':
  c.call('STDICE2','discrete_tools',n+1,lambda k: ((k,1),c.call('STBHELP','binomial_exact_ratio',n,p,k)),'BINOMIAL')
 elif kind=='full':
  c.paged_results('BINOMIAL > DISTRIBUTION',n+1,lambda k: ('P('+str(k)+')',c.call('STBHELP','binomial_exact_ratio',n,p,k)),['X=COUNT; BAR HEIGHT=P(X)','SHAPE='+c.call('STBHELP','binomial_shape',p)],drawing=c.call('STGLINES','attach',c.call('STSAMP1','bars',0,n),'STGBARS','show',(('binomial',n,p),None,'BINOMIAL')))
 elif kind=='shape':
  c.results('BINOMIAL > SHAPE',[('CENTER',mean),('SHAPE',c.call('STBHELP','binomial_shape',p))],['CENTER=np; USE WHOLE SHAPE'],graph=('STGBARS','show',(('binomial',n,p),None,'BINOMIAL SHAPE')))
 elif kind=='model':
  c.results('BINOMIAL > DEFINE',[('n',n),('p',p),('X','COUNT OF TARGET OUTCOMES')],['FIXED n; TWO OUTCOMES; SAME p; INDEPENDENT'])
 else:
  cache= {}
  c.call('STBINFO','show_answer',n,p,None,None,'BINOMIAL > MEAN / USUAL',None,(1,20),cache)
  raw=input('CHECK COUNT (ENTER=SKIP): ').strip()
  if raw:
   c.call('STBINFO','show_answer',n,p,('=',c.as_ratio(raw),0),None,'BINOMIAL > COUNT CHECK',None,(1,20),cache)
  if kind=='usual':
   mu,sd,lo,hi,low,high,first=c.call('STBHELP','usual_counts',n,p)
   c.results('BINOMIAL > EXACT TAILS',[('P(INSIDE)',c.call('STBHELP','binomial_exact_event',n,p,('[]',low,high))),('P(BELOW)',c.call('STBHELP','binomial_exact_event',n,p,('<',low,0))),('P(ABOVE)',c.call('STBHELP','binomial_exact_event',n,p,('>',high,0)))],[])
def event_unusual(answer,event,threshold=(1,20)):
 raw=input('PROBABILITY CUTOFF (ENTER='+c.exact_text(threshold)+'): ').strip()
 threshold=c.as_ratio(raw)if raw else threshold
 c.results('BINOMIAL > EVENT UNUSUAL',[('EVENT',event),('P(EVENT)',answer),('CUTOFF',threshold),('UNUSUAL','YES'if c.compare_exact(answer,threshold)<=0 else'NO')],[])
 return threshold
def tables(n,p):
 c.call('STDICE2','discrete_tools',n+1,lambda k: ((k,1),c.call('STBHELP','binomial_exact_ratio',n,p,k)),'BINOMIAL')
import STCORE
import math
from STCOMB import ncr
def binomial_exact_ratio(n,p,k):
 if k<0 or k>n:
  return (0,1)
 return STCORE.ratio(ncr(n,k)*p[0]**k* (p[1]-p[0])** (n-k),p[1]**n)
def binomial_exact_event(n,p,event):
 a,den=p
 b=den-a
 if a==0:
  return (1,1)if STCORE.event_match(0,*event)else (0,1)
 if b==0:
  return (1,1)if STCORE.event_match(n,*event)else (0,1)
 if event[0]=='=':
  value=STCORE.to_ratio(event[1])
  if value[0]%value[1]:
   return (0,1)
  return binomial_exact_ratio(n,p,value[0]//value[1])
 term=b**n
 numerator=0
 for k in range(n+1):
  if STCORE.event_match(k,*event):
   numerator+=term
  if k<n:
   term=term* (n-k)*a// ((k+1)*b)
 return STCORE.ratio(numerator,den**n)
def usual_counts(n,p):
 exact_p=STCORE.to_ratio(p)
 mean=STCORE.rmul((n,1),exact_p)
 variance=STCORE.rmul(mean,STCORE.radd((1,1),(-exact_p[0],exact_p[1])))
 mu=STCORE.number(mean)
 sd=math.sqrt(STCORE.number(variance))
 lo=mu-2*sd
 hi=mu+2*sd
 start,end= (0,n+1)
 while start<end:
  mid= (start+end)//2
  if STCORE.range_relation(mid,mean,variance)<0:
   start=mid+1
  else:
   end=mid
 low=start
 start,end= (0,n+1)
 while start<end:
  mid= (start+end)//2
  if STCORE.range_relation(mid,mean,variance)<=0:
   start=mid+1
  else:
   end=mid
 high=start-1
 first=start if start<=n else None
 return (mu,sd,lo,hi,low,high,first)
def binomial_shape(p):
 if STCORE.compare_exact(p,0)==0 or STCORE.compare_exact(p,1)==0:
  return'ONE POINT'
 if STCORE.compare_exact(p,(1,2))==0:
  return'SYMMETRIC'
 return'RIGHT SKEW'if STCORE.compare_exact(p,(1,2))<0 else'LEFT SKEW'
