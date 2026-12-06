import STCORE as c
_read_number=c.read_number
def _read_confidence():
 while True:
  confidence=_read_number('CONFIDENCE LEVEL (E.G. 95%): ')
  if 0<confidence<1:
   return confidence
  print('ENTER A PERCENT OR DECIMAL BETWEEN 0 AND 1')
def _show_result(*args,**kwargs):
 return c.call('STCIRES','render',args,kwargs)
def _show_zstar(*args):
 return c.call('STCIRES','_show_zstar',*args)

def _result(defer,*args,**kwargs):
 if defer:
  return ('render',(args,kwargs),None)
 return _show_result(*args,**kwargs)

def choose(defer=False):
 routes= (('STCINUM','_one_proportion'),('STCINUM','_one_proportion_estimate'),('STCIMEAN','_one_mean'),('STCINUM','_two_proportions'),('STCIMEAN','_two_means'),('STCIMOE','_margin_error'),('STCIMOE','_interval_from_estimate_and_margin'))
 key=c.menu('CONFIDENCE INTERVAL / MOE',[(str(i+1),label)for i,label in enumerate(('ONE PROPORTION: x,n','ONE PROPORTION: p-hat,n',"ONE MEAN: x-bar,s,n / raw #'s",'TWO PROPORTIONS',"TWO MEANS / raw #'s",'MARGIN OF ERROR','GIVEN CENTER + MARGIN','PAIRED ORIGINAL MEASUREMENTS'))])
 if key=='0':
  return
 if key=='8':
  return ('STPAIRIP','session',(False,))
 module,function=routes[int(key)-1]
 return (module,function,(None,defer)if key=='3'else(defer,))

def menu():
 while True:
  route=choose()
  if route is None:
   return
  c.call(route[0],route[1],*route[2])

def advance(state,value):
 if state is None or state=='menu':
  route=choose(True)
  if route is None:
   return ('done',(),None)
  return ('call',route,'collected')
 if state=='collected':
  if value is None:
   return advance('menu',None)
  operation,payload,follow=value
  next_state=('rendered',follow)
  if operation=='render':
   return ('call',('STCIRES','render',payload),next_state)
  if operation=='zstar':
   return ('call',('STCIRES','_show_zstar',payload),next_state)
  return ('call',('STCIRES','show_interval',payload),next_state)
 follow=state[1]
 if follow:
  return ('call',('STCIMEAN','reference_check',follow),'menu')
 return advance('menu',None)
