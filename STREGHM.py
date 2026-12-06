import STCORE as c

def menu():
 while True:
  key=c.menu('LINEAR REGRESSION',[('1','ENTER DATA / FIT / PREDICT'),('2','REGRESSION DEFINITIONS'),('3','GIVEN EQUATION / r / n')])
  if key=='0':
   return
  c.call('STREGSES'if key=='1'else'STREGD1'if key=='2'else'STREGSUM','menu'if key=='2'else'session')
