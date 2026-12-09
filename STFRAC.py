import STCORE as c
from STCORE import compare_exact,ratio,rdiv,radd,rmul

def read_values(count):
 return [c.read_exact('VALUE '+str(i+1)+': ')for i in range(count)]
def to_ratio(value):
 if isinstance(value,tuple):
  return value
 if isinstance(value,int):
  return (value,1)
 return c.call('STFRAC','as_ratio',str(value))
def event_match(x,op,a,b=0):
 left=compare_exact(x,a)
 if op=='=':
  return left==0
 if op=='<':
  return left<0
 if op=='<=':
  return left<=0
 if op=='>':
  return left>0
 if op=='>=':
  return left>=0
 if op=='!=':
  return left!=0
 right=compare_exact(x,b)
 if op=='[]':
  return left>=0 and right<=0
 if op=='()':
  return left>0 and right<0
 if op=='[)':
  return left>=0 and right<0
 return left>0 and right<=0
def exact_sorted(values):
 ordered= []
 for value in values:
  i=len(ordered)
  while i>0 and compare_exact(value,ordered[i-1])<0:
   i-=1
  ordered.insert(i,value)
 return ordered
def range_relation(count,mean,variance):
 delta=radd(to_ratio(count), (-mean[0],mean[1]))
 if compare_exact(rmul(delta,delta),rmul((4,1),variance))<=0:
  return 0
 return-1 if delta[0]<0 else 1
def as_ratio(text):
 text=str(text).strip()
 if text.endswith('%'):
  a=as_ratio(text[:-1])
  return ratio(a[0],a[1]*100)
 if'/'in text:
  a,b=text.split('/')
  return rdiv(as_ratio(a),as_ratio(b))
 if'e'in text.lower():
  a,e=text.lower().split('e')
  a=as_ratio(a)
  e=int(e)
  if e>=0:
   return ratio(a[0]*10**e,a[1])
  return ratio(a[0],a[1]*10** (-e))
 sign=-1 if text.startswith('-')else 1
 text=text.lstrip('+-')
 if'.'in text:
  whole,part=text.split('.')
  return ratio(sign*int((whole or'0')+part),10**len(part))
 return ratio(sign*int(text))
