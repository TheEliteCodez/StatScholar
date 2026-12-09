import subprocess
import sys
import unittest


class RawCalculationSpeed(unittest.TestCase):
    def test_usual_classification_helpers_are_shared_and_released(self):
        code='''
import gc
import STCORE as c
original=gc.collect
collections=[0]
def collect():
    collections[0]+=1
    return original()
gc.collect=collect
reports=[]
c.results=lambda title,answers,steps:reports.append((title,answers,steps))
counts=[]
stats={'MEAN':(0,1),'SAMPLE VARIANCE s^2':(1,1),'POPULATION VARIANCE':(1,1),'SAMPLE SD Sx':1.0,'POPULATION SD':1.0}
for size in (30,100):
    values=[(-3,1),(0,1),(3,1)]*(size//3)+[(0,1)]*(size%3)
    for population in (False,True):
        collections[0]=0
        c.call('STNORM4','usual_data',values,stats,'USUAL',False,population)
        counts.append(collections[0])
        title,answers,steps=reports.pop()
        assert answers[:2]==[('MIN USUAL',(-2,1)),('MAX USUAL',(2,1))],answers
        expected=[('-3','UNUSUALLY LOW'),('3','UNUSUALLY HIGH')]*(size//3)
        assert answers[2:]==expected,answers
        assert not c.topic_modules(),c.topic_modules()
assert max(counts)<=10 and max(counts)-min(counts)<=2,counts
'''
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True,timeout=15)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_paged_rows_share_formatter_and_release_it_after_table(self):
        code='''
import gc
import STCORE as c
original=gc.collect
collections=[0]
def collect():
    collections[0]+=1
    return original()
gc.collect=collect
for size in (30,100):
    costs=[];seen=[];state={'last':False}
    def row(i):
        before=collections[0]
        result=('x='+c.exact_text(c.ratio(i,10)),c.answer_text(c.ratio(i,100)))
        costs.append(collections[0]-before)
        expected=str(i//10)if i%10==0 else '%.1f'%(i/10)
        assert result==('x='+expected,'%.4f'%(i/100)),result
        seen.append(i)
        return result
    def view(title,lines):
        text=list(lines)
        state['last']=any(('..'+str(size)+'/'+str(size))in s for s in text[:1])
        return 'next'
    c.view=view
    c.menu=lambda *args,**kwargs:'0'if state['last']else'N'
    c.paged_results('PAGED FORMAT CHECK',size,row)
    assert seen==list(range(size)),seen
    assert set(costs)=={0},costs
    assert not c.topic_modules(),c.topic_modules()
'''
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True,timeout=15)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_multiple_modes_match_independent_counts_without_per_mode_loads(self):
        code='''
import gc
from collections import Counter
from fractions import Fraction
import STCORE as c
original=gc.collect
collections=[0]
def collect():
    collections[0]+=1
    return original()
gc.collect=collect
fixtures=[([1]*10+[2]*10+[3]*10+[4]*5,'1,2,3'),
          ([1]*20+[2]*10+[3]*5,'1'),
          ([Fraction(-1,2)]*15+[Fraction(1,3)]*15+[5]*5,'-0.5,1/3'),
          ([1,2,3]*10,'DNE'),(list(range(30)),'DNE')]
for values,expected in fixtures:
    assert len(values)>=30
    result=c.call('STPAIRMD','descriptive',[(Fraction(x).numerator,Fraction(x).denominator)for x in values])
    assert result['MODE']==expected,(expected,result['MODE'])
    assert Fraction(*result['MEAN'])==sum(map(Fraction,values))/len(values)
    assert not c.topic_modules(),c.topic_modules()
counts=[]
for distinct in (3,49):
    values=list(range(1,distinct+1))*2+[distinct+1,distinct+2]
    if distinct==3:values=list(range(1,4))*10+[4]*5
    frequencies=Counter(values)
    expected=','.join(str(x)for x,n in sorted(frequencies.items())if n==max(frequencies.values()))
    collections[0]=0
    result=c.call('STPAIRMD','descriptive',[(x,1)for x in values])
    counts.append(collections[0])
    assert result['MODE']==expected,(expected,result['MODE'])
    assert not c.topic_modules(),c.topic_modules()
assert max(counts)<=16 and counts[1]<=counts[0]+2,counts
'''
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True,timeout=15)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_grouping_distinct_values_does_not_reload_helpers_per_value(self):
        code='''
import gc
import STCORE as c
original=gc.collect
collections=[0]
def collect():
    collections[0]+=1
    return original()
gc.collect=collect
counts=[]
for size in (30,100):
    rows=[((i,1),1)for i in range(size)]
    collections[0]=0
    groups=c.call('STHIST','grouped_rows',rows,(0,1),(10,1),size//10)
    counts.append(collections[0])
    assert [g[2]for g in groups]==[10]*(size//10),groups
    assert groups[-1][4]==size
    assert all(g[3]==(10//c.gcd(10,size),size//c.gcd(10,size))for g in groups)
    assert not c.topic_modules(),c.topic_modules()
assert max(counts)<=12 and counts[1]<=counts[0]+2,counts
'''
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True,timeout=15)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_grouped_table_values_and_constant_loader_cost(self):
        code='''
import gc
import STCORE as c
original=gc.collect
collections=[0]
def collect():
    collections[0]+=1
    return original()
gc.collect=collect
groups=[((0,1),(4,1),12,(2,5),12),((4,1),(8,1),12,(2,5),24),((8,1),(12,1),6,(1,5),30)]
lines,bins=c.call('STDATA2','histogram_table',groups,(1,1))
assert lines==['LIMITS 0 TO 3','f=12 REL=0.4000 CUM=12','BOUNDARIES -0.5 TO 3.5',
 'LIMITS 4 TO 7','f=12 REL=0.4000 CUM=24','BOUNDARIES 3.5 TO 7.5',
 'LIMITS 8 TO 11','f=6 REL=0.2000 CUM=30','BOUNDARIES 7.5 TO 11.5'],lines
assert bins==[((-1,2),(7,2),12),((7,2),(15,2),12),((15,2),(23,2),6)],bins
fraction=[((1,10),(1,5),3,(1,1),3)]
lines,bins=c.call('STDATA2','histogram_table',fraction,(0,1))
assert lines==['LIMITS 0.1 TO 0.2','f=3 REL=1.0000 CUM=3'],lines
assert bins==[((1,10),(1,5),3)],bins
lines,bins=c.call('STDATA2','histogram_table',fraction,(1,100))
assert lines[-1]=='BOUNDARIES 0.095 TO 0.195',lines
assert bins==[((19,200),(39,200),3)],bins
counts=[]
for size in (3,25):
    groups=[((4*i,1),(4*i+4,1),2,(1,size),2*i+2)for i in range(size)]
    collections[0]=0
    lines,bins=c.call('STDATA2','histogram_table',groups,(1,1))
    counts.append(collections[0])
    assert len(lines)==3*size and len(bins)==size
    assert not c.topic_modules(),c.topic_modules()
assert max(counts)<=12 and counts[1]<=counts[0]+2,counts
'''
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True,timeout=15)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_entry_parser_loads_once_and_releases_after_thirty_and_hundred_values(self):
        code='''
import builtins,gc
from fractions import Fraction
import STCORE as c
original=gc.collect
collections=[0]
def collect():
    collections[0]+=1
    return original()
gc.collect=collect
counts=[]
for size in (30,100):
    texts=['1/3','25%','-2.5','1e2','0']*(size//5)
    answers=iter([str(size),'not a number']+texts)
    builtins.input=lambda prompt='':next(answers)
    collections[0]=0
    values=c.call('STZCRIT','read_raw')
    counts.append(collections[0])
    expected=sorted([Fraction(1,3),Fraction(1,4),Fraction(-5,2),Fraction(100),Fraction(0)]*(size//5))
    assert [Fraction(*x)for x in values]==expected
    assert not list(answers)
    assert not c.topic_modules(),c.topic_modules()
assert max(counts)<=12,counts
assert counts[1]<=counts[0]+2,counts
print(counts)
'''
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True,timeout=15)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_collection_count_does_not_grow_per_observation(self):
        code='''
import gc
from fractions import Fraction
import STCORE as c
original=gc.collect
collections=[0]
def collect():
    collections[0]+=1
    return original()
gc.collect=collect
counts=[]
for size in (30,100):
    values=[(i,10) for i in range(size)]
    collections[0]=0
    stats=c.call('STDMATH1','descriptive',values)
    counts.append(collections[0])
    reference=[Fraction(*v) for v in values]
    mean=sum(reference)/size
    squared=sum((x-mean)**2 for x in reference)
    assert Fraction(*stats['MEAN'])==mean
    assert Fraction(*stats['POPULATION VARIANCE'])==squared/size
    assert Fraction(*stats['SAMPLE VARIANCE s^2'])==squared/(size-1)
    assert not c.topic_modules(),c.topic_modules()
assert max(counts)<=12,counts
assert counts[1]<=counts[0]+2,counts
print(counts)
'''
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True,timeout=10)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)
