import math
import STCORE as c
from STCORE import rdiv,compare_exact,radd,rmul
from STEFMT import exact_text
def sub(a,b):
 return radd(a, (-b[0],b[1]))
def finish(ordered,n,total,mean,var,pop,q1,med,q3,mode):
 result= {'n':n,'SUM':total,'MEAN':mean,'SAMPLE VARIANCE s^2':var,'SAMPLE SD Sx':math.sqrt(c.number(var))if n>1 else'DNE','POPULATION VARIANCE':pop,'POPULATION SD':math.sqrt(c.number(pop)),'MIN':ordered[0],'Q1':q1,'MEDIAN':med,'Q3':q3,'MAX':ordered[-1],'MODE':mode,'RANGE':sub(ordered[-1],ordered[0]),'IQR':sub(q3,q1)if n>1 else'DNE','MIDRANGE':rdiv(radd(ordered[0],ordered[-1]), (2,1))}
 if n>1:
  distance=rmul(result['IQR'], (3,2))
  lo,hi= (sub(q1,distance),radd(q3,distance))
  inside= [x for x in ordered if compare_exact(x,lo)>=0 and compare_exact(x,hi)<=0]
  result.update({'LOWER FENCE':lo,'UPPER FENCE':hi,'LOW WHISKER':inside[0],'HIGH WHISKER':inside[-1],'OUTLIERS':','.join((exact_text(x)for x in ordered if compare_exact(x,lo)<0 or compare_exact(x,hi)>0))or'NONE'})
 return result
