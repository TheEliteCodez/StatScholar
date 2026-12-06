"""CI arithmetic should not compile the normal-data/QQ menu under its input UI."""
from pathlib import Path
import subprocess
import sys
import unittest

class ConfidenceImportMemory(unittest.TestCase):
    def test_ci_and_sample_size_routes_avoid_unrelated_normal_tools(self):
        code=r'''
import builtins,contextlib,io
import STAT1,STCORE as c
original=builtins.__import__;banned=set()
def guarded(name,*args,**kwargs):
 assert name not in banned,'Unrelated normal module imported: '+name
 return original(name,*args,**kwargs)
builtins.__import__=guarded;c.wait_key=lambda:'right'
view=c.view
def checked_view(title,*args):
 if 'INTERVAL' in title or title=='MARGIN OF ERROR':
  assert not {'STCIUI','STCINUM','STCIMOE','STCIMEAN'}.intersection(c.topic_modules()),'Input code retained during interval rendering'
 return view(title,*args)
c.view=checked_view
for inputs,expected,mean in [
 (['11','1','60','100','.95','0','0'],'CI=(0.503982, 0.696018)',False),
 (['11','2','','.6','100','.95','0','0'],'CI=(0.503982, 0.696018)',False),
 (['11','4','60','100','40','100','.95','0','0'],'CI=(0.0642097, 0.33579)',False),
 (['11','3','1','100','15','36','.95','','0','0'],'DF=35.00',True),
 (['11','5','1','100','15','25','1','105','8','40','.95','0','0'],'CI=(-11.6265, 1.62655)',True),
 (['11','6','1','.95','60','100','0','0'],'MARGIN OF ERROR=0.0960',False),
 (['11','6','2','.95','15','36','0','0'],'MARGIN OF ERROR=4.8999',False),
 (['11','6','3','.95','.6','100','0','0'],'MARGIN OF ERROR=0.0960',False),
 (['11','7','1','.6','.1','0','0'],'INTERVAL=(0.5000, 0.7000)',False),
 (['11','7','2','100','5','0','0'],'INTERVAL=(95.0000, 105.0000)',False),
 (['10','1','.95','','.05','0'],'ROUND UP: n=385',False)]:
 banned={'STZCRIT','STZINV','STHYPR','STTBALL'} if mean else {'STZCRIT','STTBALL'}
 if mean or (inputs[0]=='11' and inputs[1] in ('6','7')):
  banned.add('STCINUM')
 if inputs[0]=='11' and inputs[1] not in ('6','7'):
  banned.add('STCIMOE')
 pending=iter(inputs);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()) as output:STAT1.main()
 assert not list(pending)
 assert expected in output.getvalue(),output.getvalue()
 assert not c.topic_modules() and not c._call_depth
print('LIGHTWEIGHT_CI_AND_SIZE_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parent.parent,capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout[-2500:]+run.stderr)
        self.assertIn('LIGHTWEIGHT_CI_AND_SIZE_PASS',run.stdout)
