"""Replay exported menu inputs through native fixed-heap MicroPython."""
import argparse
from concurrent.futures import ThreadPoolExecutor,as_completed
import hashlib
import json
from pathlib import Path
import subprocess
from export_menu_replays import ROOT

DRIVER='''
import gc,sys,builtins
import STAT1
import STCORE as c
c.wait_key=lambda:'right'
def read(prompt=''):
 line=sys.stdin.readline()
 if line=='':raise EOFError('INPUT_EXHAUSTED')
 return line.rstrip('\\r\\n')
builtins.input=read
class TI:
 def recall_list(self,number):return [1,2,3,4,5] if number=='1' else [3,5,8,9,12]
sys.modules['ti_system']=TI()
GRAPHICS
for repeat in range(REPEATS):
 STAT1.main()
 assert not c.topic_modules() and not c._call_depth,'RETAINED_MODULES'
 gc.collect()
assert not sys.stdin.read(1),'UNCONSUMED_INPUT'
print('NATIVE_MENU_PASS',gc.mem_free(),gc.mem_free()+gc.mem_alloc())
'''

GRAPHICS='''
class Plot:
 def __getattr__(self,name):return lambda *args:None
def get_key(self,mode):
 self.index=(getattr(self,'index',0)+1)%3
 return (0,105,0)[self.index]
TI.get_key=get_key
sys.modules['ti_plotlib']=Plot()
c.ON_TI=True;c.KEY_STYLE='scan'
'''

def run(exe,tree,index,case,heap,repeats,graphics=False):
    code=DRIVER.replace('REPEATS',str(repeats)).replace('GRAPHICS',GRAPHICS if graphics else '')
    inputs='\n'.join(case['answers']*repeats)+'\n'
    try:
        result=subprocess.run([str(exe),'-X','heapsize='+str(heap),'-c',code],cwd=tree,input=inputs,capture_output=True,text=True,timeout=60)
        markers=[s for s in result.stdout.splitlines() if s.startswith('NATIVE_MENU_PASS')]
        ok=result.returncode==0 and bool(markers) and 'CHECK ENTERED VALUES' not in result.stdout
        if ok and heap==39872:ok=markers[-1].split()[-1]=='38912'
        return {'index':index,'path':case['path'],'heap':heap,'passed':ok,'result':markers[-1] if ok else (result.stdout+result.stderr)[-1800:]}
    except subprocess.TimeoutExpired:return {'index':index,'path':case['path'],'heap':heap,'passed':False,'result':'TIMEOUT'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('interpreter',type=Path)
    parser.add_argument('--heaps',nargs='+',type=int,default=[39872])
    parser.add_argument('--tree',type=Path,default=ROOT)
    parser.add_argument('--output',type=Path,default=ROOT/'artifacts/native_menu_audit.json')
    parser.add_argument('--indexes',nargs='*',type=int)
    parser.add_argument('--repeats',type=int,default=2)
    parser.add_argument('--allow-failures',action='store_true')
    parser.add_argument('--graphics',action='store_true')
    args=parser.parse_args()
    replay_path=ROOT/'artifacts/menu_replays.json'
    replay_bytes=replay_path.read_bytes();data=json.loads(replay_bytes)
    before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in args.tree.glob('ST*.py')}
    cases=[(i,r) for i,r in enumerate(data['runs']) if args.indexes is None or i in args.indexes]
    assert not any(r['error'] for _,r in cases)
    rows=[]
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures=[pool.submit(run,args.interpreter,args.tree,i,case,heap,args.repeats,args.graphics) for heap in args.heaps for i,case in cases]
        for future in as_completed(futures):
            rows.append(future.result())
            if len(rows)%100==0:print(len(rows),'/',len(futures),'complete;',sum(not r['passed'] for r in rows),'failures',flush=True)
    evidence={'scope':'Every exported menu path, production inputs/calculations/text viewers/import cleanup, Repeated paths per fresh fixed native heap. Inputs stream through stdin rather than occupying the calculator heap. No TI firmware; no PlotLib allocation model.',
              'observed_gc_heap_bytes':{str(heap):sorted({int(r['result'].split()[-1]) for r in rows if r['heap']==heap and r['passed']}) for heap in args.heaps},'native_interpreter_sha256':hashlib.sha256(args.interpreter.read_bytes()).hexdigest(),
              'driver_sha256':hashlib.sha256((DRIVER+GRAPHICS).encode()).hexdigest(),
              'repeats':args.repeats,'graphics':args.graphics,'runs':sorted(rows,key=lambda r:(r['heap'],r['index'])),
              'replays_sha256':hashlib.sha256(replay_bytes).hexdigest(),
              'runtime_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in args.tree.glob('ST*.py')}}
    assert before==evidence['runtime_sha256'],'Runtime source changed during native audit'
    args.output.write_text(json.dumps(evidence,indent=2)+'\n')
    for heap in args.heaps:
        group=[r for r in rows if r['heap']==heap]
        print(heap,sum(r['passed'] for r in group),'/',len(group),'pass',flush=True)
    assert args.allow_failures or all(r['passed'] for r in rows),'Native menu audit has unresolved failures; see '+str(args.output)

if __name__=='__main__':main()
