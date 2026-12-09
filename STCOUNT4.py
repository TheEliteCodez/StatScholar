import STCORE as c
import math
def table_probability(rows,event):
 from STFRAC import event_match
 return c.rsum((p for x,p in rows if event_match(x,*event)))

def event_labels(rows,event):
 from STFRAC import event_match
 from STEFMT import exact_text
 return [exact_text(x)for x,p in rows if event_match(x,*event)]
def distribution_moments(rows):
 mean=c.rsum([c.rmul(x,p)for x,p in rows])
 second=c.rsum([c.rmul(c.rmul(x,x),p)for x,p in rows])
 square=c.rmul(mean,mean)
 var=c.radd(second, (-square[0],square[1]))
 return (mean,var,math.sqrt(max(0,c.number(var))))
def read_distribution(approximate=False):
 # Keep the parser loaded across all rows; the dispatcher releases it on exit.
 from STFRAC import as_ratio
 print('ENTER x BY LABEL, EVEN IF x IS THE SECOND COLUMN')
 rows= []
 missing= []
 c.heading('X / P(X): MATCH COLUMNS')
 print('X=VALUE; P=PROBABILITY')
 print('0+ OR ~.123 ROUNDED; ? MISSING')
 for i in range(c.read_size('NUMBER OF ROWS: ',c.MAX_ROWS)):
  print('ROW '+str(i+1))
  x=c.read_exact('X VALUE: ')
  raw=input('P(X), 0+, OR ?: ').strip()
  if raw=='?':
   missing.append(i)
   p= (0,1)
  elif raw=='0+':
   approximate=True
   p= (0,1)
  else:
   if raw.startswith('~'):
    approximate=True
    raw=raw[1:]
   p=as_ratio(raw)
  rows.append((x,p))
 if missing:
  if len(missing)>1 or approximate:
   raise ValueError('MISSING P NEEDS ALL OTHER P')
  total=c.rsum([p for x,p in rows])
  i=missing[0]
  rows[i]= (rows[i][0],c.radd((1,1), (-total[0],total[1])))
  c.results('R05 COMPLETED TABLE', [('MISSING P',rows[i][1])], ['1-SUM(KNOWN P)'])
 return (rows,approximate)
def unusual_result(prob):
 raw=input('UNUSUAL CUTOFF (ENTER=.05): ').strip()
 threshold=c.as_ratio(raw or'.05')
 c.results('R06 UNUSUAL EVENT', [('P(EVENT)',prob), ('UNUSUAL','YES'if c.compare_exact(prob,threshold)<=0 else'NO')], ['UNUSUAL IF P<=CUTOFF','CUTOFF='+c.exact_text(threshold)])
def missing_probability():
 c.heading('R05 MISSING PROBABILITY')
 print('EACH P MUST BE 0 TO 1')
 known= []
 count=c.read_size('HOW MANY KNOWN P? ',c.MAX_ROWS)
 for i in range(count):
  while True:
   p=c.read_exact('KNOWN P '+str(i+1)+'/'+str(count)+': ')
   if c.compare_exact(p,0)>=0 and c.compare_exact(p,1)<=0:
    break
   c.view('R05', ['PROBABILITIES ARE 0..1','TRY AGAIN'])
  known.append(p)
 total=c.rsum(known)
 if c.compare_exact(total,1)>0:
  c.view('R05', ['KNOWN SUM='+c.exact_text(total),'SUM CANNOT EXCEED 1','CHECK YOUR P VALUES'])
  return
 missing=c.radd((1,1), (-total[0],total[1]))
 c.results('R05', [('MISSING P',missing)], ['P=1-SUM(KNOWN P)','KNOWN SUM='+c.exact_text(total),'ONE UNKNOWN CAN BE FOUND','X LABELS NOT NEEDED'])
def read_sample_distribution():
 total=c.read_int('TOTAL OBJECTS N: ')
 targets=c.read_int('TARGET OBJECTS K: ')
 draws=c.read_int('NUMBER SELECTED n: ')
 return c.call('STSAMP1','hyper_distribution',total,targets,draws)
def heights_page(rows,approximate):
 c.paged_results('APPROXIMATE HEIGHTS'if approximate else'PROBABILITY HISTOGRAM',len(rows),lambda i: ('x='+c.exact_text(rows[i][0]),rows[i][1]), ['BAR HEIGHT=P(X)','INCLUDE EVERY X, INCLUDING ZERO','NUMERIC x AXIS; PROBABILITY y AXIS','APPROXIMATE HEIGHTS: ROUNDED TABLE'if approximate else'USE EQUAL-WIDTH BARS'],graph=('STGBARS','show', (('rows',rows),None,'PROBABILITY BARS')))
def check_table(rows,note,approximate):
 from STEFMT import exact_text,answer_text
 valid=all((c.compare_exact(p,0)>=0 and c.compare_exact(p,1)<=0 for x,p in rows))and c.rsum([p for x,p in rows])== (1,1)
 lines=note+ ['VALID='+ ('UNKNOWN (ROUNDED)'if approximate else str(valid))]
 lines+= [exact_text(x)+': '+answer_text(p,'F')for x,p in rows]
 c.view('R01 TABLE',lines)
def discrete_tools(count,row_at,title,approximate=False):
 return c.call('STDICE2','discrete_tools',count,row_at,title,approximate)
