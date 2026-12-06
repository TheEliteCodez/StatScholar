import STCORE as c
def choose():
 key=c.menu('GRAPH > OUTLIERS', [('1','FROM RAW DATA'), ('2','GIVEN Q1 AND Q3')])
 if key=='0':
  return
 route= ('STGRAPH','raw_outliers')if key=='1'else ('STDESC1','solver_outlier')
 return ('once',route[0],route[1],route[2:])
import STCORE
def solver_outlier():
 q1=STCORE.read_exact('Q1: ')
 q3=STCORE.read_exact('Q3: ')
 iqr=STCORE.radd(q3, (-q1[0],q1[1]))
 distance=STCORE.rmul(iqr, (3,2))
 STCORE.results('G03 OUTLIER FENCES', [('IQR',iqr), ('LOWER FENCE',STCORE.radd(q1, (-distance[0],distance[1]))), ('UPPER FENCE',STCORE.radd(q3,distance))], ['Q1-1.5*IQR; Q3+1.5*IQR'])
 while True:
  raw=input('CHECK VALUE (ENTER=DONE): ').strip()
  if not raw:
   return
  x=STCORE.as_ratio(raw)
  low=STCORE.radd(q1, (-distance[0],distance[1]))
  high=STCORE.radd(q3,distance)
  STCORE.results('IQR OUTLIER CHECK', [('x',x), ('OUTLIER','YES'if STCORE.compare_exact(x,low)<0 or STCORE.compare_exact(x,high)>0 else'NO')], ['VALUES ON FENCES ARE NOT OUTLIERS'])
