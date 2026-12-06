import math
import STCORE as c
from STDIST import _number,_probability,_probability_text
def _normal_cdf(value,mean,sd):
 return c.call('STCLTM','normal_cdf', (value-mean)/sd)
def _normal_sf(value,mean,sd):
 return c.call('STCLTM','normal_sf', (value-mean)/sd)
def _normal_interval(low,high,mean,sd):
 zlow= (low-mean)/sd
 zhigh= (high-mean)/sd
 return c.call('STCLTM','normal_interval',zlow,zhigh)
def _normal_probability(mean,sd):
 event=c.menu('NORMAL > FIND PROBABILITY', [('1','BELOW A VALUE'), ('2','ABOVE A VALUE'), ('3','BETWEEN TWO VALUES')])
 if event=='0':
  return
 if event=='1':
  value=_number('VALUE x: ')
  probability=_normal_cdf(value,mean,sd)
  label='P(X < %.4f)'%value
 elif event=='2':
  value=_number('VALUE x: ')
  probability=_normal_sf(value,mean,sd)
  label='P(X > %.4f)'%value
 else:
  low=_number('LOWER VALUE: ')
  high=_number('UPPER VALUE: ')
  if low>high:
   raise ValueError('LOWER VALUE MUST BE <= UPPER')
  probability=_normal_interval(low,high,mean,sd)
  label='P(%.4f < X < %.4f)'% (low,high)
 bounds= (low,high)if event=='3'else (value,)
 lower,upper= ('-1E99',str(value))if event=='1'else (str(value),'1E99')if event=='2'else (str(low),str(high))
 work= ['z=(x-mu)/sigma']+ ['z=(%g-%g)/%g=%.6f'% (x,mean,sd, (x-mean)/sd)for x in bounds]
 work+= ['normalcdf('+lower+','+upper+','+str(mean)+','+str(sd)+')']
 c.view('NORMAL > INDIVIDUAL PROBABILITY',c.summary(['P=%.7g'%probability,'mu=%.6g'%mean,'SD=%.6g'%sd]+ ['z=%.6g'% ((x-mean)/sd)for x in bounds])+ [label,'X: INDIVIDUAL MEASUREMENT','MEAN mu=%.4f; SD sigma=%.4f'% (mean,sd),label,_probability_text(probability)]+work+c.call('STGINTR','curve','NORMAL',mean,sd,event, (low,high)if event=='3'else (value,)))
 raw_count=input('NUMBER OF INDIVIDUALS (ENTER=SKIP): ').strip()
 if raw_count:
  try:
   count=int(raw_count)
  except ValueError:
   raise ValueError('NUMBER OF INDIVIDUALS MUST BE A WHOLE NUMBER')
  if count<0:
   raise ValueError('NUMBER OF INDIVIDUALS MUST NOT BE NEGATIVE')
  c.view('NORMAL > EXPECTED COUNT', ['EXPECTED COUNT=N*P','N=%d; P=%.6f'% (count,probability),'EXPECTED NUMBER=%.4f'% (count*probability)])
