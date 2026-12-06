"""The wind-energy prediction must release input/menu modules before rendering."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT=Path(__file__).resolve().parent.parent

class PredictionMemory(unittest.TestCase):
    def test_wind_prediction_residual_rounding_and_repeated_routes(self):
        code=r'''
import builtins,contextlib,gc,io,sys,types,weakref
import STAT1,STCORE as c
xs=[2008,2010,2012,2014,2016,2018,2020,2022]
ys=[55,95,141,182,227,273,338,435]
original=builtins.__import__;refs=[];pages=[];menus=[];viewer=c.view
def guarded(name,*args,**kwargs):
 module=original(name,*args,**kwargs)
 if name in ('STREGPR','STREGNAV'):
  refs.append(weakref.ref(module))
  refs.extend(weakref.ref(value)for value in vars(module).values()
              if isinstance(value,(types.FunctionType,type))and value.__module__==name)
 return module
def view(title,rows,graph=None):
 assert title!='CHECK ENTERED VALUES',list(rows)
 if title in ('PREDICTION / RESIDUAL','ROUNDED MODEL / PREDICTION'):
  gc.collect()
  assert not any(name in sys.modules for name in
   ('STGRAPH','STREGNAV','STREGPR','STREGWK','STTCRIT','STAFMT')),c.topic_modules()
  assert all(ref()is None for ref in refs),'Prediction/menu code still retained'
  pages.append((title,list(rows)))
 return viewer(title,rows,graph)
builtins.__import__=guarded;c.view=view;c.wait_key=lambda:'right'
routes=[['16','1'],['4','8'],['5','1'],['15','7']]
for repeat in range(2):
 for prefix in routes:
  data=['1','8']+[str(v)for pair in zip(xs,ys)for v in pair]+['year','billion kWh','.05']
  pending=iter(prefix+data+['3','2021','4','2022','435','10','5','6','2','2021',
                          '3','2021','0','0','0'])
  def read(prompt=''):
   try:return next(pending)
   except StopIteration:raise AssertionError(prompt)
  builtins.input=read
  with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
  assert not list(pending)
  assert not c.topic_modules()and c._call_depth==0
  assert all(ref()is None for ref in refs)
text='\n'.join(row for title,rows in pages for row in rows)
assert 'PREDICTED y=372.39286'in text,text
assert 'PREDICTED y=372.39'in text,text
assert 'PREDICTED y=398.08333'in text,text
assert 'RESIDUAL=36.916667'in text,text
assert len(pages)==32,len(pages)
print('WIND_PREDICTION_STAGE_RELEASE_PASS',len(pages))
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,
                           capture_output=True,text=True,timeout=40)
        self.assertEqual(run.returncode,0,run.stdout[-3000:]+run.stderr)

if __name__=='__main__':unittest.main()
