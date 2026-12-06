import STCORE as c
_number=c.read_number
def _uniform_cdf(value,low,high):
 return c.call('STUPROB','_uniform_cdf',value,low,high)
def _uniform_probability(low,high):
 return c.call('STUPROB','_uniform_probability',low,high)
def _uniform_percentile(low,high):
 return c.call('STUPCT','_uniform_percentile',low,high)
def _uniform_axes(low,high,draw=True):
 return c.call('STUAXES','_uniform_axes',low,high,draw)
def uniform_menu():
 low=high=None
 while True:
  key=c.menu('UNIFORM DISTRIBUTION', [('1','FIND A PROBABILITY'), ('2','FIND A PERCENTILE / CUTOFF'), ('3','MEAN / VAR / SD / HEIGHT'), ('4','DRAW / LABEL RECTANGLE'), ('5','CHANGE ENDPOINTS a / b')])
  if key=='0':
   return
  if low is None or key=='5':
   low=_number('LOWER ENDPOINT a: ')
   high=_number('UPPER ENDPOINT b: ')
   if low>=high:
    low=high=None
    raise ValueError('UPPER ENDPOINT b MUST EXCEED LOWER ENDPOINT a')
  if key=='1':
   c.call('STUPROB','_uniform_probability',low,high)
  elif key=='2':
   c.call('STUPCT','_uniform_percentile',low,high)
  elif key=='3':
   c.call('STUAXES','_uniform_axes',low,high,False)
  elif key=='4':
   c.call('STUAXES','_uniform_axes',low,high)
