import STCORE as c

def dice_count(n,event,value,good):
 total=6**n
 rows=[]
 if n==1 and event in ('2','3','4'):
  faces=[x for x in range(1,7)if x==value]if event=='2'else[x for x in range(1,7)if x<=value]if event=='3'else[x for x in range(1,7)if x>=value]
  rows=['FAVORABLE FACES: '+(', '.join(str(x)for x in faces)or'NONE')]
 elif event in ('2','3','4'):
  rows=['G(v)=SUM_j (-1)^j*C(n,j)*C(v-6j,n)',
   'G(v) COUNTS SUM<=v; j=0..FLOOR((v-n)/6)',
   'G(v)=0 IF v<n; G(v)=6^n IF v>=6n']
  if event=='2':
   rows+=['FAVORABLE=G(%d)-G(%d)=%d'%(value,value-1,good)]
  elif event=='3':
   rows+=['FAVORABLE=G(%d)=%d'%(value,good)]
  else:
   rows+=['FAVORABLE=6^%d-G(%d)=%d'%(n,value-1,good)]
 elif event=='5':
  rows=['P=1-(5/6)^%d'%n]
 elif event=='6':
  rows=['P=C(%d,%d)*(1/6)^%d*(5/6)^(%d-%d)'%(n,value,value,n,value)]if 0<=value<=n else['r OUTSIDE 0..n: P=0']
 elif event=='7':
  rows=['P=(5/6)^%d'%n]
 elif event in ('8','9'):
  rows=['3 EVEN / ODD FACES PER DIE','P=(3/6)^%d'%n]
 elif event=='10':
  rows=['P=1-(3/6)^%d'%n]
 elif event in ('11','12'):
  rows=['P=%d/6^%d'%(6 if event=='11'else 1,n)]
 p=c.ratio(good,total)
 return rows+['P=%d/%d=%s'%(good,total,str(p[0])if p[1]==1 else'%d/%d'%p)]
