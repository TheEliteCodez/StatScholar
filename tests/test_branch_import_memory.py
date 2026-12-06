from pathlib import Path
import subprocess
import sys
import unittest

ROOT=Path(__file__).resolve().parent.parent

class BranchImportMemory(unittest.TestCase):
 def run_fresh(self,code):
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
  self.assertEqual(result.returncode,0,result.stdout[-3000:]+result.stderr)

 def test_study_graph_and_data_solvers_avoid_definition_menu_owner(self):
  self.run_fresh(r'''
import builtins,contextlib,io
import STAT1,STCORE as c
original=builtins.__import__
def guarded(name,*args,**kwargs):
 assert name!='STSTUDY','Branch solver loaded or retained definition-menu owner'
 return original(name,*args,**kwargs)
builtins.__import__=guarded;c.wait_key=lambda:'right'
for answers,expected in [
 (['6','3','1','1','','','','0','0','0'],'SYSTEMATIC SAMPLE'),
 (['5','5','1','0','0','0'],'SHAPE / NORMALITY'),
 (['4','7','100','.45','1','0','0'],'ANSWER=45.0000')]:
 pending=iter(answers);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()) as out:STAT1.main()
 assert expected in out.getvalue(),out.getvalue()
 assert not list(pending) and not c.topic_modules() and not c._call_depth
''')

 def test_definition_calculation_link_releases_menu_then_resumes_search(self):
  self.run_fresh(r'''
import builtins,contextlib,io,sys
import STAT1,STCORE as c,STTEXT
text=STTEXT;text.definition_pages=lambda *args:None
original=builtins.__import__;call=c.call;opened=[]
def imported(name,*args,**kwargs):
 if name=='STTEXT':sys.modules[name]=text;return text
 return original(name,*args,**kwargs)
def dispatch(module,function,*args):
 if module=='STDESC1' and function=='solver_outlier':
  assert 'STSTUDY' not in c.topic_modules(),'Definition menu retained during linked calculation'
  opened.append(function)
 return call(module,function,*args)
builtins.__import__=imported;c.call=dispatch;c.wait_key=lambda:'right'
pending=iter(['6','7','5','1','2','1','10','20','1','','0','0','0','0'])
builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()) as out:STAT1.main()
assert opened==['solver_outlier'] and 'LOWER FENCE=-5.0000' in out.getvalue(),out.getvalue()
assert not list(pending) and not c.topic_modules() and not c._call_depth
''')

 def test_groups_then_members_opens_multistage_sampling(self):
  self.run_fresh(r'''
import builtins,contextlib,io
import STAT1,STCORE as c
c.wait_key=lambda:'right'
pending=iter(['6','3','1','9','','','0','0','0'])
builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()) as out:STAT1.main()
text=out.getvalue()
assert 'MULTISTAGE SAMPLING' in text and 'SELECT GROUPS, THEN SAMPLE' in text,text
assert 'ALTERNATIVE HYPOTHESIS' not in text,text
assert not list(pending) and not c.topic_modules() and not c._call_depth
''')

if __name__=='__main__':unittest.main()
