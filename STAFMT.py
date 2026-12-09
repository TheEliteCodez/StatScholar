import STCORE as c

def significant(value,places):
 text='%.*g'% (places,value)
 parts=text.split('e')
 m=parts[0]
 if 'n'in m or'f'in m:
  return text
 pad=places-(len(m.lstrip('+-').replace('.','').lstrip('0'))or 1)
 parts[0]=m+(''if'.'in m else'.')+'0'*max(0,pad)
 return'e'.join(parts)

def _answer_text(value,style='D',places=4):
 if isinstance(value,str):
  return value
 if style=='S':
  return significant(c.number(value),places)
 if isinstance(value,tuple):
  if style=='F':
   return str(value[0])+'/'+str(value[1])
  a,b=value
  if style=='P':
   a=a*100
  scaled,rem=divmod(abs(a)*10**places,b)
  if rem*2>=b:
   scaled+=1
  sign='-'if a<0 and scaled else''
  digits=str(scaled)
  while len(digits)<=places:
   digits='0'+digits
  if places:
   return sign+digits[:-places]+'.'+digits[-places:]+ ('%'if style=='P'else'')
  return sign+digits+ ('%'if style=='P'else'')
 if style=='F':
  try:
   if abs(value-int(value))<1e-10:
    return str(int(value))
  except:
   pass
  return str(round(value,10))+' (APPROX)'
 if style=='P':
  value=value*100
 return'%.*f'% (places,value)+ ('%'if style=='P'else'')

def answer_rows(answers,style,places):
 return [label+'='+_answer_text(value,'D'if style=='P'and(label.endswith(' xP')or label.endswith(' x^2P'))else style,places)for label,value in answers]
class Lines:
 def __init__(self,count,row):
  self.count,self.row= (count,row)
 def __len__(self):
  return self.count
 def __iter__(self):
  for i in range(self.count):
   yield self.row(i)
from STGLINES import Chain,GraphLines,attach
