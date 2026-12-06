import STCORE as c
_number=c.read_number
def _uniform_percentile(low,high):
 request=c.call('STDIST','cutoff_request')
 if request is None:
  return
 probability,shading,work=request
 cutoff=low+probability* (high-low)
 answer='VALUE CUTOFF x=%.4f'%cutoff
 if c.view('UNIFORM > PERCENTILE ANSWER', [answer,'a=%.6g; b=%.6g'% (low,high),'AREA TO LEFT=%.6f'%probability,'x=a+LEFT AREA*(b-a)']+work)in ('back','exit'):
  return
 c.view('UNIFORM > PERCENTILE', [answer,'X UNIFORM ON [%.4f, %.4f]'% (low,high),'AREA TO LEFT=%.4f (%.2f%%)'% (probability,100*probability),'x=a+LEFT AREA*(b-a)']+ ['x=%g+%g*(%g-%g)=%g'% (low,probability,high,low,cutoff)]+c.call('STGINTR','curve','UNIFORM',low,high,shading, (cutoff,)))
