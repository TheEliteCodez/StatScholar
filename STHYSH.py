import STCORE as c
def summary(setup,result,probability,critical,reject):
 return c.summary(['REJECT H0'if reject else'FAIL TO REJECT H0',('t'if result['df']is not None else'z')+'=%.6g'%result['ts'],'p=%.6g'%probability,'alpha=%.5g'%setup['alpha'],'CV='+', '.join(('%.6g'%v for v in critical)),'PE=%.6g'%result['estimate'],'H0=%.6g'%setup['null'],'SE=%.6g'%result['se']]+ (['df=%.6g'%result['df']]if result['df']is not None else [])+result.get('summary_inputs',result['inputs']))+c.p_words(probability,setup['alpha'],setup['alternative'])
def drawing(setup,result,critical):
 ts=result['ts']
 null=setup['null']
 se=result['se']
 scale=max(3,abs(ts),max((abs(v)for v in critical)))*1.15
 axis= ['-']*29
 for label,value in [('0',0)]+ [('C',v)for v in critical]+ [('T',ts)]:
  i=max(0,min(28,int(round(14+14*value/scale))))
  axis[i]=label if axis[i]=='-'else'*'
 return [''.join(axis),'STANDARDIZED AXIS: 0=CENTER; C=CV; T=TS; *=OVERLAP','0 ALIGNS WITH H0 VALUE %.8g'%null,'TS %.8g ALIGNS WITH PE %.8g'% (ts,result['estimate'])]+ ['CV %.8g ALIGNS WITH %.8g'% (v,null+v*se)for v in critical]
def step(index,setup,result,probability,critical,reject):
 return drawing(setup,result,critical)
