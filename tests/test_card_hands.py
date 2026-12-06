"""Card-hand overlaps and ordered draws checked against enumeration and counting."""
import itertools
import math
from pathlib import Path
import subprocess
import sys
import unittest

import STCARDM as solver
from STCARDW import Work

ROOT=Path(__file__).resolve().parent.parent
DECK=list(itertools.product('SHDC',range(1,14)))

def groups(predicates):
    counts={}
    for card in DECK:
        mask=sum(1<<i for i,p in enumerate(predicates)if p(card))
        counts[mask]=counts.get(mask,0)+1
    return list(counts.items())

class CardHands(unittest.TestCase):
    def test_numeric_card_predicates_without_per_card_module_dispatch(self):
        import operator
        from unittest.mock import patch
        import STCORE as c
        from STEVPAR import experiment_indices
        deck=list(range(52))
        for symbol,compare in [('=',operator.eq),('!=',operator.ne),
                ('<',operator.lt),('<=',operator.le),('>',operator.gt),('>=',operator.ge)]:
            for cutoff,text in [(7,'7'),(3.5,'7/2')]:
                expected=[i for i in deck if compare(i%13+1,cutoff)]
                with patch.object(c,'event_match',side_effect=AssertionError('per-card lazy import')):
                    self.assertEqual(experiment_indices(deck,'cards',symbol+text),expected)
        self.assertEqual(len(experiment_indices(deck,'cards','=7 OR HEARTS')),16)

    def test_five_card_hand_with_overlaps_and_distinct_additional_seven(self):
        predicates=[lambda c:c[0]=='H',lambda c:c[0]=='S',lambda c:c[1]==7]
        g=groups(predicates)
        expected=math.comb(12,3)*12*2+math.comb(12,2)*12*24+math.comb(12,3)*24
        self.assertEqual(expected,29568)
        self.assertEqual(solver.hand(5,g,[(3,3),(1,1),(1,1)]),(expected,math.comb(52,5)))
        self.assertEqual(solver.hand(5,g,[(3,3),(1,1),(1,1)],True),(4147200,52**5))
        expected_at_least=math.comb(13,3)*13*26-math.comb(12,3)*12*24
        self.assertEqual(solver.hand(5,g,[(3,3),(1,1),(1,5)])[0],expected_at_least)
        g=groups(predicates[:2]+[lambda c:c[1]==7 and c[0]not in 'HS'])
        self.assertEqual(solver.hand(5,g,[(3,3),(1,1),(1,1)])[0],math.comb(13,3)*13*2)

    def test_hand_counts_against_brute_force(self):
        predicates=[lambda c:c[0]=='H',lambda c:c[1]==7]
        g=groups(predicates)
        for replaced in (False,True):
            hands=itertools.product(DECK,repeat=3)if replaced else itertools.combinations(DECK,3)
            expected=0
            for hand in hands:
                h=sum(c[0]=='H'for c in hand);seven=sum(c[1]==7 for c in hand)
                expected+=h>=2 and seven==1
            self.assertEqual(solver.hand(3,g,[(2,3),(1,1)],replaced)[0],expected)
        self.assertEqual(solver.hand(5,g,[(4,3),(0,5)])[0],0)
        self.assertEqual(solver.hand(5,[(0,52)],[]),(math.comb(52,5),math.comb(52,5)))

    def test_sequences_and_worked_category_sums(self):
        predicates=[lambda c:c[0]=='H',lambda c:c[1]==7]
        for replaced in (False,True):
            g=groups(predicates)
            expected=52 if replaced else 51
            self.assertEqual(solver.sequence(2,g,replaced),(expected,52**2 if replaced else 52*51))
        for predicates,expected in [([lambda c:c[0]=='H']*3,13*12*11),
                ([lambda c:c[0]=='H',lambda c:c[0]=='S',lambda c:c[0]=='D'],13**3)]:
            self.assertEqual(solver.sequence(3,groups(predicates))[0],expected)
        g=groups([lambda c:c[0]=='H',lambda c:c[0]=='S',lambda c:c[1]==7])
        for replaced in (False,True):
            limits=[(3,3),(1,1),(1,1)]
            result=solver.hand(5,g,limits,replaced)
            w=Work((False,5,replaced,['HEARTS','SPADES','7'],limits,g),result)
            self.assertEqual(sum(value for terms,value in w.hands(0,5,[0,0,0],[],1)),result[0])
            self.assertEqual(len(list(w)),len(w))
        g=groups([lambda c:c[0]=='H',lambda c:c[1]==7,lambda c:c[0]=='S'])
        result=solver.sequence(3,g)
        w=Work((True,3,False,['H','7','S'],[],g),result)
        self.assertEqual(sum(value for factors,value in w.paths(0,[size for mask,size in g],[],1)),result[0])

    def test_real_hand_sequence_and_show_work_menus(self):
        code=r'''
import builtins,contextlib,io
import STAT1,STCORE as c
c.wait_key=lambda:'right'
dispatch=c.call
def staged(module,function,*args):
 if module=='STEVPAR':
  assert 'STEVWORK'not in c.topic_modules(), 'parser must be unloaded before work rendering'
 return dispatch(module,function,*args)
c.call=staged
cases=[
 (['3','1','9','1','5','3', '1','4','1','1','3', '1','4','4','1','1',
   '1','1','1','7','1','1', '5','0','0','0','0'],
  ['FAVORABLE=29568','TOTAL=2598960','C(12,3)','A CARD MAY MATCH MULTIPLE CONDITIONS']),
 (['3','1','10','1','2', '1','4','1', '1','1','1','7', '5','0','0','0','0'],
  ['FAVORABLE=51','FAVORABLE=13*4-1=51','TOTAL=52*51*...*(52-2+1)=2652'])]
for inputs,expected in cases:
 pending=iter(inputs);logical=[];viewer=c.view
 def view(title,rows,graph=None):
  logical.extend(list(rows))
  return viewer(title,rows,graph)
 c.view=view
 def read(prompt=''):
  try:return next(pending)
  except StopIteration:raise AssertionError(prompt)
 builtins.input=read
 with contextlib.redirect_stdout(io.StringIO())as output:STAT1.main()
 text=output.getvalue()+'\n'+'\n'.join(logical)
 assert 'CHECK ENTERED VALUES'not in text,text[-2000:]
 text=' '.join(text.split())
 for value in expected:assert value in text,(value,text[-6000:])
 assert not list(pending)
 assert not c.topic_modules()and c._call_depth==0
 c.view=viewer
print('CARD_HAND_SEQUENCE_WORK_PASS')
'''
        r=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True,timeout=30)
        self.assertEqual(r.returncode,0,r.stdout[-3000:]+r.stderr)

if __name__=='__main__':unittest.main()
