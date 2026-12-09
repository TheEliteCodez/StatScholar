import STCORE as c
from STAFMT import Lines
from STWNUM import num
from STBW2 import event_bounds,floor_ratio,ceil_ratio,translation
def answer_page(n,p,event,answer,style,places,math_text):
 return c.call('STAFMT','Chain', ['ANSWER='+c.answer_text(answer,style,places),'n=%d; p=%.6g'% (n,c.number(p)),'MEAN=%.5g; SD=%.5g'% (n*c.number(p), (n*c.number(p)* (1-c.number(p)))**0.5),math_text,'RIGHT: STATS / USUAL / z'if c.HAS_KEYS else'ENTER: STATS / USUAL / z'],work(n,p,event,answer))
def work(n,p,event,answer=None):
 op,a,b=event
 q=c.radd((1,1), (-p[0],p[1]))
 complement=op in ('>=','>','!=')
 if op=='>=':
  low,high= (0,ceil_ratio(a)-1)
 elif op=='>':
  low,high= (0,floor_ratio(a))
 elif op=='!=':
  low,high=event_bounds(n, ('=',a,0))
 else:
  low,high=event_bounds(n,event)
 low,high= (max(0,low),min(n,high))
 count=max(0,high-low+1)
 if answer is None:
  answer=c.call('STBHELP','binomial_exact_event',n,p,event)
 command=translation(n,p,event)[2]
 p_text,q_text=num(p),num(q)
 def row(i):
  if i==0:
   return'P(X=k)=C(n,k)*p^k*q^(n-k)'
  if i==1:
   return'n=%d; p=%s; q=1-%s=%s'% (n,p_text,p_text,q_text)
  if i==2:
   return'P=1-('if complement else'P=('
  if i==count+3:
   return ('0'if not count else'')+') = '+num(answer)
  if i==count+4:
   return command
  k=low+i-3
  return ('+ 'if i>3 else'')+'C(%d,%d)*(%s)^%d*(%s)^%d'% (n,k,p_text,k,q_text,n-k)
 return Lines(count+5,row)
