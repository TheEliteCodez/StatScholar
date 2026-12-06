import STCORE as c
def step(index,setup,result,probability,critical,reject):
 null=setup['null']
 alt=setup['alternative']
 alpha=setup['alpha']
 parameter=setup['parameter']
 kind='z'if result['df']is None else't'
 if index==7:
  ts=result['ts']
  df=result['df']
  variable='Z'if df is None else'T'
  distribution='STANDARD NORMAL (z)'if df is None else't DISTRIBUTION; df=%.10g'%df
  if alt=='<':
   work= ['LEFT-TAILED TEST','p=P(%s <= %.10g)'% (variable,ts),'LEFT-TAIL AREA=%.10g'%probability]
  elif alt=='>':
   work= ['RIGHT-TAILED TEST','p=P(%s >= %.10g)'% (variable,ts),'p=1-P(%s <= %.10g)'% (variable,ts),'p=1-%.10g=%.10g'% (1-probability,probability)]
  else:
   work= ['TWO-TAILED TEST','p=P(%s <= -%.10g)+P(%s >= %.10g)'% (variable,abs(ts),variable,abs(ts)),'p=2*P(%s >= %.10g)'% (variable,abs(ts)),'TWO TAILS: p=2*%.10g=%.10g'% (probability/2,probability)]
  return [distribution]+work+ ['p-VALUE=%.10g'%probability]
