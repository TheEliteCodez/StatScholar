import STCORE as c
def _event_probability(mean,se,sketch=None):
 return c.call('STCLTPE','_event_probability',mean,se,sketch)
def _result(title,statistic,mean,se,n,conditions,distribution,context,probability_allowed,find_probability,input_label,population_sd=None,fallback=None,defer=False):
 lines= ['INPUT CHECK: n=%d; %s=%.4f; SE=%.4f'% (n,input_label,mean,se)]
 if context:
  lines.append('CONTEXT: '+context)
 lines.extend(['SAMPLING DISTRIBUTION: '+distribution,'MEAN OF '+statistic+'=%.4f'%mean,'SD OF '+statistic+'=SE=%.4f'%se])
 lines.extend(conditions)
 if find_probability and (not probability_allowed):
  lines.append('NORMAL PROBABILITY NOT CALCULATED: CHECK FAILED ASSUMPTIONS.')
  if defer:
   return ('view',(title,lines),fallback)
  c.view(title,lines)
  if fallback:
   return ('fallback',fallback)
  return
 sketch= []
 if find_probability:
  event=_event_probability(mean,se,sketch)
  if event is None:
   return
  label,probability,work=event
  if probability<1e-06:
   answer='%s=%.6e (%.6e%%)'% (label,probability,100*probability)
  else:
   answer='%s=%.6f (%.4f%%)'% (label,probability,100*probability)
  lines=c.summary([answer,'n=%d'%n,'MEAN=%.6g'%mean,'SE=%.6g'%se])+ [work]+lines
 lines.extend(['HORIZONTAL AXIS: '+statistic,'CENTER / MEAN: %.4f'%mean,'SD / TICK SPACING: %.4f'%se])
 if se==0:
  lines.append('ONE POINT AT MEAN; SD=0.')
 elif'NOT'in distribution:
  lines.append('BELL SHAPE NOT ESTABLISHED.')
 else:
  lines.extend(['AXIS TICKS (LEFT TO RIGHT):'])
  lines.extend(['%+d SD: %.4f'% (i,mean+i*se)for i in range(-3,4)])
 if find_probability:
  lines.extend(sketch+ [answer])
  if se>0:
   lines.extend(['SAME SHADED AREA ON z CURVE:','CENTER=0; SD=1',work])
 if population_sd is not None:
  lines.extend(['COMPARE WITH INDIVIDUAL X:','SAME CENTER: %.4f'%mean,'INDIVIDUAL SD: %.4f'%population_sd])
 graph=None
 if se==0 or (probability_allowed and'NOT'not in distribution):
  bounds=tuple((float(x.split(': ')[1])for x in sketch if x.startswith('MARK CUTOFF:')or x.startswith('MARK LOWER:')or x.startswith('MARK UPPER:')))
  shading= ('3'if len(bounds)==2 else'1'if event[0]=='P(BELOW)'else'2')if find_probability else None
  graph= ('STGCPLOT','show',('NORMAL',mean,se,shading,bounds,statistic,probability if find_probability else None))
 rows=c.graph_lines(lines,graph)if graph else lines
 if defer:
  return ('view',(title,rows),None)
 c.view(title,rows)
from STCLTX0 import read_event,design,show
def mean_fallback(mean,sigma,n,random,population,normal_known=False,exact_mean=None,defer=False):
 model=design(random,population)
 if model=='0':
  return
 if model=='2'and population==n:
  event=read_event()
  if event is not None:
   probability= (1,1)if c.event_match(exact_mean if exact_mean is not None else c.as_ratio(str(mean)),*event)else (0,1)
   return show('EXACT CENSUS MEAN',probability,event,['ENTIRE POPULATION: x-bar=mu=%.4f'%mean,'STANDARD ERROR=0.'],defer=defer)
  return
 if model=='3':
  c.view('MEAN NEEDS MORE INFORMATION',['FINITE / DEPENDENT SAMPLE MEANS NEED THE POPULATION VALUES OR JOINT MODEL.','MEAN AND SD ALONE DO NOT DETERMINE THIS PROBABILITY.'])
  return
 if model=='1'and (normal_known or n>=30):
  return c.call('STCLTR','_result','INDEPENDENT SAMPLE MEAN','x-bar',mean,sigma/n**0.5,n,['CONFIRMED INDEPENDENT / WITH REPLACEMENT.'],'NORMAL POPULATION'if normal_known else'APPROXIMATELY NORMAL BY CLT','',True,True,'mu',sigma,None,defer)
 key='2'if model=='2'else c.menu('SMALL SAMPLE: POPULATION MODEL',[('1','KNOWN UNIFORM POPULATION'),('2','KNOWN DISCRETE X / P(X) TABLE'),('3','ONLY MEAN / SD KNOWN')])
 if key=='0':
  return
 if key=='3':
  c.view('INSUFFICIENT DISTRIBUTION DATA',['MEAN AND SD DO NOT DETERMINE THE SMALL-SAMPLE PROBABILITY.','t IS NOT A REPLACEMENT FOR A NONNORMAL POPULATION MODEL.'])
  return
 return ('EXACT',(key,model,mean,sigma,n,population))
def uniform_cdf(x,a,b,n):
 return c.call('STCLTXE','uniform_cdf',x,a,b,n)
