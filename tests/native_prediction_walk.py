"""Stream full prediction workflows through a fixed-heap 32-bit MicroPython."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parent.parent
DRIVER='''
import builtins,sys,gc
import STAT1,STCORE as c
c.wait_key=lambda:'right'
viewer=c.view
def view(title,rows,*args):
 if title in ('PREDICTION / RESIDUAL','ROUNDED MODEL / PREDICTION','GIVEN REGRESSION: ANSWER'):
  print('PREDICTION_VIEW_FREE',gc.mem_free())
 return viewer(title,rows,*args)
c.view=view
def read(prompt=''):
 s=sys.stdin.readline()
 if not s:raise EOFError(prompt)
 if prompt=='x TO PREDICT: ':print('PREDICTION_INPUT_FREE',gc.mem_free())
 return s.rstrip('\\r\\n')
builtins.input=read
class TI:
 index=0
 def get_key(self,mode):
  self.index=(self.index+1)%3
  return (0,105,0)[self.index]
 def recall_list(self,number):
  return list(range(100))if number=='1'else[2*i+3+i%2 for i in range(100)]
class Plot:
 def __getattr__(self,name):return lambda *args:None
sys.modules['ti_system']=TI()
sys.modules['ti_plotlib']=Plot()
c.ON_TI=True;c.KEY_STYLE='scan'
for repeat in range(2):
 STAT1.main()
 assert not c.topic_modules()and not c._call_depth
assert not sys.stdin.read(1),'UNCONSUMED_INPUT'
print('PREDICTION_NATIVE_PASS',gc.mem_free()+gc.mem_alloc())
'''
PRESSURE_DRIVER='''
import builtins,sys,gc
import STAT1,STCORE as c
c.wait_key=lambda:'right'
held=[]
def read(prompt=''):
 s=sys.stdin.readline()
 if not s:raise EOFError(prompt)
 if prompt=='x TO PREDICT: ':
  for i in range(55):held.append(bytearray(128))
  print('X_ACCEPTED',s.strip(),gc.mem_free())
 return s.rstrip('\\r\\n')
builtins.input=read
STAT1.main()
print('PRESSURE_PASS',gc.mem_free()+gc.mem_alloc())
'''

def hashes(tree):
    return {p.name:hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(tree.glob('ST*.py'))}

def cases(legacy=False):
    wind=list(zip([2008,2010,2012,2014,2016,2018,2020,2022],
                  [55,95,141,182,227,273,338,435]))
    data=['1','8']+[str(v)for pair in wind for v in pair]+['year','billion kWh','.05']
    rounding=['9']if legacy else['10','5']
    actions=['2','3','2021','4','2022','435']+rounding+['6','2','2021','3','2021','0','0','0']
    rows=[(name,prefix+data+actions)for name,prefix in [
        ('wind-home16',['16','1']),('wind-data',['4','8']),
        ('wind-graphs',['5','1']),('wind-hypothesis',['15','7'])]]
    values=[str(v)for i in range(100)for v in (i,2*i+3+i%2)]
    for name,source in [('100-raw',['1','100']+values),('100-lists',['2','1','2'])]:
        rows.append((name,['16','1']+source+['x','y','.05',
                     '3','45','4','45','95']+rounding+['6','2','45','0','0','0']))
    rows.append(('given-model',['16','3','1','25.69047619047619','-51548.05952380953',
                 '.988','8','','218.25','2008','2022','billion kWh',
                 '2021','2','1','2022','2','0','0','0']))
    return rows

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('interpreter',type=Path)
    parser.add_argument('--baseline',type=Path)
    parser.add_argument('--heaps',type=int,nargs='+',default=[39680,49152,65536])
    parser.add_argument('--output',type=Path,default=ROOT/'artifacts/regression_prediction_native.json')
    parser.add_argument('--allow-failures',action='store_true')
    args=parser.parse_args()
    exe=args.interpreter.resolve()
    trees=[('current',ROOT)]+([('baseline',args.baseline.resolve())]if args.baseline else[])
    rows=[];before=hashes(ROOT)
    for label,tree in trees:
        for heap in args.heaps:
            legacy=label=='baseline'and(not(tree/'STREGNAV.py').exists()or'BEST PREDICTION'not in(tree/'STREGNAV.py').read_text())
            for name,answers in cases(legacy):
                result=subprocess.run([str(exe),'-X','heapsize='+str(heap),'-c',DRIVER],
                    cwd=tree,input='\n'.join(answers*2)+'\n',capture_output=True,text=True,timeout=40)
                output=result.stdout+result.stderr
                markers=[line for line in output.splitlines()if line.startswith('PREDICTION_')]
                passed=result.returncode==0 and any(line.startswith('PREDICTION_NATIVE_PASS')for line in markers)
                passed=passed and 'CHECK ENTERED VALUES'not in output
                if name.startswith('wind-'):
                    passed=passed and all(s in output for s in ['PREDICTED y=372.39','RESIDUAL=36.916667'])
                rows.append({'tree':label,'case':name,'heap_requested':heap,'passed':passed,
                             'markers':markers,'error':None if passed else output[-1800:]})
            print(label,heap,sum(row['passed']for row in rows if row['tree']==label and row['heap_requested']==heap),'/ 7 PASS',flush=True)
    assert before==hashes(ROOT),'Runtime changed during native replay'
    pressure=[]
    if args.baseline:
        wind=cases()[0][1]
        end=wind.index('.05')+1
        answers=wind[:end]+['3','2021','0','0','0']
        for label,tree in trees:
            result=subprocess.run([str(exe),'-X','heapsize=39680','-c',PRESSURE_DRIVER],
                cwd=tree,input='\n'.join(answers)+'\n',capture_output=True,text=True,timeout=30)
            output=result.stdout+result.stderr
            passed=result.returncode==0 and 'PRESSURE_PASS'in output
            pressure.append({'tree':label,'heap_requested':39680,'retained_chunks':55,
                             'chunk_bytes':128,'passed':passed,
                             'markers':[line for line in output.splitlines()if line.startswith(('X_ACCEPTED','PRESSURE_PASS'))],
                             'error':None if passed else output[-1600:]})
            print('pressure-55',label,'PASS'if passed else'FAIL',flush=True)
    evidence={'scope':'Fixed native 32-bit MicroPython; real streamed input, calculations, text viewers and import cleanup. Each route repeated twice; graphics and TI-list API stubs. Not TI firmware, physical input(), or PlotLib allocation proof. Baseline source hashes are recorded; legacy menu keys adapt the same operations to the baseline menu. Pressure comparison artificially retains 55 chunks after reading x; this does not establish the physical device RAM state.',
              'interpreter_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),
              'driver_sha256':hashlib.sha256(DRIVER.encode()).hexdigest(),
              'runtime_sha256':before,'baseline_sha256':hashes(args.baseline)if args.baseline else None,'runs':rows,
              'pressure_driver_sha256':hashlib.sha256(PRESSURE_DRIVER.encode()).hexdigest(),'pressure_runs':pressure}
    args.output.write_text(json.dumps(evidence,indent=2)+'\n')
    if not args.allow_failures:
        assert all(row['passed']for row in rows if row['tree']=='current'),args.output
    assert all(row['passed']for row in pressure if row['tree']=='current'),args.output

if __name__=='__main__':main()
