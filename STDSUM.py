import STCORE as c
from STCORE import to_ratio,rdiv,compare_exact,radd,rmul,rsum,exact_sorted
def sub(a,b):
 return radd(a, (-b[0],b[1]))

def median_span(values,start,end):
 length=end-start
 if not length:
  return None
 mid=start+length//2
 return values[mid]if length%2 else rdiv(radd(values[mid-1],values[mid]), (2,1))

def quartiles(values):
 n=len(values)
 return (median_span(values,0,n//2),median_span(values,0,n),median_span(values,(n+1)//2,n))
def prepare(rows):
 counts= {}
 for x,f in rows:
  x=to_ratio(x)
  if f>0:
   counts[x]=counts.get(x,0)+f
 ordered=exact_sorted(counts)
 n=sum(counts.values())
 if not n:
  raise ValueError('NO OBSERVATIONS')
 def at(index):
  running=0
  for x in ordered:
   running+=counts[x]
   if index<running:
    return x
 def middle(start,end):
  length=end-start
  if not length:
   return'DNE'
  m=start+length//2
  return at(m)if length%2 else rdiv(radd(at(m-1),at(m)), (2,1))
 total=rsum((rmul(x, (counts[x],1))for x in ordered))
 mean=rdiv(total, (n,1))
 def squared_deviation(x):
  delta=sub(x,mean)
  return rmul(rmul(delta,delta),(counts[x],1))
 ss=rsum((squared_deviation(x)for x in ordered))
 var=rdiv(ss, (n-1,1))if n>1 else'DNE'
 pop=rdiv(ss, (n,1))
 q1,med,q3= (middle(0,n//2),middle(0,n),middle((n+1)//2,n))
 peak=max(counts.values())
 modes= [x for x in ordered if counts[x]==peak]
 mode='DNE'if peak==1 or (len(modes)==len(ordered)and len(ordered)>1)else c.call('STEFMT','exact_list',modes)
 return (ordered,n,total,mean,var,pop,q1,med,q3,mode)
