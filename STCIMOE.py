import STCORE as c
from STCIUI import _read_number,_read_confidence,_show_zstar
def _margin_error(defer=False):
 key=c.menu('MARGIN OF ERROR',[('1','PROPORTION (x,n)'),('2','MEAN (sigma OR estimated s,n)'),('3','PROPORTION (p-hat,n)')])
 if key=='0':
  return
 confidence=_read_confidence()
 if key=='1':
  successes=c.read_int('NUMBER WITH EVENT (successes x): ')
  n=c.read_int('SAMPLE SIZE (n): ')
  estimate,se,critical,margin=c.call('STCICALC','proportion_margin_error',successes,n,confidence)
  values= ['p-hat='+'%.4f'%estimate,'STANDARD ERROR='+'%.4f'%se,'MARGIN OF ERROR='+'%.4f'%margin]
 elif key=='2':
  sigma=_read_number('POPULATION SD sigma (OR SAMPLE SD s): ')
  n=c.read_int('SAMPLE SIZE (n): ')
  se,critical,margin=c.call('STCICALC','mean_margin_error',sigma,n,confidence)
  values= ['STANDARD ERROR='+'%.4f'%se,'MARGIN OF ERROR='+'%.4f'%margin]
 else:
  estimate=_read_number('SAMPLE PROPORTION p-hat (DECIMAL OR PERCENT): ')
  n=c.read_int('SAMPLE SIZE (n): ')
  estimate,se,critical,margin=c.call('STCICALC','proportion_margin_error_estimate',estimate,n,confidence)
  values= ['p-hat='+'%.4f'%estimate,'STANDARD ERROR='+'%.4f'%se,'MARGIN OF ERROR='+'%.4f'%margin]
 values=c.summary(['E=%.6g'%margin,'n=%d'%n,'C=%.5g%%'% (100*confidence),'SE=%.6g'%se,'z*=%.6g'%critical])+values
 values+=c.call('STCIWK','mean_se',sigma,n,se,'sigma')if key=='2'else c.call('STCIWK','prop_se',estimate,n,se)
 if key=='2':
  values+= ['z MARGIN; USING SAMPLE s IN PLACE OF sigma IS APPROXIMATE.']
 if key=='1':
  values+= ['p-hat=x/n=%d/%d=%.10g'% (successes,n,estimate)]
 values+= ['E=z*SE=%.10g*%.10g=%.10g'% (critical,se,margin)]
 if defer:
  return ('zstar',('MARGIN OF ERROR',confidence,critical,values),None)
 _show_zstar('MARGIN OF ERROR',confidence,critical,values)
def _interval_from_estimate_and_margin(defer=False):
 kind=c.menu('GIVEN POINT ESTIMATE + MARGIN OF ERROR',[('1','PROPORTION p-hat'),('2','MEAN x-bar')])
 if kind=='0':
  return
 estimate=_read_number('POINT ESTIMATE / CENTER: ')
 margin=_read_number('MARGIN OF ERROR E: ')
 if margin<0:
  raise ValueError('MARGIN OF ERROR MUST NOT BE NEGATIVE')
 if kind=='1'and (not 0<=estimate<=1):
  raise ValueError('PROPORTION ESTIMATE MUST BE BETWEEN 0 AND 1')
 low,high= (estimate-margin,estimate+margin)
 lines= ['POINT ESTIMATE='+'%.4f'%estimate,'MARGIN OF ERROR E=%.4f'%margin,'INTERVAL=(%.4f, %.4f)'% (low,high)]
 lines+=endpoints(estimate,margin,(low,high))
 if kind=='1':
  lines.append('PROPORTION BOUNDS '+ ('EXTEND OUTSIDE [0,1]; NOT CLAMPED.'if low<0 or high>1 else'ARE WITHIN [0,1].'))
 graph=('STGINTR','show',(estimate,low,high,None,'p-hat'if kind=='1'else'x-bar'))
 if defer:
  return ('view',('INTERVAL FROM ESTIMATE +/- E',lines,graph),None)
 c.view('INTERVAL FROM ESTIMATE +/- E',c.graph_lines(lines,graph))
def prepare(data):
 return c.call('STCIWK','prepare',data)

def num(value):
 return c.call('STCIWK','num',value)

def endpoints(estimate,margin,interval):
 return c.call('STCIWK','endpoints',estimate,margin,interval)

def mean_se(sd,n,se,label='s'):
 return c.call('STCIWK','mean_se',sd,n,se,label)

def prop_se(p,n,se,label='p-hat'):
 return c.call('STCIWK','prop_se',p,n,se,label)

def mean_two(sd1,n1,sd2,n2,se,df):
 return c.call('STCIWK','mean_two',sd1,n1,sd2,n2,se,df)

def prop_two(p1,n1,p2,n2,se):
 return c.call('STCIWK','prop_two',p1,n1,p2,n2,se)
