try:
 from ti_system import get_key
 ON_TI=True
 HAS_KEYS=True
 KEY_STYLE='scan'
except ImportError:
 try:
  from ti_system import wait_key as ti_wait_key
  ON_TI=True
  KEY_STYLE='ce'
 except ImportError:
  ON_TI=False
  KEY_STYLE='text'
 HAS_KEYS=False
try:
 from ti_system import disp_clr as _clear_shell
except ImportError:
 _clear_shell=None
REVISION='261205-R23'
_LAST_RAW=None
_menu_pages= {}
def read_raw_key():
 global _LAST_RAW
 if KEY_STYLE=='ce':
  return ti_wait_key()
 while True:
  raw=get_key(0)
  if raw in (0,None,''):
   _LAST_RAW=None
  elif raw!=_LAST_RAW:
   _LAST_RAW=raw
   return raw
VIEW_LINES=8
def cls():
 if _clear_shell is None:
  print('\n'*18)
 else:
  _clear_shell()
def heading(text):
 cls()
 print('STAT1 '+REVISION if text=='STAT1'else text[:30])
 print('-'*min(30,len(text)))
def _real(text):
 if text.endswith('%'):
  return _real(text[:-1])/100
 if'/'in text:
  a,b=text.split('/')
  return _real(a)/_real(b)
 return float(text)
def read_number(prompt):
 while True:
  try:
   return _real(input(prompt).strip())
  except (ValueError,ZeroDivisionError):
   print('USE NUMBER, A/B OR %')
def p_words(p,alpha,tail=None):
 extreme={'<':'THIS SMALL OR SMALLER','>':'THIS LARGE OR LARGER','!=':'THIS FAR FROM ZERO OR FARTHER'}.get(tail,'AS EXTREME AS OBSERVED OR MORE EXTREME IN THE TESTED TAIL(S)')
 reject=p<=alpha
 return ['IF H0 WERE TRUE, THE CHANCE OF A TEST STATISTIC '+extreme+' IS %.6g%%.'%(100*p),
  'p %s alpha=%.6g: %sSTATISTICALLY SIGNIFICANT; %s H0.'%('<='if reject else'>',alpha,''if reject else'NOT ','REJECT'if reject else'FAIL TO REJECT')]

def read_int(prompt):
 while True:
  try:
   return int(input(prompt))
  except ValueError:
   print('ENTER WHOLE NUMBER')
def yesno(prompt):
 while True:
  print()
  print(prompt)
  s=input('Y/N: ').strip().upper()
  if s=='Y'or s=='YES':
   return True
  if s=='N'or s=='NO':
   return False
  print('ENTER Y OR N')
def normalize_key(key):
 if isinstance(key,str):
  return key.strip().lower()
 if KEY_STYLE=='ce':
  codes= (3,4,2,14,1,15,5,13,9,10,11)
  names= ('up','down','left','left','right','right','enter','enter','esc','delete','delete')
 else:
  codes= (25,34,24,26,105,45,23)
  names= ('up','down','left','right','enter','esc','delete')
 return names[codes.index(key)]if key in codes else''
def wait_key():
 if HAS_KEYS:
  while True:
   raw=read_raw_key()
   key=normalize_key(raw)
   if raw in ((148,248,175)if KEY_STYLE=='ce'else (84,))or raw=='6':
    return'6'
   if raw in ((147,247,174)if KEY_STYLE=='ce'else (83,))or raw=='5':
    return'5'
   if key in ('up','down','left','right','enter','esc','u','d','b'):
    return key
 key=input('ENTER NEXT, - PREV, 0 BACK: ').strip().lower()
 return {'':'right','-':'left','0':'esc','5':'5','6':'6'}.get(key,normalize_key(key))
def read_choice():
 if not HAS_KEYS:
  key=input('> ').strip().upper()
  return {'':'N','-':'P'}.get(key,key)
 text=''
 while True:
  raw=read_raw_key()
  key=normalize_key(raw)
  if key=='left':
   return'P'
  if key=='right':
   return'N'
  if key=='esc':
   return'0'
  if key=='delete':
   text=text[:-1]
   print('CHOICE: '+text)
   continue
  if key=='enter':
   return text or input('CHOICE / ID: ').strip().upper()
  char=''
  if isinstance(raw,str)and len(raw)==1:
   char=raw.upper()
  elif KEY_STYLE=='ce':
   if 142<=raw<=151:
    char=str(raw-142)
   elif 243<=raw<=251:
    char=str(raw-242)
   elif raw==62:
    char='0'
   elif raw in (178,179,204,173,174,175,168,169,170,153):
    char=str((178,179,204,173,174,175,168,169,170,153).index(raw)+1)[-1]
   elif 154<=raw<=179:
    char=chr(65+raw-154)
  else:
   digits= (102,92,93,94,82,83,84,72,73,74)
   if raw in digits:
    char=str(digits.index(raw))
  if char:
   text+=char
   print('> '+text)
def wrapped_lines(lines):
 for line in lines:
  line=str(line)
  while len(line)>30:
   cut=line.rfind(' ',0,31)
   if cut<1:
    cut=30
   yield line[:cut]
   line=line[cut:].lstrip()
  yield line
def summary(items):
 lines= []
 row=''
 for item in items:
  if row and len(row)+len(item)+2>30:
   lines.append(row)
   row=''
  row= (row+'; 'if row else'')+item
 if row:
  lines.append(row)
 return lines
def view(title,lines,graph=None):
 graph=graph or getattr(lines,'graph',None)
 work=getattr(lines,'work',None)
 top=0
 while True:
  action=call('STVDISP','view',title,lines,bool(graph),top,bool(work))
  if not isinstance(action,tuple):
   return action
  top=action[1]
  if action[0]=='work':
   view('SHOW WORK',call(work[1],work[2],*work[3])if isinstance(work,tuple)and len(work)==4 and work[0]=='LAZY'else work)
  else:
   show_graph(graph)
def graph_lines(lines,graph):
 return call('STGLINES','attach',lines,*graph)if graph else lines
def show_graph(graph):
 while graph:
  module,function,args=graph
  result=call(module,function,*args)
  if not isinstance(result,tuple)or len(result)!=3:
   return result
  graph=result
def fmt(x):
 return call('STEFMT','fmt',x)
def gcd(a,b):
 a=abs(int(a))
 b=abs(int(b))
 while b!=0:
  a,b= (b,a%b)
 return a
def ratio(a,b=1):
 if b==0:
  raise ValueError('ZERO DENOMINATOR')
 a,b= (int(a),int(b))
 g=gcd(a,b)
 if b<0:
  g=-g
 return (a//g,b//g)
def as_ratio(text):
 return call('STFRAC','as_ratio',text)
def to_ratio(value):
 if isinstance(value,tuple):
  return value
 if isinstance(value,int):
  return (value,1)
 return call('STFRAC','to_ratio',value)
def compare_exact(a,b):
 a=to_ratio(a)
 b=to_ratio(b)
 delta=a[0]*b[1]-b[0]*a[1]
 return (delta>0)- (delta<0)
def exact_sorted(values):
 return call('STFRAC','exact_sorted',values)
def exact_text(value):
 return call('STEFMT','exact_text',value)
def range_relation(count,mean,variance):
 return call('STFRAC','range_relation',count,mean,variance)
def radd(a,b):
 return ratio(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
def rmul(a,b):
 return ratio(a[0]*b[0],a[1]*b[1])
def rdiv(a,b):
 return ratio(a[0]*b[1],a[1]*b[0])
def rsum(values):
 total= (0,1)
 for value in values:
  total=radd(total,value)
 return total
def number(value):
 return value[0]/value[1]if isinstance(value,tuple)else value
def read_exact(prompt):
 while True:
  try:
   return as_ratio(input(prompt))
  except (ValueError,ZeroDivisionError):
   print('USE NUMBER, A/B OR %')
def fixed(value,places):
 return call('STEFMT','fixed',value,places)
def answer_text(value,style='D',places=4):
 return call('STEFMT','answer_text',value,style,places)
def menu(title,items,shortcuts=(),other_shortcuts=(),page_size=5):
 return call('STVMENU','menu',title,items,shortcuts,other_shortcuts,page_size)
def results(title,answers,steps=None,default_places=4,drawing=(),graph=None):
 return call('STVRES','results',title,answers,steps,default_places,drawing,graph)
def data_summary(stats,title='DATA > RAW > SUMMARY',population=False,values=None,rows=None):
 answers,steps,drawing=call('STDDESC','prepare',stats,title,population,values,rows)
 return results(title,answers,steps,drawing=drawing)
def event_match(x,op,a,b=0):
 return call('STFRAC','event_match',x,op,a,b)
def event_input(binomial=False):
 return call('STEVENT','event_input',binomial)
import sys
import gc
def topic_modules():
 return tuple((n for n in sys.modules if n.startswith('ST')and n not in ('STAT1','STCORE')))
_call_depth=0
_pinned=()
def release_topics(keep=()):
 for name in topic_modules():
  if name not in keep and name not in _pinned:
   del sys.modules[name]
 gc.collect()
def call(module_name,function_name,*args):
 global _call_depth
 module=sys.modules.get(module_name)
 if module is not None:
  return getattr(module,function_name)(*args)
 gc.collect()
 keep=topic_modules()
 _call_depth+=1
 try:
  module=__import__(module_name)
  return getattr(module,function_name)(*args)
 finally:
  _call_depth-=1
  module=None
  release_topics(keep if _call_depth else ())
def branch(name):
 return call('STBRANCH','run',name)
MAX_ROWS=25
MAX_OUTCOMES=60
def read_size(prompt,maximum,minimum=1):
 return call('STEVENT','read_size',prompt,maximum,minimum)
def paged_results(title,count,row_at,steps=None,drawing=(),graph=None):
 return call('STVPAGE','paged_results',title,count,row_at,steps,drawing,graph)
def choice_pages(title,pages):
 return call('STVCP','choice_pages',title,pages)
def ht_plot(setup,result,probability,critical,regions=('p',)):
 return call('STHTRUN','run',setup,result,probability,critical,regions)
