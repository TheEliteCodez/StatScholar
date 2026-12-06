import STCORE as c
def show(key,title,rows,note,drawing,approximate,total):
 count=len(rows)
 def row(i):
  return rows[i]
 def cumulative(x):
  return c.rsum((p for value,p in rows if c.compare_exact(value,x)<=0))
 repeats=c.read_int('NUMBER OF REPEATED EXPERIMENTS: ')
 if repeats<0:
  raise ValueError('REPETITIONS MUST BE NONNEGATIVE')
 c.paged_results(title+' > EXPECTED COUNTS',count,lambda i: ('x='+c.exact_text(row(i)[0]),c.rmul((repeats,1),row(i)[1])),note+ ['EXPECTED COUNT=m*P(x); m='+str(repeats),'EXPECTED, NOT OBSERVED COUNTS.'])
