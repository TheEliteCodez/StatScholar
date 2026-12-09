import STCORE as c
def predict(result,x):
 return result['my']+result['slope']*(x-result['mx'])

def rounded_prediction(result,ylabel,defer=False):
 c.heading('ROUND MODEL / LINE ANSWER')
 print('ALWAYS EVALUATES FITTED LINE')
 print('USES UNROUNDED COEFFICIENTS')
 digits=c.read_int('EQUATION SIGNIFICANT DIGITS: ')
 places=c.read_int('PREDICTION DECIMAL PLACES: ')
 x=c.read_number('x TO PREDICT: ')
 predicted=predict(result,x)
 slope=c.call('STAFMT','significant',result['slope'],digits)
 intercept=c.call('STAFMT','significant',abs(result['intercept']),digits)
 sign=' - 'if result['intercept']<0 else' + '
 page=('ROUNDED MODEL / PREDICTION', ['PREDICTED y='+ ('%.'+str(places)+'f')%predicted,'x=%.8g'%x,'UNITS: '+ylabel,'EQUATION: %d SIGNIFICANT DIGITS'%digits,'yhat='+slope+'*x'+sign+intercept,'SLOPE='+slope,'INTERCEPT='+ (''if result['intercept']>=0 else'-')+intercept,'x=%.10g; yhat=%.10g'% (x,predicted),'PREDICTED y='+ ('%.'+str(places)+'f')%predicted,'PREDICTION UNITS: '+ylabel,'PREDICTION USES UNROUNDED COEFFICIENTS.'])
 if defer:
  return page
 return c.view(*page)
def show(result,points,ylabel,residual=False,defer=False,best=False,xlabel='x'):
 if best:
  c.heading('BEST PREDICTION: LINE / MEAN')
  print('COURSE RULE: OUTSIDE x RANGE')
  print('DNE; WITHIN: LINE IF r IS')
  print('SIGNIFICANT, OTHERWISE MEAN y')
 elif not residual:
  c.heading('EVALUATE FITTED LINE')
  print('ALWAYS USES THE FITTED LINE')
 x=c.read_number('x TO PREDICT: ')
 predicted=predict(result,x)
 outside=x<min((p[0]for p in points))or x>max((p[0]for p in points))
 lines=['x=%.8g'%x,'PREDICTION UNITS: '+ylabel]
 if best:
  if outside:
   page=('BEST PREDICTION',['ANSWER=DNE','x=%.8g'%x,'OUTSIDE OBSERVED x RANGE.'])
   return page if defer else c.view(*page)
  significant=result['p']is not None and result['p']<=result.get('alpha',0.05)
  predicted=predicted if significant else result['my']
  lines+=['METHOD: '+('REGRESSION LINE'if significant else'MEAN y'),
   'SIGNIFICANT LINEAR CORRELATION.'if significant else'NO SIGNIFICANT LINEAR CORRELATION; USE MEAN y.']
  if not significant:
   lines+=['yhat=ybar=%.10g'%predicted]
 elif outside:
  lines.append('EXTRAPOLATION: OUTSIDE OBSERVED x RANGE.')
 if not residual and (not best or significant):
  lines+=['yhat=%.10g+%.10g*(%.10g-%.10g)=%.10g'%(result['my'],result['slope'],x,result['mx'],predicted)]
 if residual:
  y=c.read_number('OBSERVED y: ')
  e=y-predicted
  lines= ['RESIDUAL=%.8g'%e,'OBSERVED y=%.8g'%y]+lines
  lines+=['RESIDUAL=y-yhat=%.10g-%.10g=%.10g'%(y,predicted,e),
   'Observed %s is %.8g %s the fitted prediction.'%(ylabel,abs(e),'above'if e>0 else'below')if e else'Observed and predicted %s are equal.'%ylabel]
 page=('PREDICTION / RESIDUAL',['PREDICTED y=%.8g'%predicted]+lines)
 if defer:
  return page
 return c.view(*page)
