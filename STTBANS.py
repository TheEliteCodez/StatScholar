import STCORE as c
def event_symbol(name,fallback):
 token=name[name.rfind('(')+1:-1]if name.endswith(')')and'('in name else name
 return token if 0<len(token)<=3 and token.isalpha()else fallback
def notation(line,a,b):
 return''.join(((a if ch=='A'else b)if ch in ('A','B')and (i==0 or not line[i-1].isalpha())and (i+1==len(line)or not line[i+1].isalpha())else ch for i,ch in enumerate(line)))
def counts(cells,a,b):
 if a[:2]==b[:2]:
  return a[3]
 if a[0]==b[0]:
  return 0
 return cells[a[1]][b[1]]if a[0]==0 else cells[b[1]][a[1]]
def answer(cells,a,b,kind,rounding):
 total=sum((sum(row)for row in cells))
 ac=a[3]
 bc=b[3]if b else 0
 both=counts(cells,a,b)if b else 0
 numerator,denominator= (ac,total)
 symbol='P(A)'
 formula='P(A)=COUNT(A)/n'
 sub='%d/%d'% (ac,total)
 if kind=='2':
  numerator=ac+bc-both
  symbol='P(A U B)'
  formula='P(A U B)=P(A)+P(B)-P(A&B)'
  sub='(%d+%d-%d)/%d'% (ac,bc,both,total)
 elif kind=='3':
  numerator=both
  symbol='P(A & B)'
  formula='P(A & B)=COUNT(A & B)/n'
  sub='%d/%d'% (both,total)
 elif kind=='4':
  numerator,denominator= (both,bc)
  symbol='P(A|B)'
  formula='P(A|B)=P(A & B)/P(B)'
  sub='(%d/%d)/(%d/%d)'% (both,total,bc,total)
 elif kind=='5':
  numerator=total-ac
  symbol='P(NOT A)'
  formula='P(NOT A)=1-P(A)'
  sub='1-%d/%d=(%d-%d)/%d'% (ac,total,total,ac,total)
 ratio=None
 if denominator:
  left,right= (numerator,denominator)
  while right:
   left,right= (right,left%right)
  ratio= (numerator//left,denominator//left)
 value='UNDEFINED'if ratio is None else '%.*f'% (rounding[1],numerator/denominator)if rounding[0]=='D'else c.call('STAFMT','significant',numerator/denominator,rounding[1])
 lines= [symbol+'='+value,'FRACTION='+ ('%d/%d'%ratio if ratio else'UNDEFINED'),'n=%d; A=%d'% (total,ac)+ ('; B=%d'%bc if b else'')]
 if b:
  lines.append('A & B=%d'%both)
 lines+= [formula,sub,'A='+a[2]]
 if b:
  lines.append('B='+b[2])
 lines+= ['COUNTS: %d/%d'% (numerator,denominator),'ROUNDING: %d %s'% (rounding[1],'DECIMAL PLACES'if rounding[0]=='D'else'SIGNIFICANT DIGITS')]
 if b:
  lines.append('U = UNION (OR); & = INTERSECTION (AND); | = GIVEN.')
 if kind=='4':
  lines.append('GIVEN GROUP: '+b[2]+'. USE ITS COUNT AS THE DENOMINATOR.')
 if not denominator:
  lines.append('THE GIVEN GROUP HAS ZERO OBSERVATIONS; THIS CONDITIONAL PROBABILITY IS UNDEFINED.')
 sa=event_symbol(a[2],'A')
 sb=event_symbol(b[2],'B')if b else'B'
 if b and sa==sb:
  sa,sb= ('A','B')
 for i in range(8 if b else 6):
  lines[i]=notation(lines[i],sa,sb)
 lines[1:1]=['TARGET: '+a[2]]+(['GIVEN GROUP: '+b[2],'DENOMINATOR=%d'%denominator]if kind=='4'else[])
 return lines
def event(rl,cl,cells,title):
 names=rl+cl
 key=c.menu(title, [(str(i+1), ('ROW 'if i<len(rl)else'COLUMN ')+name)for i,name in enumerate(names)])
 if key=='0':
  return None
 i=int(key)-1
 return (0,i,rl[i],sum(cells[i]))if i<len(rl)else (1,i-len(rl),cl[i-len(rl)],sum((row[i-len(rl)]for row in cells)))
def session(rl,cl,cells,rounding):
 while True:
  key=c.menu('TABLE: WHAT IS ASKED?', [('1','ONE ROW / COLUMN'), ('2','EITHER EVENT (OR)'), ('3','ROW AND COLUMN'), ('4','TARGET GIVEN GROUP'), ('5','NOT THE SELECTED EVENT')])
  if key=='0':
   return
  a=event(rl,cl,cells,'TARGET ROW / COLUMN')
  if a is None:
   continue
  b=event(rl,cl,cells,'GIVEN GROUP'if key=='4'else'EVENT B')if key in ('2','3','4')else None
  if b is None and key in ('2','3','4'):
   continue
  c.view('TABLE PROBABILITY ANSWER',c.call('STTBANS','answer',cells,a,b,key,rounding))
def table(rl,cl,cells):
 total=sum((sum(row)for row in cells))
 lines= ['TOTAL n=%d'%total]
 for i,row in enumerate(cells):
  lines+= ['R%d: '% (i+1)+','.join((str(n)for n in row))+'; TOTAL=%d'%sum(row)]
 lines+= ['COL TOTALS: '+','.join((str(sum((row[j]for row in cells)))for j in range(len(cl)))),'ROW / COLUMN LABELS:']
 lines+= ['R%d='% (i+1)+name for i,name in enumerate(rl)]
 lines+= ['C%d='% (j+1)+name for j,name in enumerate(cl)]
 c.view('OBSERVED TABLE / TOTALS',lines)
