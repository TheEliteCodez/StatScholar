import STCORE as c
def choose():
 return c.menu('STUDENT t DISTRIBUTION', [('1','CRITICAL t*: CONFIDENCE + df'), ('2','FIND A t PROBABILITY'), ('3','FIND A t PERCENTILE'), ('4','CRITICAL t*: OTHER INPUTS'), ('5','DRAW / INTERPRET t CURVE')])

def t_menu():
 while True:
  key=choose()
  if key=='0':
   return
  if key=='1':
   c.call('STCRTIN','critical_session','t','1',True)
  elif key=='2':
   degrees=c.read_number('DEGREES OF FREEDOM df: ')
   event=c.menu('t PROBABILITY EVENT', [('1','BELOW A VALUE'), ('2','ABOVE A VALUE'), ('3','BETWEEN TWO VALUES')])
   if event=='0':
    continue
   c.call('STTDIST','t_probability_session',degrees,event)
  elif key=='4':
   c.call('STCRTIN','critical_session','t')
  elif key=='5':
   degrees=c.read_number('DEGREES OF FREEDOM df: ')
   if degrees<=0:
    raise ValueError('df MUST BE POSITIVE')
   c.call('STGCPLOT','show','t',0,degrees)
  else:
   degrees=c.read_number('DEGREES OF FREEDOM df: ')
   c.call('STTDIST','percentile_session',degrees)
_read_number=c.read_number
def t_probability_session(degrees,event,defer=False):
 from STTCRIT import t_cdf,t_sf,t_interval
 if degrees<=0:
  raise ValueError('df MUST BE POSITIVE')
 if event=='1':
  value=_read_number('t VALUE: ')
  probability=t_cdf(value,degrees)
  label='P(T < %.4f)'%value
 elif event=='2':
  value=_read_number('t VALUE: ')
  probability=t_sf(value,degrees)
  label='P(T > %.4f)'%value
 else:
  low=_read_number('LOWER t VALUE: ')
  high=_read_number('UPPER t VALUE: ')
  if low>high:
   raise ValueError('LOWER t VALUE MUST NOT EXCEED UPPER t VALUE')
  probability=t_interval(low,high,degrees)
  label='P(%.4f < T < %.4f)'% (low,high)
 probability_text='%.6e (%.6e%%)'% (probability,100*probability)if probability<1e-06 else'%.7f (%.4f%%)'% (probability,100*probability)
 lower,upper= ('-1E99',str(value))if event=='1'else (str(value),'1E99')if event=='2'else (str(low),str(high))
 result=('STUDENT t PROBABILITY', ['P=%.7g; df=%.6g'% (probability,degrees),'DEGREES OF FREEDOM df=%g'%degrees,label,'tcdf('+lower+','+upper+','+str(degrees)+')','PROBABILITY='+probability_text]+c.call('STGINTR','curve','t',0,degrees,event, (low,high)if event=='3'else (value,)))
 if defer:
  return result
 c.view(*result)

def percentile_session(degrees,defer=False):
 request=c.call('STDIST','cutoff_request')
 if request is None:
  return
 probability,shading,work=request
 value=c.call('STTCRIT','t_quantile',probability,degrees)
 answer='t CUTOFF=%.6f'%value
 first=('t PERCENTILE ANSWER',[answer,'df=%g'%degrees,'AREA TO LEFT=%.6f'%probability]+work)
 if not defer and c.view(*first)in ('back','exit'):
  return
 second=('t PERCENTILE',[answer,'df=%g; AREA TO LEFT=%.4f (%.2f%%)'% (degrees,probability,100*probability),'t CUTOFF=%.6f'%value]+c.call('STGINTR','curve','t',0,degrees,shading,(value,)))
 if defer:
  return (first,second)
 c.view(*second)

def advance(state,value):
 if state is None or state=='menu':
  key=choose()
  if key=='0':
   return ('done',(),None)
  if key in ('1','4'):
   return ('call',('STCRTIN','critical_session',('t','1',True)if key=='1'else ('t',)),'menu')
  degrees=c.read_number('DEGREES OF FREEDOM df: ')
  if key=='5':
   if degrees<=0:
    raise ValueError('df MUST BE POSITIVE')
   return ('call',('STGCPLOT','show',('t',0,degrees)),'menu')
  if key=='2':
   event=c.menu('t PROBABILITY EVENT',[('1','BELOW A VALUE'),('2','ABOVE A VALUE'),('3','BETWEEN TWO VALUES')])
   if event=='0':
    return advance('menu',None)
   return ('call',('STTDIST','t_probability_session',(degrees,event,True)),'probability')
  return ('call',('STTDIST','percentile_session',(degrees,True)),'percentile')
 if isinstance(state,tuple):
  return advance('menu',None)if value in ('back','exit')else ('view',state[1],'menu')
 if value is None:
  return advance('menu',None)
 if state=='probability':
  return ('view',value,'menu')
 return ('view',value[0],('percentile_viewed',value[1]))
