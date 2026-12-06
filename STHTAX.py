from STGINK import ink
BLACK= (0,0,0)
RED= (210,45,45)
GREEN= (0,135,55)
def labels(setup,result,probability,critical,region,extent):
 import ti_plotlib as plt
 ts=result['ts']
 df=result['df']
 def at(score):
  return 8+303* (score+extent)/ (2*extent)
 kind='z'if df is None else't'
 symbol= {'mu':'x-bar','p':'p-hat','mu1-mu2':'x1bar-x2bar','p1-p2':'p1hat-p2hat','mu_d':'d-bar'}[setup['parameter']]
 ink(plt,kind,1,91,BLACK)
 ink(plt,symbol,1,124,BLACK)
 ink(plt,kind+'=0',at(0)-9,107,BLACK)
 ink(plt,'H0=%.5g'%setup['null'],at(0)-3*len('H0=%.5g'%setup['null']),139,BLACK)
 for score in critical:
  text=kind+'=%.4g'%score
  ink(plt,text,at(score)-3*len(text),107,RED)
  text='%.5g'% (setup['null']+score*result['se'])
  ink(plt,text,at(score)-3*len(text),139,RED)
 text=kind+'=%.4g'%ts
 ink(plt,text,at(ts)-3*len(text),117,GREEN)
 text='%.5g'%result['estimate']
 ink(plt,text,at(ts)-3*len(text),149,GREEN)
