import STCORE
RAW_LIMIT=100
def value_counts(values):
 return STCORE.call('STDMATH1','value_counts',values)
def read_raw(title):
 return STCORE.call('STZCRIT','read_raw',title)
def dotplot_rows(values):
 rows=value_counts(values)
 if all((x[1]==1 for x,f in rows))and rows[-1][0][0]-rows[0][0][0]<RAW_LIMIT:
  counts=dict(rows)
  return [((x,1),counts.get((x,1),0))for x in range(rows[0][0][0],rows[-1][0][0]+1)]
 return rows
def dotplot_session(values=None):
 values=read_raw('GRAPH > DOTPLOT')if values is None else values
 rows=dotplot_rows(values)
 graph= ('STGRT','paint',(rows,'DOTPLOT'))
 if STCORE.ON_TI:
  STCORE.show_graph(graph)
 gaps=all(x[1]==1 for x,f in rows)and rows[-1][0][0]-rows[0][0][0]<RAW_LIMIT
 STCORE.paged_results('GRAPH > DOTPLOT COUNTS',len(rows),lambda i: (STCORE.exact_text(rows[i][0]),rows[i][1]),['VALUE / COUNT','INTEGER GAPS: COUNT 0'if gaps else'OBSERVED VALUES ONLY'],drawing=[],graph=graph)
def paint(rows,title='DOTPLOT'):
 from STGPEN import frame,line,ink,scale,dot,number,BLACK
 n=len(rows)
 if not n:
  return False
 ymax=max((number(r[-1])for r in rows))or 1
 gap=min((number(rows[i+1][0])-number(rows[i][0])for i in range(n-1)))if n>1 else 1
 if gap<=0:
  gap=1
 low=number(rows[0][0])-gap*0.5
 high=number(rows[-1][0])+gap*0.5
 plt=frame(title,'VALUE / CLASS','COUNT; ROWS 1-%d/%d'% (n,n))
 if plt is None:
  return False
 line(plt,26,160,306,160)
 line(plt,26,40,26,160)
 ink(plt,'%.4g'%ymax,1,40,BLACK)
 for i,(x,f)in enumerate(rows):
  x=number(x)
  at=scale(x,low,high)
  for j in range(int(number(f))):
   dot(plt,at,160-110* (j+1)/ymax)
  if i in (0,n-1):
   ink(plt,'%.4g'%x,at-6,167,BLACK)
 return ('STGKEY','wait',(plt,))
import STCORE as c
def choose():
 key=c.menu('DATA > DRAWING VALUES',[('1','BOXPLOT'),('2','DOTPLOT'),('3','HISTOGRAM'),('4','NORMAL PROBABILITY PLOT VALUES')])
 return {'1': ('STGBOX','boxplot_data'),'2': ('STGRT','dotplot_session'),'3': ('STHIST2','histogram_session'),'4': ('STZCRIT','normal_probability_plot')}.get(key)
def show(ts,df,alpha,p,cv,key):
 try:
  import ti_plotlib as plt
 except ImportError:
  return False
 rejection=key=='1'
 cutoff=cv if rejection else abs(ts)
 extent=max(4,abs(ts)+0.5,cv+0.5)
 at=lambda x:166+140*x/extent
 plt.cls()
 plt.window(0,319,0,209)
 plt.pen('thin','solid')
 plt.color(0,0,0)
 plt.text_at(1,'CORRELATION '+ ('REJECTION'if rejection else'p-VALUE'),'center')
 plt.text_at(2,('t AXIS; df=%d; TWO TAILS'if rejection else'UNDER H0: |t| OR LARGER; df=%d')%df,'center')
 plt.color(210,45,45)
 plt.text_at(3,'CV=+/-%.8g (RED)'%cv,'center')
 plt.color(0,135,55)
 plt.text_at(4,'TS=%.8g (GREEN)'%ts,'center')
 plt.color(0,0,0)
 plt.line(26,54,306,54)
 previous=None
 for i in range(161):
  x=-extent+2*extent*i/160
  px=26+280*i/160
  y=54+70* (1+x*x/df)** (-(df+1)/2)
  if abs(x)>=cutoff:
   plt.color(0,100,210)
   plt.line(px,54,px,y)
  plt.color(0,0,0)
  if previous:
   plt.line(previous[0],previous[1],px,y)
  previous= (px,y)
 plt.color(210,45,45)
 for x in (-cv,cv):
  plt.line(at(x),54,at(x),124)
 plt.color(0,135,55)
 plt.line(at(ts),54,at(ts),124)
 plt.color(0,0,0)
 plt.line(at(0),50,at(0),57)
 plt.text_at(10,'AXIS: %.6g TO %.6g'% (-extent,extent),'center')
 plt.text_at(11,'alpha=%.7g'%alpha if rejection else'p-VALUE=%.7g CHANCE'%p,'center')
 plt.text_at(12,'LEFT = BACK  RIGHT = NEXT','center')
 return c.call('STGKEY','wait',plt)
