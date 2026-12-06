import STCORE as c

def prepare(data):
 points,first,second,sign,label,differences,stats,n,mean,sd,setup,random,normal,confidence,interval,result,inference=data
 estimate,se,critical,bounds=interval
 margin=critical*se
 return ['d='+label,'CONFIDENCE=%.8g%%'% (100*confidence),'df=%d; t*=%.10g'% (n-1,critical)]+mean_se(sd,n,se,'sd')+ ['E=t*SE=%.10g*%.10g=%.10g'% (critical,se,margin)]+endpoints(mean,margin,bounds)+ ['INTERVAL=(%.10g, %.10g)'%bounds]
def num(value):
 return c.call('STWNUM','num',value)if isinstance(value,tuple)else'%.10g'%value

def endpoints(estimate,margin,interval):
 return ['LOWER=estimate-E='+num(estimate)+'-'+num(margin)+'='+num(interval[0]),'UPPER=estimate+E='+num(estimate)+'+'+num(margin)+'='+num(interval[1])]
def mean_se(sd,n,se,label='s'):
 return ['SE='+label+'/sqrt(n)','SE='+num(sd)+'/sqrt('+str(n)+')='+num(se)]
def prop_se(p,n,se,label='p-hat'):
 return ['SE=sqrt('+label+'*(1-'+label+')/n)','SE=sqrt('+num(p)+'*(1-'+num(p)+')/'+str(n)+')='+num(se)]
def mean_two(sd1,n1,sd2,n2,se,df):
 a,b= (sd1*sd1/n1,sd2*sd2/n2)
 return ['a=s1^2/n1='+num(sd1)+'^2/'+str(n1)+'='+num(a),'b=s2^2/n2='+num(sd2)+'^2/'+str(n2)+'='+num(b),'SE=sqrt(s1^2/n1+s2^2/n2)','SE=sqrt('+num(sd1)+'^2/'+str(n1)+'+'+num(sd2)+'^2/'+str(n2)+')='+num(se),'Welch df=(a+b)^2/(a^2/(n1-1)+b^2/(n2-1))','df=('+num(a)+'+'+num(b)+')^2/('+num(a)+'^2/('+str(n1)+'-1)+'+num(b)+'^2/('+str(n2)+'-1))='+num(df)]

def prop_two(p1,n1,p2,n2,se):
 return ['SE=sqrt(p1-hat*(1-p1-hat)/n1+p2-hat*(1-p2-hat)/n2)','SE=sqrt('+num(p1)+'*(1-'+num(p1)+')/'+str(n1)+'+'+num(p2)+'*(1-'+num(p2)+')/'+str(n2)+')='+num(se)]
