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
 boundary=ts if region=='p'else critical[0]if alt=='<'else critical[-1]
 bounds= (boundary,)if alt!='!='else (-abs(boundary),abs(boundary))
 for i,score in enumerate(bounds):
  middle= (score-extent)/2 if alt=='<'or (alt=='!='and i==0)else (score+extent)/2
  area= (probability if region=='p'else setup['alpha'])/ (2 if alt=='!='else 1)
  text= ('p'if region=='p'else'alpha')+ ('/2'if alt=='!='else'')+'=%.4g'%area
  rows.append((False,text,at(middle),100- (100-height(middle,df))/2,BLUE if region=='p'else RED))
 return rows
