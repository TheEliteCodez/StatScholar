import STCORE as c
def session(table=False,display=True):
 c.heading('CHI-SQUARE INDEPENDENCE'if table else'CHI-SQUARE GOODNESS OF FIT')
 fitted=0
 meta={}
 rt=ct=None
 label=input('POPULATION / CATEGORY LABEL (ENTER=SKIP): ').strip()
 random=c.call('STHTIN','check','RANDOM INDEPENDENT OBSERVATIONS?')
 if random is None:
  return
 alpha=c.read_number('SIGNIFICANCE alpha: ')
 if not 0<alpha<1:
  raise ValueError('USE 0<alpha<1')
 if table:
  nr=c.read_size('ROW COUNT: ',10,2)
  nc=c.read_size('COLUMN COUNT: ',10,2)
  rows= [[c.read_int('COUNT R%d C%d: '% (i+1,j+1))for j in range(nc)]for i in range(nr)]
  expected,ts,df,rt,ct=c.call('STCHIM','independence',rows)
  observed= [o for row in rows for o in row]
 else:
  nr=1
  nc=c.read_size('NUMBER OF CATEGORIES: ',c.MAX_OUTCOMES,2)
  observed= [c.read_int('SURVEY COUNT %d: '% (i+1))for i in range(nc)]
  total=sum(observed)
  while True:
   key=c.menu('CLAIMED MODEL n=%d'%total, [('1','EQUAL SHARES'), ('2','GIVEN EXPECTED COUNTS'), ('3','GIVEN PROPORTIONS / %'),('4','ADD CATEGORY NAMES'),('5','FITTED MODEL PARAMETERS')])
   if key=='0':
    return
   if key=='4':
    meta['labels']=[input('CATEGORY %d NAME: '%(i+1)).strip()or'CATEGORY '+str(i+1)for i in range(nc)]
   elif key=='5':
    fitted=c.read_int('PARAMETERS FITTED FROM SAMPLE: ')
   else:
    break
  c.heading('SURVEY SIZE n=%d'%total)
  print('n=SUM OF OBSERVED COUNTS')
  print('PARAMETERS FITTED=%d'%fitted)
  if key=='3':
   print('MODEL %: .102 OR 10.2%')
  if key=='1':
   expected= [total/nc]*nc
  else:
   expected= [c.read_number(('EXPECTED COUNT 'if key=='2'else'MODEL PROPORTION / % ')+str(i+1)+': ')for i in range(nc)]
   if key=='3':
    if abs(sum(expected)-1)>1e-07:
     raise ValueError('PROBABILITIES MUST SUM TO 1')
    meta['probabilities']=expected[:]
    expected= [total*p for p in expected]
  if key=='1':
   meta['probabilities']=[1/nc]*nc
  ts,df=c.call('STCHIM','goodness',observed,expected,fitted)
 probability=c.call('STCHIM','survival',ts,df)
 cv=c.call('STCHIM','critical',alpha,df)
 payload= (table,label,random,alpha,nc,observed,expected,ts,df,probability,cv,fitted,rt,ct,meta)
 if not display:
  return payload
 return c.call('STCHISH','show',payload)

def expected_session():
 n=c.read_int('SURVEY / SAMPLE SIZE n: ')
 k=c.read_size('NUMBER OF CATEGORIES: ',c.MAX_OUTCOMES,2)
 # Reuse input/format helpers for this calculation; release them on return.
 import STFRAC,STEFMT
 print('PROPORTIONS: .102 OR 10.2%')
 probabilities=[c.read_exact('MODEL PROPORTION / %% %d: '%(i+1))for i in range(k)]
 if c.compare_exact(c.rsum(probabilities),(1,1))!=0:
  raise ValueError('PROPORTIONS MUST SUM TO 1')
 expected=[c.rmul((n,1),p)for p in probabilities]
 work=['E=n*p','n=%d'%n]+['CATEGORY %d: E=%d*(%s)=%s'%(i+1,n,c.exact_text(p),c.exact_text(e))for i,(p,e)in enumerate(zip(probabilities,expected))]
 c.results('EXPECTED CATEGORY COUNTS',[('CATEGORY '+str(i+1),e)for i,e in enumerate(expected)],work)
