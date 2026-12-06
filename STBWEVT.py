import STCORE as c
from STBEXTRA import WORDS
def event_session(n,p,op,style,places,threshold,cache):
 event=c.call('STBW2','read_event',op)
 if event is None:
  return (n,p,style,places,threshold,False)
 answer=c.call('STBHELP','binomial_exact_event',n,p,event)
 words,math_text,command,why=c.call('STBW2','translation',n,p,event)
 while True:
  lines= ('ANSWER',style,places,math_text)
  c.call('STBINFO','show_answer',n,p,event,answer,'BINOMIAL > '+WORDS[event[0]],lines,threshold,cache)
  lines=None
  key=c.menu('BINOMIAL > SAME n,p',[('1','NEXT PART, SAME n,p'),('2','SHOW WHY'),('3','TRANSLATION / FORMULA'),('4','CHANGE n,p'),('5','ANSWER FORMAT'),('6','IS THIS EVENT UNUSUAL?'),('7','MEAN / SD / VAR / USUAL')])
  if key=='0':
   return (n,p,style,places,threshold,True)
  if key=='1':
   return (n,p,style,places,threshold,False)
  if key=='2':
   c.view('BINOMIAL > WHY',[why,'n='+str(n)+' p='+c.exact_text(p)])
  elif key=='3':
   c.view('BINOMIAL > FORMULA',[words,math_text,command,'P(X=k)=C(n,k)*p^k*(1-p)^(n-k)','SUM OVER INCLUDED INTEGER k'])
  elif key=='4':
   n,p=c.call('STBEXTRA','read_parameters')
   cache.clear()
   return (n,p,style,places,threshold,False)
  elif key=='7':
   c.call('STBHELP','parameter_results','stats',n,p)
  elif key=='6':
   threshold=c.call('STBHELP','event_unusual',answer,math_text,threshold)
  elif key=='5':
   fmt=c.menu('BINOMIAL > FORMAT',[('1','DECIMAL'),('2','FRACTION'),('3','PERCENT')])
   if fmt=='0':
    continue
   style= {'1':'D','2':'F','3':'P'}[fmt]
   if style!='F':
    places=c.read_int('DECIMAL PLACES: ')
