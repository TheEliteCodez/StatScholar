import STCORE as c
_read_number=c.read_number
def _event_probability(mean,se,sketch=None):
 event=c.menu('WHAT PROBABILITY IS ASKED?', [('1','BELOW A VALUE'), ('2','ABOVE A VALUE'), ('3','BETWEEN TWO VALUES')])
 if event=='0':
  return None
 if event=='1':
  bound=_read_number('CUTOFF VALUE: ')
  if sketch is not None:
   sketch.extend(['MARK CUTOFF: %.4f'%bound])
  if se==0:
   return ('P(BELOW)',1.0 if mean<bound else 0.0,'BOUNDARY z: DNE (SD=0)')
  z= (bound-mean)/se
  return ('P(BELOW)',c.call('STCLTM','normal_cdf',z),'z=(cutoff-mean)/SE=(%.10g-%.10g)/%.10g=%.4f'% (bound,mean,se,z))
 if event=='2':
  bound=_read_number('CUTOFF VALUE: ')
  if sketch is not None:
   sketch.extend(['MARK CUTOFF: %.4f'%bound])
  if se==0:
   return ('P(ABOVE)',1.0 if mean>bound else 0.0,'BOUNDARY z: DNE (SD=0)')
  z= (bound-mean)/se
  return ('P(ABOVE)',c.call('STCLTM','normal_sf',z),'z=(cutoff-mean)/SE=(%.10g-%.10g)/%.10g=%.4f'% (bound,mean,se,z))
 low=_read_number('LOWER VALUE: ')
 high=_read_number('UPPER VALUE: ')
 if low>high:
  raise ValueError('LOWER VALUE MUST BE <= UPPER')
 if sketch is not None:
  sketch.extend(['MARK LOWER: %.4f'%low,'MARK UPPER: %.4f'%high])
 if se==0:
  probability=1.0 if low<=mean<=high else 0.0
  return ('P(BETWEEN)',probability,'MEAN=%.4f; SE=0'%mean)
 zlow,zhigh= ((low-mean)/se, (high-mean)/se)
 probability=c.call('STCLTM','normal_interval',zlow,zhigh)
 return ('P(BETWEEN)',probability,'z lower=(%.10g-%.10g)/%.10g=%.4f; z upper=(%.10g-%.10g)/%.10g=%.4f'% (low,mean,se,zlow,high,mean,se,zhigh))
