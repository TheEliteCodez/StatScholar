import math
from STTBETA import _log_gamma,_beta_fraction,_regularized_beta
def _t_cdf(value,degrees,nb=None):
 x=degrees/ (degrees+value*value)
 tail=0.5*_regularized_beta(x,degrees/2,0.5,nb)
 return 1-tail if value>=0 else tail
def t_critical(confidence,degrees):
 if not 0<confidence<1:
  raise ValueError('CONFIDENCE LEVEL MUST BE BETWEEN 0 AND 1')
 return t_quantile((1+confidence)/2,degrees)
def t_cdf(value,degrees):
 if degrees<=0:
  raise ValueError('df MUST BE POSITIVE')
 return _t_cdf(value,degrees)
def t_sf(value,degrees):
 return t_cdf(-value,degrees)
def t_interval(low,high,degrees):
 if low>high:
  raise ValueError('LOWER t VALUE MUST NOT EXCEED UPPER t VALUE')
 if low>=0:
  return t_sf(low,degrees)-t_sf(high,degrees)
 if high<=0:
  return t_cdf(high,degrees)-t_cdf(low,degrees)
 return 1-t_cdf(low,degrees)-t_sf(high,degrees)
def t_quantile(probability,degrees):
 if not 0<probability<1:
  raise ValueError('AREA TO LEFT MUST BE BETWEEN 0 AND 1')
 if degrees<=0:
  raise ValueError('df MUST BE POSITIVE')
 if probability==0.5:return 0.0
 if probability<0.5:return-t_quantile(1-probability,degrees)
 a=degrees/2
 nb=_log_gamma(a+0.5)-_log_gamma(a)-_log_gamma(0.5)
 target=1-probability
 scale=nb-0.5*math.log(degrees)
 low,high=0.0,1.0
 while _t_cdf(-high,degrees,nb)>target:
  low=high;high*=2
  if high>1e100:raise ValueError('PERCENTILE IS TOO EXTREME TO CALCULATE')
 x=(low+high)/2
 for i in range(60):
  tail=_t_cdf(-x,degrees,nb)
  if abs(tail-target)<=target*1e-12:return x
  if tail>target:low=x
  else:high=x
  density=math.exp(scale-(degrees+1)/2*math.log(1+x*x/degrees))
  new=x+(tail-target)/density
  x=new if low<new<high else(low+high)/2
 return x
def regression_inference(ts,df,alpha):
 return (t_critical(1-alpha,df),0.0 if ts is None else 2*t_sf(abs(ts),df))

def one_mean(mean,sd,n,confidence):
 if sd<0 or n<2:
  raise ValueError('SD MUST BE NONNEGATIVE AND n MUST BE AT LEAST 2')
 critical=t_critical(confidence,n-1)
 se=sd/n**0.5
 return (mean,se,critical,(mean-critical*se,mean+critical*se))
