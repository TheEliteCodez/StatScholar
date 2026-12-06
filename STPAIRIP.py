import STCORE as c
def session(test=True):
 data=c.call('STPAIRIP','prepare',test)
 if data is not None:
  return review(test,data)
def review(test,data):
 state=value=None
 while True:
  operation,args,state=c.call('STPAIRUI','advance',test,data,state,value)
  value=None
  if operation=='done':
   return
  if operation=='call':
   value=c.call(*args)
  elif operation=='plot':
   value=c.ht_plot(*args)
  elif operation=='view':
   value=c.view(*args)
  else:
   value=c.menu(*args)
  args=None
def prepare(test=True):
 data=c.call('STPAIRIP','collect',test)
 if data is not None:
  return c.call('STPAIRMD','prepare',data)
def collect(test=True):
 points=c.call('STREGIN','read_pairs',2)
 if points is None:
  return
 first=input('FIRST MEASUREMENT LABEL: ').strip()or'FIRST'
 second=input('SECOND MEASUREMENT LABEL: ').strip()or'SECOND'
 direction=c.menu('PAIRED DIFFERENCE d', [('1',first+' MINUS '+second), ('2',second+' MINUS '+first)])
 if direction=='0':
  return
 sign=1 if direction=='1'else-1
 label=first+' MINUS '+second if sign==1 else second+' MINUS '+first
 differences= [c.to_ratio(sign* (x-y))for x,y in points]
 n=len(differences)
 setup=c.call('STHTIN','setup','mu_d')if test else None
 if test and setup is None:
  return
 random=setup['random']if test else c.call('STHTIN','check','RANDOM INDEPENDENT PAIRS?')
 if random is None:
  return
 normal=c.call('STHTIN','check','DIFFERENCES NORMAL / NO STRONG SKEW?')if n<=30 else'n > 30; CHECK EXTREME OUTLIERS'
 if normal is None:
  return
 confidence=c.read_number('CONFIDENCE LEVEL (94% OR .94): ')
 return (points,first,second,sign,label,differences,n,setup,random,normal,confidence)
def show(data):
 lines=c.call('STCIWK','prepare',data)
 lines=lines+c.call('STGINTR','prepare',data)
 c.view('PAIRED CONFIDENCE INTERVAL',lines)
