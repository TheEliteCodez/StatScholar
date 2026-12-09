import STCORE as c

def observation_report(x,mean,sd,variance=None,inclusive=False):
 variance=c.rmul(sd,sd)if variance is None else variance
 position=usual_classification(x,mean,variance,inclusive)
 low,high=x_value((-2,1),mean,sd),x_value((2,1),mean,sd)
 work=usual_work(mean,sd,low,high)+['z=(x-MEAN)/SD','z=(%s-%s)/%s=%s'%(c.exact_text(x),c.exact_text(mean),c.exact_text(sd),c.exact_text(z_value(x,mean,sd))if sd[0]else'DNE (SD=0)'),'BOUNDARIES UNUSUAL'if inclusive else'BOUNDARIES USUAL']
 if position in('UNUSUALLY LOW','UNUSUALLY HIGH'):
  work+=['%s%s%s: %s'%(c.exact_text(x),('<='if inclusive else'<')if position=='UNUSUALLY LOW'else('>='if inclusive else'>'),c.exact_text(low if position=='UNUSUALLY LOW'else high),position)]
 c.results('VALUE / Z / USUAL',[('x',x),('z',z_value(x,mean,sd)),('MIN USUAL',low),('MAX USUAL',high),('UNUSUAL','NO'if position=='NOT UNUSUAL'else'YES'),('CLASSIFICATION',position)],work,graph=('STGAXIS','paint_position',(c.number(mean),c.number(sd),c.number(x))))

def usual_session(mean,sd):
 inclusive=boundary_rule()
 if inclusive is not None:
  usual_range(mean,sd,inclusive,rule_selected=True)

def usual_range(mean,sd,inclusive,variance=None,rule_selected=False):
 twice_sd=c.rmul((2,1),sd)
 low=c.radd(mean,(-twice_sd[0],twice_sd[1]))
 high=c.radd(mean,twice_sd)
 rule='x<=MIN OR x>=MAX' if inclusive else 'x<MIN OR x>MAX'
 note='RULE SELECTED ABOVE' if rule_selected else 'CHANGE RULE: NORMAL MENU 7'
 c.results('GRAPH > USUAL RANGE',[('MIN USUAL',low),('MAX USUAL',high),('UNUSUAL RULE',rule)],usual_work(mean,sd,low,high)+[note])
 raw=input('CHECK NUMBER (ENTER=SKIP): ').strip()
 if raw:
  observation_report(c.as_ratio(raw),mean,sd,variance,inclusive)

def sub(a,b):
 return c.radd(a,(-b[0],b[1]))

def usual_work(mean,sd,low,high):
 m,s=c.exact_text(mean),c.exact_text(sd)
 return ['MEAN +/- 2 SD','LOW=%s-2*(%s)=%s'%(m,s,c.exact_text(low)),'HIGH=%s+2*(%s)=%s'%(m,s,c.exact_text(high))]
def z_value(x,mean,sd):
 return c.rdiv(sub(x,mean),sd)if sd[0]else'DNE (SD=0)'
def x_value(z,mean,sd):
 return c.radd(mean,c.rmul(z,sd))
def boundary_rule():
 key=c.menu('UNUSUAL BOUNDARIES',[('1','STRICT: x<LOW OR x>HIGH'),('2','INCLUSIVE: x<=LOW OR >=HIGH')])
 return None if key=='0'else key=='2'
def usual_classification(x,mean,variance,inclusive=False):
 delta=sub(x,mean)
 cmp=c.compare_exact(c.rmul(delta,delta),c.rmul((4,1),variance))
 if cmp<0 or (cmp==0 and (not inclusive)):
  return'NOT UNUSUAL'
 if delta[0]==0:
  return'BOTH LOW AND HIGH'
 return'UNUSUALLY LOW'if delta[0]<0 else'UNUSUALLY HIGH'

def position_lines(mean,sd,x):
 lines= ['x CENTER='+c.exact_text(mean)+'; z CENTER=0','x TICK SPACING='+c.exact_text(sd)+'; z SPACING=1','x='+c.exact_text(x)]
 return c.call('STGLINES','attach',lines,'STGAXIS','paint_position',(c.number(mean),c.number(sd),c.number(x)))

def normal_menu():
 mean=sd=None
 while True:
  choice=c.call('STNDIST','normal_choice',mean,sd)
  if choice is None:
   return
  key,mean,sd=choice
  choice=None
  if key=='8':
   continue
  if key=='9':
   c.call('STCRTIN','critical_session','z')
  elif key=='4':
   m=c.as_ratio(str(mean)) if mean is not None else None
   s=c.as_ratio(str(sd)) if sd is not None else None
   m,s=c.call('STNORM3','empirical_session',m,s)
   if m is not None:
    mean,sd=c.number(m),c.number(s)
    if sd<=0:
     raise ValueError('SD MUST BE POSITIVE')
  elif key=='1':
   c.call('STNPROB','_normal_probability',mean,sd)
  elif key=='2':
   c.call('STZCRIT','_normal_percentile',mean,sd)
  elif key=='6':
   c.call('STGCPLOT','_normal_axes',mean,sd)
  else:
   m,s=c.as_ratio(str(mean)),c.as_ratio(str(sd))
   if key=='3':
    c.call('STNDIST','z_menu',m,s)
   elif key=='5':
    usual_session(m,s)
   else:
    c.call('STNDIST','z_list',m,s,c.rmul(s,s))
