import STCORE
def dice_distribution(n,face_count=False):
 if n<1:
  raise ValueError('USE AT LEAST ONE DIE')
 if face_count:
  face=STCORE.read_size('TARGET FACE (1-6): ',6)
  STCORE.call('STDICE2','discrete_tools',n+1,lambda k: ((k,1),STCORE.call('STBHELP','binomial_exact_ratio',n,(1,6),k)),'DICE COUNT FACE '+str(face))
 else:
  STCORE.call('STDICE2','discrete_tools',5*n+1,lambda i: ((n+i,1),STCORE.ratio(STCORE.call('STDICE2','dice_event_count',n,'2',n+i),6**n)),'DICE SUM')
def read_pair_event():
 return STCORE.call('STDEVENT','read_pair_event')
def dice_session(word=None):
 return STCORE.call('STDCMENU','dice_session',word)

import STCORE as c
def prepare(count,row_at):
 from STCORE import rsum
 order= []
 for i in range(count):
  x,p=row_at(i)
  if c.compare_exact(p,0)<0 or c.compare_exact(p,1)>0:
   raise ValueError('TABLE PROBABILITIES MUST BE 0..1')
  at=len(order)
  while at and c.compare_exact(row_at(order[at-1])[0],x)>0:
   at-=1
  order.insert(at,i)
 starts= [i for i in range(count)if i==0 or c.compare_exact(row_at(order[i])[0],row_at(order[i-1])[0])!=0]
 def row(i):
  low=starts[i]
  high=starts[i+1]if i+1<len(starts)else len(order)
  return (row_at(order[low])[0],rsum((row_at(order[j])[1]for j in range(low,high))))
 count=len(starts)
 return [row(i)for i in range(count)]
def discrete_tools(count,row_at,title,approximate=False):
 rows=c.call('STDICE2','prepare',count,row_at)
 row_at=None
 count=len(rows)
 total=c.rsum((p for x,p in rows))
 note= ['X=VALUE; P=P(X=x); CDF=P(X<=x).','SUM P='+c.exact_text(total),'ROUNDED INPUT: APPROXIMATE OUTPUT.'if approximate else'EXACT ENTERED MODEL.']
 drawing=c.call('STSAMP1','bars',c.exact_text(rows[0][0]),c.exact_text(rows[-1][0]))
 while True:
  key=c.menu(title+' > TABLE TOOLS',[('1','PROBABILITY TABLE / BAR HEIGHTS'),('2','CUMULATIVE PROBABILITY TABLE'),('3','WORK TABLE: P, xP, x^2P'),('4','PERCENTILE / DISCRETE CUTOFF'),('5','EXPECTED FREQUENCIES'),('6','MEAN / VAR / SD / SUMS')])
  if key=='0':
   return
  c.call(('STDTQ1','STDTQ2','STDTQ3','STDTQ4','STDTQ5','STCOUNT3')[int(key)-1],'show',key,title,rows,note,drawing,approximate,total)
from STCOMB import ncr
def solver_dice_space():
 n=STCORE.read_int('# DICE: ')
 STCORE.results('C02 DICE OUTCOMES',[('TOTAL',(6**n,1))],['6^'+str(n)])
def dice_sum_at_most(n,value):
 if value<n:
  return 0
 if value>=6*n:
  return 6**n
 count=0
 for j in range(min(n,(value-n)//6)+1):
  term=ncr(n,j)*ncr(value-6*j,n)
  count+=-term if j%2 else term
 return count
def dice_event_count(n,event,value=0):
 total=6**n
 if event=='1':
  return total
 if event=='2':
  return dice_sum_at_most(n,value)-dice_sum_at_most(n,value-1)
 if event=='3':
  return dice_sum_at_most(n,value)
 if event=='4':
  return total-dice_sum_at_most(n,value-1)
 if event=='5':
  return total-5**n
 if event=='6':
  if value<0 or value>n:
   return 0
  return ncr(n,value)*5** (n-value)
 if event=='7':
  return 5**n
 if event in ('8','9'):
  return 3**n
 if event=='10':
  return total-3**n
 if event=='11':
  return 6
 if event=='12':
  return 1
def solver_multi_dice(n=None):
 return STCORE.call('STMDICE2','solver_multi_dice',n)
def word_event(n,word,sum_only=False):
 return STCORE.call('STMDICE2','word_event',n,word,sum_only)
