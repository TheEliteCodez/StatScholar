import STCORE as c
from STPMATH import _subtract,_given,_regions,_area
def _event():
 key=c.menu('CHOOSE EVENT',[('1','A'),('2','B'),('3','NOT A / A COMPLEMENT'),('4','NOT B / B COMPLEMENT'),('5','A AND B / INTERSECTION'),('6','A OR B / UNION'),('7','A AND NOT B / A ONLY'),('8','NOT A AND B / B ONLY'),('9','NEITHER A NOR B'),('10','EXACTLY ONE OF A, B')])
 if key=='0':
  return None
 return {'1': ('A',3),'2': ('B',5),'3': ('NOT A',12),'4': ('NOT B',10),'5': ('A AND B',1),'6': ('A OR B',7),'7': ('A AND NOT B',2),'8': ('NOT A AND B',4),'9': ('NOT A AND NOT B',8),'10': ('EXACTLY ONE',6)}[key]
def _report(a,b,both,work):
 parts=_regions(a,b,both)
 union=c.radd(c.radd(a,b),(-both[0],both[1]))
 while True:
  key=c.menu('A / B: FIND',[('1','ALL PROBABILITIES / GIVEN'),('2','BUILD AN EVENT / GIVEN'),('3','VENN REGIONS / TWO-WAY TABLE'),('4','INDEPENDENT / EXCLUSIVE')])
  if key=='0':
   return
  if key=='1':
   answers= [('P(A)',a),('P(B)',b),('P(A AND B)',both),('P(A OR B)',union),('P(NOT A)',_subtract((1,1),a)),('P(NOT B)',_subtract((1,1),b)),('P(A ONLY)',parts[1]),('P(B ONLY)',parts[2]),('P(NEITHER)',parts[3]),('P(EXACTLY ONE)',c.radd(parts[1],parts[2]))]
   for name,den,num in [('A|B',b,both),('B|A',a,both),('NOT A|B',b,parts[2]),('NOT B|A',a,parts[1]),('A|NOT B',_subtract((1,1),b),parts[1]),('B|NOT A',_subtract((1,1),a),parts[2])]:
    answers.append(('P('+name+')',_given(num,den)))
   c.results('AND / OR / GIVEN',answers,work+ ['AND=INTERSECTION; OR=UNION (INCLUDES BOTH)','P(A OR B)=P(A)+P(B)-P(A AND B)',c.exact_text(a)+'+'+c.exact_text(b)+'-'+c.exact_text(both)+'='+c.exact_text(union),'P(A|B)=P(A AND B)/P(B)',c.exact_text(both)+'/'+c.exact_text(b)+'='+c.answer_text(_given(both,b),'F'),'P(B|A)=P(A AND B)/P(A)','NOT E=1-P(E); NEITHER=1-P(A OR B)'],graph=('STGDIAG','venn',(1,c.number(a),c.number(b),c.number(both))))
  elif key=='2':
   target=_event()
   if target is None:
    continue
   how=c.menu('PROBABILITY TYPE',[('1','P(EVENT)'),('2','P(EVENT | GIVEN EVENT)')])
   if how=='0':
    continue
   numerator=_area(parts,target[1])
   label='P('+target[0]+')'
   formula= ['ADD THE SELECTED VENN REGIONS.']
   answer=numerator
   if how=='2':
    group=_event()
    if group is None:
     continue
    numerator=_area(parts,target[1]&group[1])
    denominator=_area(parts,group[1])
    answer=_given(numerator,denominator)
    label='P(('+target[0]+')|('+group[0]+'))'
    formula= ['P(E|G)=P(E AND G)/P(G)','INTERSECTION WITH GIVEN GROUP='+c.exact_text(numerator),'GIVEN GROUP='+c.exact_text(denominator),c.exact_text(numerator)+'/'+c.exact_text(denominator),'RESTRICT TO GIVEN GROUP; DIVIDE BY ITS AREA.']
   c.results('EVENT ANSWER',[(label,answer)],work+formula,graph=('STGDIAG','venn',(1,c.number(a),c.number(b),c.number(both),None,target[1],group[1]if how=='2'else None)))
  elif key=='3':
   c.view('VENN / TWO-WAY PROBABILITIES',c.graph_lines(work+ ['A ONLY='+c.exact_text(parts[1]),'BOTH='+c.exact_text(parts[0]),'B ONLY='+c.exact_text(parts[2]),'NEITHER='+c.exact_text(parts[3]),'TABLE COLUMNS: B, NOT B, TOTAL','A: '+', '.join((c.exact_text(x)for x in (parts[0],parts[1],a))),'NOT A: '+', '.join((c.exact_text(x)for x in (parts[2],parts[3],_subtract((1,1),a)))),'TOTAL: '+', '.join((c.exact_text(x)for x in (b,_subtract((1,1),b),(1,1))))],('STGDIAG','venn',(1,c.number(a),c.number(b),c.number(both)))))
  else:
   product=c.rmul(a,b)
   c.results('EVENT RELATIONSHIPS',[('INDEPENDENT','YES'if c.compare_exact(both,product)==0 else'NO'),('MUTUALLY EXCLUSIVE','YES'if not both[0]else'NO')],work+ ['INDEPENDENT: P(A AND B)=P(A)*P(B)',c.exact_text(both)+' COMPARED WITH '+c.exact_text(product),'MUTUALLY EXCLUSIVE: P(A AND B)=0'])
