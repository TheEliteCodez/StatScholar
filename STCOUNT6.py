import STCORE as c
def choose():
 key=c.menu('COUNT / CHOOSE / ARRANGE', [('1','CHOOSE: ORDER DOES NOT MATTER'), ('2','ARRANGE: ORDER MATTERS'), ('3','TOTAL OUTCOMES')])
 if key=='0':
  return
 route= ('STCOUNT6', {'1':'solver_ncr','2':'solver_npr','3':'solver_sample_space'}[key])
 return ('once',route[0],route[1],route[2:])
def payoff_session():
 return c.call('STDWK','payoff_session')
def insurance_session():
 perspective=c.menu('WHOSE EXPECTED PROFIT?', [('1','INSURANCE COMPANY'), ('2','POLICYHOLDER / BENEFICIARY')])
 if perspective=='0':
  return
 survive=c.read_exact('P(SURVIVE): ')
 premium=c.read_exact('PREMIUM RECEIVED: ')
 benefit=c.read_exact('DEATH BENEFIT PAID: ')
 death=c.radd((1,1), (-survive[0],survive[1]))
 payout=c.rmul(death,benefit)
 mean=c.radd(premium, (-payout[0],payout[1]))
 if perspective=='2':
  mean= (-mean[0],mean[1])
 work= ['P(DEATH)=1-%s=%s'% (c.exact_text(survive),c.exact_text(death)),'EXPECTED PAYOUT=%s*%s=%s'% (c.exact_text(death),c.exact_text(benefit),c.exact_text(payout))]
 work+= ['E=PREMIUM-PAYOUT=%s-%s=%s'% (c.exact_text(premium),c.exact_text(payout),c.exact_text(mean))]if perspective=='1'else ['E=PAYOUT-PREMIUM=%s-%s=%s'% (c.exact_text(payout),c.exact_text(premium),c.exact_text(mean))]
 c.results('INSURANCE EXPECTED PROFIT', [('COMPANY EXPECTED PROFIT'if perspective=='1'else'POLICY NET EXPECTED VALUE',mean)],work,default_places=2)
def raffle_session():
 total=c.read_int('TOTAL TICKETS: ')
 cost=c.read_exact('PRICE PER TICKET: ')
 prize=c.read_exact('ONE PRIZE VALUE/COST: ')
 bought=c.read_int('TICKETS YOU BUY: ')
 gross=c.rdiv(prize, (total,1))
 buyer=c.radd(gross, (-cost[0],cost[1]))
 org= (-buyer[0],buyer[1])
 work= ['E(BUYER ONE)=PRIZE/TOTAL-PRICE=%s/%d-%s=%s'% (c.exact_text(prize),total,c.exact_text(cost),c.exact_text(buyer)),'E(BUYER ALL)=%d*(%s)=%s'% (bought,c.exact_text(buyer),c.exact_text(c.rmul(buyer, (bought,1)))),'E(ORGANIZER ONE)=-(%s)=%s'% (c.exact_text(buyer),c.exact_text(org)),'E(ORGANIZER SOLD)=%d*%s-%s=%s'% (total,c.exact_text(cost),c.exact_text(prize),c.exact_text(c.rmul(org, (total,1)))),'ONE PRIZE; NO OTHER COSTS; ROUND MONEY TO 2 PLACES']
 c.results('RAFFLE EXPECTED PROFIT', [('BUYER ONE',buyer), ('BUYER ALL BOUGHT',c.rmul(buyer, (bought,1))), ('ORGANIZER ONE',org), ('ORGANIZER ALL SOLD',c.rmul(org, (total,1)))],work,default_places=2)
from STCOMB import ncr,npr
def win_loss_session():
 chance=c.read_exact('CHANCE CORRECT EACH TRY: ')
 trials=c.read_int('CORRECT EVERY TIME: HOW MANY? ')
 win=c.read_exact('NET PROFIT IF WIN: ')
 loss=c.read_exact('AMOUNT LOST IF LOSE: ')
 p=c.ratio(chance[0]**trials,chance[1]**trials)
 rows= [((-abs(loss[0]),loss[1]),c.radd((1,1), (-p[0],p[1]))), (win,p)]
 mean,var,sd=c.call('STCOUNT4','distribution_moments',rows)
 c.results('WIN OR LOSE: EXPECTED PROFIT', [('P(LOSE)',rows[0][1]), ('P(WIN)',p), ('E(PROFIT)',mean), ('SD',sd)],c.call('STAFMT','Chain', ['P(WIN)=(%s)^%d=%s'% (c.exact_text(chance),trials,c.exact_text(p)),'P(LOSE)=1-%s=%s'% (c.exact_text(p),c.exact_text(rows[0][1]))],c.call('STDWK','moments',len(rows),lambda i:rows[i],mean,var,sd)))
 c.call('STCOUNT3','distribution_session',rows)
def solver_sample_space():
 stages=c.read_int('# STAGES: ')
 total=1
 work= []
 for i in range(stages):
  choices=c.read_int('CHOICES '+str(i+1)+': ')
  total*=choices
  work.append('STAGE '+str(i+1)+'='+str(choices))
 c.results('TOTAL OUTCOMES', [('TOTAL', (total,1))], ['MULTIPLY CHOICES']+work)
def solver_ncr():
 n=c.read_int('n: ')
 r=c.read_int('r: ')
 answer=ncr(n,r)
 work= ['nCr=n!/(r!*(n-r)!)','C(%d,%d)=%d!/(%d!*%d!)=%d'% (n,r,n,r,n-r,answer)]if 0<=r<=n else ['INVALID n,r: COUNT=0']
 c.results('COMBINATIONS nCr', [('ANSWER', (answer,1))],work)
def solver_npr():
 n=c.read_int('n: ')
 r=c.read_int('r: ')
 answer=npr(n,r)
 work= ['nPr=n!/(n-r)!','P(%d,%d)=%d!/%d!=%d'% (n,r,n,n-r,answer)]if 0<=r<=n else ['INVALID n,r: COUNT=0']
 c.results('PERMUTATIONS nPr', [('ANSWER', (answer,1))],work)
