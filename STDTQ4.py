import STCORE as c
def show(key,title,rows,note,drawing,approximate,total):
 count=len(rows)
 def row(i):
  return rows[i]
 def cumulative(x):
  return c.rsum((p for value,p in rows if c.compare_exact(value,x)<=0))
 if approximate or total!= (1,1):
  c.view('EXACT MODEL NEEDED',note+ ['EXACT MOMENTS / CUTOFF NEED P SUMMING TO 1.'])
  return
 area=c.read_exact('PERCENTILE / LEFT AREA: ')
 if c.compare_exact(area,0)<0 or c.compare_exact(area,1)>0:
  raise ValueError('USE AREA 0..1')
 running= (0,1)
 for i in range(count):
  x,p=row(i)
  running=c.radd(running,p)
  if c.compare_exact(running,area)>=0:
   break
 left=cumulative(x)
 point=c.rsum((row(j)[1]for j in range(count)if c.compare_exact(row(j)[0],x)==0))
 below=c.radd(left, (-point[0],point[1]))
 c.results(title+' > CUTOFF', [('x CUTOFF',x), ('P(X<x)',below), ('P(X<=x)',left)],note+ ['SMALLEST LISTED x WITH CDF>=GIVEN AREA.','CDF MAY JUMP PAST THE REQUESTED AREA.','AREA 0 USES MINIMUM LISTED x.'])
