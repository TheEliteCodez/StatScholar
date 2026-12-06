import STCORE as c
_number=c.read_number
from STDIST import _probability_text
def _uniform_cdf(value,low,high):
 if value<=low:
  return 0.0
 if value>=high:
  return 1.0
 return (value-low)/ (high-low)
def _uniform_probability(low,high):
 event=c.menu('UNIFORM > FIND PROBABILITY', [('1','BELOW A VALUE'), ('2','ABOVE A VALUE'), ('3','BETWEEN TWO VALUES')])
 if event=='0':
  return
 if event=='1':
  value=_number('VALUE x: ')
  probability=_uniform_cdf(value,low,high)
  label='P(X < %.4f)'%value
 elif event=='2':
  value=_number('VALUE x: ')
  probability=1-_uniform_cdf(value,low,high)
  label='P(X > %.4f)'%value
 else:
  lower=_number('LOWER VALUE: ')
  upper=_number('UPPER VALUE: ')
  if lower>upper:
   raise ValueError('LOWER VALUE MUST BE <= UPPER')
  probability=max(0.0,min(upper,high)-max(lower,low))/ (high-low)
  label='P(%.4f < X < %.4f)'% (lower,upper)
 clipped=max(low,min(high,value))-low if event=='1'else high-max(low,min(high,value))if event=='2'else max(0.0,min(upper,high)-max(lower,low))
 work= ['P=SHADED WIDTH/(b-a)','P=%g/(%g-%g)=%.6f'% (clipped,high,low,probability)]
 c.view('UNIFORM > PROBABILITY', ['P=%.7g; a=%.5g; b=%.5g'% (probability,low,high),'X UNIFORM ON [%.4f, %.4f]'% (low,high),label,_probability_text(probability)]+work+c.call('STGINTR','curve','UNIFORM',low,high,event, (lower,upper)if event=='3'else (value,)))
