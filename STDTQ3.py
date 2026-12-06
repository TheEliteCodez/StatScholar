import STCORE as c
def show(key,title,rows,note,drawing,approximate,total):
 count=len(rows)
 def row(i):
  return rows[i]
 def cumulative(x):
  return c.rsum((p for value,p in rows if c.compare_exact(value,x)<=0))
 def cell(i):
  x,p=row(i//3)
  values= (p,c.rmul(x,p),c.rmul(c.rmul(x,x),p))
  return ('x='+c.exact_text(x)+' '+ ('P','xP','x^2P')[i%3],values[i%3])
 mean=c.rsum((c.rmul(*row(i))for i in range(count)))
 second=c.rsum((c.rmul(c.rmul(row(i)[0],row(i)[0]),row(i)[1])for i in range(count)))
 if not approximate and total== (1,1):
  square=c.rmul(mean,mean)
  variance=c.radd(second, (-square[0],square[1]))
  import math
  work= ('LAZY','STCOUNT3','moments', (rows,note,mean,variance,math.sqrt(c.number(variance))))
 else:
  work= ('LAZY','STCOUNT3','weighted', (rows,note,mean,second))
 c.paged_results(title+' > WORK TABLE',3*count,cell,work)
