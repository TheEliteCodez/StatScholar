c=None
try:
 import ti_system as _ti
 _scan=hasattr(_ti,'get_key')
 _device=_scan or hasattr(_ti,'wait_key')
except ImportError:
 _scan=_device=False
if _scan:
 _key=_ti.get_key
_clear=getattr(_ti,'disp_clr',None)if _device else None
_pages={}
_last=None
def _core():
 global c
 if c is None:
  import STCORE as c
  if _scan:
   c._menu_pages=_pages
   c._LAST_RAW=_last
 return c
def _lines(text):
 while len(text)>30:
  cut=text.rfind(' ',0,31)
  if cut<1:
   cut=30
  yield text[:cut]
  text=text[cut:].lstrip()
 yield text
def _choice():
 global _last
 text=''
 while True:
  raw=_key(0)
  if raw in (0,None,''):
   _last=None
   continue
  if raw==_last:
   continue
  _last=raw
  if c is not None:
   c._LAST_RAW=raw
  if raw==24:
   return 'P'
  if raw==26:
   return 'N'
  if raw==45:
   return '0'
  if raw==23:
   text=text[:-1]
   print('CHOICE: '+text)
  elif raw==105:
   return text or input('CHOICE / ID: ').strip().upper()
  elif raw in (102,92,93,94,82,83,84,72,73,74):
   text+=str((102,92,93,94,82,83,84,72,73,74).index(raw))
   print('> '+text)
def _menu(title,items,size=5):
 global _last
 if not _scan:
  return _core().menu(title,items,page_size=size)
 if c is not None:
  _last=c._LAST_RAW
 pages=[(i,min(len(items),i+size))for i in range(0,len(items),size)]
 page=min(_pages.get(title,0),len(pages)-1)
 while True:
  if _clear:
   _clear()
  else:
   print('\n'*18)
  print('STAT1 261205-R23'if title=='STAT1'else title)
  print('-'*min(30,len(title)))
  if len(pages)>1:
   print('MENU %d OF %d'%(page+1,len(pages)))
  first,last=pages[page]
  for key,label in items[first:last]:
   for line in _lines(key+' '+label):
    print(line)
  footer='0 EXIT'if title=='STAT1'else'LEFT / 0 BACK'if page==0 else'0 BACK'
  if len(pages)>1:
   footer+=' RIGHT NEXT'if page==0 else' RIGHT NEXT LEFT PREV'
  print(footer)
  key=_choice()
  if key=='0'or key=='P'and page==0:
   _pages.pop(title,None)
   return '0'
  if key=='N':
   page=(page+1)%len(pages)
  elif key=='P':
   page-=1
  else:
   for i,(item,label)in enumerate(items):
    if key==item:
     _pages[title]=next(j for j,(lo,hi)in enumerate(pages)if lo<=i<hi)
     return key
def run_flow(flow,state=None,value=None):
 _core()
 keep=c._pinned
 if flow=='STHYFLOW':
  c._pinned+=('STHYFLOW','STVDISP','STVMENU','STHYREQ','STHYTS','STHYPVAL','STPAIRUI','STHYSH')
 try:
  while True:
   operation,args,state=c.call(flow,'advance',state,value)
   value=None
   if operation=='done':
    return
   if operation=='call':
    value=c.call(args[0],args[1],*args[2])
   elif operation=='plot':
    value=c.ht_plot(*args)
   elif operation=='view':
    value=c.view(*args)
   else:
    value=c.menu(*args)
   args=None
 finally:
  c._pinned=keep
  c.release_topics()
def hypothesis():
 choice=hypothesis_choice()
 if choice is not None:
  return run_flow('STHYFLOW',{'phase':'chosen'},choice)
def hypothesis_choice():
 key=_menu('HYPOTHESIS TESTING', tuple(zip(('1', '2', '3', '4', '8', '5', '6', '7', '9', '10', '11'),('1-PROP z / ONE PERCENT', '2-PROP z / COMPARE TWO %', '1-MEAN t / ONE AVERAGE', '2-MEAN t / INDEPENDENT', 'PAIRED t / DEPENDENT GROUPS', 'X2 GOF / OBS VS EXP COUNTS', 'X2 TEST IND / TEST IF VARS ARE RELATED', 'r/t TEST / LINEAR RELATION', 'TYPE I/II / DECISION ERRORS', 'ANOVA F / COMPARE 3+ MEANS', 'EXPECTED COUNTS / n TIMES %'))))
 if key=='0':
  return
 if key=='11':
  return ('call','STCHI','expected_session',())
 if key=='10':
  return ('anova','STANOVA','session',())
 if key=='9':
  return ('call','STHERR','menu',())
 if key=='7':
  return ('call','STREGSES','session',())
 if key=='8':
  return ('call','STPAIRIP','session',())
 number=int(key)
 module='STHYPR'if number<=2 else'STHYME'if number<=4 else'STCHI'
 args=(number%2==0,)if number<=4 else(number%2==0,False)
 return ('test'if number<=4 else'chi',module,'session',args)
def choose():
 routes='STNOBS.normal_menu STBEXTRA.wording_session STSTUDY.prob STSTUDY.data STSTUDY.graphs STSTUDY.study STUNIF.uniform_menu STTDIST.t_menu STCLTMNU.clt_menu STSIZE._required_sample_size STCIUI.menu STZSCORE.solver_zscore STCRTIN.critical_session STCRTIN.critical_session STHYP.choose STREGHM.menu'.split()
 key=_menu('STAT1',tuple((str(i+1),v)for i,v in enumerate(('NORMAL DISTRIBUTION', 'BINOMIAL', 'PROBABILITY', 'DATA / STATS', 'GRAPHS / DATA SHAPE', 'STUDY / CONCEPTS', 'UNIFORM DISTRIBUTION', 'STUDENT t DISTRIBUTION', 'CLT / SAMPLING DISTRIBUTIONS', 'SAMPLE SIZE CALCULATOR', 'CONFIDENCE INTERVAL / MOE', 'Z-SCORE CALCULATOR', 'Z* CRITICAL VALUE', 'T* CRITICAL VALUE', 'HYPOTHESIS TESTING', 'LINEAR REGRESSION / CORRELATION'))),size=6)
 if key=='0':
  return
 module,func=routes[int(key)-1].split('.')
 args=('z'if key=='13'else't',)if key in ('13','14')else ()
 return (module,func,args)
def main():
 while True:
  route=choose()
  if route is None:
   return
  module,function,args=route
  route=None
  try:
   if module=='STHYP':
    hypothesis()
   else:
    _core()
    if module in ('STCIUI','STCLTMNU','STTDIST'):
     run_flow(module)
    elif module=='STSTUDY':
     c.branch(function)
    else:
     c.call(module,function,*args)
  except (ValueError,ZeroDivisionError,IndexError)as exc:
   _core().view('CHECK ENTERED VALUES', [str(exc)])
  args=None
  pages=_pages if _scan else _core()._menu_pages
  page=pages.get('STAT1',0)
  pages.clear()
  pages['STAT1']=page
if __name__=='__main__'or _device:
 main()
