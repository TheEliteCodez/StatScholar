import STCORE as c
def num(value):
 if not isinstance(value,tuple):
  return'%.10g'%value
 a,b=value
 if b==1:
  return str(a)
 tail=b
 twos=fives=0
 while tail%2==0:
  tail//=2
  twos+=1
 while tail%5==0:
  tail//=5
  fives+=1
 if tail!=1:
  return str(a)+'/'+str(b)
 places=max(twos,fives)
 digits=str(abs(a)*10**places//b)
 digits='0'*max(0,places+1-len(digits))+digits
 return ('-'if a<0 else'')+digits[:-places]+'.'+digits[-places:]
def sum_work(label,count,term,total):
 def row(i):
  if i==0:
   return label+' ='
  if i==count+1:
   return'= '+num(total)
  return ('  'if i==1 else'+ ')+term(i-1)
 return c.call('STAFMT','Lines',count+2,row)
