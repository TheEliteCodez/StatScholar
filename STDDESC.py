import STCORE as c
from STCORE import to_ratio,rdiv,radd,rmul
def descriptive(stats,values=None,rows=None):
 from STAFMT import Lines,Chain
 from STWNUM import num,sum_work
 n=stats['n']
 mean=stats['MEAN']
 ss=rmul(stats['POPULATION VARIANCE'], (n,1))
 count=len(rows)if rows is not None else len(values)if values is not None else 0
 def pair(i):
  return (to_ratio(rows[i][0]),rows[i][1])if rows is not None else (to_ratio(values[i]),1)
 def deviation(i):
  x,f=pair(i)
  return radd(x, (-mean[0],mean[1]))
 def cell(i):
  j,part=divmod(i,4)
  x,f=pair(j)
  d=deviation(j)
  if part==0:
   return'x=%s; f=%d; x*f=%s*%d=%s'% (num(x),f,num(x),f,num(rmul(x, (f,1))))
  if part==1:
   return'd=x-mean=%s-(%s)=%s'% (num(x),num(mean),num(d))
  square=rmul(d,d)
  if part==2:
   return'd^2=(%s)^2=%s'% (num(d),num(square))
  return'f*d^2=%d*(%s)=%s'% (f,num(square),num(rmul(square, (f,1))))
 end= ['MEAN=SUM(x*f)/n=%s/%d=%s'% (num(stats['SUM']),n,num(mean)),'POP VAR=SS/n=%s/%d=%s'% (num(ss),n,num(stats['POPULATION VARIANCE'])),'POP SD=sqrt(%s)=%s'% (num(stats['POPULATION VARIANCE']),num(stats['POPULATION SD']))]
 if n>1:
  end+= ['SAMPLE VAR=SS/(n-1)=%s/(%d-1)=%s'% (num(ss),n,num(stats['SAMPLE VARIANCE s^2'])),'SAMPLE SD=sqrt(%s)=%s'% (num(stats['SAMPLE VARIANCE s^2']),num(stats['SAMPLE SD Sx']))]
 if not count:
  return end
 return Chain(sum_work('n=SUM(f)',count,lambda i:str(pair(i)[1]),n),sum_work('SUM(x*f)',count,lambda i:'('+num(pair(i)[0])+'*'+str(pair(i)[1])+')',stats['SUM']), ['MEAN=%s/%d=%s'% (num(stats['SUM']),n,num(mean)),'WORK TABLE: x, f, d, f*d^2'],Lines(4*count,cell),sum_work('SS=SUM(f*(x-mean)^2)',count,lambda i:str(pair(i)[1])+'*('+num(pair(i)[0])+'-('+num(mean)+'))^2',ss),end)
def summary_work(stats,values=None,rows=None,population=False):
 from STGLINES import Chain
 return Chain(['MEAN=SUM/n','VAR=SUM((x-MEAN)^2)/'+ ('n'if population else'(n-1)'),'QUARTILES: MEDIANS OF HALVES','ODD n: OMIT CENTER FROM HALVES','MODE: MOST FREQUENT VALUE(S); FLAT COUNTS = DNE','IQR OUTLIERS AND 2-SD UNUSUAL ARE DIFFERENT'],descriptive(stats,values,rows))
SUMMARY_KEYS= ('n','SUM','MEAN','SAMPLE SD Sx','SAMPLE VARIANCE s^2','MIN','Q1','MEDIAN','Q3','MAX','MODE','RANGE','IQR','MIDRANGE')
def prepare(stats,title='DATA > RAW > SUMMARY',population=False,values=None,rows=None):
 keys= ['n','MEAN','MEDIAN','POPULATION SD'if population else'SAMPLE SD Sx','MIN','Q1','Q3','MAX']
 keys+= [k for k in SUMMARY_KEYS+ ('POPULATION SD','POPULATION VARIANCE')if k not in keys]
 answers= [(k,stats[k])for k in keys]
 if stats['n']>1:
  answers.extend(((k,stats[k])for k in ('LOWER FENCE','UPPER FENCE','LOW WHISKER','HIGH WHISKER','OUTLIERS')))
 sd=stats['POPULATION SD'if population else'SAMPLE SD Sx']
 if sd!='DNE':
  distance=c.as_ratio(str(2*sd))
  answers.extend([('MIN USUAL',c.radd(stats['MEAN'], (-distance[0],distance[1]))), ('MAX USUAL',c.radd(stats['MEAN'],distance))])
 return (answers, ('LAZY','STDDESC','summary_work', (stats,values,rows,population)), ['POPULATION: mu=MEAN; sigma=POPULATION SD.','SAMPLE: x-bar=MEAN; s=SAMPLE SD Sx.','SUM SQUARED DEVIATIONS='+c.exact_text(c.rmul(stats['POPULATION VARIANCE'], (stats['n'],1))),'sigma=SQRT(SUM SQUARED DEVIATIONS/n).','s=SQRT(SUM SQUARED DEVIATIONS/(n-1)).'])
