import STCORE as c
def _subtract(a,b):
 return c.radd(a, (-b[0],b[1]))
def _given(both,group):
 return c.rdiv(both,group)if group[0]else'UNDEFINED (GIVEN GROUP HAS P=0)'
def _prob(prompt):
 value=c.read_exact(prompt)
 if c.compare_exact(value,0)<0 or c.compare_exact(value,1)>0:
  raise ValueError('USE A PROBABILITY FROM 0 TO 1')
 return value
def _regions(a,b,both):
 parts= (both,_subtract(a,both),_subtract(b,both),_subtract(_subtract((1,1),a),_subtract(b,both)))
 if any((c.compare_exact(x,0)<0 for x in parts)):
  raise ValueError('A, B AND THEIR OVERLAP ARE INCONSISTENT')
 return parts
def _area(parts,mask):
 value= (0,1)
 for i,p in enumerate(parts):
  if mask&1<<i:
   value=c.radd(value,p)
 return value
