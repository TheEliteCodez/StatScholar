import STCORE as c

def event(rl,cl,cells,title):
  names=rl+cl
  key=c.menu(title,[(str(i+1),('ROW ' if i<len(rl) else 'COLUMN ')+name) for i,name in enumerate(names)])
  if key=='0':return None
  i=int(key)-1
  return (0,i,rl[i],sum(cells[i])) if i<len(rl) else (1,i-len(rl),cl[i-len(rl)],sum(row[i-len(rl)] for row in cells))

def session(rl,cl,cells,rounding):
  while True:
    key=c.menu('TABLE: WHAT IS ASKED?',[('1','ONE EVENT'),('2','A OR B (UNION)'),('3','A AND B (INTERSECTION)'),('4','A GIVEN B (CONDITIONAL)'),('5','NOT A (COMPLEMENT)')])
    if key=='0':return
    a=event(rl,cl,cells,'EVENT A: TARGET')
    if a is None:continue
    b=event(rl,cl,cells,'EVENT B: GIVEN GROUP' if key=='4' else 'EVENT B') if key in ('2','3','4') else None
    if b is None and key in ('2','3','4'):continue
    c.view('TABLE PROBABILITY ANSWER',c.call('STTBANS','answer',cells,a,b,key,rounding))

def table(rl,cl,cells):
  total=sum(sum(row) for row in cells)
  lines=['TOTAL n=%d' % total]
  for i,row in enumerate(cells):lines+=['R%d: ' % (i+1)+','.join(str(n) for n in row)+'; TOTAL=%d' % sum(row)]
  lines+=['COL TOTALS: '+','.join(str(sum(row[j] for row in cells)) for j in range(len(cl))),
    'ROW / COLUMN LABELS:']
  lines+=['R%d=' % (i+1)+name for i,name in enumerate(rl)]
  lines+=['C%d=' % (j+1)+name for j,name in enumerate(cl)]
  c.view('OBSERVED TABLE / TOTALS',lines)
