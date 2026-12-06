import STCORE as c

def pair_label(event):
 name={'sum':'SUM','first':'FIRST DIE','second':'SECOND DIE','doubles':'DOUBLES','even':'BOTH EVEN','odd':'BOTH ODD','face':'AT LEAST ONE FACE','sumodd':'SUM ODD','sumeven':'SUM EVEN','anyeven':'AT LEAST ONE EVEN'}[event[0]]
 if event[0]in ('sum','first','second'):
  name+=' '+event[1]+' '+c.exact_text(event[2])
  if len(event)>3:
   name+=' TO '+c.exact_text(event[3])
 elif event[0]=='face':
  name+=' '+str(event[2])
 return name

def dice_pair(first,second,join):
 ia=list(c.call('STPAIRDC','pair_outcomes',first))
 chosen=list(c.call('STPAIRDC','pair_outcomes',first,second,join))
 rows=['TOTAL=6*6=36 ORDERED PAIRS','A: '+pair_label(first),'n(A)=%d'%len(ia)]
 if second:
  ib=list(c.call('STPAIRDC','pair_outcomes',second))
  both=sum(pair in ib for pair in ia)
  rows+=['B: '+pair_label(second),'n(B)=%d; n(A AND B)=%d'%(len(ib),both)]
  if join=='OR':
   rows+=['P(A OR B)=P(A)+P(B)-P(A AND B)',
    'P=%d/36+%d/36-%d/36'%(len(ia),len(ib),both),
    'P=(%d+%d-%d)/36'%(len(ia),len(ib),both)]
  else:
   rows+=['P(A AND B)=n(A AND B)/36']
 elif len(chosen)<=6:
  rows+=['MATCHING PAIRS: '+', '.join('(%d,%d)'%pair for pair in chosen)]
 p=c.ratio(len(chosen),36)
 return rows+['P=%d/36=%s'%(len(chosen),str(p[0])if p[1]==1 else'%d/%d'%p)]
