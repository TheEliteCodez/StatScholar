import STCORE as c
from STCORE import ratio,radd,rmul
from STEFMT import fixed,exact_text
from STBINFO2 import model_of,fences_of
def page(n,p,event,answer,threshold,cache,target):
 if target==2:
  lower,upper=fences_of(n,p,cache)
  q1,q3=cache['quartiles']
  iqr=q3-q1
  return ['IQR FENCES','Q1='+str(q1),'Q3='+str(q3),'IQR='+str(iqr),'LOWER FENCE='+exact_text(lower),'UPPER FENCE='+exact_text(upper),'CDF QUARTILES']
 mean,variance,model=model_of(n,p,cache)
 mu,sd,lo,hi,low,high,first=model
 if target==0:
  return ['MEAN / SD / USUAL','MEAN='+fixed(mean,4),'SD='+fixed(sd,4),'VARIANCE='+fixed(variance,4),'MIN USUAL='+fixed(lo,4),'MAX USUAL='+fixed(hi,4),'USUAL=MEAN +/- 2SD']
 return ['USUAL COUNTS','MIN COUNT='+str(low),'MAX COUNT='+str(high),'UNUSUALLY LOW='+str(low-1 if low>0 else'NONE'),'UNUSUALLY HIGH='+str(first if first is not None else'NONE'),'BOUNDARIES USUAL','COUNTS 0 TO '+str(n)]
