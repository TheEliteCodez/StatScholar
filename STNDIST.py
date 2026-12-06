import STCORE as c
_number=c.read_number
def _normal_cdf(value,mean,sd):
 return c.call('STNPROB','_normal_cdf',value,mean,sd)
def _normal_sf(value,mean,sd):
 return c.call('STNPROB','_normal_sf',value,mean,sd)
def _normal_interval(low,high,mean,sd):
 return c.call('STNPROB','_normal_interval',low,high,mean,sd)
def _normal_probability(mean,sd):
 return c.call('STNPROB','_normal_probability',mean,sd)
def _normal_percentile(mean,sd):
 return c.call('STZCRIT','_normal_percentile',mean,sd)
def _normal_axes(mean,sd):
 return c.call('STGCPLOT','_normal_axes',mean,sd)
def normal_probability_plot(values=None):
 return c.call('STZCRIT','normal_probability_plot',values)
def normal_menu():
 return c.call('STNOBS','normal_menu')

def normal_choice(mean,sd):
 key=c.menu('NORMAL DISTRIBUTION', [('1','FIND A PROBABILITY'), ('2','FIND A PERCENTILE / CUTOFF'), ('3','Z-SCORE / FIND x'), ('4','EMPIRICAL RULE'), ('5','USUAL / UNUSUAL VALUES'), ('6','DRAW / LABEL x AND z AXES'), ('7','SEVERAL VALUES: z / USUAL / AXES'), ('8','CHANGE MEAN / SD'), ('9','CRITICAL z* VALUE')])
 if key=='0':
  return None
 if key not in ('4','9') and (mean is None or key=='8'):
  mean=_number('POPULATION MEAN mu: ')
  sd=_number('POPULATION SD sigma: ')
  if sd<=0:
   raise ValueError('POPULATION SD sigma MUST BE POSITIVE')
 return key,mean,sd
import STCORE
def sub(a,b):
 return STCORE.call('STNOBS','sub',a,b)
def z_value(x,mean,sd):
 return STCORE.call('STNOBS','z_value',x,mean,sd)
def x_value(z,mean,sd):
 return STCORE.call('STNOBS','x_value',z,mean,sd)
def empirical_percent(k,region='within'):
 return STCORE.call('STNORM3','empirical_percent',k,region)
def empirical_session(mean=None,sd=None):
 return STCORE.call('STNORM3','empirical_session',mean,sd)
def normal_session(mean=None,sd=None,first=None,variance=None,single=False):
 return STCORE.call('STNORM3','normal_session',mean,sd,first,variance,single)
def relative_session():
 return STCORE.call('STNORM4','relative_session')
def z_menu(mean=None,sd=None):
 while True:
  key=STCORE.menu('Z-SCORE / FIND x', [('1','FIND z FROM x'), ('2','FIND x FROM z')])
  if key=='0':
   return
  normal_session(mean,sd,first=key,single=True)
def z_list(mean,sd,variance,inclusive=False,values=None):
 import STNOBS as normal
 owned=values is None
 values=values if values is not None else [c.read_exact('OBSERVATION x: ')for i in range(c.read_size('HOW MANY OBSERVATIONS: ',c.MAX_ROWS))]
 while True:
  key=c.menu('SAVED OBSERVATIONS', [('1','Z / LOW-HIGH REPORT'), ('2','x AND z AXES / MARK VALUES'), ('3','EDIT OBSERVATION'), ('4','BOUNDARY RULE')])
  if key=='0':
   return
  if key=='3':
   if not owned:
    values=list(values)
    owned=True
   index=c.read_size('OBSERVATION NUMBER: ',len(values))-1
   values[index]=c.read_exact('NEW x: ')
   continue
  if key=='4':
   rule=normal.boundary_rule()
   if rule is not None:
    inclusive=rule
   continue
  if key=='1':
   c.results('USUAL LIMITS', [('MIN USUAL',normal.x_value((-2,1),mean,sd)), ('MAX USUAL',normal.x_value((2,1),mean,sd))], ['BOUNDARIES UNUSUAL'if inclusive else'BOUNDARIES USUAL'])
   c.paged_results('OBSERVATION REPORT',len(values),lambda i: ('x='+c.exact_text(values[i]),'z='+c.answer_text(normal.z_value(values[i],mean,sd))+' '+normal.usual_classification(values[i],mean,variance,inclusive)), ['CLASSIFY BEFORE ROUNDING z'])
  else:
   c.call('STNORM4','show_axes','ALIGNED AXES (* = OBSERVATION)',mean,sd,values)
   c.results('LABEL AXES', [('z='+str(z)+' x',normal.x_value((z,1),mean,sd))for z in range(-3,4)], ['CENTER MODEL BELL AT z=0','MARK OBSERVATIONS BELOW AT THEIR z'])
   c.paged_results('MARK OBSERVATIONS',len(values),lambda i: ('x='+c.exact_text(values[i])+' AT z',normal.z_value(values[i],mean,sd)))
