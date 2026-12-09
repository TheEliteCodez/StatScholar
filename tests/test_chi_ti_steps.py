import unittest
from unittest.mock import patch

import STCORE as c
import STCHIM as math
import STCHISH as display


class ChiAnswerPages(unittest.TestCase):
    def test_gof_preserves_cell_work_and_final_conclusion_without_walkthrough(self):
        data=(False, 'dice', 'PASS', .05, 3, [10,20,30], [10,20,30],
              0, 1, 1, math.critical(.05,1), 1, None, None)
        pages=[]
        with patch.object(c,'ON_TI',False),patch.object(c,'menu',side_effect=['7','6','0']),patch.object(c,'view',side_effect=lambda title,lines:pages.append((title,list(lines)))):
            display.show(data)
        self.assertEqual([title for title,rows in pages],
                         ['CHI GOF ANSWER','CHI-SQUARE: SHOW WORK','CHI-SQUARE: CONCLUSION'])
        self.assertIn('df=3-1-1=1',pages[1][1])
        for k,count in enumerate((10,20,30)):
            self.assertIn('CATEGORY %d: O=%g; E=60*(%g)=%g; (O-E)^2/E=(%g-%g)^2/%g=0'%
                          (k+1,count,count/60,count,count,count,count),pages[1][1])
        self.assertIn('FAIL TO REJECT H0',pages[0][1])
        self.assertIn('NOT SUFFICIENT EVIDENCE',' '.join(pages[2][1]))

    def test_independence_retains_matrix_orientation_and_expected_calculations(self):
        observed=[35,62,20,21,65,33]
        expected,ts,df,rt,ct=math.independence([observed[:3],observed[3:]])
        data=(True, '', 'PASS', .05, 3, observed, expected,ts,df,
              math.survival(ts,df),math.critical(.05,df),0,rt,ct)
        pages=[]
        with patch.object(c,'ON_TI',False),patch.object(c,'menu',side_effect=['7','6','0']),patch.object(c,'view',side_effect=lambda title,lines:pages.append(list(lines))):
            display.show(data)
        for i,value in enumerate(observed):
            row=next(line for line in pages[1] if line.startswith('R%d C%d:'%(i//3+1,i%3+1)))
            self.assertIn('O=%g'%value,row)
            self.assertIn('E=%g*%g/%g=%g'%(rt[i//3],ct[i%3],sum(observed),expected[i]),row)
        self.assertAlmostEqual(sum(expected),sum(observed))

    def test_back_from_answer_skips_work_and_conclusion(self):
        data=(False,'','PASS',.05,2,[20,20],[20,20],0,1,1,3.841459,0,None,None)
        for action in ('back','exit'):
            with patch.object(c,'view',return_value=action) as view:
                display.show(data)
            self.assertEqual(view.call_count,1)


if __name__=='__main__':unittest.main()
