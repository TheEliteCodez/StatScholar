"""Attaching a graph must not compile unrelated answer-formatting functions."""
from pathlib import Path
import subprocess
import sys
import unittest

class GraphMetadataMemory(unittest.TestCase):
 def test_results_release_numeric_formatter_before_answer_and_graph(self):
  code=r'''
import STCORE as c
seen=[]
def checked(title,rows,*args):
 assert 'STAFMT' not in c.topic_modules(),'Numeric formatting retained during answer/graph'
 seen.append((title,list(rows),getattr(rows,'graph',None)))
 return 'exit'
c.view=checked
graph=('test_renderer','show',())
c.results('SMALL',[('A',(1,4)),('B',(1,3))],graph=graph)
c.paged_results('LARGE',10,lambda i:(str(i),(i,4)),graph=graph)
assert seen[0][1]==['A=0.2500; B=0.3333'],seen
assert '0=0.0000' in seen[1][1] and '7=1.7500' in seen[1][1],seen
assert all(item[2]==graph for item in seen),seen
assert not c.topic_modules()
'''
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parent.parent,capture_output=True,text=True,timeout=20)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)

 def test_graph_attachment_avoids_numeric_formatter(self):
  code=r'''
import builtins
import STCORE as c
original=builtins.__import__
def guarded(name,*args,**kwargs):
 assert name!='STAFMT','Graph attachment loaded numeric formatting'
 return original(name,*args,**kwargs)
builtins.__import__=guarded
for rows,expected in [(c.call('STGINTR','confidence',.6,.5,.7,.95,1.96,'z'),'STGINTR'),(c.call('STGINTR','curve','NORMAL',0,1,'1',(1,),'z'),'STGCPLOT'),(c.graph_lines(['VALUE=.6'],('STGINTR','show',(.6,.5,.7))),'STGINTR')]:
 assert rows.graph[0]==expected
 joined=['WORK']+rows+['END']
 assert joined.graph==rows.graph
 assert list(joined)==['WORK']+list(rows)+['END']
 assert joined[0]=='WORK' and joined[-1]=='END'
 assert not c.topic_modules()
print('LIGHTWEIGHT_GRAPH_METADATA_PASS')
'''
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parent.parent,capture_output=True,text=True,timeout=20)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)
  self.assertIn('LIGHTWEIGHT_GRAPH_METADATA_PASS',result.stdout)

 def test_curve_dispatch_releases_bridge_before_compiling_renderer(self):
  code=r'''
import builtins,itertools,sys,types
import STCORE as c
original=builtins.__import__
def guarded(name,*args,**kwargs):
 assert name!='STDIST','Curve renderer loaded unused distribution input UI'
 if name=='STGCPLOT':
  assert 'STGCURV' not in sys.modules,'Curve bridge retained while compiling renderer'
 return original(name,*args,**kwargs)
builtins.__import__=guarded
plot=types.ModuleType('ti_plotlib');plot.lines=0
for name in ('cls','window','pen','color','text_at'):
 setattr(plot,name,lambda *args:None)
def line(*args):plot.lines+=1
plot.line=line
keys=types.ModuleType('ti_system');events=itertools.cycle((0,105,0));keys.get_key=lambda mode:next(events)
sys.modules['ti_plotlib']=plot;sys.modules['ti_system']=keys
rows=c.call('STGINTR','curve','NORMAL',0,1,'3',(-1.96,1.96),'z')
assert rows.graph[:2]==('STGCPLOT','show')
assert c.show_graph(rows.graph)
assert plot.lines>100
assert not c.topic_modules()
print('DIRECT_CURVE_RENDERER_PASS')
'''
  result=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parent.parent,capture_output=True,text=True,timeout=20)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)
  self.assertIn('DIRECT_CURVE_RENDERER_PASS',result.stdout)
