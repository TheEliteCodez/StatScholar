import STCORE as c

def summary(r,alpha):
 rows=['n=%d'%r['n'],'yhat=%.10g*x %s %.10g'%(r['slope'],'-'if r['intercept']<0 else'+',abs(r['intercept']))]
 if r['r']is None:
  rows+=['r AND r^2: UNDEFINED (CONSTANT y)','SIGNIFICANT CORRELATION: UNDEFINED']
 else:
  rows+=['r=%.10g'%r['r'],'r* (CRITICAL r)=%.10g'%r['rc'],
   '|r|=%.6g %s r*=%.6g'%(abs(r['r']),'>='if abs(r['r'])>=r['rc']else'<',r['rc']),
   'SIGNIFICANT LINEAR CORRELATION: '+('YES'if r['p']<=alpha else'NO'),
   'r^2=%.10g'%r['r2']]
 return ('REGRESSION: ANSWERS',rows+['SLOPE b=%.10g'%r['slope']])

def interpretation(r,xlabel,ylabel):
 key=c.menu('REGRESSION: MEANING',[('1','SLOPE + ITS MEANING'),('2','r^2 + ITS MEANING')])
 if key=='0':
  return
 if key=='1':
  b=r['slope']
  meaning=('For each 1-unit increase in %s, predicted %s %s by %.8g.'%(xlabel,ylabel,'increases'if b>0 else'decreases',abs(b)))if b else'Predicted %s does not change as %s increases.'%(ylabel,xlabel)
  return ('SLOPE: ANSWER',['SLOPE b=%.10g'%b,meaning])
 if r['r2']is None:
  rows=['r^2: UNDEFINED','All observed %s values are equal.'%ylabel]
 else:
  rows=['r^2=%.10g'%r['r2'],'EXPLAINED VARIATION=%.6g%%'%(100*r['r2']),
   'About %.6g%% of the variation in %s is explained by its linear relationship with %s.'%(100*r['r2'],ylabel,xlabel)]
 return ('r^2: ANSWER',rows)
