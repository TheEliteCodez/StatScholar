"""Discrete-table answers and helper-loading costs with the real dispatcher."""
from pathlib import Path
import subprocess
import sys
import unittest


class DiscretePerformance(unittest.TestCase):
    def test_entry_and_events_have_constant_helper_loading_cost(self):
        code = '''
import builtins,contextlib,gc,io
from fractions import Fraction
import STCORE as c
original=gc.collect
collections=[0]
def collect():
 collections[0]+=1
 return original()
gc.collect=collect
costs=[]
for size in (5,25):
 pending=iter([str(size),'bad','-1/2','25%']+['0','0+','1','~.25']+['2','0']*(size-3))
 builtins.input=lambda prompt='':next(pending)
 collections[0]=0
 with contextlib.redirect_stdout(io.StringIO()):
  rows,approx=c.call('STCOUNT4','read_distribution')
 entry=collections[0]
 assert not list(pending)
 assert approx and rows[:3]==[((-1,2),(1,4)),((0,1),(0,1)),((1,1),(1,4))],rows
 assert not c.topic_modules(),c.topic_modules()
 rows=[(c.ratio(i-2,2),(1,size))for i in range(size)]
 tables=[]
 c.view=lambda title,lines:tables.append((title,lines))
 collections[0]=0
 c.call('STCOUNT4','check_table',rows,[],False)
 table_cost=collections[0]
 assert tables[0][1][0]=='VALID=True',tables
 assert len(tables[0][1])==size+1,tables
 for op in ('=','!=','<','<=','>','>=','[]','()','[)','(]'):
  a,b=Fraction(1,2),Fraction(3,2)
  def matches(x):
   return {'=':x==a,'!=':x!=a,'<':x<a,'<=':x<=a,'>':x>a,'>=':x>=a,
           '[]':a<=x<=b,'()':a<x<b,'[)':a<=x<b,'(]':a<x<=b}[op]
  event=(op,(1,2),(3,2))
  expected=[(x,p)for x,p in rows if matches(Fraction(*x))]
  collections[0]=0
  actual=c.call('STCOUNT4','table_probability',rows,event)
  probability=collections[0]
  assert Fraction(*actual)==sum((Fraction(*p)for x,p in expected),Fraction(0)),(event,actual)
  collections[0]=0
  labels=c.call('STCOUNT4','event_labels',rows,event)
  formatting=collections[0]
  assert labels==[str(x[0])if x[1]==1 else str(x[0]/x[1])for x,p in expected],labels
  assert not c.topic_modules(),c.topic_modules()
  costs.append((entry,probability,formatting,table_cost))
assert len(set(costs))==1,costs
assert max(costs[0])<=6,costs
print(costs[0])
'''
        result=subprocess.run([sys.executable,'-B','-c',code],
                              cwd=Path(__file__).resolve().parents[1],
                              capture_output=True,text=True,timeout=15)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)

    def test_missing_probability_and_repeated_session_answers(self):
        code = '''
import builtins,contextlib,io
from fractions import Fraction
import STCORE as c
reports=[]
c.results=lambda title,answers,*args,**kw:reports.append((title,dict(answers)))
pending=iter(['3','-1','25%','0','?','2','1/4'])
builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()):
 rows,approx=c.call('STCOUNT4','read_distribution')
assert rows==[((-1,1),(1,4)),((0,1),(1,2)),((2,1),(1,4))],rows
assert reports.pop()[1]['MISSING P']==(1,2)
for repeat in range(2):
 actions=iter(['1','2','3','5','0'])
 c.menu=lambda *args,**kwargs:next(actions)
 c.event_input=lambda:('>=',0,0)
 c.view=lambda *args,**kwargs:'exit'
 c.call('STCOUNT3','distribution_session',rows)
 assert [r[1].get('P')for r in reports if 'P'in r[1]]==[(3,4),(1,4)],reports
 moments=[r[1]for r in reports if 'mu'in r[1]][0]
 assert moments['mu']==(1,4) and moments['VAR']==(19,16),moments
 reports.clear()
 assert not c.topic_modules(),c.topic_modules()
 assert c._call_depth==0
'''
        result=subprocess.run([sys.executable,'-B','-c',code],
                              cwd=Path(__file__).resolve().parents[1],
                              capture_output=True,text=True,timeout=15)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
