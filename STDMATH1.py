import STCORE as c
def frequency_data_session():
 rows=c.call('STDMATH1','read_frequency_rows')
 population=False
 stats=c.call('STPAIRMD','weighted_stats',rows)
 c.data_summary(stats,'DATA > FREQUENCY',population,None,rows)
 while True:
  key=c.menu('DATA > FREQUENCY > NEXT', [('1','FULL SUMMARY / FENCES'), ('2','HISTOGRAM / GROUP CLASSES'), ('3','CHANGE DATA'), ('4','RELATIVE / CUM / EVENT'), ('5','Z-SCORE A VALUE'), ('6','USUAL / UNUSUAL'), ('7','EDIT ONE ROW'), ('8','SAMPLE / POPULATION'), ('9','CHECK ALL VALUES')])
  if key=='0':
   return
  if key=='3':
   rows=c.call('STDMATH1','read_frequency_rows')
  if key=='7':
   rows=c.call('STDMATH1','edit_frequency',rows)
  if key in ('3','7'):
   stats=c.call('STPAIRMD','weighted_stats',rows)
  if key=='8':
   population=c.call('STDATA','choose_population',population)
  if key in ('1','3','7','8'):
   c.data_summary(stats,'DATA > FREQUENCY',population,None,rows)
  elif key=='2':
   c.call('STHIST2','histogram_session',None,False,rows)
  elif key=='4':
   c.call('STPCT','frequency_tools',rows)
  elif key in ('5','6'):
   c.call('STDATA','data_normal',stats,'1'if key=='5'else'5',population)
  elif key=='9':
   rule=c.call('STNOBS','boundary_rule')
   if rule is not None:
    c.call('STNORM4','usual_data', [x for x,f in rows if f>0],stats,'FREQUENCY OBSERVATIONS',rule,population)
from STCORE import compare_exact,to_ratio
read_exact=c.read_exact
from STCORE import exact_sorted
RAW_LIMIT=100
def sub(a,b):
 return c.call('STDATA2','sub',a,b)
def read_raw(title='DATA > RAW'):
 return c.call('STZCRIT','read_raw',title)
def read_os_list(number='1'):
 try:
  from ti_system import recall_list
 except ImportError:
  raise ValueError('TI LIST IMPORT REQUIRES ti_system.recall_list')
 values=recall_list(number)
 if values is None or not 1<=len(values)<=RAW_LIMIT:
  raise ValueError('L'+number+' MUST CONTAIN 1..100 VALUES')
 return exact_sorted((to_ratio(x)for x in values))
def median_span(values,start,end):
 return c.call('STDSUM','median_span',values,start,end)
def quartiles(values):
 return c.call('STDSUM','quartiles',values)
def descriptive(values):
 return c.call('STPAIRMD','weighted_stats', ((x,1)for x in values))
def value_counts(values):
 counts= {}
 for x in values:
  counts[x]=counts.get(x,0)+1
 return [(x,counts[x])for x in exact_sorted(counts)]
def min_exact(a,b):
 return c.call('STDATA2','min_exact',a,b)
def max_exact(a,b):
 return c.call('STDATA2','max_exact',a,b)
def edit_raw(values):
 c.paged_results('SORTED VALUES / EDIT INDEX',len(values),lambda i: (str(i+1),values[i]))
 index=c.read_size('SORTED INDEX TO CHANGE: ',len(values))-1
 values[index]=read_exact('NEW VALUE: ')
 return exact_sorted(values)
def edit_frequency(rows):
 c.paged_results('FREQUENCY ROWS',len(rows),lambda i: (str(i+1),c.exact_text(rows[i][0])+' COUNT='+str(rows[i][1])))
 index=c.read_size('ROW TO CHANGE: ',len(rows))-1
 x=read_exact('VALUE: ')
 f=c.read_int('FREQUENCY: ')
 if f<0:
  raise ValueError('FREQUENCY MUST BE NONNEGATIVE')
 rows[index]= (x,f)
 return rows
def read_frequency_rows():
 print('EXACT VALUES, NOT CLASS LIMITS')
 rows= []
 for i in range(c.read_size('NUMBER OF ROWS: ',c.MAX_ROWS)):
  x=read_exact('VALUE: ')
  f=c.read_int('FREQUENCY: ')
  if f<0:
   raise ValueError('FREQUENCY MUST BE NONNEGATIVE')
  rows.append((x,f))
 return rows
