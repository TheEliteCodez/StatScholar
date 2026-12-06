import STCORE as c
class Points:
 def __init__(self,values,scores):
  self.values=values
  self.scores=scores
 def __iter__(self):
  for z,x in zip(self.scores,self.values):
   yield (z,c.number(x))
def prepare(values,method):
 n=len(values)
 scores= []
 for i in range(n):
  rank=i+1
  p= (rank-0.375)/ (n+0.25)if method=='1'else (rank-0.5)/n if method=='2'else rank/ (n+1)
  scores.append(c.call('STZCRIT','standard_normal_quantile',p))
 return Points(values,scores)
def pairs(values,method):
 n=len(values)
 points= []
 for i,x in enumerate(values):
  rank=i+1
  p= (rank-0.375)/ (n+0.25)if method=='1'else (rank-0.5)/n if method=='2'else rank/ (n+1)
  points.append((c.call('STZCRIT','standard_normal_quantile',p),c.number(x)))
 return points
def show(values,method):
 points=pairs(values,method)
 return c.call('STGSCAT','show',points,'NORMAL z','ORDERED x')
def graph(values,method):
 return ('STGSCAT','show',(c.call('STZCRIT','prepare',values,method),'NORMAL z','ORDERED x'))
def table(values,method):
 n=len(values)
 def row_at(index):
  rank=index+1
  if method=='1':
   position= (rank-0.375)/ (n+0.25)
  elif method=='2':
   position= (rank-0.5)/n
  else:
   position=rank/ (n+1)
  quantile=c.call('STZCRIT','standard_normal_quantile',position)
  return (str(rank),'x='+c.exact_text(values[index])+'; normal z=%.4f'%quantile)
 formula= {'1':'BLOM NORMAL SCORES; USE THE CONVENTION THAT MATCHES THE PROVIDED PLOT.','2':'HAZEN NORMAL SCORES; USE THE CONVENTION THAT MATCHES THE PROVIDED PLOT.','3':'RANK/(n+1) NORMAL SCORES; USE THE CONVENTION THAT MATCHES THE PROVIDED PLOT.'}[method]
 method_name= {'1':'BLOM','2':'HAZEN','3':'RANK'}[method]
 graph= ('STZCRIT','graph',(values,method))
 c.paged_results('QQ PLOT > '+method_name+' ORDERED PAIRS',n,row_at,[formula,'ASSESS LINEARITY AND OUTLIERS YOURSELF; NO AUTOMATIC NORMALITY VERDICT.'],drawing=['HORIZONTAL AXIS: NORMAL z.','VERTICAL AXIS: ORDERED x.'],graph=graph)
from STDIST import _number,_probability,_probability_text
def _normal_percentile(mean,sd):
 request=c.call('STDIST','cutoff_request')
 if request is None:
  return
 probability,shading,work=request
 if probability==0:
  cutoff='-INFINITY'
 elif probability==1:
  cutoff='INFINITY'
 else:
  z=c.call('STZCRIT','standard_normal_quantile',probability)
  cutoff=mean+z*sd
 answer='VALUE CUTOFF x='+ ('%.4f'%cutoff if 0<probability<1 else cutoff)
 zanswer='z CUTOFF='+ ('%.4f'%z if 0<probability<1 else cutoff)
 if c.view('NORMAL > PERCENTILE ANSWER',[answer,zanswer,'mu=%.6g; SD=%.6g'% (mean,sd),'AREA TO LEFT=%.6f'%probability,'x=mu+z*sigma']+work)in ('back','exit'):
  return
 c.view('NORMAL > DRAW CUTOFF',[answer,'X: INDIVIDUAL MEASUREMENT','MEAN mu=%.4f; SD sigma=%.4f'% (mean,sd),'AREA TO LEFT=%.4f (%.2f%%)'% (probability,100*probability),zanswer,'invNorm(%g,%g,%g)'% (probability,mean,sd)]+c.call('STGINTR','curve','NORMAL',mean,sd,shading,(cutoff,)))
def normal_probability_plot(values=None):
 if values is None:
  values=c.call('STZCRIT','read_raw','QQ PLOT > RAW MEASUREMENTS')
 if len(values)<2:
  raise ValueError('QQ PLOT NEEDS AT LEAST TWO VALUES')
 values=c.exact_sorted(values)
 method=c.menu('NORMAL QUANTILE PLOTTING POSITIONS',[('1','BLOM: (i-0.375)/(n+0.25)'),('2','HAZEN: (i-0.5)/n'),('3','RANK: i/(n+1)')])
 if method=='0':
  return
 if c.ON_TI:
  c.show_graph(('STZCRIT','graph',(values,method)))
 c.call('STZCRIT','table',values,method)
read_exact=c.read_exact
compare_exact=c.compare_exact
RAW_LIMIT=100
def read_raw(title='DATA > RAW'):
 c.heading(title)
 while True:
  raw=input('NUMBER OF VALUES (1..100) OR L1: ').strip().upper()
  if raw in ('L1','L2','L3','L4','L5','L6'):
   return c.call('STDMATH1','read_os_list',raw[1])
  try:
   n=int(raw)
  except ValueError:
   print('ENTER A COUNT OR L1-L6')
   continue
  if 1<=n<=RAW_LIMIT:
   break
  print('USE 1..100 VALUES')
 values= [read_exact('VALUE '+str(i+1)+': ')for i in range(n)]
 for i in range(1,n):
  x,j= (values[i],i)
  while j and compare_exact(values[j-1],x)>0:
   values[j]=values[j-1]
   j-=1
  values[j]=x
 return values
from STZINV import _validate_confidence,_normal_quantile,z_critical,standard_normal_quantile
