def summary(values):
 import STCORE as c
 q1,med,q3,iqr,lo,hi,wl,wh,out=c.call('STGBOX','boxplot_values',values)
 return (tuple((c.number(x)for x in (values[0],q1,med,q3,values[-1],wl,wh))),tuple((c.number(x)for x in out)))
def compare(a,b):
 return show((summary(a),summary(b)))
def paint(boxes):
 from STGPEN import frame,line,ink,scale,dot,number,wait,BLACK,BLUE,RED
 low=min((b[0][0]for b in boxes))
 high=max((b[0][4]for b in boxes))
 pad= (high-low)*0.1 or 1
 plt=frame('BOXPLOT'+ (' COMPARISON'if len(boxes)>1 else''),'SAME NUMERIC SCALE','RED DOTS = OUTLIERS')
 if plt is None:
  return False
 at=lambda x:scale(x,low-pad,high+pad)
 line(plt,26,165,306,165)
 ink(plt,'%.5g'%low,at(low)-10,166,BLACK)
 ink(plt,'%.5g'%high,at(high)-10,166,BLACK)
 for i,(box,out)in enumerate(boxes):
  mn,q1,med,q3,mx,wl,wh=box
  y=65+i*60
  plt.color(*BLUE)
  line(plt,at(wl),y,at(wh),y)
  for x in (wl,wh):
   line(plt,at(x),y-8,at(x),y+8)
  for x in (q1,med,q3):
   line(plt,at(x),y-17,at(x),y+17)
  line(plt,at(q1),y-17,at(q3),y-17)
  line(plt,at(q1),y+17,at(q3),y+17)
  for x in out:
   dot(plt,at(x),y,RED)
  for j,x in enumerate((wl,q1,med,q3,wh)):
   ink(plt,'%.4g'%x,at(x)-10,y+20+j%2*9,BLACK)
 return ('STGKEY','wait',(plt,))
def show(boxes):
 import STCORE as c
 return c.show_graph(paint(boxes))
import STCORE
def prepare(values):
 q1,med,q3,iqr,low,high,wl,wh,out=STCORE.call('STGBOX','boxplot_values',values)
 graph= ('STGBOX','paint',(((tuple((STCORE.number(x)for x in (values[0],q1,med,q3,values[-1],wl,wh))),tuple((STCORE.number(x)for x in out))),),))
 return ([('MIN',values[0]),('Q1',q1),('MEDIAN',med),('Q3',q3),('MAX',values[-1]),('IQR',iqr),('LOWER FENCE',low),('UPPER FENCE',high),('LOW WHISKER',wl),('HIGH WHISKER',wh),('OUTLIERS',','.join((STCORE.exact_text(x)for x in out))or'NONE')],[],[],graph)
def boxplot_data(values,title='BOXPLOT VALUES / DRAWING',direct=False):
 answers,steps,drawing,graph=STCORE.call('STGBOX','prepare',values)
 if direct and STCORE.ON_TI:
  STCORE.show_graph(graph)
 STCORE.results(title,answers,steps,drawing=drawing,graph=graph)
def quartiles(values):
 return STCORE.call('STDSUM','quartiles',values)
def sub(a,b):
 return STCORE.radd(a,(-b[0],b[1]))
def boxplot_values(values):
 q1,med,q3=quartiles(values)
 if q1 is None:
  raise ValueError('BOXPLOT NEEDS TWO VALUES')
 iqr=sub(q3,q1)
 low=sub(q1,STCORE.rmul(iqr,(3,2)))
 high=STCORE.radd(q3,STCORE.rmul(iqr,(3,2)))
 inside= [x for x in values if STCORE.compare_exact(x,low)>=0 and STCORE.compare_exact(x,high)<=0]
 outside= [x for x in values if STCORE.compare_exact(x,low)<0 or STCORE.compare_exact(x,high)>0]
 return (q1,med,q3,iqr,low,high,inside[0],inside[-1],outside)
