"""Hypothesis input must not compile the confidence-interval menu flow."""
from pathlib import Path
import subprocess
import sys
import unittest
class MeanInputMemory(unittest.TestCase):
 def test_mean_input_avoids_unrelated_confidence_ui(self):
  code=r'''
import builtins,contextlib,io
import STCORE as c
original=builtins.__import__
def guarded(name,*args,**kwargs):
 assert name not in ('STCIUI','STCIMOE','STCINUM','STDATA2','STDMATH','STHYPR'),name
 return original(name,*args,**kwargs)
builtins.__import__=guarded
for two,answers,expected in [(False,['','1','6','5','.05','2','5','2','4','6','8','10','1000','1'],.7071067811865475),(True,['','1','1','0','.05','1','1','100','15','25','1000','1','1','105','8','40','2000'],-1.535737793)] :
 pending=iter(answers);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()):data=c.call('STHYME','session',two)
 assert abs(data[1]['ts']-expected)<1e-8,data[1]
 assert not list(pending)
 assert not c.topic_modules() and not c._call_depth
print('LIGHTWEIGHT_SHARED_MEAN_INPUT_PASS')
'''
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parent.parent,capture_output=True,text=True,timeout=20)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)
  self.assertIn('LIGHTWEIGHT_SHARED_MEAN_INPUT_PASS',result.stdout)
