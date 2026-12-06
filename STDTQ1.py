import STCORE as c
def show(key,title,rows,note,drawing,approximate,total):
 count=len(rows)
 def row(i):
  return rows[i]
 def cumulative(x):
  return c.rsum((p for value,p in rows if c.compare_exact(value,x)<=0))
 c.paged_results(title+' > P(x)',count,lambda i: ('x='+c.exact_text(row(i)[0]),row(i)[1]),note,drawing=drawing,graph=('STGBARS','show', (('accessor',count,row),None,title+ (' APPROX'if approximate else''),key=='2')))
