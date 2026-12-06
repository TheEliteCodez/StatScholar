"""One-way ANOVA numerical references, actual Home workflows, and F graphs."""
import math
from pathlib import Path
import statistics
import subprocess
import sys
import unittest
from unittest.mock import patch

import STANOVM as am
import STCORE as c

ROOT=Path(__file__).resolve().parent.parent
ACT=[[25,22,19,25,24,25,24,23],
     [21,27,29,26,30,27,26,23],
     [22,21,24,27,19,23,17]]

class Anova(unittest.TestCase):
    def test_practice_final_unequal_groups(self):
        groups=[(statistics.mean(x),statistics.stdev(x),len(x))for x in ACT]
        r=am.calculate(groups,.05)
        for name,expected in {'n':23,'grand':23.869565217391305,
                'ssb':71.00155279503103,'ssw':155.60714285714286,
                'df1':2,'df2':20,'msb':35.500776397515516,
                'msw':7.780357142857143,'ts':4.562872339363941,
                'p':.023309318476868294,'critical':3.492828476735632}.items():
            with self.subTest(name=name):
                self.assertAlmostEqual(r[name],expected,places=9)
        changed=am.calculate(groups,.01)
        self.assertEqual(changed['p'],r['p'])
        self.assertGreater(changed['critical'],r['critical'])
        self.assertGreater(changed['p'],.01)

    def test_f_tail_and_inverse_against_independent_identities(self):
        # F(2,v) has the closed-form survival (1+2F/v)^(-v/2).
        for df2 in (2,7,20,100):
            for value in (0,.1,1,5,100):
                self.assertAlmostEqual(am.survival(value,2,df2),
                    (1+2*value/df2)**(-df2/2),places=11)
            for alpha in (.001,.01,.05,.5,.9):
                expected=df2/2*(alpha**(-2/df2)-1)
                self.assertAlmostEqual(am.critical(alpha,2,df2),expected,places=8)
        import STTCRIT
        for df2 in (1,7,80):
            for alpha in (.01,.05):
                t=STTCRIT.t_critical(1-alpha,df2)
                self.assertAlmostEqual(am.critical(alpha,1,df2),t*t,places=6)
        for df in (1,3,20):
            self.assertAlmostEqual(am.survival(1,df,df),.5,places=11)

    def test_equal_means_and_invalid_anova_inputs(self):
        r=am.calculate([(12,2,10),(12,3,7),(12,1,5)],.05)
        self.assertEqual(r['ts'],0)
        self.assertEqual(r['p'],1)
        for groups,alpha in [([(1,1,3)],.05), ([(1,-1,3),(2,1,3)],.05),
                ([(1,1,1),(2,1,3)],.05), ([(1,1,2.5),(2,1,3)],.05),
                ([(1,0,3),(2,0,3)],.05), ([(1,1,3),(2,1,3)],1)]:
            with self.subTest(groups=groups,alpha=alpha),self.assertRaises(ValueError):
                am.calculate(groups,alpha)

    def test_real_home_raw_summary_alpha_review_and_cleanup(self):
        code=r'''
import builtins,contextlib,io,sys,weakref
import STAT1,STCORE as c
pending=iter(['15','10','ACT scores','.05','3',
 'Baseball','2','8','25','22','19','25','24','25','24','23',
 'Non-athletes','1','26.125','2.948970764763288','8',
 'Football','2','7','22','21','24','27','19','23','17',
 '1','2','3','4','5','7','8','6','.01','1','0','0','0'])
pages=[];refs=[];prompts=[];viewer=c.view
def read(prompt=''):
 prompts.append(prompt)
 try:return next(pending)
 except StopIteration:raise AssertionError(prompt)
def view(title,lines,graph=None):
 rows=list(lines)
 assert title!='CHECK ENTERED VALUES',rows
 pages.append((title,rows))
 refs.extend(weakref.ref(sys.modules[n])for n in c.topic_modules())
 return viewer(title,lines,graph)
builtins.input=read;c.view=view;c.wait_key=lambda:'right'
with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
assert not list(pending)
assert not c.topic_modules()and c._call_depth==0
assert all(ref()is None for ref in refs)
answers=[rows for title,rows in pages if title=='ONE-WAY ANOVA: ANSWER']
assert len(answers)==2,answers
assert 'REJECT H0'in answers[0]and 'FAIL TO REJECT H0'in answers[1]
assert answers[0][0].startswith('F=4.562872339; df=(2,20)'),answers
text='\n'.join(line for title,rows in pages for line in rows)
for expected in ('AT LEAST ONE POPULATION MEAN DIFFERS','71.0015528','155.6071429',
                 'TOTAL n=23','MS=SS/df','AN OMNIBUS REJECTION DOES NOT IDENTIFY',
                 'RANDOM INDEPENDENT OBSERVATIONS / GROUPS'):
 assert expected in text,(expected,text)
assert sum(p.startswith('NUMBER OF VALUES')for p in prompts)==2
print('ANOVA_HOME_FLOW_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,
                           capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout[-2500:]+run.stderr)

    def test_probability_first_page_and_card_union_through_home(self):
        import STVENN
        with patch.object(c,'menu',return_value='0')as menu:
            STVENN.choose()
        self.assertEqual(menu.call_args.args[1][:3],
                         [('1','CARDS'),('2','DICE'),('3','DEFECTIVE ITEMS / BOX')])
        code=r'''
import builtins,contextlib,io
import STAT1,STCORE as c
viewer=c.view;pages=[]
pending=iter(['3','1','3','1','1','7','4','1','0','0','0','0'])
def read(prompt=''):
 try:return next(pending)
 except StopIteration:raise AssertionError(prompt)
def view(title,lines,graph=None):
 rows=list(lines);pages.extend(rows)
 assert title!='CHECK ENTERED VALUES',rows
 return viewer(title,lines,graph)
builtins.input=read;c.view=view;c.wait_key=lambda:'right'
with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
assert not list(pending)
assert any('P(EVENT)=0.3077'in row for row in pages),pages
assert 'EVENT==7 OR HEARTS'in pages,pages
assert 'MATCHES=16'in pages,pages
assert not c.topic_modules()
print('CARDS_HOME_UNION_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,
                           capture_output=True,text=True,timeout=20)
        self.assertEqual(run.returncode,0,run.stdout[-2500:]+run.stderr)

    def test_os_lists_cancel_and_answer_back_release_modules(self):
        code=r'''
import builtins,contextlib,io,sys,types
import STAT1,STCORE as c
ti=types.ModuleType('ti_system')
ti.recall_list=lambda number:[1,2,3]if number=='1'else[4,5,6]
sys.modules['ti_system']=ti
cases=[
 (['15','10','','.05','2','','0','0','0'],False),
 (['15','10','','.05','2','','2','L1','','2','L2','0','0','0'],False),
 (['15','10','','.05','2','','1','2','1','3','','1','5','1','3','0','0'],True)]
for answers,back in cases:
 pending=iter(answers);pages=[]
 def read(prompt=''):
  try:return next(pending)
  except StopIteration:raise AssertionError(prompt)
 def view(title,lines,graph=None):
  assert title!='CHECK ENTERED VALUES',list(lines)
  pages.append(title)
  return 'back'if back else None
 builtins.input=read;c.view=view
 with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
 assert not list(pending)
 assert not c.topic_modules()and c._call_depth==0
 assert ('ONE-WAY ANOVA: ANSWER'in pages)==('L1'in answers or back)
print('ANOVA_LISTS_CANCEL_BACK_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,
                           capture_output=True,text=True,timeout=20)
        self.assertEqual(run.returncode,0,run.stdout[-2500:]+run.stderr)

    def test_f_graph_regions_marks_and_back(self):
        from test_graph_expansion import Plot
        import STGANOV
        r=am.calculate([(statistics.mean(x),statistics.stdev(x),len(x))for x in ACT],.05)
        args=(r['ts'],2,20,.05,r['p'],r['critical'])
        high=max(1,1.6*r['critical'],1.15*r['ts'])
        for key,cutoff in [('1',r['critical']),('2',r['ts'])]:
            plot=Plot()
            with patch.dict(sys.modules,ti_plotlib=plot), \
                 patch.object(c,'menu',return_value=key):
                self.assertEqual(STGANOV.choose(*args),'next')
            lines,labels=plot.frames[0]
            blue=[coords for color,coords in lines if color==(0,100,210)]
            self.assertTrue(blue)
            self.assertTrue(all((coords[0]-26)*high/280>=cutoff-1e-10 for coords in blue))
            for value,color in [(r['critical'],(210,45,45)),(r['ts'],(0,135,55))]:
                self.assertTrue(any(rgb==color and math.isclose(coords[0],26+280*value/high)
                                    for rgb,coords in lines))
            self.assertTrue(any('df=(2,20)'in str(label)for label in labels))
            self.assertTrue(any(('alpha='if key=='1'else'p-VALUE=')in str(label)for label in labels))
        with patch.object(c,'menu',return_value='0'):
            self.assertEqual(STGANOV.choose(*args),'back')

if __name__=='__main__':unittest.main()
