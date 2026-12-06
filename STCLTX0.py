import STCORE as c
def read_event():
 key=c.menu('EXACT SAMPLING PROBABILITY', [('1','BELOW A VALUE'), ('2','ABOVE A VALUE'), ('3','BETWEEN (ENDS INCLUDED)')])
 if key=='0':
  return None
 a=c.read_exact('LOWER VALUE: 'if key=='3'else'CUTOFF VALUE: ')
 b=c.read_exact('UPPER VALUE: ')if key=='3'else (0,1)
 if key=='3'and c.compare_exact(a,b)>0:
  raise ValueError('LOWER VALUE MUST BE <= UPPER')
 return ({'1':'<','2':'>','3':'[]'}[key],a,b)
def design(random,population):
 if random=='PASS'and population is None:
  return'1'
 return c.menu('EXACT METHOD: SAMPLE DESIGN', [('1','INDEPENDENT / WITH REPLACEMENT'), ('2','RANDOM WITHOUT REPLACEMENT'), ('3','NOT KNOWN / OTHER DEPENDENCE')])
def show(title,probability,event,lines,graph=None,defer=False):
 args=(title,[('P',probability)],lines+ ['REQUESTED EVENT: '+event[0]+' '+c.exact_text(event[1])+ (' TO '+c.exact_text(event[2])if event[0]=='[]'else'')],graph)
 if defer:
  return ('RESULT',args,None)
 render(*args)

def render(title,answers,drawing,graph):
 c.results(title,answers,drawing=drawing,graph=graph)

def heights(rows):
 return c.paged_results('EXACT x-bar HEIGHTS',len(rows),lambda i:(c.exact_text(rows[i][0]),rows[i][1]))

def bars(low,high,event=None):
 lines= ['X AXIS: '+str(low)+' TO '+str(high),'VERTICAL AXIS: P(X).']
 if event:
  op,a,b=event
  lines+= ['EVENT:',op[0]+c.exact_text(a)+', '+c.exact_text(b)+op[1]if op in ('[]','()','[)','(]')else'X '+op+' '+c.exact_text(a)]
 return lines
