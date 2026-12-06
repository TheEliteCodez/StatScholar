import math
import STCORE as c
def cdf(kind,x,center,spread):
 if abs(x)==float('inf'):
  return float(x>0)
 if kind=='UNIFORM':
  return max(0,min(1, (x-center)/ (spread-center)))
 if kind=='t':
  return c.call('STTCRIT','t_cdf',x,spread)
 if kind=='CHI':
  return 1-c.call('STCHIM','survival',max(0,x),spread)
 if spread==0:
  return float(x>=center)
 return c.call('STCLTM','normal_cdf', (x-center)/spread)
def area(kind,center,spread,event,bounds):
 if not event or not bounds:
  return None
 if spread==0 and kind=='NORMAL':
  return float(center<bounds[0])if event=='1'else float(center>bounds[0])if event=='2'else float(bounds[0]<=center<=bounds[-1])if event=='3'else float(center<=bounds[0]or center>=bounds[-1])
 a=cdf(kind,bounds[0],center,spread)
 if event=='1':
  return a
 if event=='2':
  if kind=='NORMAL'and spread:
   return c.call('STCLTM','normal_sf', (bounds[0]-center)/spread)
  if kind=='t':
   return c.call('STTCRIT','t_sf',bounds[0],spread)
  if kind=='CHI':
   return c.call('STCHIM','survival',max(0,bounds[0]),spread)
  return 1-a
 b=cdf(kind,bounds[-1],center,spread)
 return b-a if event=='3'else a+1-b
def selected(x,event,bounds):
 if not event or not bounds:
  return False
 if event=='1':
  return x<=bounds[0]
 if event=='2':
  return x>=bounds[0]
 if event=='3':
  return bounds[0]<=x<=bounds[-1]
 return x<=bounds[0]or x>=bounds[-1]
def show(kind,center,spread,event=None,bounds=(),label=None,probability=None,area_label='AREA'):
 return c.call('STGCPLOT','show',kind,center,spread,event,bounds,label,probability,area_label)
