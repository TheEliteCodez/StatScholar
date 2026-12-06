from STCIUI import _read_number,_read_confidence,_show_result,_result,_show_zstar
import STCORE as c
def zstar_session():
 critical_session('z')
def tstar_session():
 critical_session('t')
def critical_session(kind,first=None,direct_df=False):
 return c.call('STCRTIN','critical_session',kind,first,direct_df)
def estimate_work(critical,method,side):
 return c.call('STCIEST','estimate_work',critical,method,side)
from STCIUI import _read_number,_read_confidence,_show_result,_result
def _one_mean(stats=None,defer=False):
 source='2'if stats is not None else c.menu('ONE-MEAN INPUT',[('1','SUMMARY (x-bar,s,n)'),('2','RAW MEASUREMENTS')])
 if source=='0':
  return
 if source=='2':
  if stats is None:
   mean,sd,n=c.call('STMEANIN','read_raw','MEASUREMENTS (SAME UNITS)')
  else:
   if stats['n']<2:
    raise ValueError('NEED TWO VALUES FOR A SAMPLE MEAN INTERVAL')
   mean=c.number(stats['MEAN'])
   sd=stats['SAMPLE SD Sx']
   n=stats['n']
 else:
  mean=_read_number('SAMPLE AVERAGE (x-bar): ')
  sd=_read_number('SAMPLE STANDARD DEVIATION (s): ')
  n=c.read_int('SAMPLE SIZE (n): ')
 confidence=_read_confidence()
 estimate,se,critical,interval=c.call('STCICALC','one_mean',mean,sd,n,confidence)
 warning='CHECK RANDOM SAMPLE, OUTLIERS, AND NORMAL/NEAR-NORMAL SHAPE.'
 response=_result(defer,'ONE-MEAN t INTERVAL',estimate,se,critical,interval,confidence,df=n-1,warning=warning,estimate_label='x-bar',parameter='POPULATION MEAN mu',critical_label='t*',input_summary=['INPUT CHECK: x-bar=%.4f; s=%.4f; n=%d'% (mean,sd,n)],work=c.call('STCIWK','mean_se',sd,n,se))
 if defer:
  return (response[0],response[1],(interval,))
 reference_check(interval)

def reference_check(interval):
 raw_reference=input('REFERENCE POPULATION MEAN (ENTER=SKIP): ').strip()
 if raw_reference:
  reference=c.number(c.as_ratio(raw_reference))
  inside=interval[0]<=reference<=interval[1]
  c.view('ONE-MEAN CLAIM CHECK',['REFERENCE MEAN=%.4f'%reference,'REFERENCE IS '+ ('INSIDE'if inside else'OUTSIDE')+' THE CI.','CLAIM IS '+ ('REASONABLE'if inside else'NOT REASONABLE')+' AT THIS CONFIDENCE LEVEL.'])
def _two_means(defer=False):
 first=c.call('STMEANIN','mean_data','GROUP 1')
 if first is None:
  return
 second=c.call('STMEANIN','mean_data','GROUP 2')
 if second is None:
  return
 mean1,sd1,n1=first
 mean2,sd2,n2=second
 confidence=_read_confidence()
 estimate,se,critical,degrees,interval=c.call('STCICALC','two_means',mean1,sd1,n1,mean2,sd2,n2,confidence)
 return _result(defer,'TWO-MEAN t INTERVAL',estimate,se,critical,interval,confidence,df=degrees,summary_inputs=['xbar1=%.6g'%mean1,'s1=%.6g'%sd1,'n1=%d'%n1,'xbar2=%.6g'%mean2,'s2=%.6g'%sd2,'n2=%d'%n2],warning='CHECK INDEPENDENT GROUPS, RANDOMNESS, AND EACH GROUP SHAPE.',estimate_label='x-bar1 - x-bar2',parameter='GROUP 1 - GROUP 2 MEAN DIFFERENCE',critical_label='t*',input_summary=['INPUT CHECK: GROUP 1 x-bar=%.4f, s=%.4f, n=%d'% (mean1,sd1,n1),'GROUP 2 x-bar=%.4f, s=%.4f, n=%d'% (mean2,sd2,n2),'INTERVAL DIRECTION: GROUP 1 - GROUP 2'],work=['PE=x-bar1-x-bar2=%.10g-%.10g=%.10g'% (mean1,mean2,estimate)]+c.call('STCIWK','mean_two',sd1,n1,sd2,n2,se,degrees))
def menu():
 return c.call('STCIUI','menu')

def choose():
 routes= (('STNOBS','normal_menu'),('STBEXTRA','wording_session'),('STSTUDY','prob'),('STSTUDY','data'),('STSTUDY','graphs'),('STSTUDY','study'),('STUNIF','uniform_menu'),('STTDIST','t_menu'),('STCLTMNU','clt_menu'),('STSIZE','_required_sample_size'),('STCIUI','menu'),('STZSCORE','solver_zscore'),('STCRTIN','critical_session'),('STCRTIN','critical_session'),('STHYP','choose'),('STREGHM','menu'))
 key=c.menu('STAT1',(('1','NORMAL DISTRIBUTION'),('2','BINOMIAL'),('3','PROBABILITY'),('4','DATA / STATS'),('5','GRAPHS / DATA SHAPE'),('6','STUDY / CONCEPTS'),('7','UNIFORM DISTRIBUTION'),('8','STUDENT t DISTRIBUTION'),('9','CLT / SAMPLING DISTRIBUTIONS'),('10','SAMPLE SIZE CALCULATOR'),('11','CONFIDENCE INTERVAL / MOE'),('12','Z-SCORE CALCULATOR'),('13','Z* CRITICAL VALUE'),('14','T* CRITICAL VALUE'),('15','HYPOTHESIS TESTING'),('16','LINEAR REGRESSION / CORRELATION')),page_size=6)
 if key=='0':
  return
 module,func=routes[int(key)-1]
 args=('z'if key=='13'else't',)if key in ('13','14')else ()
 return (module,func,args)
