import STCORE as c
def choose():
 key=c.menu('PROB > EXPECTED / MONEY', [('1','X + P(X): EXPECTED VALUE'), ('2','PRIZES / PAYOFFS'), ('3','INSURER PROFIT'), ('4','RAFFLE'), ('5','COUNT / CHOOSE / ARRANGE')])
 if key=='0':
  return
 if key=='5':
  return ('branch','count')
 route= ('STCOUNT3','distribution_session')if key=='1'else ('STDWK'if key=='2'else'STCOUNT6', {'2':'payoff_tasks','3':'insurance_session','4':'raffle_session'}[key])
 return ('solve',route[0],route[1],route[2:])
import math
from STCORE import to_ratio,rdiv
from STCORE import radd,rmul
from STAFMT import Lines,Chain
from STWNUM import num,sum_work
def descriptive(stats,values=None,rows=None):
 return c.call('STDDESC','descriptive',stats,values,rows)
def moments(count,row_at,mean,variance,sd):
 second=radd(variance,rmul(mean,mean))
 return Chain(sum_work('E(X)=SUM(x*P(x))',count,lambda i:'('+num(row_at(i)[0])+'*'+num(row_at(i)[1])+')',mean),sum_work('E(X^2)=SUM(x^2*P(x))',count,lambda i:'(('+num(row_at(i)[0])+')^2*'+num(row_at(i)[1])+')',second), ['VAR=E(X^2)-E(X)^2=%s-(%s)^2=%s'% (num(second),num(mean),num(variance)),'SD=sqrt(%s)=%s'% (num(variance),num(sd))])
def payoff(rows,cost,total,mean,variance,sd):
 def row(i):
  x,p=rows[i]
  return'NET=%s-%s=%s; P=%s/%s=%s'% (num(radd(x,cost)),num(cost),num(x),num(rmul(p,total)),num(total),num(p))
 return Chain(Lines(len(rows),row),moments(len(rows),lambda i:rows[i],mean,variance,sd))
def payoff_tasks():
 key=c.menu('GAME PAYOFFS', [('1','PRIZES / NET + P TABLE'), ('2','ALL GUESSES MUST WIN')])
 if key=='1':
  c.call('STDWK','payoff_session')
 elif key=='2':
  c.call('STCOUNT6','win_loss_session')
def payoff_session():
 c.heading('R08 PAYOFF TABLE')
 print('WHOSE MONEY? USE THEIR SIGNS')
 print('USE ALL COUNTS OR ALL P VALUES')
 who=input('PERSPECTIVE (PLAYER ETC): ')
 print('NET OUTCOMES: ENTER COST 0')
 cost=c.read_exact('SEPARATE COST PER PLAY: ')
 rows= []
 for i in range(c.read_size('NUMBER OF OUTCOMES: ',c.MAX_ROWS)):
  x=c.read_exact('PRIZE OR SIGNED NET VALUE: ')
  p=c.read_exact('CHANCE WEIGHT (COUNT OR P): ')
  rows.append((c.radd(x, (-cost[0],cost[1])),p))
 total=c.rsum([p for x,p in rows])
 rows= [(x,c.rdiv(p,total))for x,p in rows]
 mean,var,sd=c.call('STCOUNT4','distribution_moments',rows)
 c.results('R08 '+who, [('EXPECTED PROFIT',mean), ('SD',sd)],c.call('STDWK','payoff',rows,cost,total,mean,var,sd),default_places=2)
 c.call('STCOUNT3','distribution_session',rows)
