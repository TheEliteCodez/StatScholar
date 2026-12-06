import STCORE as c
def choose():
 key=c.menu('GRAPHS / DATA SHAPE',[('1','SCATTER / REGRESSION'),('2','BOXPLOT'),('3','DOTPLOT'),('4','HISTOGRAM'),('5','INTERPRET SHAPE / NORMALITY'),('6','OUTLIERS'),('7','COMPARE RELATIVE POSITION')])
 if key=='0':
  return
 if key=='6':
  return ('branch','outliers')
 route= {'1': ('STREGSES','session'),'2': ('STGRAPH','boxplot_session'),'3': ('STGRT','dotplot_session'),'4': ('STHIST2','histogram_session'),'5': ('STGRAPH','shape_guide'),'7': ('STNORM4','relative_session')}[key]
 return ('solve',route[0],route[1],route[2:])
import STCORE
RAW_LIMIT=100
def quartiles(values):
 return STCORE.call('STDSUM','quartiles',values)
def read_raw(title='DATA > RAW'):
 return STCORE.call('STZCRIT','read_raw',title)
def sub(a,b):
 return STCORE.call('STDATA2','sub',a,b)
def value_counts(values):
 return STCORE.call('STDMATH1','value_counts',values)
def boxplot_values(values):
 return STCORE.call('STGBOX','boxplot_values',values)
def boxplot_data(values,title='BOXPLOT VALUES / DRAWING',direct=False):
 return STCORE.call('STGBOX','boxplot_data',values,title,direct)
def boxplot_session():
 key=STCORE.menu('BOXPLOT VALUES / DRAWING',[('1','FROM RAW DATA'),('2','FROM 5-NUMBER SUMMARY'),('3','SIDE-BY-SIDE BOXPLOTS')])
 if key=='1':
  boxplot_data(read_raw(),direct=True)
 elif key=='3':
  STCORE.call('STDATA2','compare_session',None,True)
 elif key=='2':
  five= [STCORE.read_exact(k+': ')for k in ('MIN','Q1','MEDIAN','Q3','MAX')]
  iqr=sub(five[3],five[1])
  low=sub(five[1],STCORE.rmul(iqr,(3,2)))
  high=STCORE.radd(five[3],STCORE.rmul(iqr,(3,2)))
  out=STCORE.compare_exact(five[0],low)<0 or STCORE.compare_exact(five[-1],high)>0
  graph= ('STGBOX','paint',(((tuple((STCORE.number(x)for x in five+ [five[0],five[-1]])),()),),))
  if STCORE.ON_TI:
   STCORE.show_graph(graph)
  STCORE.results('GRAPH > BOX > SUMMARY',list(zip(('MIN','Q1','MEDIAN','Q3','MAX'),five))+ [('IQR',iqr),('LOWER FENCE',low),('UPPER FENCE',high)],['MODIFIED WHISKERS/OUTLIER LIST REQUIRE RAW DATA'if out else'WHISKERS TO MIN AND MAX'],drawing=[],graph=graph)
def dotplot_rows(values):
 return STCORE.call('STGRT','dotplot_rows',values)
def dotplot_session(values=None):
 return STCORE.call('STGRT','dotplot_session',values)
def raw_outliers():
 boxplot_data(read_raw('GRAPH > OUTLIERS'))
def shape_guide():
 while True:
  key=STCORE.menu('INTERPRET GRAPH SHAPE',[('1','NORMAL / SKEW GUIDANCE'),('2','HISTOGRAM DRAWING VALUES'),('3','BOXPLOT DRAWING VALUES')])
  if key=='0':
   return
  if key=='1':
   STCORE.view('SHAPE / NORMALITY',['RIGHT SKEW: LONG RIGHT TAIL','LEFT SKEW: LONG LEFT TAIL','NORMAL-LIKE: SYMMETRIC BELL','CHECK GAPS AND OUTLIERS','MEAN / SD ALONE DO NOT SHOW NORMALITY','USE TI STAT PLOT FOR A DRAWN GRAPH'])
  elif key=='2':
   STCORE.call('STHIST2','histogram_session')
  else:
   boxplot_session()
def menu():
 return c.call('STREGHM','menu')
def read_pairs(minimum=3):
 return c.call('STREGIN','read_pairs',minimum)
def rounded_prediction(result,ylabel):
 return c.call('STREGPR','rounded_prediction',result,ylabel)
def session():
 return c.call('STREGSES','session')
