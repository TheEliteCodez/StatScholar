import STCORE as c
def summary(ts,df,alpha,p,cv,extra=()):
 return ['TS (chi-square)=%.8g'%ts,'CV (right tail)=%.8g'%cv,'p-VALUE=%.8g'%p,'df=%d; alpha=%.8g'% (df,alpha),'REJECT H0'if p<=alpha else'FAIL TO REJECT H0','p %.6g %s alpha %.6g'% (p,'<='if p<=alpha else'>',alpha)]+list(extra)+c.p_words(p,alpha,'>')
def work(data,plotted):
 table,label,random,alpha,nc,observed,expected,ts,df,p,cv,fitted,rt,ct=data[:14]
 hypotheses= ['H0: ROW AND COLUMN VARIABLES ARE INDEPENDENT.','H1: ROW AND COLUMN VARIABLES ARE ASSOCIATED.']if table else ['H0: POPULATION CATEGORY PROBABILITIES MATCH THE SPECIFIED MODEL.','H1: AT LEAST ONE CATEGORY PROBABILITY DIFFERS.']
 if table and' AND 'in label.upper():
  hypotheses= ['H0: '+label+' ARE INDEPENDENT.','H1: '+label+' ARE ASSOCIATED.']
 work= ['Eij=ROW TOTAL*COLUMN TOTAL/n','df=(%d-1)*(%d-1)=%d'% (len(rt),nc,df)]if table else ['Ei=n*pi; pi=MODEL PROBABILITY','df=%d-1-%d=%d'% (nc,fitted,df)]
 prefix= [label or'CHI-SQUARE TEST','RANDOM INDEPENDENT: '+random]+hypotheses+ ['EXPECTED >=5: '+ ('PASS'if min(expected)>=5 else'NOT MET; ASYMPTOTIC RESULT MAY BE UNRELIABLE')]+work+ ['chi-square=SUM((O-E)^2/E)=%.10g'%ts,'df=%d; alpha=%.8g'% (df,alpha),'RIGHT-TAIL CV=%.10g'%cv,'p=P(chi-square_%d >= %.10g)=%.10g'% (df,ts,p),'REJECT H0'if p<=alpha else'FAIL TO REJECT H0',('SUFFICIENT'if p<=alpha else'INSUFFICIENT')+' EVIDENCE OF '+ ('AN ASSOCIATION.'if table else'A DIFFERENCE FROM THE MODEL.'),'CELL WORK / EXPECTED MATRIX (ROW-MAJOR)']
 return c.call('STCHROW','make',data,prefix[:-1]+c.p_words(p,alpha,'>')+prefix[-1:],(),('STGCHI','chi',(ts,df,alpha,p,cv)))

def hypotheses(data):
 table,label=data[:2]
 if table:
  subject=label+' ARE 'if ' AND 'in label.upper()else'THE ROW AND COLUMN VARIABLES ARE '
  return ['H0: '+subject+'INDEPENDENT.','H1: '+subject+'ASSOCIATED.']
 return ['H0: POPULATION CATEGORY PROPORTIONS MATCH THE GIVEN MODEL.','H1: AT LEAST ONE CATEGORY PROPORTION DIFFERS.']

def expected_rows(data):
 table,label,random,alpha,nc,observed,expected=data[:7]
 meta=data[14]if len(data)>14 else{}
 n=sum(observed)
 rows=['SURVEY SIZE n=%d'%n,'E=ROW TOTAL*COLUMN TOTAL/n'if table else'E=n*p']
 if table:
  for i in range(len(observed)//nc):
   rows.append('ROW %d: '%(i+1)+', '.join('%.8g'%x for x in expected[i*nc:(i+1)*nc]))
 else:
  labels=meta.get('labels',[])
  for i,(o,e)in enumerate(zip(observed,expected)):
   name=labels[i]if labels else'CATEGORY '+str(i+1)
   p=meta['probabilities'][i]if meta.get('probabilities')else e/n
   rows+= [name+': O=%.8g'%o,'E=%d*(%.8g)=%.8g'%(n,p,e)]
 return rows

def statistic_rows(data):
 observed,expected,ts=data[5:8]
 return ['chi-square=SUM((O-E)^2/E)']+['(%g-%g)^2/%g=%.10g'%(o,e,e,(o-e)**2/e)for o,e in zip(observed,expected)]+['TS=%.10g'%ts,'df=%d'%data[8]]
