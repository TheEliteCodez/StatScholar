import STCORE as c
from STPMATH import _subtract,_given,_prob,_regions,_area
def solver_conditional():
 while True:
  key=c.menu('GIVEN / AND / OR / NOT', [('1','FIND A GIVEN B / B GIVEN A'), ('2','FIND AND FROM A GIVEN PROBABILITY'), ('3','GIVEN P(A), P(B), P(AND)'), ('4','GIVEN P(A), P(B), P(OR)'), ('5','GIVEN P(A), P(B), P(A|B)'), ('6','GIVEN P(A), P(B), P(B|A)'), ('7','TOTAL / A / B / BOTH COUNTS'), ('8','ENTER A TWO-WAY COUNT TABLE'), ('9','SYMBOLS / WORDING GUIDE'), ('10','EVENTS EXPLICITLY INDEPENDENT'), ('11','EVENTS MUTUALLY EXCLUSIVE')])
  if key=='0':
   return
  if key=='9':
   c.view('PROBABILITY SYMBOLS', ['A|B: A GIVEN B; B IS THE GIVEN GROUP.','A cap B: INTERSECTION = A AND B = BOTH.','A cup B: UNION = A OR B, INCLUDING BOTH.','A PRIME / A^c: COMPLEMENT = NOT A.','(A cup B)^c: NEITHER A NOR B.','A cap B^c: A ONLY / A BUT NOT B.','P(A|B)=P(A cap B)/P(B).','P(A cup B)=P(A)+P(B)-P(A cap B).','CHOOSE WORDS IN MENUS; NO SYMBOL TYPING.'])
   continue
  if key=='8':
   c.call('STPROB3','two_way_session')
   continue
  if key in ('1','2'):
   direction=c.menu('CONDITIONAL DIRECTION', [('1','A GIVEN B: P(A|B)'), ('2','B GIVEN A: P(B|A)')])
   if direction=='0':
    continue
   target,group= ('A','B')if direction=='1'else ('B','A')
   counts=False
   if key=='1':
    mode=c.menu('GIVEN VALUES', [('1','PROBABILITIES'), ('2','BOTH / GIVEN GROUP COUNTS')])
    if mode=='0':
     continue
    counts=mode=='2'
   den= (c.read_int('COUNT IN GIVEN GROUP '+group+': '),1)if counts else _prob('P('+group+') GIVEN GROUP: ')
   if key=='1':
    both= (c.read_int('COUNT IN BOTH A AND B: '),1)if counts else _prob('P(A AND B) / INTERSECTION: ')
    if den[0]<0 or both[0]<0:
     raise ValueError('COUNTS MUST BE NONNEGATIVE')
    if c.compare_exact(both,den)>0:
     raise ValueError('OVERLAP EXCEEDS GIVEN GROUP')
    answer=_given(both,den)
    label='P('+target+'|'+group+')'
    formula=label+ ('=n(A AND B)/n('+group+')'if counts else'=P(A AND B)/P('+group+')')
    numbers=c.exact_text(both)+'/'+c.exact_text(den)
   else:
    conditional=_prob('P('+target+'|'+group+'): ')
    answer=c.rmul(conditional,den)
    label='P(A AND B)'
    formula=label+'=P('+target+'|'+group+')*P('+group+')'
    numbers=c.exact_text(conditional)+'*'+c.exact_text(den)
    if not den[0]:
     answer='UNDEFINED (GIVEN GROUP HAS P=0)'
   c.results('CONDITIONAL / INTERSECTION', [(label,answer)], [formula,numbers,'| MEANS GIVEN; AND MEANS INTERSECTION.','GIVEN GROUP IS '+group],drawing=[formula,numbers,'GIVEN GROUP IS '+group])
   continue
  if key=='7':
   total=c.read_int('TOTAL PEOPLE / ITEMS: ')
   ac=c.read_int('COUNT A INCLUDING BOTH: ')
   bc=c.read_int('COUNT B INCLUDING BOTH: ')
   overlap=c.read_int('COUNT BOTH / INTERSECTION: ')
   c.call('STVENN2','regions',total,ac,bc,overlap)
   a,b,both= [c.ratio(x,total)for x in (ac,bc,overlap)]
   work= ['TOTAL='+str(total)+' A='+str(ac)+' B='+str(bc)+' BOTH='+str(overlap)]
  else:
   a=_prob('P(A): ')
   b=_prob('P(B): ')
   work= ['P(A)='+c.exact_text(a)+'; P(B)='+c.exact_text(b)]
   if key=='3':
    both=_prob('P(A AND B) / INTERSECTION: ')
   elif key=='4':
    union=_prob('P(A OR B) / UNION: ')
    both=_subtract(c.radd(a,b),union)
    work+= ['P(AND)=P(A)+P(B)-P(OR)',c.exact_text(a)+'+'+c.exact_text(b)+'-'+c.exact_text(union)]
   elif key in ('5','6'):
    group=b if key=='5'else a
    conditional=_prob('P('+ ('A|B'if key=='5'else'B|A')+'): ')
    if not group[0]:
     raise ValueError('GIVEN CONDITIONAL REQUIRES NONZERO GIVEN GROUP')
    both=c.rmul(conditional,group)
    work+= ['P(AND)=CONDITIONAL*GIVEN GROUP',c.exact_text(conditional)+'*'+c.exact_text(group)]
   else:
    both=c.rmul(a,b)if key=='10'else (0,1)
    work+= ['GIVEN INDEPENDENT: P(AND)=P(A)*P(B)'if key=='10'else'GIVEN MUTUALLY EXCLUSIVE: P(AND)=0']
   work+= ['P(A AND B)='+c.exact_text(both)]
  c.call('STPCREP','_report',a,b,both,work)
def _report(a,b,both,work):
 return c.call('STPCREP','_report',a,b,both,work)
def _event():
 return c.call('STPCREP','_event')
