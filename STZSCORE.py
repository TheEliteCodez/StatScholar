import STCORE
def solver_zscore():
 mode=STCORE.menu('Z-SCORE: WHAT VALUE?', [('1','INDIVIDUAL VALUE x'), ('2','SAMPLE MEAN x-bar')])
 if mode=='0':
  return
 x=STCORE.read_exact('SAMPLE MEAN x-bar: 'if mode=='2'else'x: ')
 mean=STCORE.read_exact('POPULATION MEAN mu: 'if mode=='2'else'MEAN: ')
 sd=STCORE.read_exact('POPULATION SD sigma: 'if mode=='2'else'SD: ')
 extra= []
 prefix= []
 if mode=='2':
  n=STCORE.read_int('SAMPLE SIZE n: ')
  if n<1 or sd[0]<=0:
   raise ValueError('USE POSITIVE n AND POPULATION SD')
  sigma=sd
  sd=STCORE.as_ratio(str(STCORE.number(sigma)/n**0.5))
  extra= [('POPULATION SD sigma',sigma), ('n',n)]
  prefix= ['SAMPLE-MEAN z: USE SE, NOT INDIVIDUAL SD.','SE=sigma/sqrt(n)=%.6f/sqrt(%d)=%.6f'% (STCORE.number(sigma),n,STCORE.number(sd)),'z=(x-bar-mu)/(sigma/sqrt(n))']
 z=STCORE.rdiv(STCORE.radd(x, (-mean[0],mean[1])),sd)
 label='HIGH'if STCORE.compare_exact(z,2)>0 else'LOW'if STCORE.compare_exact(z,-2)<0 else'NOT EXTREME'
 work= ['z=(x-MEAN)/SD','('+STCORE.exact_text(x)+'-'+STCORE.exact_text(mean)+')/'+STCORE.exact_text(sd)]
 work=prefix+work
 STCORE.results('SAMPLE-MEAN Z-SCORE'if mode=='2'else'Z-SCORE CALCULATOR', [('z',z), ('x-bar'if mode=='2'else'x',x), ('MEAN',mean), ('STANDARD ERROR SE'if mode=='2'else'SD',sd)]+extra+ [('CLASSIFICATION',label)],work,drawing=work+STCORE.call('STNOBS','position_lines',mean,sd,x))
