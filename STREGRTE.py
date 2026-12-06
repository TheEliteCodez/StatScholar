def route(key,r,points,alpha,xlabel,ylabel):
 if key=='Q':
  return ('page','STREGPR','rounded_prediction',(r,ylabel,True))
 if key=='D':
  return ('call','STREGD1','menu',())
 if key in ('2','L','R','S'):
  return ('graph','STGSCAT','show',(points,xlabel,ylabel,(r['intercept'],r['slope'])if key!='S'else None,key=='R',key=='L'))
 if key=='T':
  if r['r']is None:
   return ('view',None,None,('NO CORRELATION INFERENCE',['CONSTANT y: CORRELATION UNDEFINED.']))
  return ('call','STGCHI','correlation',(r['ts'],r['df'],alpha,r['p'],r['tc']))
 if key in ('3','4','F'):
  return ('page','STREGPR','show',(r,points,ylabel,key=='4',True,key=='3',xlabel))
 return ('call','STREGWK','show',(points,r,alpha,xlabel,ylabel,key=='P'))
