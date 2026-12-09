import STCORE as c

def session():
 context=input('MEASURE / UNITS (ENTER=SKIP): ').strip()
 alpha=c.read_number('SIGNIFICANCE alpha: ')
 if not 0<alpha<1:
  raise ValueError('USE 0<alpha<1')
 groups=[]
 labels=[]
 for i in range(c.read_size('NUMBER OF GROUPS: ',10,2)):
  label=input('GROUP %d NAME (ENTER=DEFAULT): '%(i+1)).strip()or'GROUP '+str(i+1)
  data=c.call('STMEANIN','mean_data',label)
  if data is None:
   return
  labels.append(label)
  groups.append(data)
 return (context,labels,groups,alpha,c.call('STANOVM','calculate',groups,alpha))

def summary(data):
 context,labels,groups,alpha,r=data
 reject=r['p']<=alpha
 return ['F=%.10g; df=(%d,%d)'%(r['ts'],r['df1'],r['df2']),
  'RIGHT-TAIL CV=%.10g'%r['critical'],'p-VALUE=%.10g'%r['p'],
  'REJECT H0'if reject else'FAIL TO REJECT H0',
  'p %.8g %s alpha %.8g'%(r['p'],'<='if reject else'>',alpha),
  ('SUFFICIENT'if reject else'INSUFFICIENT')+' EVIDENCE THE POPULATION MEANS DIFFER.']+c.p_words(r['p'],alpha,'>')

def hypotheses(data):
 return ['H0: ALL POPULATION MEANS ARE EQUAL',
  'Ha: AT LEAST ONE POPULATION MEAN DIFFERS',
  'MEASURE: '+(data[0]or'ENTERED MEASUREMENTS'),
  'INFERENCE CONCERNS THE POPULATIONS REPRESENTED BY THE ENTERED GROUPS.',
  'AN OMNIBUS REJECTION DOES NOT IDENTIFY WHICH MEANS DIFFER.']

def table(r):
 return ['SOURCE: SS; df; MS',
  'BETWEEN GROUPS: SS=%.10g; df=%d; MS=%.10g'%(r['ssb'],r['df1'],r['msb']),
  'WITHIN GROUPS: SS=%.10g; df=%d; MS=%.10g'%(r['ssw'],r['df2'],r['msw']),
  'TOTAL: SS=%.10g; df=%d'%(r['ssb']+r['ssw'],r['n']-1),
  'F=MSbetween/MSwithin=%.10g/%.10g=%.10g'%(r['msb'],r['msw'],r['ts'])]

def group_rows(data):
 rows=['TOTAL n=%d; GRAND MEAN=%.10g'%(data[4]['n'],data[4]['grand'])]
 for label,(mean,sd,n)in zip(data[1],data[2]):
  rows+= [label,'n=%d; x-bar=%.10g; s=%.10g'%(n,mean,sd)]
 return rows

def work(data):
 r=data[4]
 rows=hypotheses(data)+group_rows(data)+[
  'GRAND MEAN=SUM(n_i*xbar_i)/N',
  'SSbetween=SUM(n_i*(xbar_i-grand)^2)',
  'SSwithin=SUM((n_i-1)*s_i^2)']
 for label,(mean,sd,n)in zip(data[1],data[2]):
  rows+= [label+':',
   'BETWEEN: %d*(%.10g-%.10g)^2=%.10g'%(n,mean,r['grand'],n*(mean-r['grand'])**2),
   'WITHIN: (%d-1)*%.10g^2=%.10g'%(n,sd,(n-1)*sd*sd)]
 return rows+['dfbetween=k-1=%d; dfwithin=N-k=%d'%(r['df1'],r['df2']),
  'MS=SS/df']+table(r)+[
  'REJECT IF F>%.10g'%r['critical'],
  'p=P(F_%d,%d >= %.10g)=%.10g'%(r['df1'],r['df2'],r['ts'],r['p'])]+summary(data)

def show(data):
 while True:
  r=data[4]
  args=(r['ts'],r['df1'],r['df2'],data[3],r['p'],r['critical'])
  graph=('STGANOV','choose',args)
  if c.view('ONE-WAY ANOVA: ANSWER',c.graph_lines(summary(data),graph))in ('back','exit'):
   return
  while True:
   key=c.menu('ANOVA > REVIEW',[('1','HYPOTHESES / CONCLUSION'),('2','ANOVA TABLE'),('3','GROUP SUMMARIES'),('4','SHOW WORK'),('5','REQUIREMENTS'),('6','CHANGE alpha'),('7','REJECTION REGION GRAPH'),('8','p-VALUE GRAPH')])
   if key=='0':
    return
   if key=='6':
    alpha=c.read_number('SIGNIFICANCE alpha: ')
    data=data[:3]+(alpha,c.call('STANOVM','calculate',data[2],alpha))
    break
   if key in ('7','8'):
    c.show_graph(('STGANOV','show',args+('1'if key=='7'else'2',)))
    continue
   rows=hypotheses(data)+summary(data)if key=='1'else table(r)if key=='2'else group_rows(data)if key=='3'else work(data)if key=='4'else[
    'RANDOM INDEPENDENT OBSERVATIONS / GROUPS',
    'APPROXIMATELY NORMAL POPULATIONS',
    'EQUAL POPULATION VARIANCES',
    'CHECK CONDITIONS FROM STUDY DESIGN AND RAW DATA; SUMMARIES ALONE DO NOT ESTABLISH THEM.']
   c.view('ANOVA > '+{'1':'CONCLUSION','2':'TABLE','3':'GROUPS','4':'WORK','5':'REQUIREMENTS'}[key],c.graph_lines(rows,graph))
