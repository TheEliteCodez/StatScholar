import STCORE as c
def _sample_proportion(find_probability=False):
 args=c.call('STCLTXP','prepare',find_probability)
 if args is not None:
  return c.call('STCLTXE','_result',*args)
def _result(*args):
 action=c.call('STCLTR','_result',*args)
 if action and action[0]=='fallback':
  follow=c.call(*action[1])
  if follow and follow[0]=='EXACT':
   result=c.call('STCLTXE','solve',*follow[1])
   if result and result[0]=='HEIGHTS':
    rows=result[1]
    c.paged_results('EXACT x-bar HEIGHTS',len(rows),lambda i: (c.exact_text(rows[i][0]),rows[i][1]))
from STCLTX0 import read_event,show
def uniform_cdf(x,a,b,n):
 t=c.rdiv(c.rmul(c.radd(x,(-a[0],a[1])),(n,1)),c.radd(b,(-a[0],a[1])))
 if c.compare_exact(t,0)<=0:
  return (0,1)
 if c.compare_exact(t,n)>=0:
  return (1,1)
 total= (0,1)
 for k in range(t[0]//t[1]+1):
  delta=c.radd(t,(-k,1))
  term=c.rmul(((-1)**k*c.call('STCLTXE','ncr',n,k),1),(delta[0]**n,delta[1]**n))
  total=c.radd(total,term)
 factorial=1
 for k in range(2,n+1):
  factorial*=k
 return c.rdiv(total,(factorial,1))
def solve(key,model,mean,sigma,n,population,defer=False):
 if key=='1':
  a=c.read_exact('POPULATION LOWER ENDPOINT a: ')
  b=c.read_exact('POPULATION UPPER ENDPOINT b: ')
  if c.compare_exact(a,b)>=0:
   raise ValueError('REQUIRE a<b')
  lines= ['EXACT MEAN OF %d INDEPENDENT UNIFORMS.'%n,'POPULATION [a,b]=[%s,%s]'% (c.exact_text(a),c.exact_text(b)),'SUPPORT a TO b; CENTER=(a+b)/2.','SD=(b-a)/sqrt(12*n).']
  width=c.number(c.radd(b,(-a[0],a[1])))
  lines+= ['CENTER=%.4f; SD=%.4f'% (c.number(c.radd(a,b))/2,width/ (12*n)**0.5)]
 else:
  if model=='2':
   values=c.call('STZCRIT','read_raw','ENTIRE FINITE POPULATION')
   if n>len(values)or (population is not None and len(values)!=population):
    raise ValueError('NEED ALL N VALUES AND n<=N')
   ways= [{}for i in range(n+1)]
   ways[0][0,1]=1
   for i,x in enumerate(values):
    for j in range(min(n,i+1),0,-1):
     for total,count in ways[j-1].items():
      value=c.radd(total,x)
      ways[j][value]=ways[j].get(value,0)+count
   denom=c.call('STCLTXE','ncr',len(values),n)
   sums= {x:c.ratio(count,denom)for x,count in ways[n].items()}
  else:
   rows,approximate=c.call('STCOUNT4','read_distribution')
   if approximate or any((c.compare_exact(p,0)<0 for x,p in rows))or c.rsum((p for x,p in rows))!= (1,1):
    raise ValueError('EXACT METHOD NEEDS NONNEGATIVE P SUMMING TO 1')
   sums= {(0,1): (1,1)}
   for i in range(n):
    next_sums= {}
    for total,prob in sums.items():
     for x,p in rows:
      value=c.radd(total,x)
      next_sums[value]=c.radd(next_sums.get(value,(0,1)),c.rmul(prob,p))
    sums=next_sums
  rows= [(c.rdiv(x,(n,1)),p)for x,p in sums.items()]
  lines= ['EXACT DISCRETE SAMPLE MEAN; n=%d.'%n,'RANDOM WITHOUT REPLACEMENT.'if model=='2'else'INDEPENDENT DRAWS FROM ENTERED TABLE.']
  actual_mean,variance,sd=c.call('STCOUNT4','distribution_moments',rows)
  lines+= ['CENTER=%s; SD=%.4f'% (c.exact_text(actual_mean),sd)]
 lines+= ['ENTERED ENDPOINTS / TABLE DEFINE THE EXACT MODEL.','ORIGINAL mu=%.4f; SD=%.4f; n=%d'% (mean,sigma,n)]
 c.view('SWITCH TO EXACT SAMPLE MEAN',lines)
 event=read_event()
 if event is None:
  return
 op,low,high=event
 if key=='1':
  left=uniform_cdf(low,a,b,n)
  probability=left if op=='<'else c.radd((1,1),(-left[0],left[1]))if op=='>'else c.radd(uniform_cdf(high,a,b,n),(-left[0],left[1]))
 else:
  probability=c.call('STCOUNT4','table_probability',rows,event)
 graph= ('STGUMEA','show',(c.number(a),c.number(b),n,event,c.number(probability)))if key=='1'else ('STGBARS','show',(('rows',sorted(rows,key=lambda row:c.number(row[0]))),event,'EXACT SAMPLE MEAN'))
 result=show('EXACT SAMPLE MEAN',probability,event,lines,graph,defer)
 if key=='2':
  rows=sorted(rows,key=lambda row:c.number(row[0]))
  if defer:
   return (result[0],result[1],rows)
  return ('HEIGHTS',rows)
 return result
from STCOMB import factorial,ncr,npr
