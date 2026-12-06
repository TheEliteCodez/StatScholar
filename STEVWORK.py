import STCORE as c
def fraction(value):
 return str(value[0])if value[1]==1 else'%d/%d'%value

def events(outcomes,weights,kind,query,chosen,parts=None):
 if parts is None:
  parts=c.call('STEVPAR','component_weights',outcomes,weights,kind,query)
 total=c.rsum(weights)
 good=c.rsum(weights[i]for i in chosen)
 answer=c.rdiv(good,total)
 text=lambda value:'('+fraction(value)+')'if value[1]!=1 else fraction(value)
 rows=['EVENT='+query,'MATCHES='+str(len(chosen)),'TOTAL='+str(len(outcomes))]
 if ' OR 'in query or ' AND 'in query:
  join=' OR 'if ' OR 'in query else' AND '
  a,b=query.split(join,1)
  na,nb,both=parts
  label='WEIGHT'if kind=='spinner'else'n'
  rows+=['A: '+a,'B: '+b,
   '%s(A)=%s; %s(B)=%s; %s(A AND B)=%s'%(label,text(na),label,text(nb),label,text(both))]
  if join==' OR ':
   rows+=['P(A OR B)=P(A)+P(B)-P(A AND B)',
    'P=%s/%s+%s/%s-%s/%s'%(text(na),text(total),text(nb),text(total),text(both),text(total)),
    'P=(%s+%s-%s)/%s'%(text(na),text(nb),text(both),text(total))]
  else:
   rows+=['P(A AND B)=OVERLAP / TOTAL']
 elif query.startswith('NOT '):
  na=parts[0]
  rows+=['P(NOT A)=1-P(A)',
   'P=1-%s/%s=(%s-%s)/%s'%(text(na),text(total),text(total),text(na),text(total))]
 else:
  rows+=['P=FAVORABLE WEIGHT / TOTAL WEIGHT'if kind=='spinner'else'P=FAVORABLE OUTCOMES / TOTAL OUTCOMES']
 return rows+['P=%s/%s=%s'%(text(good),text(total),fraction(answer)),
  'P=%.10g'%c.number(answer)]
