import STCORE as c
_number=c.read_number
import math
def _uniform_axes(low,high,draw=True):
 lines= ['X UNIFORM ON [a,b]=[%.4f, %.4f]'% (low,high),'MEAN=(a+b)/2=%.4f'% ((low+high)/2),'VAR=(b-a)^2/12=%.4f'% ((high-low)**2/12),'SD=(b-a)/sqrt(12)=%.4f'% ((high-low)/math.sqrt(12)),'CONSTANT HEIGHT=1/(b-a)=%.4f'% (1/ (high-low))]
 if draw:
  c.call('STGCPLOT','show','UNIFORM',low,high)
 else:
  c.view('UNIFORM > MEAN / SD / HEIGHT',lines)
