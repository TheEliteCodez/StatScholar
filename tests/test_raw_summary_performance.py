"""Exercise entry-to-summary imports with the real lazy module lifecycle."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]


class RawSummaryPerformance(unittest.TestCase):
    def test_first_summary_defers_work_and_loads_formatter_once(self):
        code=r'''
import builtins,collections,contextlib,io,sys
from fractions import Fraction
import STCORE as c
original=builtins.__import__
loads=collections.Counter()
tracking=[False]
def imported(name,*args,**kwargs):
 if tracking[0] and name.startswith('ST') and name not in sys.modules:
  loads[name]+=1
 return original(name,*args,**kwargs)
builtins.__import__=imported
for size in (30,100):
 loads.clear()
 # Many distinct outliers previously reloaded the formatter for each value.
 outliers=list(range(100,100+size//10))
 numbers=[0]*(size-len(outliers))+outliers
 answers=iter([str(size)]+[str(x)for x in numbers])
 def entry(prompt=''):
  value=next(answers)
  if prompt=='VALUE %d: '%size:tracking[0]=True
  return value
 builtins.input=entry
 seen=[]
 summary=c.data_summary
 def checked(stats,*args):
  assert Fraction(*stats['MEAN'])==Fraction(sum(numbers),size),stats
  assert stats['MEDIAN']==(0,1),stats
  assert stats['OUTLIERS']==','.join(map(str,outliers)),stats
  seen.append(stats)
  return summary(stats,*args)
 c.data_summary=checked
 c.menu=lambda *args,**kwargs:'0'
 c.wait_key=lambda:'esc'
 with contextlib.redirect_stdout(io.StringIO()) as output:
  c.call('STDATA2','raw_session')
 c.data_summary=summary
 tracking[0]=False
 text=output.getvalue()
 assert 'DATA > RAW > SUMMARY' in text,text
 assert 'MEAN=' in text and 'SAMPLE SD Sx=' in text,text
 assert len(seen)==1,seen
 assert loads['STEFMT']<=1,loads
 assert loads['STWNUM']==0,loads
 assert not list(answers)
 assert not c.topic_modules(),c.topic_modules()
'''
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,
                              capture_output=True,text=True,timeout=20)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)


if __name__=='__main__':
    unittest.main()
