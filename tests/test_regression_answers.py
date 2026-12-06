"""Exam-facing answers, original/refit comparison, and preserved worked maths."""
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

import STCORE as c
import STREG
import STREGANS as answers
import STEVWORK as work
from STDPAIRW import dice_pair
from STDMWORK import dice_count

ROOT=Path(__file__).resolve().parent.parent

class ExamAnswers(unittest.TestCase):
    def test_compact_answers_and_contextual_interpretations(self):
        r=STREG.fit([(1,8),(2,6),(3,4),(4,2)])
        title,rows=answers.summary(r,.05)
        self.assertEqual(title,'REGRESSION: ANSWERS')
        self.assertLessEqual(len(rows),8)
        self.assertTrue(any('SIGNIFICANT LINEAR CORRELATION: YES'in s for s in rows))
        self.assertIn('r=-1',rows)
        self.assertIn('r* (CRITICAL r)=0.95',rows)
        self.assertIn('|r|=1 >= r*=0.95',rows)
        self.assertFalse(any('CRITICAL |r|'in s for s in rows))
        self.assertFalse(any('Sxx'in s or'PAIR 'in s or'df='in s for s in rows))
        with patch.object(c,'menu',return_value='1'):
            title,rows=answers.interpretation(r,'Temperature (F)','Plant growth (cm)')
        self.assertEqual(title,'SLOPE: ANSWER')
        self.assertIn('decreases by 2',' '.join(rows))
        self.assertIn('Temperature (F)',' '.join(rows))
        self.assertIn('Plant growth (cm)',' '.join(rows))
        with patch.object(c,'menu',return_value='2'):
            title,rows=answers.interpretation(r,'Temperature (F)','Plant growth (cm)')
        self.assertIn('100% of the variation in Plant growth (cm)',' '.join(rows))
        for points,word in [([(1,2),(2,4),(3,6)],'increases by 2'),
                            ([(1,3),(2,3),(3,3)],'does not change')]:
            with patch.object(c,'menu',return_value='1'):
                self.assertIn(word,' '.join(answers.interpretation(STREG.fit(points),'x','y')[1]))

    def test_original_mean_prediction_refit_restore_and_optional_work(self):
        code=r'''
import builtins,contextlib,io,sys
import STAT1,STCORE as c
pairs=[(.68,.71),(.89,.81),(.95,.96),(.25,.95),(.65,.75),(.89,.83),(.99,.52),(.91,.92),(.84,.90)]
data=['1','9']+[str(v)for pair in pairs for v in pair]+['Homework score','Final grade','.05']
pending=iter(['16','1']+data+[
 '3','.85','5','1','5','2','7','4,7','8','3','.85','6','9','3','.85',
 '7','0','0','0','0'])
pages=[];viewer=c.view;c.wait_key=lambda:'right'
def read(prompt=''):
 try:return next(pending)
 except StopIteration:raise AssertionError(prompt)
def view(title,rows,graph=None):
 assert title!='CHECK ENTERED VALUES',list(rows)
 if title in ('REGRESSION: ANSWERS','PREDICTION / RESIDUAL','SLOPE: ANSWER','r^2: ANSWER','ORIGINAL / REFIT'):
  assert not any(n in c.topic_modules()for n in ('STREGANS','STREGED','STREGPR','STTCRIT','STREGWK')),c.topic_modules()
 pages.append((title,list(rows)))
 return viewer(title,rows,graph)
builtins.input=read;c.view=view
with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
assert not list(pending)
assert not c.topic_modules()and not c._call_depth
summaries=[rows for title,rows in pages if title=='REGRESSION: ANSWERS']
assert len(summaries)==3 and [rows[0]for rows in summaries]==['n=9','n=7','n=9']
assert 'SIGNIFICANT LINEAR CORRELATION: NO'in summaries[0]
assert 'SIGNIFICANT LINEAR CORRELATION: YES'in summaries[1]
predictions=[rows for title,rows in pages if title=='PREDICTION / RESIDUAL']
assert predictions[0][0]=='PREDICTED y=0.81666667',predictions
assert predictions[1][0]=='PREDICTED y=0.85318072',predictions
assert predictions[2][0]==predictions[0][0]
assert 'METHOD: MEAN y'in predictions[0]
assert 'METHOD: REGRESSION LINE'in predictions[1]
titles=[title for title,rows in pages]
assert titles[0]=='REGRESSION: ANSWERS'
assert titles.count('REGRESSION WORK / RESULTS')==1
assert titles.index('REGRESSION WORK / RESULTS')>titles.index('ORIGINAL / REFIT')
work=next(rows for title,rows in pages if title=='REGRESSION WORK / RESULTS')
assert any('Sxx=SUM'in row for row in work)
assert any('PAIR 7:'in row for row in work)
print('EXAM_ANSWER_REFIT_RESTORE_PASS')
'''
        r=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
        self.assertEqual(r.returncode,0,r.stdout[-3000:]+r.stderr)

    def test_best_prediction_and_fitted_prediction_remain_distinct(self):
        import STREGPR
        points=[(1,1),(2,5),(3,2),(4,4)]
        r=STREG.fit(points)
        with patch('builtins.input',return_value='2'):
            title,rows=STREGPR.show(r,points,'score',False,True,True)
        self.assertIn('METHOD: MEAN y',rows)
        with patch('builtins.input',return_value='10'):
            title,rows=STREGPR.show(r,points,'score',False,True,True)
        self.assertIn('ANSWER=DNE',rows)
        with patch('builtins.input',return_value='10'):
            title,rows=STREGPR.show(r,points,'score',False,True,False)
        self.assertTrue(any('EXTRAPOLATION'in row for row in rows))

    def test_card_union_intersection_complement_and_dice_substitutions(self):
        import STEXPER1
        deck=list(range(52));weights=[(1,1)]*52
        for query,expected in [('7 OR HEARTS','P=4/52+13/52-1/52'),
                               ('KING AND HEARTS','P=1/52=1/52'),
                               ('NOT HEARTS','P=1-13/52=(52-13)/52')]:
            indices=STEXPER1.experiment_indices(deck,'cards',query)
            rows=work.events(deck,weights,'cards',query,indices)
            self.assertIn(expected,rows)
        rows=work.events(deck,weights,'cards','7 OR HEARTS',STEXPER1.experiment_indices(deck,'cards','7 OR HEARTS'))
        self.assertIn('P=16/52=4/13',rows)
        first=('sum','=',7);second=('first','=',6)
        rows=dice_pair(first,second,'OR')
        self.assertIn('P=6/36+6/36-1/36',rows)
        self.assertIn('P=11/36=11/36',rows)
        self.assertIn('P=1/36=1/36',dice_pair(first,second,'AND'))
        self.assertIn('P=6/36=1/6',dice_pair(first,None,'AND'))
        self.assertIn('P=1-(5/6)^3',dice_count(3,'5',0,91))
        self.assertIn('P=(1/5)/(1/2)=2/5',work.events([('1',1),('2',2)],[(1,5),(3,10)],'spinner','=1',[0]))

if __name__=='__main__':unittest.main()
