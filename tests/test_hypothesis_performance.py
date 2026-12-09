"""Regression checks for redundant imports and repeated distribution work."""
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]


class HypothesisPerformance(unittest.TestCase):
    def test_flow_and_page_renderers_import_once_then_release_on_exit(self):
        code=r'''
import builtins,collections,contextlib,io,sys
import STAT1,STCORE as c
original=builtins.__import__;loads=collections.Counter()
watched={'STHYFLOW','STVDISP','STHYREQ','STHYTS','STHYPVAL','STPAIRUI','STHYSH'}
def tracked(name,*args,**kwargs):
 if name in watched and name not in sys.modules:loads[name]+=1
 return original(name,*args,**kwargs)
builtins.__import__=tracked
c.wait_key=lambda:'right'
viewer=c.view;after_requirements=[None];transition=[False]
def view(title,rows):
 if title.startswith('HT 2:') and after_requirements[0] is not None:
  assert dict(loads)==after_requirements[0],('Requirements transition reloaded code',loads)
  transition[0]=True
 result=viewer(title,rows)
 if title.startswith('HT 1:'):after_requirements[0]=dict(loads)
 return result
c.view=view
answers=iter(['15','1','rates','1','2','.5','.05','60','100','',
              '1','2','1','2','0','0','0'])
builtins.input=lambda prompt='':next(answers)
with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
assert not list(answers)
assert loads==dict.fromkeys(watched,1),loads
assert transition[0]
assert not c._pinned and not c.topic_modules() and not c._call_depth
'''
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,
                              capture_output=True,text=True,timeout=20)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)

    def test_t_inference_loads_distribution_once(self):
        code=r'''
import builtins,sys
import STCORE as c
original=builtins.__import__;loaded=[]
def tracked(name,*args,**kwargs):
 if name=='STTCRIT':loaded.append(name)
 return original(name,*args,**kwargs)
builtins.__import__=tracked
p,critical,reject=c.call('STHYINF','inference',2,.05,'!=',9)
assert len(loaded)==1,loaded
assert abs(p-.0765528237707)<1e-11
assert abs(critical[1]-2.26215716285)<1e-10
assert not c.topic_modules()
'''
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,
                              capture_output=True,text=True,timeout=20)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)

    def test_t_quantile_computes_beta_normalizer_once(self):
        import STTCRIT as t
        original=t._log_gamma
        with patch.object(t,'_log_gamma',wraps=original) as gamma:
            actual=t.t_quantile(.975,9)
        self.assertEqual(gamma.call_count,3)
        self.assertAlmostEqual(actual,2.2621571628540993,delta=1e-9)

    def test_three_group_anova_critical_uses_closed_form(self):
        import STANOVM as a
        with patch.object(a,'survival',side_effect=AssertionError('Redundant F search')):
            actual=a.critical(.05,2,20)
        self.assertAlmostEqual(actual,3.492828476735632,places=11)


if __name__=='__main__':
    unittest.main()
