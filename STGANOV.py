import math
import STCORE as c

def choose(ts,df1,df2,alpha,p,cv):
 key=c.menu('ANOVA F GRAPH',[('1','REJECTION REGION'),('2','p-VALUE REGION')])
 if key=='0':
  return 'back'
 return show(ts,df1,df2,alpha,p,cv,key)

def show(ts,df1,df2,alpha,p,cv,key):
 try:
  import ti_plotlib as plt
 except ImportError:
  c.view('ANOVA F GRAPH',['F AXIS >=0; df=(%d,%d)'%(df1,df2),
   'TS=%.10g; CV=%.10g'%(ts,cv),
   'SHADE RIGHT OF %.10g'%(cv if key=='1'else ts),
   'AREA=%.10g'%(alpha if key=='1'else p)])
  return False
 high=max(1,1.6*cv,1.15*ts)
 rejection=key=='1'
 cutoff=cv if rejection else ts
 detail=df1<2
 mode=max(high/1600,(cutoff if cutoff>0 else cv)if detail else(df1-2)*df2/(df1*(df2+2)))
 a,b=df1/2,df2/2
 def height(x):
  x=max(x,high/1600)
  return math.exp(min(0,(a-1)*math.log(x/mode)-(a+b)*math.log((df2+df1*x)/(df2+df1*mode))))
 plt.cls()
 plt.window(0,319,0,209)
 plt.pen('thin','solid')
 plt.color(0,0,0)
 plt.text_at(1,'ANOVA F '+('REJECTION'if rejection else'p-VALUE UNDER H0'),'center')
 plt.text_at(2,('TAIL SCALED / DENSITY CAPPED; 'if detail else'F AXIS; ')+'df=(%d,%d)'%(df1,df2),'center')
 plt.color(210,45,45)
 plt.text_at(3,'CV=%.8g (RED MARK)'%cv,'center')
 plt.color(0,135,55)
 plt.text_at(4,'F=%.8g (GREEN MARK)'%ts,'center')
 plt.color(0,0,0)
 plt.line(26,54,306,54)
 previous=None
 for i in range(161):
  x=high*i/160
  px=26+280*i/160
  y=54+70*height(x)
  if x>=cutoff:
   plt.color(0,100,210)
   plt.line(px,54,px,y)
  plt.color(0,0,0)
  if previous:
   plt.line(previous[0],previous[1],px,y)
  previous=(px,y)
 for value,color in ((cv,(210,45,45)),(ts,(0,135,55))):
  plt.color(*color)
  px=26+280*value/high
  plt.line(px,54,px,124)
 plt.color(0,0,0)
 plt.text_at(10,'RIGHT OF %.6g; F AXIS 0..%.5g'%(cutoff,high),'center')
 plt.text_at(11,('alpha=%.7g'%alpha)if rejection else'p-VALUE=%.7g CHANCE'%p,'center')
 plt.text_at(12,'LEFT = BACK  RIGHT = NEXT','center')
 return c.call('STGKEY','wait',plt)
