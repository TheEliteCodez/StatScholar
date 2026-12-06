import STCORE as c
def descriptive(values):
 return c.call('STPAIRMD','weighted_stats', ((x,1)for x in values))
def sub(a,b):
 return c.radd(a, (-b[0],b[1]))
def weighted_stats(rows):
 values=c.call('STDSUM','prepare',rows)
 return c.call('STDSRES','finish',*values)
def prepare(data):
 points,first,second,sign,label,differences,n,setup,random,normal,confidence=data
 test=setup is not None
 stats=c.call('STPAIRMD','descriptive',differences)
 n=stats['n']
 mean=c.number(stats['MEAN'])
 sd=stats['SAMPLE SD Sx']
 interval=c.call('STTCRIT','one_mean',mean,sd,n,confidence)
 result=c.call('STHYME','one',mean,sd,n,setup['null'])if test else None
 inference=None
 if test:
  result['name']='PAIRED t TEST ON DIFFERENCES'
  result['command']='T-Test ON PAIRED DIFFERENCES; NOT 2-SampTTest'
  result['inputs']= ['d='+label,'PAIRS n=%d; d-bar=%.10g; sd=%.10g'% (n,mean,sd)]
  result['formula']='t=(d-bar-d0)/(sd/sqrt(n))'
  result['checks']= ['PAIRED OBSERVATIONS; INDEPENDENCE IS BETWEEN PAIRS.','DIFFERENCE SHAPE: '+normal,'DIFFERENCE OUTLIERS: '+stats['OUTLIERS']]
  inference=c.call('STHYINF','inference',result['ts'],setup['alpha'],setup['alternative'],n-1)
 return (points,first,second,sign,label,differences,stats,n,mean,sd,setup,random,normal,confidence,interval,result,inference)
