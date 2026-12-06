import STCORE as c
from STBHELP import STCORE,binomial_exact_event,binomial_exact_ratio,binomial_shape,math,ncr,usual_counts
import math
def solver_bin_exact():
 n=c.read_int('n TRIALS: ')
 p=c.read_exact('p SUCCESS: ')
 x=c.read_int('x CUTOFF: ')
 c.results('BINOMIAL =', [('P',binomial_exact_event(n,p, ('=',x,0)))], ['n='+str(n)+' p='+c.exact_text(p),'X = '+str(x)]+binomial_method(n,p, ('=',x,0)))
def solver_bin_at_most():
 n=c.read_int('n TRIALS: ')
 p=c.read_exact('p SUCCESS: ')
 x=c.read_int('x CUTOFF: ')
 c.results('BINOMIAL <=', [('P',binomial_exact_event(n,p, ('<=',x,0)))], ['n='+str(n)+' p='+c.exact_text(p),'X <= '+str(x)]+binomial_method(n,p, ('<=',x,0)))
def solver_bin_less():
 n=c.read_int('n TRIALS: ')
 p=c.read_exact('p SUCCESS: ')
 x=c.read_int('x CUTOFF: ')
 c.results('BINOMIAL <', [('P',binomial_exact_event(n,p, ('<',x,0)))], ['n='+str(n)+' p='+c.exact_text(p),'X < '+str(x)]+binomial_method(n,p, ('<',x,0)))
def solver_bin_at_least():
 n=c.read_int('n TRIALS: ')
 p=c.read_exact('p SUCCESS: ')
 x=c.read_int('x CUTOFF: ')
 c.results('BINOMIAL >=', [('P',binomial_exact_event(n,p, ('>=',x,0)))], ['n='+str(n)+' p='+c.exact_text(p),'X >= '+str(x)]+binomial_method(n,p, ('>=',x,0)))
def solver_bin_more():
 n=c.read_int('n TRIALS: ')
 p=c.read_exact('p SUCCESS: ')
 x=c.read_int('x CUTOFF: ')
 c.results('BINOMIAL >', [('P',binomial_exact_event(n,p, ('>',x,0)))], ['n='+str(n)+' p='+c.exact_text(p),'X > '+str(x)]+binomial_method(n,p, ('>',x,0)))
def solver_bin_between():
 n=c.read_int('n TRIALS: ')
 p=c.read_exact('p SUCCESS: ')
 a=c.read_int('LOWER: ')
 b=c.read_int('UPPER: ')
 c.results('B10 BETWEEN', [('P',binomial_exact_event(n,p, ('[]',a,b)))], [str(a)+'<=X<='+str(b),'n='+str(n)+' p='+c.exact_text(p)]+binomial_method(n,p, ('[]',a,b)))
def solver_bin_mean_sd():
 n=c.read_int('n TRIALS: ')
 p=c.read_exact('p SUCCESS: ')
 mean=c.rmul((n,1),p)
 var=c.rmul(mean,c.radd((1,1), (-p[0],p[1])))
 c.results('B08/B09', [('mu',mean), ('VAR',var), ('sigma',math.sqrt(c.number(var)))], ['mu=np; VAR=np(1-p)'])
def binomial_method(n,p,event):
 return c.call('STAFMT','Chain',c.call('STBNWK','work',n,p,event))
def binomial_session(n=None,exact_p=None,first_action=None):
 c.heading('BINOMIAL: COUNT A RESULT')
 print('FIXED n, SAME p, INDEPENDENT')
 if n is None:
  n=c.read_int('HOW MANY TRIALS n: ')
 if exact_p is None:
  exact_p=c.read_exact('CHANCE EACH TRIAL p: ')
 mean=c.rmul((n,1),exact_p)
 variance=c.rmul(mean,c.radd((1,1), (-exact_p[0],exact_p[1])))
 while True:
  key=first_action or c.menu('BINOMIAL > NEXT', [('1','EVENT PROBABILITY'), ('2','MEAN / SD / SYMBOLS'), ('3','FULL TABLE / SHAPE'), ('4','USUAL RANGE / TAILS'), ('5','GRAPH / SHAPE'), ('6','UNUSUAL PROBABILITY'), ('7','CHANGE n,p')])
  first_action=None
  if key=='0':
   return
  if key=='7':
   n=c.read_int('HOW MANY TRIALS n: ')
   exact_p=c.read_exact('CHANCE EACH TRIAL p: ')
   mean=c.rmul((n,1),exact_p)
   variance=c.rmul(mean,c.radd((1,1), (-exact_p[0],exact_p[1])))
   continue
  if key=='5':
   c.results('BINOMIAL > SHAPE', [('SHAPE',binomial_shape(exact_p)), ('CENTER',mean)], ['BAR HEIGHT=P(X=k)','USE FULL DISTRIBUTION FOR HEIGHTS'])
   continue
  if key in ('1','6'):
   event=c.event_input(True)
   if event is None:
    continue
   answer=binomial_exact_event(n,exact_p,event)
   if key=='6':
    c.call('STCOUNT4','unusual_result',answer)
   else:
    op,a,b=event
    guide_id= {'=':'B02','<=':'B03','<':'B04','>=':'B05','>':'B06'}.get(op,'B10')
    c.results(guide_id, [('P',answer)], ['X '+op+' '+c.exact_text(a)+ (','+c.exact_text(b)if len(op)==2 and op[0]in'[('else''),'n='+str(n)+' p='+c.exact_text(exact_p),'SUM MATCHING BINOMIAL P']+c.call('STBINOM2','binomial_method',n,exact_p,event),drawing=c.call('STAFMT','attach',c.call('STSAMP1','bars',0,n,event),'STGBARS','show', (('binomial',n,exact_p),event,'BINOMIAL')))
  elif key=='2':
   c.results('B08/B09', [('mu',mean), ('VAR',variance), ('sigma',math.sqrt(c.number(variance)))], ['mu=n*p','sigma=SQRT(n*p*(1-p))','UNITS: NUMBER OF SUCCESSES','mu: LONG-RUN AVERAGE COUNT','sigma: DISTRIBUTION SD','X: COUNT; n: TRIALS; p: CHANCE'],drawing=c.call('STAFMT','attach',c.call('STSAMP1','bars',0,n),'STGBARS','show', (('binomial',n,exact_p),None,'BINOMIAL')))
  elif key=='3':
   c.paged_results('B11 DISTRIBUTION',n+1,lambda k: ('P('+str(k)+')',binomial_exact_ratio(n,exact_p,k)), ['X=NUMBER OF SUCCESSES','X VALUES: 0 THROUGH n','SHAPE='+binomial_shape(exact_p),'mu='+c.exact_text(c.rmul((n,1),exact_p)),'P(k)=nCk*p^k*(1-p)^(n-k)'],drawing=c.call('STAFMT','attach',c.call('STSAMP1','bars',0,n),'STGBARS','show', (('binomial',n,exact_p),None,'BINOMIAL')))
  else:
   mu,sd,lo,hi,low,high,first=usual_counts(n,exact_p)
   inside=binomial_exact_event(n,exact_p, ('[]',low,high))
   answers= [('mu',mean), ('sigma',sd), ('MIN USUAL',lo), ('MAX USUAL',hi), ('MIN USUAL COUNT',str(low)if low<=high else'NONE'), ('MAX USUAL COUNT',str(high)if low<=high else'NONE'), ('USUAL INTEGERS',str(low)+'..'+str(high)if low<=high else'NONE'), ('FIRST UNUSUALLY HIGH',str(first)if first is not None else'NONE ATTAINABLE'), ('P(INSIDE)',inside), ('P(BELOW)',binomial_exact_event(n,exact_p, ('<',low,0))), ('P(ABOVE)',binomial_exact_event(n,exact_p, ('>',high,0)))]
   if first is not None:
    answers.append(('P(X>=FIRST HIGH)',binomial_exact_event(n,exact_p, ('>=',first,0))))
   c.results('B13 RANGE RULE',answers, ['mu +/- 2*sigma','ROUND INWARD FOR INTEGERS','HIGH UNUSUAL: STRICTLY >','TAILS USE BINOMIAL SUMS','APPROX 95% ONLY IF BELL-SHAPED'])
   print('IS A NUMBER UNUSUAL?')
   observed=input('COUNT (ENTER=SKIP): ').strip()
   if observed:
    k=int(observed)
    mean=c.rmul((n,1),exact_p)
    variance=c.rmul(mean,c.radd((1,1), (-exact_p[0],exact_p[1])))
    position=c.range_relation(k,mean,variance)
    c.results('B13 OBSERVATION', [('NUMBER',k), ('UNUSUAL','YES'if position else'NO'), ('CLASSIFICATION','UNUSUALLY LOW'if position<0 else'UNUSUALLY HIGH'if position>0 else'NOT UNUSUAL')], ['COMPARE WITH mu +/- 2 SD'])
