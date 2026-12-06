import STCORE as c
def choose():
 key=c.menu('DATA / STATISTICS', [('1','RAW LIST OF NUMBERS'), ('2','VALUE + FREQUENCY'), ('3','DISCRETE DISTR: x / P(x)'), ('4','ROW / COLUMN TABLE'), ('5','CATEGORY COUNTS'), ('6','COMPARE TWO DATA SETS'), ('7','PERCENT OF TOTAL'), ('8','CORRELATION / REGRESSION')],page_size=7)
 if key=='0':
  return
 route= (('STDATA2','raw_session'), ('STDMATH1','frequency_data_session'), ('STCOUNT3','distribution_session'), ('STPROB3','two_way_session'), ('STPCT','category_session'), ('STDATA2','compare_session'), ('STPCT','percent_session'), ('STREGSES','session'))[int(key)-1]
 return ('solve',route[0],route[1],route[2:])

SUMMARY_KEYS= ('n','SUM','MEAN','SAMPLE SD Sx','SAMPLE VARIANCE s^2','MIN','Q1','MEDIAN','Q3','MAX','MODE','RANGE','IQR','MIDRANGE')
def data_normal(stats,first,population=False):
 sd=stats['POPULATION SD'if population else'SAMPLE SD Sx']
 if sd=='DNE':
  c.view('DATA', ['NEED TWO VALUES FOR SAMPLE SD'])
  return
 sd=c.as_ratio(str(sd))
 variance=stats['POPULATION VARIANCE'if population else'SAMPLE VARIANCE s^2']
 if first=='1':
  x=c.read_exact('x: ')
  c.call('STNOBS','observation_report',x,stats['MEAN'],sd,variance)
  first=None
 c.call('STNORM3','normal_session',stats['MEAN'],sd,first,variance)
def choose_population(population):
 key=c.menu('VARIANCE / SD USE', [('1','SAMPLE (n-1)'), ('2','POPULATION (n)')])
 return population if key=='0'else key=='2'
def raw_session(values=None):
 return c.call('STDATA2','raw_session',values)
def comparison(a,b):
 return c.call('STDATA2','comparison',a,b)
def compare_session(a=None,boxes=False):
 return c.call('STDATA2','compare_session',a,boxes)
def frequency_data_session():
 return c.call('STDMATH1','frequency_data_session')
