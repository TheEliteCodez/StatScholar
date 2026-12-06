import STCORE as c
def floor_ratio(x):
 a,b=c.to_ratio(x)
 return a//b
def ceil_ratio(x):
 a,b=c.to_ratio(x)
 return-(-a//b)
def event_bounds(n,event):
 op,a,b=event
 if op=='=':
  k=floor_ratio(a)
  return (k,k)if c.compare_exact(a,k)==0 else (1,0)
 if op=='<=':
  return (0,floor_ratio(a))
 if op=='<':
  return (0,ceil_ratio(a)-1)
 if op=='>=':
  return (ceil_ratio(a),n)
 if op=='>':
  return (floor_ratio(a)+1,n)
 return (ceil_ratio(a)if op[0]=='['else floor_ratio(a)+1,floor_ratio(b)if op[-1]==']'else ceil_ratio(b)-1)
def translation(n,p,event):
 from STBEXTRA import WORDS
 op,a,b=event
 if op=='!=':
  k=floor_ratio(a)
  command='1-binompdf(%d,%s,%s)'% (n,c.exact_text(p),c.exact_text(a))if c.compare_exact(a,k)==0 and 0<=k<=n else'1'
  return ('NOT EQUAL '+c.exact_text(a),'P(X != '+c.exact_text(a)+')',command,'REMOVE THE EXACT POINT FROM THE WHOLE DISTRIBUTION.')
 text=c.exact_text(a)
 words=WORDS[op]+' '+text
 if op in ('[]','()','[)','(]'):
  words+=' TO '+c.exact_text(b)
 low,high=event_bounds(n,event)
 def cdf(k):
  if k<0:
   return'0'
  if k>=n:
   return'1'
  return'binomcdf('+str(n)+','+c.exact_text(p)+','+str(k)+')'
 if op=='=':
  command='binompdf('+str(n)+','+c.exact_text(p)+','+text+')'if low<=high and 0<=low<=n else'0'
  why='PDF COUNTS ONE EXACT VALUE; CDF ADDS A LOWER TAIL.'
 elif op in ('<','<='):
  command=cdf(high)
  why='KEEP 0 THROUGH '+str(min(n,high))+'. '+ ('CUTOFF INCLUDED.'if op=='<='else'CUTOFF EXCLUDED: USE THE INTEGER BELOW IT.')
 elif op in ('>','>='):
  command='1-'+cdf(low-1)
  why='KEEP '+str(max(0,low))+' THROUGH '+str(n)+'. REMOVE 0 THROUGH '+str(low-1)+'. AT LEAST INCLUDES THE CUTOFF; MORE THAN EXCLUDES IT.'
 else:
  command=cdf(high)+' - '+cdf(low-1)
  why='KEEP INTEGERS '+str(low)+' THROUGH '+str(high)+'. SUBTRACT THE TAIL BELOW THE LOWER INCLUDED VALUE.'
 if low>high:
  command='0'
 math_text='P(X '+op+' '+text+')'if len(op)==1 or op in ('<=','>=')else'P('+str(low)+' <= X <= '+str(high)+')'
 return (words,math_text,command,why)
PAGES= ((('EXACTLY / P(X=n)','='), ('AT MOST / X<=n','<='), ('AT LEAST / X>=n','>='), ('LESS THAN / X<n','<'), ('MORE THAN / X>n','>'), ('BETWEEN TWO VALUES','[]'), ('AT LEAST ONE','one')), (('MEAN / VAR / SD / USUAL','stats'), ('USUAL COUNTS / TAILS','usual'), ('DISTRIBUTION SHAPE','shape'), ('DEFINE X, n, p','model'), ('PROBABILITY TABLE / HEIGHTS','full'), ('CDF / WORK / CUTOFF / COUNTS','tables')), (('IS THIS BINOMIAL?','conditions'), ('FINITE SAMPLE / 5% CHECK','finite'), ('WITHOUT REPLACE / HYPERGEOM','sample'), ('FORMULA / CHEAT SHEET','cheat')))
def pages():
 return PAGES
def read_event(op):
 if op=='none':
  return ('=',0,0)
 if op=='one':
  return ('>=', (1,1),0)
 a=c.read_exact('LOWER: 'if op=='[]'else'CUTOFF r: ')
 b=0
 if op=='[]':
  b=c.read_exact('UPPER: ')
  key=c.menu('BINOMIAL > ENDPOINTS', [('1','BOTH INCLUDED [a,b]'), ('2','NEITHER (a,b)'), ('3','LOWER ONLY [a,b)'), ('4','UPPER ONLY (a,b]')])
  if key=='0':
   return None
  op= {'1':'[]','2':'()','3':'[)','4':'(]'}[key]
 return (op,a,b)
