from pathlib import Path
import subprocess
import sys
import unittest

ROOT=Path(__file__).resolve().parent.parent

class StudentTFlowMemory(unittest.TestCase):
 def test_actual_home8_routes_release_input_and_math_before_view(self):
  code=r'''
import builtins,contextlib,io
import STAT1,STCORE as c
view=c.view;c.wait_key=lambda:'right';seen=[]
def checked(title,rows,*args):
 if title in ('STUDENT t PROBABILITY','t PERCENTILE ANSWER','t PERCENTILE','T* CRITICAL VALUE'):
  assert 'STTDIST' not in c.topic_modules(),'Student t input retained during result/graph'
  assert 'STTCRIT' not in c.topic_modules(),'Student t math retained during result/graph'
  seen.append(title)
 return view(title,rows,*args)
c.view=checked
cases=[
 (['8','2','9','1','1','0','0'],'P=0.8282818'),
 (['8','2','9','2','1','0','0'],'P=0.1717182'),
 (['8','2','9','3','-1','1','0','0'],'P=0.6565636'),
 (['8','3','9','1','.025','0','0'],'t CUTOFF=-2.262157'),
 (['8','3','9','2','.025','0','0'],'t CUTOFF=2.262157'),
 (['8','3','9','3','.975','0','0'],'t CUTOFF=2.262157'),
 (['8','1','.95','9','0','0','0'],'CV=+/-2.26216'),
 (['8','4','2','.1','2','11','0','0','0'],'CV=+/-1.81246')]
for answers,expected in cases:
 pending=iter(answers);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()) as out:STAT1.main()
 assert expected in out.getvalue(),(expected,out.getvalue())
 assert not list(pending) and not c.topic_modules() and not c._call_depth
assert seen.count('STUDENT t PROBABILITY')==3 and seen.count('t PERCENTILE')==3
# Backing out of the answer must return directly to the menu.
c.view=lambda title,rows,*args:'back' if title=='t PERCENTILE ANSWER' else checked(title,rows,*args)
before=len(seen);pending=iter(['8','3','9','3','.975','0','0'])
builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
assert len(seen)==before and not list(pending)
# The direct curve route must hand off after the input module is released.
call=c.call;plots=[]
def dispatch(module,function,*args):
 if module=='STGCPLOT':
  assert 'STTDIST' not in c.topic_modules()
  plots.append((function,args));return 'next'
 return call(module,function,*args)
c.call=dispatch;pending=iter(['8','5','9','0','0'])
builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
assert plots==[('show',('t',0,9.0))] and not list(pending)
'''
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
  self.assertEqual(result.returncode,0,result.stdout[-3000:]+result.stderr)

if __name__=='__main__':unittest.main()
