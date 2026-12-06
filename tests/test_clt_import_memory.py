"""Sampling input, answer rendering, and exact fallback must load independently."""
from pathlib import Path
import subprocess
import sys
import unittest
ROOT=Path(__file__).resolve().parent.parent
class SamplingImportMemory(unittest.TestCase):
 def test_census_preserves_exact_decimal_and_fraction_boundaries(self):
  self.run_fresh(r'''
import builtins,contextlib,io
import STAT1,STCORE as c
c.wait_key=lambda:'right';number=c.number
c.number=lambda value:9.300000000000001 if value==(93,10) else number(value)
for mean in ('9.3','1/3'):
 for event,bounds,expected in [('1',[mean],'P=0.0000'),('2',[mean],'P=0.0000'),('3',[mean,mean],'P=1.0000')]:
  pending=iter(['9','2','',mean,'1','4','1','4','1','2',event]+bounds+['1','0','0'])
  builtins.input=lambda prompt='':next(pending)
  with contextlib.redirect_stdout(io.StringIO()) as output:STAT1.main()
  assert expected in output.getvalue(),(mean,event,output.getvalue())
  assert not list(pending) and not c.topic_modules() and not c._call_depth
''')

 def test_exact_hypergeometric_avoids_sampling_menu_import(self):
  self.run_fresh(r'''
import builtins,contextlib,io
import STAT1,STCORE as c
original=builtins.__import__
def guarded(name,*args,**kwargs):
 assert name!='STSAMP1','Exact hypergeometric calculation loaded sampling menu'
 return original(name,*args,**kwargs)
builtins.__import__=guarded;c.wait_key=lambda:'right'
pending=iter(['9','4','','.333','5','1','20','2','7','3','.2','.4','1','0','0'])
builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()) as output:STAT1.main()
assert 'P=0.7102' in output.getvalue() and 'N=20; K=7; n=5' in output.getvalue(),output.getvalue()
assert not list(pending) and not c.topic_modules() and not c._call_depth
''')

 def test_exact_binomial_avoids_hypergeometric_ui_and_releases_sampling_input(self):
  self.run_fresh(r'''
import builtins,contextlib,io
import STAT1,STCORE as c
original=builtins.__import__;view=c.view
def guarded(name,*args,**kwargs):
 assert name!='STSAMP1','Binomial fallback loaded hypergeometric UI for axis text'
 return original(name,*args,**kwargs)
def checked(title,rows,*args):
 if title=='SWITCH TO EXACT PROPORTION':
  assert 'STCLTIN' not in c.topic_modules(),'Sampling input retained during exact fallback'
 return view(title,rows,*args)
builtins.__import__=guarded;c.view=checked;c.wait_key=lambda:'right'
pending=iter(['9','4','','.1','5','1','','2','.2','1','0','0'])
builtins.input=lambda prompt='':next(pending)
with contextlib.redirect_stdout(io.StringIO()) as output:STAT1.main()
assert 'P=0.0815' in output.getvalue() and 'X > 1' in output.getvalue(),output.getvalue()
assert not list(pending) and not c.topic_modules() and not c._call_depth
''')

 def run_fresh(self,code):
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
  self.assertEqual(result.returncode,0,result.stdout[-3000:]+result.stderr)
 def test_normal_routes_avoid_exact_solver_and_release_input_before_view(self):
  self.run_fresh(r'''
import builtins,contextlib,io
import STAT1,STCORE as c
original=builtins.__import__
def guarded(name,*args,**kwargs):
 assert name!='STCLTXE','Normal approximation loaded exact-sampling solver'
 return original(name,*args,**kwargs)
builtins.__import__=guarded;c.wait_key=lambda:'right';view=c.view

def checked(title,rows,*args):
 if title.startswith('CLT >'):
  assert not {'STCLTMNU','STCLTMI','STCLTXP','STCLTIN','STCLTXE','STCLTR'}.intersection(c.topic_modules()),'Sampling input retained while rendering'
 return view(title,rows,*args)
c.view=checked
for answers,expected in [
 (['9','1','','100','15','36','1','1000','1','0','0'],'MEAN OF x-bar=100.0000'),
 (['9','2','','100','15','36','1','1000','1','1','105','0','0'],'P(BELOW)=0.977250'),
 (['9','3','','.4','100','1','10000','0','0'],'MEAN OF p-hat=0.4000'),
 (['9','4','','.4','100','1','10000','3','.3','.5','0','0'],'P(BETWEEN)=0.958773')]:
 pending=iter(answers);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()) as output:STAT1.main()
 assert expected in output.getvalue(),output.getvalue()
 assert not list(pending) and not c.topic_modules() and not c._call_depth
assert c.call('STCOMB','ncr',5,2)==10
assert c.call('STCOMB','npr',5,2)==20
assert c.call('STCOMB','factorial',5)==120
''')
 def test_exact_fallback_and_following_heights_return_to_menu(self):
  self.run_fresh(r'''
import builtins,contextlib,io
import STAT1,STCORE as c
c.wait_key=lambda:'right';view=c.view

def checked(title,rows,*args):
 if title in ('EXACT SAMPLE PROPORTION','EXACT SAMPLE MEAN','EXACT CENSUS MEAN','INDEPENDENT SAMPLE MEAN'):
  assert not {'STCLTXP','STCLTXE','STCLTR','STCLTMNU'}.intersection(c.topic_modules()),'Exact solver retained during answer/graph view'
 if title=='EXACT x-bar HEIGHTS':
  assert 'STCLTXE' not in c.topic_modules(),'Exact solver retained during height-table view'
 return view(title,rows,*args)
c.view=checked
cases=[
 (['9','4','','.1','5','1','','2','.2','1','0','0'],['EXACT BINOMIAL','P=0.0815']),
 (['9','2','','.5','.288675','2','1','','2','1','0','1','2','.75','1','0','0'],['EXACT MEAN OF 2 INDEPENDENT UNIFORMS','P=0.1250']),
 (['9','2','','.5','.5','2','1','','2','2','2','0','.5','1','.5','1','.5','1','1','0','0'],['P=0.2500','EXACT x-bar HEIGHTS','0.5=0.5000']),
 (['9','2','','9.3','1','4','1','4','1','2','3','9.3','9.3','1','0','0'],['EXACT CENSUS MEAN','P=1.0000']),
 (['9','2','','9.3','2','9','1','20','1','1','2','10','0','0'],['INDEPENDENT SAMPLE MEAN','P(ABOVE)=0.146859'])]
for answers,expected in cases:
 pending=iter(answers);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()) as output:STAT1.main()
 for text in expected:assert text in ' '.join(output.getvalue().split()),(text,output.getvalue())
 assert not list(pending) and not c.topic_modules() and not c._call_depth
''')
