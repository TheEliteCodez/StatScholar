from STBINFO2 import model_of,fences_of
import STCORE as c
from STCORE import ratio,radd,rmul,to_ratio,compare_exact,range_relation
from STCORE import number
from STEFMT import fixed,exact_text
def page(n,p,event,answer,threshold,cache,target):
 mean,variance,model=model_of(n,p,cache)
 mu,sd,lo,hi,low,high,first=model
 observations= []if event is None else [('LOWER CUTOFF',event[1]), ('UPPER CUTOFF',event[2])]if event[0]in ('[]','()','[)','(]')else [('CUTOFF',event[1])]
 if target-3<len(observations):
  label,x=observations[target-3]
  lower,upper=fences_of(n,p,cache)
  delta=radd(to_ratio(x), (-mean[0],mean[1]))
  z=fixed(number(delta)/sd,4)if sd else'DNE (SD=0)'
  relation=range_relation(x,mean,variance)
  position='UNUSUALLY LOW'if relation<0 else'UNUSUALLY HIGH'if relation>0 else'NOT UNUSUAL'
  outlier=compare_exact(x,lower)<0 or compare_exact(x,upper)>0
  return [label+'='+exact_text(x),'z='+z,'2 SD: '+position,'OUTLIER='+ ('YES'if outlier else'NO'),'z=(X-MEAN)/SD','2 SD UNROUNDED','IQR: Q1/Q3 +/-1.5IQR']
 if answer is not None and target-3==len(observations):
  relation='POINT: P(X=k)'if event and event[0]=='='else'LOWER TAIL'if event and event[0]in('<','<=')else'UPPER TAIL'if event and event[0]in('>','>=')else'EXCLUDE ONE POINT'if event and event[0]=='!='else'INTERVAL EVENT'
  return ['REQUESTED EVENT','P(EVENT)='+fixed(answer,4),'PROBABILITY CUTOFF='+exact_text(threshold),'EVENT UNUSUAL='+ ('YES'if compare_exact(answer,threshold)<=0 else'NO'),'EVENT P VS 2SD',relation,'NEXT: SAME n,p']
 return None
