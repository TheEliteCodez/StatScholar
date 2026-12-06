import STCORE as c
def distribution_session(rows=None,approximate=False,source=None,first_word=None):
 if rows is None:
  rows,approximate=c.call('STCOUNT4','read_distribution')
 while True:
  key='1'if first_word else c.menu('DISCRETE DISTRIBUTION', [('1','EVENT PROBABILITY'), ('2','MEAN / VAR / SD'), ('3','X>=1 BY COMPLEMENT'), ('4','UNUSUAL EVENT'), ('5','CHECK / SHOW TABLE'), ('6','EXACT BINOMIAL MODEL'), ('7','CHANGE DATA'), ('8','MARK TABLE AS ROUNDED'), ('9','BAR HEIGHTS / DRAWING STEPS'), ('10','TABLE / CDF / WORK / CUTOFF')])
  if key=='0':
   return
  if key=='10':
   c.call('STDICE2','discrete_tools',len(rows),lambda i:rows[i],'DISCRETE TABLE',approximate)
   continue
  if key=='9':
   c.call('STCOUNT4','heights_page',rows,approximate)
   continue
  if key=='8':
   approximate=True
   continue
  if key=='7':
   if source=='sample':
    rows=c.call('STCOUNT4','read_sample_distribution')
    approximate=False
   else:
    rows,approximate=c.call('STCOUNT4','read_distribution',approximate)
   continue
  if key=='6':
   c.call('STBEXTRA','wording_session')
   continue
  note= ['ENTERED P TOTAL='+c.exact_text(c.rsum([p for x,p in rows]))]
  if approximate:
   note+= ['ROUNDED TABLE: APPROXIMATE P','EXACT ANSWER UNAVAILABLE','ROUNDED ZERO NEED NOT BE IMPOSSIBLE','NO AUTOMATIC NORMALIZATION','USE MODEL IF ITS ASSUMPTIONS APPLY']
  if key=='2':
   if approximate or c.rsum((p for x,p in rows))!= (1,1):
    c.view('ROUNDED TABLE / TOTAL',note+ ['EXACT MOMENTS REQUIRE KNOWN P SUMMING TO 1.','OPTION 8 MARKS ROUNDED INPUT.','OPTION 6: BINOMIAL ONLY IF JUSTIFIED.'])
    continue
   mean,var,sd=c.call('STCOUNT4','distribution_moments',rows)
   c.results('R02/R03', [('mu',mean), ('VAR',var), ('sigma',sd)],c.call('STAFMT','Chain',note,c.call('STDWK','moments',len(rows),lambda i:rows[i],mean,var,sd)),drawing=c.call('STGLINES','attach',c.call('STSAMP1','bars',c.exact_text(rows[0][0]),c.exact_text(rows[-1][0])),'STGBARS','show', (('rows',rows),None,'DISCRETE DISTRIBUTION')))
  elif key=='5':
   c.call('STCOUNT4','check_table',rows,note,approximate)
  else:
   counts_only=all((x[1]==1 and x[0]>=0 for x,p in rows))
   if first_word:
    ev=c.call('STBW2','read_event',first_word)
    first_word=None
   else:
    ev= (('=',0,0)if counts_only else ('<',1,0))if key=='3'else c.event_input()
   if ev is None:
    continue
   p=c.call('STCOUNT4','table_probability',rows,ev)
   if key=='3':
    p=c.radd((1,1), (-p[0],p[1]))
   if key=='4'and (not approximate):
    c.call('STCOUNT4','unusual_result',p)
   else:
    selected= [c.exact_text(x)for x,q in rows if c.event_match(x,*ev)]
    c.results('R04 TABLE EVENT', [('P APPROX'if approximate else'P',p)],note+ (['P=1-P(0)'if counts_only else'P(X>=1)=1-P(X<1)']if key=='3'else ['ADD MATCHING ROWS'])+ ['ROWS: '+','.join(selected)],drawing=c.call('STSAMP1','bars',c.exact_text(rows[0][0]),c.exact_text(rows[-1][0]), ('>=',1,0)if key=='3'else ev),graph=('STGBARS','show', (('rows',rows), ('>=',1,0)if key=='3'else ev,'DISCRETE EVENT')))
def show(key,title,rows,note,drawing,approximate,total):
 count=len(rows)
 def row(i):
  return rows[i]
 def cumulative(x):
  return c.rsum((p for value,p in rows if c.compare_exact(value,x)<=0))
 if approximate or total!= (1,1):
  c.view('EXACT MODEL NEEDED',note+ ['EXACT MOMENTS / CUTOFF NEED P SUMMING TO 1.'])
  return
 mean=c.rsum((c.rmul(*row(i))for i in range(count)))
 second=c.rsum((c.rmul(c.rmul(row(i)[0],row(i)[0]),row(i)[1])for i in range(count)))
 variance=c.radd(second, (-c.rmul(mean,mean)[0],c.rmul(mean,mean)[1]))
 import math
 sd=math.sqrt(c.number(variance))
 c.results(title+' > SUMMARY', [('SUM P',total), ('SUM xP / MEAN',mean), ('SUM x^2P',second), ('VAR',variance), ('SD',sd)], ('LAZY','STCOUNT3','moments', (rows,note,mean,variance,sd)))
def moments(rows,note,mean,variance,sd):
 return c.call('STAFMT','Chain',note,c.call('STDWK','moments',len(rows),lambda i:rows[i],mean,variance,sd))
def weighted(rows,note,mean,second):
 return c.call('STAFMT','Chain',note,c.call('STWNUM','sum_work','SUM xP',len(rows),lambda i:'('+c.exact_text(rows[i][0])+'*'+c.exact_text(rows[i][1])+')',mean),c.call('STWNUM','sum_work','SUM x^2P',len(rows),lambda i:'('+c.exact_text(rows[i][0])+'^2*'+c.exact_text(rows[i][1])+')',second), ['ROUNDED / UNNORMALIZED: THESE ARE WEIGHTED SUMS, NOT EXACT MOMENTS.'])
