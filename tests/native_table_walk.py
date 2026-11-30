import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent.parent
if __name__=='__main__':
    exe=Path(sys.argv[1]).resolve();code=(ROOT/'tests/micropython_table.py').read_text()
    rows=[];maximum=[]
    for heap in (40000,48000,64000):
        run=subprocess.run([str(exe),'-X','heapsize='+str(heap),'-c',code],cwd=ROOT,capture_output=True,text=True,timeout=60)
        passed=run.returncode==0 and 'TABLE_NATIVE_PASS 24 4 ' in run.stdout
        rows.append(dict(heap_requested_bytes=heap,passed=passed,
                         result=run.stdout.splitlines()[-1:] if passed else (run.stdout+run.stderr)[-2500:]))
        print(heap,'PASS' if passed else 'FAIL',flush=True)
        run=subprocess.run([str(exe),'-X','heapsize='+str(heap),'-c',code+'\n'+(ROOT/'tests/micropython_table_max.py').read_text()],cwd=ROOT,capture_output=True,text=True,timeout=60)
        passed=run.returncode==0 and 'TABLE_MAX_PASS' in run.stdout
        maximum.append(dict(heap_requested_bytes=heap,passed=passed,
                            result=run.stdout.splitlines()[-1:] if passed else (run.stdout+run.stderr)[-2500:]))
        print(heap,'10x10','PASS' if passed else 'FAIL',flush=True)
    evidence={'scope':'Four complete walking/blood-pressure worksheets; enter table once per worksheet, 24 probability answers, four chi-square tests, real math/viewers/import cleanup, plot/key stubs. Not physical Evo proof.',
              'interpreter_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'runs':rows,
              'maximum_scope':'After the four worksheets, solve marginal/joint/conditional probability and chi-square for a 10x10 table via Home 4 > 4. The 40 KB failure is retained; 48/64 KB required.',
              'maximum_runs':maximum,
              'runtime_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.glob('ST*.py')}}
    (ROOT/'artifacts/table_memory.json').write_text(json.dumps(evidence,indent=2)+'\n')
    assert all(r['passed'] for r in rows),rows
    assert all(r['passed'] for r in maximum if r['heap_requested_bytes']>=48000),maximum
