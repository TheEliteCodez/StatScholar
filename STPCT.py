import STCORE as c
def choose():
 return c.call('STDATA','choose')
def text_pages(title,definition):
 return c.call('STTEXT','definition_pages',title,definition)

def percent_session():
 total=c.read_exact('TOTAL: ')
 rate=c.read_exact('PERCENT (45% OR .45): ')
 answer=c.rmul(total,rate)
 c.results('PERCENT OF TOTAL', [('ANSWER',answer)], ['TOTAL * PERCENT/100','ANSWER=%s*(%s)=%s'% (c.exact_text(total),c.exact_text(rate),c.exact_text(answer)),'ENTERED RATE AS PERCENT=(%s)*100=%s%%'% (c.exact_text(rate),c.fixed(c.rmul(rate, (100,1)),4)),'ENTER 45% OR .45, NOT 45','FOR WHOLE ITEMS, ROUND ONLY IF THE QUESTION ALLOWS AN APPROXIMATION.','NEAREST WHOLE: '+c.fixed(answer,0)])
def frequency_lines(rows):
 total=sum((f for x,f in rows))
 if total<=0:
  raise ValueError('NEED POSITIVE TOTAL FREQUENCY')
 cumulative=0
 for x in c.exact_sorted(set((x for x,f in rows))):
  f=sum((f for value,f in rows if c.compare_exact(value,x)==0))
  cumulative+=f
  yield ('VALUE='+c.exact_text(x)+' COUNT='+str(f))
  yield ('RELATIVE='+str(f)+'/'+str(total)+'='+c.fixed(c.ratio(f,total),4))
  yield ('CUM COUNT='+str(cumulative))
  yield ('CUM REL='+str(cumulative)+'/'+str(total)+'='+c.fixed(c.ratio(cumulative,total),4))
def frequency_event(rows,op,cutoff):
 total=sum((f for x,f in rows))
 selected=0
 for x,f in rows:
  comparison=c.compare_exact(x,cutoff)
  if {'=':comparison==0,'<=':comparison<=0,'>=':comparison>=0,'<':comparison<0,'>':comparison>0}[op]:
   selected+=f
 return c.ratio(selected,total)
def frequency_tools(rows=None):
 if rows is None:
  rows=c.call('STDMATH1','read_frequency_rows')
 while True:
  key=c.menu('FREQUENCY TABLE', [('1','RELATIVE / CUMULATIVE'), ('2','EXACTLY'), ('3','AT MOST'), ('4','AT LEAST'), ('5','LESS THAN'), ('6','MORE THAN'), ('7','BETWEEN')])
  if key=='0':
   return
  if key=='1':
   c.call('STPCT','text_pages','TABLE / IN VALUE ORDER','; '.join(frequency_lines(rows)))
  elif key=='7':
   event=c.call('STBW2','read_event','[]')
   if event:
    total=sum((f for x,f in rows))
    matching=sum((f for x,f in rows if c.event_match(x,*event)))
    c.results('FREQUENCY BETWEEN', [('PROPORTION',c.ratio(matching,total))],c.call('STTBALL','ratio_work','PROPORTION',matching,total),graph=('STGBARS','show', (('rows', [(x,c.ratio(f,total))for x,f in rows]),event,'FREQUENCY EVENT')))
  else:
   op= {'2':'=','3':'<=','4':'>=','5':'<','6':'>'}[key]
   cutoff=c.read_exact('CATEGORY / VALUE CUTOFF: ')
   probability=frequency_event(rows,op,cutoff)
   total=sum((f for x,f in rows))
   matching=probability[0]*total//probability[1]
   c.results('FREQUENCY > X'+op+c.exact_text(cutoff), [('PROPORTION',probability)],c.call('STTBALL','ratio_work','PROPORTION',matching,total),graph=('STGBARS','show', (('rows', [(x,c.ratio(f,total))for x,f in rows]), (op,cutoff,0),'FREQUENCY EVENT')))
def category_session():
 labels= []
 counts= []
 c.heading('F02 CATEGORY COUNTS')
 for i in range(c.read_size('NUMBER OF CATEGORIES: ',c.MAX_OUTCOMES)):
  labels.append(input('CATEGORY NAME: '))
  counts.append(c.read_int('COUNT: '))
 total=sum(counts)
 selected=None
 while True:
  key=c.menu('SELECT CATEGORY', [(str(i+1),x)for i,x in enumerate(labels)]+ [('E','COMPARE EXPECTED P'), ('C','EDIT CATEGORY COUNT'), ('T','SHOW ALL PROPORTIONS')])
  if key=='0':
   return
  if key=='T':
   work=c.call('STAFMT','Lines',len(labels),lambda i:'P(%s)=%d/%d=%.10g; PERCENT=(%d/%d)*100=%.10g%%'% (labels[i],counts[i],total,counts[i]/total,counts[i],total,100*counts[i]/total))
   c.paged_results('CATEGORY PROPORTIONS',len(labels),lambda i: (labels[i],c.ratio(counts[i],total)),work,graph=('STGDATA','show', (list(zip(labels,counts)),'category','CATEGORY COUNTS',selected)))
   continue
  if key=='C':
   i=c.read_size('CATEGORY NUMBER: ',len(labels))-1
   labels[i]=input('CATEGORY NAME: ')
   counts[i]=c.read_int('COUNT: ')
   total=sum(counts)
   continue
  if key=='E':
   if selected is None:
    c.view('SELECT CATEGORY FIRST', ['CHOOSE THE CATEGORY TO COMPARE'])
    continue
   target=c.read_exact('EXPECTED PROBABILITY: ')
   estimate=c.ratio(counts[selected],total)
   delta=c.radd(estimate, (-target[0],target[1]))
   c.results('F02 COMPARE', [('ESTIMATED P',estimate), ('EXPECTED P',target), ('DIFFERENCE (PERCENT POINTS)',c.rmul(delta, (100,1)))],c.call('STTBALL','ratio_work','ESTIMATED P',counts[selected],total)+ ['DIFFERENCE=(%s-%s)*100=%s PERCENT POINTS'% (c.exact_text(estimate),c.exact_text(target),c.exact_text(c.rmul(delta, (100,1))))])
   continue
  i=int(key)-1
  selected=i
  c.results('CATEGORY PROBABILITY', [('P('+labels[i]+')',c.ratio(counts[i],total)), ('P(NOT)',c.ratio(total-counts[i],total))],c.call('STTBALL','ratio_work','P('+labels[i]+')',counts[i],total)+c.call('STTBALL','ratio_work','P(NOT)',total-counts[i],total),graph=('STGDATA','show', (list(zip(labels,counts)),'category','CATEGORY COUNTS',selected)))
