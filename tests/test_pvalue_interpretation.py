"""Written p-value meaning across hypothesis result families."""
import unittest
from unittest.mock import patch

import STCORE as c


class PValueInterpretation(unittest.TestCase):
    def assert_meaning(self,rows,percent):
        text=' '.join(rows)
        self.assertIn('IF H0 WERE TRUE',text)
        self.assertIn(percent+'%',text)
        return text

    def test_tail_meaning_and_significance_boundary(self):
        for tail,word in [('<','THIS SMALL OR SMALLER'),('>','THIS LARGE OR LARGER'),('!=','THIS FAR FROM ZERO OR FARTHER')]:
            for p,percent,reject in [(0,'0',True),(.01,'1',True),(.05,'5',True),(.2,'20',False),(1,'100',False),(1e-12,'1e-10',True)]:
                with self.subTest(tail=tail,p=p):
                    rows=c.p_words(p,.05,tail)
                    text=self.assert_meaning(rows,percent)
                    self.assertIn(word,text)
                    self.assertIn('alpha=0.05',text)
                    self.assertIn('REJECT H0'if reject else'FAIL TO REJECT H0',rows[1])
                    self.assertEqual('NOT STATISTICALLY SIGNIFICANT'in rows[1],not reject)

    def test_chi_anova_and_conclusion_pages(self):
        import STCHRES,STCHEND,STANOVA,STANOVM
        from test_chi_conclusion import payload
        data=payload(p=.01)
        self.assert_meaning(STCHRES.summary(4,1,.05,.01,3.84),'1')
        self.assert_meaning(STCHEND.conclusion(data),'1')
        with patch.object(c,'call',side_effect=lambda module,function,data,prefix,*args:prefix):
            self.assert_meaning(STCHRES.work(data,False),'1')
        groups=[(10,2,8),(15,3,9),(18,2,10)]
        for alpha in (.05,.001):
            result=STANOVM.calculate(groups,alpha)
            rows=STANOVA.summary(('score',['A','B','C'],groups,alpha,result))
            self.assert_meaning(rows,'%.6g'%(100*result['p']))
            self.assertIn('THIS LARGE OR LARGER',' '.join(rows))

    def test_regression_work_and_prediction_keep_iterable_lengths(self):
        import STREG,STREGWK,STREGSUM
        for points in [[(1,2),(2,5),(3,4),(4,8)],[(1,2),(2,2),(3,2)],[(1,2),(2,4),(3,6)]]:
            result=STREG.fit(points)
            rows=STREGWK.RegressionWork(points,result,.05,'x','y')
            actual=list(rows)
            self.assertEqual(len(actual),len(rows))
            if result['p']is None:
                self.assertNotIn('IF H0 WERE TRUE',' '.join(actual))
            else:
                self.assert_meaning(actual,'%.6g'%(100*result['p']))
        data=STREGSUM.prepare(2,1,.8,10,5,1,10)
        rows=STREGSUM.PredictionRows(data,3,2,'points')
        self.assertEqual(len(list(rows)),len(rows))
        self.assert_meaning(list(rows),'%.6g'%(100*data['p']))

    def test_given_pvalue_preserves_exact_fraction_comparison(self):
        import STSTU2
        # These values round to the same float but differ as exact fractions.
        with patch.object(c,'menu',side_effect=['3','0']),patch.object(c,'read_exact',side_effect=[(1,3),(3333333333333333,10000000000000000)]),patch.object(c,'results') as show:
            STSTU2.significance_menu()
        title,answers,rows=show.call_args.args
        self.assertEqual(dict(answers)['STATISTICALLY SIGNIFICANT'],'NO')
        self.assert_meaning(rows,'33.3333')
        self.assertNotIn('REJECT H0',' '.join(rows))


if __name__=='__main__':
    unittest.main()
