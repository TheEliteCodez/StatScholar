import STCORE as c

def histogram_table(grouped,unit):
 from STEFMT import exact_text,answer_text
 half=c.rdiv(unit,(2,1))if unit[0]else(0,1)
 lines=[]
 bins=[]
 for low,edge,f,rel,cum in grouped:
  upper=sub(edge,unit)if unit[0]else edge
  lines+=['LIMITS '+exact_text(low)+' TO '+exact_text(upper),'f='+str(f)+' REL='+answer_text(rel)+' CUM='+str(cum)]
  if unit[0]:
   lines.append('BOUNDARIES '+exact_text(sub(low,half))+' TO '+exact_text(sub(edge,half)))
  bins.append((sub(low,half),sub(edge,half),f))
 return lines,bins
def raw_session(values=None):
 # Keep the formatter shared by statistics and summary pages for this session.
 import STEFMT
 values=c.call('STZCRIT','read_raw')if values is None else values
 stats=c.call('STPAIRMD','descriptive',values)
 population=False
 c.data_summary(stats,'DATA > RAW > SUMMARY',False,values)
 while True:
  key=c.menu('DATA > RAW > NEXT', [('1','FULL SUMMARY'), ('2','Z-SCORE A VALUE'), ('3','USUAL / UNUSUAL'), ('4','OUTLIERS / FENCES'), ('5','GRAPH THIS DATA'), ('6','COMPARE ANOTHER LIST'), ('7','CHANGE DATA'), ('8','SAMPLE / POPULATION'), ('9','EDIT ONE VALUE'), ('10','CHECK ALL VALUES'), ('11','LOAD L1'), ('12','CONFIDENCE INTERVAL: MEAN')])
  if key=='0':
   return
  if key=='1':
   c.data_summary(stats,'DATA > RAW > SUMMARY',population,values)
  elif key=='12':
   c.call('STCIMEAN','_one_mean',stats)
  elif key in ('2','3'):
   c.call('STDATA','data_normal',stats,'1'if key=='2'else'5',population)
  elif key=='4':
   c.call('STGBOX','boxplot_data',values)
  elif key=='5':
   route=c.call('STGRT','choose')
   if route:
    stats=None
    if route[1]=='boxplot_data':
     c.call(route[0],route[1],values,'BOXPLOT VALUES / DRAWING',True)
    else:
     c.call(route[0],route[1],values)
    stats=c.call('STPAIRMD','descriptive',values)
  elif key=='6':
   stats=None
   c.call('STDATA2','compare_session',values)
   stats=c.call('STPAIRMD','descriptive',values)
  elif key in ('7','11'):
   values=c.call('STDMATH1','read_os_list','1')if key=='11'else c.call('STZCRIT','read_raw')
   stats=c.call('STPAIRMD','descriptive',values)
   c.data_summary(stats,'DATA > RAW > SUMMARY',population,values)
  elif key=='8':
   population=c.call('STDATA','choose_population',population)
  elif key=='9':
   values=c.call('STDMATH1','edit_raw',values)
   stats=c.call('STPAIRMD','descriptive',values)
   c.data_summary(stats,'DATA > RAW > SUMMARY',population,values)
  elif key=='10':
   rule=c.call('STNOBS','boundary_rule')
   if rule is not None:
    if stats['n']>1 or population:
     c.call('STNDIST','z_list',stats['MEAN'],c.as_ratio(str(stats['POPULATION SD'if population else'SAMPLE SD Sx'])),stats['POPULATION VARIANCE'if population else'SAMPLE VARIANCE s^2'],rule,values)
    else:
     c.view('DATA', ['NEED TWO VALUES FOR SAMPLE SD'])
def comparison(a,b):
 return (c.call('STPAIRMD','descriptive',a),c.call('STPAIRMD','descriptive',b))
def compare_session(a=None,boxes=False):
 a=c.call('STZCRIT','read_raw','DATA > COMPARE > A')if a is None else a
 b=c.call('STZCRIT','read_raw','DATA > COMPARE > B')
 sa=c.call('STPAIRMD','descriptive',a)
 sb=c.call('STPAIRMD','descriptive',b)
 show=True
 population=False
 while True:
  if show and boxes:
   c.call('STDATA2','compare',a,b)
   c.results('GRAPH > SAME SCALE', [('AXIS MIN',c.call('STDATA2','min_exact',a[0],b[0])), ('AXIS MAX',c.call('STDATA2','max_exact',a[-1],b[-1]))], ['USE SAME AXIS AND TICK SPACING'])
   c.call('STGBOX','boxplot_data',a,'GRAPH > BOX A')
   c.call('STGBOX','boxplot_data',b,'GRAPH > BOX B')
  elif show:
   sb=None
   c.data_summary(sa,'DATA > COMPARE > A',population,a)
   sa=None
   sb=c.call('STPAIRMD','descriptive',b)
   c.data_summary(sb,'DATA > COMPARE > B',population,b)
   sa=c.call('STPAIRMD','descriptive',a)
   for title,keys in [('CENTERS', ('MEAN','MEDIAN')), ('SPREAD', ('POPULATION SD','POPULATION VARIANCE','IQR','RANGE')if population else ('SAMPLE SD Sx','SAMPLE VARIANCE s^2','IQR','RANGE'))]:
    c.results('DATA > COMPARE > '+title, [(name+' '+label,stats[label])for label in keys for name,stats in [('A',sa), ('B',sb)]], ['COMPARE EACH MEASURE IN CONTEXT'])
  key=c.menu('DATA > COMPARE', [('1','SHOW AGAIN'), ('2','CHANGE SET A'), ('3','CHANGE SET B'), ('4','SIDE-BY-SIDE BOXPLOTS'), ('5','COMPARE CENTERS / SPREAD'), ('6','USUAL / UNUSUAL BOTH SETS'), ('7','SAMPLE / POPULATION')])
  if key=='0':
   return
  show=key in ('1','2','3','4','5','7')
  if key=='7':
   population=c.call('STDATA','choose_population',population)
  if key=='6':
   rule=c.call('STNOBS','boundary_rule')
   if rule is not None:
    c.call('STNORM4','usual_data',a,sa,'USUAL > A',rule,population)
    c.call('STNORM4','usual_data',b,sb,'USUAL > B',rule,population)
  if key=='4':
   boxes=True
  if key=='5':
   boxes=False
  if key=='2':
   a=c.call('STZCRIT','read_raw','DATA > COMPARE > A')
   sa=c.call('STPAIRMD','descriptive',a)
  if key=='3':
   b=c.call('STZCRIT','read_raw','DATA > COMPARE > B')
   sb=c.call('STPAIRMD','descriptive',b)
def frequency_data_session():
 return c.call('STDMATH1','frequency_data_session')
def compare(a,b):
 boxes= (c.call('STGBOX','summary',a),c.call('STGBOX','summary',b))
 return c.show_graph(('STGBOX','paint', (boxes,)))
compare_exact=c.compare_exact
def sub(a,b):
 return c.radd(a, (-b[0],b[1]))
def median_span(values,start,end):
 return c.call('STDSUM','median_span',values,start,end)
def quartiles(values):
 return c.call('STDSUM','quartiles',values)
def min_exact(a,b):
 return a if compare_exact(a,b)<=0 else b
def max_exact(a,b):
 return a if compare_exact(a,b)>=0 else b
