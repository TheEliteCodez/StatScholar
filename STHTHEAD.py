import math
RED= (210,45,45)
GREEN= (0,135,55)
BLUE= (0,100,210)
def height(score,degrees):
 return 100-60* (math.exp(-score*score/2)if degrees is None else (1+score*score/degrees)** (-(degrees+1)/2))
def prepare(setup,result,probability,critical,region,extent):
 ts=result['ts']
 df=result['df']
 alt=setup['alternative']
 at=lambda x:8+303* (x+extent)/ (2*extent)
 rows= []
 for score in critical:
  rows.append((True,'CV=%.4g'%score,at(score),max(36,height(score,df)-8),RED))
 rows.append((True,'TS=%.4g'%ts,at(ts),max(36,height(ts,df)-8),GREEN))
 return rows
def heading(setup,result,probability,critical,region):
 import ti_plotlib as plt
 BLACK= (0,0,0)
 RED= (210,45,45)
 BLUE= (0,100,210)
 ts=result['ts']
 df=result['df']
 alt=setup['alternative']
 alpha=setup['alpha']
 plt.color(*BLACK)
 kind='z'if df is None else't'
 plt.text_at(1,'STANDARD NORMAL (z)'if df is None else't DISTRIBUTION df=%.5g'%df,'center')
 tail= {'<':'LEFT','>':'RIGHT','!=':'TWO-TAILED'}[alt]
 plt.text_at(2,tail+ (' REJECTION REGION'if region!='p'else' p-VALUE REGION'),'center')
 if region=='p':
  plt.text_at(10,'SHADE '+ ('LEFT OF TS'if alt=='<'else'RIGHT OF TS'if alt=='>'else'BEYOND +/-abs(TS)'),'center')
  plt.color(*BLUE)
  plt.text_at(11,'p-VALUE=%.6g'%probability,'center')
 else:
  comparison='TS'if alt!='!='else'|TS|'
  a,b= (abs(ts),critical[-1])if alt=='!='else (ts,critical[0])
  comparison+=' > CV'if a>b else' < CV'if a<b else' = CV'
  plt.text_at(10,comparison+ (': REJECT H0'if probability<=alpha else': FAIL TO REJECT H0'),'center')
  plt.color(*RED)
  plt.text_at(11,'alpha=%.6g'%alpha,'center')
 plt.color(*BLACK)
 plt.text_at(12,'LEFT/CLEAR:BACK ENTER:NEXT','center')
 return plt
from STGINK import line,ink,tag
def labels(rows):
 import ti_plotlib as plt
 boxes= []
 for stem,text,x,y,color in rows:
  if stem:
   plt.color(*color)
   line(plt,x,100,x,y)
  tag(plt,text,x,y,color,boxes)
