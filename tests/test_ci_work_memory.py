"""Arithmetic work helpers must not compile collector UI or numeric display classes."""
from pathlib import Path
import subprocess
import sys
import unittest
class CIWorkMemory(unittest.TestCase):
 def test_numeric_work_avoids_unrelated_modules(self):
  code=r'''
import builtins
import STCORE as c
original=builtins.__import__
def guarded(name,*args,**kwargs):
 assert name not in ('STCIMOE','STCIUI','STAFMT','STGLINES'),name
 return original(name,*args,**kwargs)
builtins.__import__=guarded
assert c.call('STCIWK','mean_se',15,36,2.5)==['SE=s/sqrt(n)','SE=15/sqrt(36)=2.5']
assert c.call('STCIWK','prop_se',.6,100,.04898979486)[1]=='SE=sqrt(0.6*(1-0.6)/100)=0.04898979486'
assert c.call('STCIWK','endpoints',(3,5),(1,10),((1,2),(7,10)))==['LOWER=estimate-E=0.6-0.1=0.5','UPPER=estimate+E=0.6+0.1=0.7']
assert c.call('STWNUM','num',(2,3))=='2/3'
assert not c.topic_modules()
print('LIGHTWEIGHT_NUMERIC_WORK_PASS')
'''
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parent.parent,capture_output=True,text=True,timeout=20)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)
  self.assertIn('LIGHTWEIGHT_NUMERIC_WORK_PASS',result.stdout)
