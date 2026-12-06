import STCORE as c
_read_number=c.read_number
def estimate_work(critical,method,side):
 options= [('1','POINT ESTIMATE + STANDARD ERROR'),('2','POINT ESTIMATE + MARGIN OF ERROR')]
 if method!='5':
  options.append(('3','GIVEN TWO-SIDED INTERVAL ENDS'))
 source=c.menu('ESTIMATE / MARGIN: 0 SKIP',options)
 if source=='0':
  return
 if source=='3':
  low=_read_number('LOWER INTERVAL END: ')
  high=_read_number('UPPER INTERVAL END: ')
  if low>high:
   raise ValueError('LOWER END MUST NOT EXCEED UPPER END')
  estimate= (low+high)/2
  margin= (high-low)/2
  work= ['POINT ESTIMATE=(LOW+HIGH)/2','(%.6f+%.6f)/2=%.6f'% (low,high,estimate),'E=(HIGH-LOW)/2','(%.6f-%.6f)/2=%.6f'% (high,low,margin)]
 else:
  estimate=_read_number('POINT ESTIMATE (x-bar OR p-hat): ')
  work= ['POINT ESTIMATE=%.6f (GIVEN)'%estimate]
  if source=='1':
   se=_read_number('STANDARD ERROR SE: ')
   if se<0:
    raise ValueError('SE MUST BE NONNEGATIVE')
   margin=abs(critical)*se
   work+= ['E=abs(CRITICAL)*SE','abs(%.6f)*%.6f=%.6f'% (critical,se,margin)]
  else:
   margin=_read_number('GIVEN MARGIN OF ERROR E: ')
   if margin<0:
    raise ValueError('MARGIN MUST BE NONNEGATIVE')
   work+= ['E=%.6f (GIVEN)'%margin]
 if source!='1':
  if critical==0:
   se=None
   work+= ['SE CANNOT BE RECOVERED FROM A ZERO CRITICAL VALUE.']
  else:
   se=margin/abs(critical)
   work+= ['SE=E/abs(CRITICAL)','%.6f/abs(%.6f)=%.6f'% (margin,critical,se)]
 lines= ['POINT ESTIMATE=%.6f'%estimate,'MARGIN OF ERROR E=%.6f'%margin,'CRITICAL CUTOFF=%.6f'%critical]
 if se is not None:
  lines+= ['STANDARD ERROR=%.6f'%se]
 lines+=work
 if method=='5':
  if source=='1':
   bound=estimate-critical*se
  else:
   bound=estimate-margin if critical>=0 else estimate+margin
  lines+= ['UPPER ONE-SIDED BOUND'if side=='1'else'LOWER ONE-SIDED BOUND','BOUND=ESTIMATE-CRITICAL*SE'if source=='1'else'BOUND=ESTIMATE +/- GIVEN E (USING CRITICAL SIGN)','BOUND=%.6f'%bound,'CONFIDENCE REGION EXTENDS LEFT.'if side=='1'else'CONFIDENCE REGION EXTENDS RIGHT.']
 else:
  low,high= (estimate-margin,estimate+margin)
  lines+= ['INTERVAL=ESTIMATE +/- E'if method in ('1','2')or source=='3'else'SYMMETRIC RANGE USING abs(CUTOFF)','(%.6f-%.6f, %.6f+%.6f)'% (estimate,margin,estimate,margin),'ENDS=(%.6f, %.6f)'% (low,high)]
 graph= ('STGINTR','show',(estimate,bound if side=='2'else estimate,bound if side=='1'else estimate,None,'ESTIMATE','upper'if side=='1'else'lower'))if method=='5'else ('STGINTR','show',(estimate,low,high,None))
 c.view('POINT ESTIMATE / MARGIN / WORK',c.graph_lines(lines,graph))
