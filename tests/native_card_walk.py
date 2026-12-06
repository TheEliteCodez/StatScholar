"""Real card/dice input and SHOW WORK paths on native fixed heaps."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from native_menu_audit import DRIVER,ROOT

def cases():
    hand=['3','1','9','1','5','3','1','4','1','1','3','1','4','4','1','1','1','1','1','7','1','1','5','0','0','0','0']
    return [
      ('seven-or-heart',['3','1','3','1','1','7','4','1','0','0','0','0'],['P=16/52=4/13']),
      ('king-and-heart',['3','1','2','1','1','13','4','1','0','0','0','0'],['P=1/52=1/52']),
      ('not-heart',['3','1','4','4','1','0','0','0','0'],['P=39/52=3/4']),
      ('hand-overlap',hand,['FAVORABLE=29568','TOTAL=2598960','C(12,3)']),
      ('hand-replacement',hand[:3]+['2']+hand[4:],['FAVORABLE=4147200','TOTAL=380204032']),
      ('ordered-heart-seven',['3','1','10','1','2','1','4','1','1','1','1','7','5','0','0','0','0'],['FAVORABLE=13*4-1=51']),
      ('ordered-replacement',['3','1','10','2','2','1','4','1','1','4','1','5','0','0','0','0'],['FAVORABLE=13*13=169']),
      ('dice-union',['3','2','2','3','1','1','7','2','1','6','0','0','0','0'],['P=6/36+6/36-1/36','P=11/36=11/36']),
      ('dice-intersection',['3','2','2','2','1','1','7','2','1','6','0','0','0','0'],['P=1/36=1/36']),
      ('one-die',['3','2','1','3','3','5','0','0','0','0'],['FAVORABLE FACES: 1, 2, 3','P=3/6=1/2'])]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('interpreter',type=Path)
    p.add_argument('--output',type=Path,default=ROOT/'artifacts/r23_probability_native.json')
    a=p.parse_args();exe=a.interpreter.resolve()
    hashes=lambda:{q.name:hashlib.sha256(q.read_bytes()).hexdigest()for q in ROOT.glob('ST*.py')}
    before=hashes();rows=[]
    code=DRIVER.replace('REPEATS','2').replace('GRAPHICS','')
    for heap in (39680,49152,65536):
        for name,inputs,expected in cases():
            r=subprocess.run([str(exe),'-X','heapsize='+str(heap),'-c',code],cwd=ROOT,
                input='\n'.join(inputs*2)+'\n',capture_output=True,text=True,timeout=40)
            text=r.stdout+r.stderr
            passed=r.returncode==0 and 'NATIVE_MENU_PASS'in text and 'CHECK ENTERED VALUES'not in text
            passed=passed and all(s in text for s in expected)
            rows.append({'case':name,'heap_requested':heap,'passed':passed,
                         'result':text.splitlines()[-1:]if passed else text[-1800:]})
        print(heap,sum(q['passed']for q in rows if q['heap_requested']==heap),'/ 10 PASS',flush=True)
    assert before==hashes()
    a.output.write_text(json.dumps({'scope':'Native 32-bit MicroPython, streamed real inputs and text viewers, twice per case. Verifies displayed counting substitutions. No TI firmware/input()/PlotLib allocation model.',
        'runtime_sha256':before,'driver_sha256':hashlib.sha256(code.encode()).hexdigest(),
        'interpreter_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'runs':rows},indent=2)+'\n')
    assert all(q['passed']for q in rows),a.output

if __name__=='__main__':main()
