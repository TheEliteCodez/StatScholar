import ast
import importlib
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
import STCORE as c
import STSTUDY

ROOT=Path(__file__).resolve().parent.parent

class MemoryRemediation(unittest.TestCase):
    def test_flat_branch_targets_exist_for_every_choice(self):
        for name,count in [('prob',14),('data',8),('graphs',7),('study',10),('outliers',2),('experiments',6),('money',5),('count',3)]:
            for number in range(1,count+1):
                if name=='prob' and number==13:continue
                with patch.object(c,'menu',return_value=str(number)):
                    result=STSTUDY.choose(name)
                if result[0]=='branch':self.assertIn(result[1],('experiments','money','count','outliers'))
                else:
                    _,module,function,args=result
                    self.assertTrue(callable(getattr(importlib.import_module(module),function)),(name,number,result))

    def test_micropython_prefixes_do_not_use_desktop_tuple_overload(self):
        for path in ROOT.glob('ST*.py'):
            for node in ast.walk(ast.parse(path.read_text())):
                if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr in ('startswith','endswith') and node.args:
                    self.assertNotIsInstance(node.args[0],ast.Tuple,(path.name,node.lineno))

    def test_parsed_bounds_and_probability_route_avoid_unneeded_imports(self):
        code=r'''
import builtins,gc,sys,contextlib,io
import STAT1,STCORE as c
c.wait_key=lambda:'right'
original=builtins.__import__
def bounds_guard(name,*args,**kwargs):
 assert name not in ('STEXACT','STFRAC','STBEXTRA'),name
 return original(name,*args,**kwargs)
builtins.__import__=bounds_guard
assert c.to_ratio((7,2))==(7,2) and c.to_ratio(-2)==(-2,1)
assert c.compare_exact((7,2),3)==1
for op,expected in [('<',(0,3)),('<=',(0,3)),('>',(4,10)),('>=',(4,10)),('=',(1,0))]:
 assert c.call('STBW2','event_bounds',10,(op,(7,2),0))==expected
assert c.call('STBW2','event_bounds',10,('[]',(-3,2),(7,2)))==(-1,3)
def route_guard(name,*args,**kwargs):
 if name=='STPROB3':assert not any(n in sys.modules for n in ('STVENN','STPROB3','STPROB','STPROB1'))
 return original(name,*args,**kwargs)
builtins.__import__=route_guard
pending=iter(['3','15','25%','10','1','0','0']);builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
assert not list(pending) and not c.topic_modules() and not c._call_depth
print('IMPORT_GUARDS_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout[-1800:]+run.stderr)

    def test_binomial_answer_code_dies_before_followup_import(self):
        code=r'''
import builtins,contextlib,gc,io,sys,types,weakref
import STAT1,STCORE as c
c.wait_key=lambda:'right'
original=builtins.__import__;refs=[];checked=[]
def guard(name,*args,**kwargs):
 if name=='STBINFO5':
  gc.collect();assert all(r() is None for r in refs),'ANSWER WORK RETAINED';checked.append(True)
 module=original(name,*args,**kwargs)
 if name=='STBNWK':
  refs.append(weakref.ref(module))
  refs.extend(weakref.ref(v) for v in vars(module).values() if isinstance(v,(types.FunctionType,type)) and v.__module__==name)
 return module
builtins.__import__=guard
for repeat in range(2):
 pending=iter(['2','4','20','.25','7.5','0','0']);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
 assert not list(pending) and not c.topic_modules()
assert checked
print('BINOMIAL_WORK_RELEASE_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout[-1800:]+run.stderr)

if __name__=='__main__':unittest.main()
