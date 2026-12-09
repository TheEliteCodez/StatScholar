from STTBETA import _regularized_beta,_log_gamma

def survival(value,df1,df2,nb=None):
 if value<0 or df1<=0 or df2<=0:
  raise ValueError('USE F>=0 AND POSITIVE df')
 return _regularized_beta(df2/(df2+df1*value),df2/2,df1/2,nb)

def critical(alpha,df1,df2):
 if not 0<alpha<1 or min(df1,df2)<=0:
  raise ValueError('USE 0<alpha<1 AND POSITIVE df')
 if df1==2:
  return df2/2*(alpha**(-2/df2)-1)
 a,b=df2/2,df1/2
 nb=_log_gamma(a+b)-_log_gamma(a)-_log_gamma(b)
 low,high=0.0,1.0
 while survival(high,df1,df2,nb)>alpha:
  high*=2
 for i in range(55):
  mid=(low+high)/2
  if survival(mid,df1,df2,nb)>alpha:
   low=mid
  else:
   high=mid
 return (low+high)/2

def calculate(groups,alpha):
 if len(groups)<2 or not 0<alpha<1:
  raise ValueError('USE 2+ GROUPS AND 0<alpha<1')
 for mean,sd,n in groups:
  if sd<0 or n<2 or int(n)!=n:
   raise ValueError('USE s>=0 AND WHOLE n>=2')
 total=sum(n for mean,sd,n in groups)
 origin=groups[0][0]
 offset=sum(n*(mean-origin)for mean,sd,n in groups)/total
 between=sum(n*((mean-origin)-offset)**2 for mean,sd,n in groups)
 within=sum((n-1)*sd*sd for mean,sd,n in groups)
 if within==0:
  raise ValueError('WITHIN-GROUP VARIANCE=0; F IS UNDEFINED')
 df1,df2=len(groups)-1,total-len(groups)
 ms1,ms2=between/df1,within/df2
 value=ms1/ms2
 return {'n':total,'grand':origin+offset,'ssb':between,'ssw':within,'df1':df1,'df2':df2,'msb':ms1,'msw':ms2,'ts':value,'p':survival(value,df1,df2),'critical':critical(alpha,df1,df2)}
