import STCORE as c

def choose():
 key=c.menu('CLT / SAMPLING DISTRIBUTIONS', [('1','MEAN x-bar: DISTRIBUTION'), ('2','MEAN x-bar: PROBABILITY'), ('3','PROPORTION p-hat: DISTRIBUTION'), ('4','PROPORTION p-hat: PROBABILITY')])
 return None if key=='0'else key

def clt_menu():
 while True:
  key=choose()
  if key is None:
   return
  c.call('STCLTMI'if key in ('1','2')else'STCLTXE','_sample_mean'if key in ('1','2')else'_sample_proportion',key in ('2','4'))

def advance(state,value):
 if state is None or state=='menu':
  key=choose()
  if key is None:
   return ('done',(),None)
  return ('call',('STCLTMI'if key in ('1','2')else'STCLTXP','prepare',(key in ('2','4'),)),'collected')
 if state=='collected':
  if value is None:
   return advance('menu',None)
  return ('call',('STCLTR','_result',value+(True,)),'result')
 if state=='result':
  if value is None:
   return advance('menu',None)
  operation,payload,follow=value
  return ('view',payload,('viewed',follow))
 if isinstance(state,tuple):
  route=state[1]
  if state[0]=='heights':
   return ('call',('STCLTX0','heights',(route,)),'menu')if route else advance('menu',None)
  if route:
   return ('call',(route[0],route[1],route[2:]+(True,)),'fallback')
  return advance('menu',None)
 if state=='fallback':
  if value and value[0]=='EXACT':
   return ('call',('STCLTXE','solve',value[1]+(True,)),'exact_result')
 if value and value[0]=='RESULT':
  return ('call',('STCLTX0','render',value[1]),('heights',value[2]))
 if value and value[0]=='view':
  return ('view',value[1],'menu')
 if value and value[0]=='HEIGHTS':
  return ('call',('STCLTX0','heights',(value[1],)),'menu')
 return advance('menu',None)
