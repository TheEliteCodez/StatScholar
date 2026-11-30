import STCORE as c

def event_symbol(name,fallback):
  token=name[name.rfind('(')+1:-1] if name.endswith(')') and '(' in name else name
  return token if 0<len(token)<=3 and token.isalpha() else fallback

def notation(line,a,b):
  return ''.join((a if ch=='A' else b) if ch in ('A','B') and
    (i==0 or not line[i-1].isalpha()) and
    (i+1==len(line) or not line[i+1].isalpha()) else ch for i,ch in enumerate(line))

def counts(cells,a,b):
  if a[:2]==b[:2]:return a[3]
  if a[0]==b[0]:return 0
  return cells[a[1]][b[1]] if a[0]==0 else cells[b[1]][a[1]]

def answer(cells,a,b,kind,rounding):
  total=sum(sum(row) for row in cells)
  ac=a[3];bc=b[3] if b else 0
  both=counts(cells,a,b) if b else 0
  numerator,denominator=ac,total
  symbol='P(A)';formula='P(A)=COUNT(A)/n';sub='%d/%d' % (ac,total)
  if kind=='2':
    numerator=ac+bc-both;symbol='P(A U B)'
    formula='P(A U B)=P(A)+P(B)-P(A&B)'
    sub='(%d+%d-%d)/%d' % (ac,bc,both,total)
  elif kind=='3':
    numerator=both;symbol='P(A & B)';formula='P(A & B)=COUNT(A & B)/n'
    sub='%d/%d' % (both,total)
  elif kind=='4':
    numerator,denominator=both,bc;symbol='P(A|B)'
    formula='P(A|B)=P(A & B)/P(B)'
    sub='(%d/%d)/(%d/%d)' % (both,total,bc,total)
  elif kind=='5':
    numerator=total-ac;symbol='P(NOT A)';formula='P(NOT A)=1-P(A)'
    sub='1-%d/%d=(%d-%d)/%d' % (ac,total,total,ac,total)
  ratio=None
  if denominator:
    left,right=numerator,denominator
    while right:left,right=right,left%right
    ratio=(numerator//left,denominator//left)
  value=('UNDEFINED' if ratio is None else ('%.*f' if rounding[0]=='D' else '%#.*g') % (rounding[1],numerator/denominator))
  lines=[symbol+'='+value,'FRACTION='+('%d/%d' % ratio if ratio else 'UNDEFINED'),
    'n=%d; A=%d' % (total,ac)+('; B=%d' % bc if b else '')]
  if b:lines.append('A & B=%d' % both)
  lines += [formula,sub,'A='+a[2]]
  if b:lines.append('B='+b[2])
  lines += ['COUNTS: %d/%d' % (numerator,denominator),
    'ROUNDING: %d %s' % (rounding[1],'DECIMAL PLACES' if rounding[0]=='D' else 'SIGNIFICANT DIGITS')]
  if b:lines.append('U = UNION (OR); & = INTERSECTION (AND); | = GIVEN.')
  if kind=='4':lines.append('GIVEN GROUP: '+b[2]+'. USE ITS COUNT AS THE DENOMINATOR.')
  if not denominator:lines.append('THE GIVEN GROUP HAS ZERO OBSERVATIONS; THIS CONDITIONAL PROBABILITY IS UNDEFINED.')
  sa=event_symbol(a[2],'A');sb=event_symbol(b[2],'B') if b else 'B'
  if b and sa==sb:sa,sb='A','B'
  for i in range(8 if b else 6):
    lines[i]=notation(lines[i],sa,sb)
  return lines
