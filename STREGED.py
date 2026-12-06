import STCORE as c

class Pairs:
 def __init__(self,points):
  self.points=points
 def __len__(self):
  return len(self.points)
 def __iter__(self):
  for i,(x,y)in enumerate(self.points):
   yield '%d: x=%.8g; y=%.8g'%(i+1,x,y)

def remove(points):
 c.view('CURRENT PAIR NUMBERS',Pairs(points))
 while True:
  raw=input('REMOVE PAIR NUMBERS (E.G. 4,7; 0=BACK): ').strip()
  if raw in ('','0'):
   return
  try:
   indices=set(int(x)-1 for x in raw.replace(',',' ').split())
   if not indices or min(indices)<0 or max(indices)>=len(points):
    raise ValueError('USE THE DISPLAYED PAIR NUMBERS')
   if len(points)-len(indices)<3:
    raise ValueError('KEEP AT LEAST 3 PAIRS FOR REGRESSION INFERENCE')
   return [p for i,p in enumerate(points)if i not in indices]
  except ValueError as exc:
   print(str(exc))

def comparison(original,current,alpha):
 rows=[]
 for title,r in (('ORIGINAL DATA',original),('CURRENT DATA',current)):
  rows += [title+'; n=%d'%r['n'],
   'r: UNDEFINED'if r['r']is None else'r=%.10g; r^2=%.10g'%(r['r'],r['r2']),
   'SIGNIFICANT: UNDEFINED'if r['p']is None else'SIGNIFICANT: '+('YES'if r['p']<=alpha else'NO'),
   'SLOPE=%.10g'%r['slope'],
   'yhat=%.10g*x%+.10g'%(r['slope'],r['intercept'])]
 return ('ORIGINAL / REFIT',rows)
