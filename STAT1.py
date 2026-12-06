import STCORE as c
def run_flow(flow):
 state=None
 value=None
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
def hypothesis():
 return run_flow('STHYFLOW')

def main():
 while True:
  route=c.call('STCIMEAN','choose')
  if route is None:
   return
  module,function,args=route
  route=None
  try:
   if module=='STHYP':
    hypothesis()
   elif module in ('STCIUI','STCLTMNU','STTDIST'):
    run_flow(module)
   elif module=='STSTUDY':
    c.branch(function)
   else:
    c.call(module,function,*args)
  except (ValueError,ZeroDivisionError,IndexError)as exc:
   c.view('CHECK ENTERED VALUES', [str(exc)])
  args=None
  page=c._menu_pages.get('STAT1',0)
  c._menu_pages.clear()
  c._menu_pages['STAT1']=page
if __name__=='__main__'or c.ON_TI:
 main()
