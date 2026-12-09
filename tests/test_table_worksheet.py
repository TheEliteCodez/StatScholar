import contextlib
import io
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
import STCORE as c
import STTBANS as q

ROOT=Path(__file__).resolve().parent.parent
CELLS=[[35,62,20],[21,65,33]]
W=(0,0,'Walkers (W)',117)
N=(0,1,'Non-walkers (N)',119)
H=(1,2,'High (H)',53)

class TableWorksheet(unittest.TestCase):
    def test_answers_formulas_and_first_screen(self):
        cases=[(H,None,'1','P(H)=0.225','FRACTION=53/236','53/236'),
               (H,W,'2','P(H U W)=0.636','FRACTION=75/118','(53+117-20)/236'),
               (H,W,'4','P(H|W)=0.171','FRACTION=20/117','(20/236)/(117/236)'),
               (H,N,'4','P(H|N)=0.277','FRACTION=33/119','(33/236)/(119/236)')]
        for a,b,kind,value,fraction,sub in cases:
            lines=q.answer(CELLS,a,b,kind,('D',3))
            first=list(c.wrapped_lines(lines))[:8]
            self.assertEqual(first[0],value)
            for text in (fraction,):
                self.assertTrue(any(text in row for row in first),(text,first))
            self.assertIn('TARGET: High (H)',first)
            self.assertIn(sub,lines)
            self.assertTrue(any('n=236; H=53' in row for row in lines))
            if kind=='4':self.assertIn('GIVEN GROUP: '+b[2],first)
        lines=q.answer(CELLS,H,W,'4',('D',3))
        self.assertIn('GIVEN GROUP: Walkers (W). USE ITS COUNT AS THE DENOMINATOR.',lines)

    def test_partition_overlap_zero_group_and_rounding(self):
        self.assertEqual(q.counts(CELLS,W,N),0)
        self.assertEqual(q.counts(CELLS,W,W),117)
        self.assertEqual(q.counts(CELLS,H,W),20)
        self.assertEqual(q.counts(CELLS,W,H),20)
        self.assertEqual(q.answer(CELLS,W,N,'2',('D',3))[0],'P(W U N)=1.000')
        self.assertEqual(q.answer(CELLS,H,H,'3',('D',3))[0],'P(A & B)=0.225')
        self.assertEqual(q.answer(CELLS,H,None,'5',('D',3))[0],'P(NOT H)=0.775')
        zero=(0,1,'Empty',0)
        self.assertEqual(q.answer([[2,3],[0,0]],(1,0,'Column',2),zero,'4',('D',3))[0],'P(A|B)=UNDEFINED')
        self.assertEqual(q.answer([[1,99],[0,0]],(1,0,'Rare',1),None,'1',('S',3))[0],'P(A)=0.0100')

    def test_table_summary_and_format_switch_keep_exact_fractions(self):
        import STTBANS
        import STVRES
        pages=[]
        with patch.object(c,'view',side_effect=lambda title,lines:pages.append(list(lines))):
            STTBANS.table(['Walkers','Non-walkers'],['Low','Moderate','High'],CELLS)
        first=list(c.wrapped_lines(pages[0]))[:8]
        for row in ('TOTAL n=236','R1: 35,62,20; TOTAL=117','R2: 21,65,33; TOTAL=119','COL TOTALS: 56,127,53'):
            self.assertIn(row,first)
        pages=[]
        with patch.object(c,'view',side_effect=lambda title,lines:pages.append(list(lines))),patch.object(c,'menu',side_effect=['3','6','1']),patch.object(c,'read_size',return_value=3):
            STVRES.results('ROUNDING',[('P',(1,100))],default_places=('S',3))
        self.assertEqual([rows[0] for rows in pages],['P=0.0100','P=1/100','P=0.0100'])

    def test_notation_does_not_corrupt_words_or_ambiguous_symbols(self):
        self.assertEqual(q.notation('FRACTION; A AND B; P(A|B)','H','W'),'FRACTION; H AND W; P(H|W)')
        self.assertEqual(q.event_symbol('High (H)','A'),'H')
        self.assertEqual(q.event_symbol('High blood pressure','A'),'A')
        self.assertEqual(q.answer(CELLS,H,H,'4',('D',3))[0],'P(A|B)=1.000')

    def test_actual_home_reuse_cleanup_and_chi_first_screen(self):
        code=r'''
import builtins,contextlib,io
import STAT1,STCORE as c
c.wait_key=lambda:'right'
pages=[];prompts=[];viewer=c.view
def view(title,lines):
 rows=list(lines);pages.append((title,rows,list(c.wrapped_lines(rows))[:8]))
 return viewer(title,rows)
c.view=view
answers=['3','8','2','3','W','N','L','M','H','35','62','20','21','65','33',
 '1','1','5','2','5','1','4','5','1','4','5','2','0',
 '2','WALKING STATUS','BLOOD PRESSURE LEVEL','1','.05',
 '6','0','1','1','5','0','3','4','2','3','1','1','5','0','0','0','0']
for repeat in range(2):
 pending=iter(answers)
 def read(prompt=''):
  prompts.append(prompt);return next(pending)
 builtins.input=read
 with contextlib.redirect_stdout(io.StringIO()):STAT1.main()
 assert not list(pending)
 assert not c.topic_modules() and c._call_depth==0
prob=[rows[0] for title,rows,first in pages if title=='TABLE PROBABILITY ANSWER']
assert prob==['P(H)=0.225','P(H U W)=0.636','P(H|W)=0.171','P(H|N)=0.277','P(H)=0.225','P(H)=0.225']*2,prob
chi=[(rows,first) for title,rows,first in pages if title=='CHI INDEPENDENCE ANSWER']
assert len(chi)==2
for rows,first in chi:
 text=' '.join(first)
 for token in ('6.7430805','0.034336709','df=2; alpha=0.05','REJECT H0','n=236','MIN E=26.2754','EXPECTED >=5: PASS'):assert token in text,(token,first)
final=[rows for title,rows,first in pages if title=='CHI-SQUARE: CONCLUSION']
assert len(final)==2 and all('WALKING STATUS AND BLOOD PRESSURE LEVEL ARE ASSOCIATED' in ' '.join(rows) for rows in final)
assert prompts.count('ROW COUNT (NO TOTAL): ')==2
assert prompts.count('W / H: ')==2
print('TABLE_WORKSHEET_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout[-2000:]+run.stderr)
        self.assertIn('TABLE_WORKSHEET_PASS',run.stdout)

if __name__=='__main__':unittest.main()
