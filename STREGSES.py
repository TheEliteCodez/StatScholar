import STCORE as c
def fitted(points,alpha):
 result=c.call('STREG','fit',points,alpha,False)
 if result['r']is not None:
  tc,p=c.call('STTCRIT','regression_inference',result['ts'],result['df'],alpha)
  result['tc']=tc
  result['p']=p
  result['rc']=tc/ (tc*tc+result['df'])**0.5
 result['alpha']=alpha
 return result

def session():
 data=c.call('STREGIN','read')
 if data is None:
  return
 points,xlabel,ylabel,alpha=data
 data=None
 original=points
 result=fitted(points,alpha)
 original_result=result
 first=True
 while True:
  key='1'if first else c.call('STREGNAV','choose')
  first=False
  if key=='0':
   return
  page=None
  if key=='1':
   page=c.call('STREGANS','summary',result,alpha)
  elif key=='5':
   page=c.call('STREGANS','interpretation',result,xlabel,ylabel)
  elif key=='7':
   updated=c.call('STREGED','remove',points)
   if updated is not None:
    try:
     updated_result=fitted(updated,alpha)
    except ValueError as exc:
     c.view('CANNOT REFIT',[str(exc)])
    else:
     points,result=updated,updated_result
     first=True
    updated=updated_result=None
  elif key=='8':
   page=c.call('STREGED','comparison',original_result,result,alpha)
  elif key=='9':
   points,result=original,original_result
   first=True
  else:
   operation,module,function,args=c.call('STREGRTE','route',key,result,points,alpha,xlabel,ylabel)
   if operation=='graph':
    if not c.call(module,function,*args):
     c.call('STREGTXT','show',*args)
   elif operation=='page':
    page=c.call(module,function,*args)
   elif operation=='view':
    c.view(*args)
   else:
    c.call(module,function,*args)
   args=None
  if page is not None:
   c.view(*page)
   page=None
