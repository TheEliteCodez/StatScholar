"""Exact binomial results and calculator-cost regression checks."""
from fractions import Fraction
from math import comb
import unittest
from unittest.mock import patch

import STBHELP as binomial
import STBNWK as work
import STCORE as c


class BinomialPerformance(unittest.TestCase):
    def test_all_event_forms_against_independent_exact_sum(self):
        for n in (0,1,8,30):
            for p in ((0,1),(1,1),(1,2),(7,20),(63,100)):
                probabilities=[Fraction(comb(n,k))*Fraction(*p)**k*
                               (1-Fraction(*p))**(n-k) for k in range(n+1)]
                for a in (-1,0,(3,2),n//2,n,n+1):
                    for op in ('=','!=','<','<=','>','>=','[]','()','[)','(]'):
                        event=(op,a,n-1)
                        cutoff=Fraction(*a)if isinstance(a,tuple)else a
                        def matches(k):
                            return {'=':k==cutoff,'!=':k!=cutoff,'<':k<cutoff,
                                    '<=':k<=cutoff,'>':k>cutoff,'>=':k>=cutoff,
                                    '[]':cutoff<=k<=n-1,'()':cutoff<k<n-1,
                                    '[)':cutoff<=k<n-1,'(]':cutoff<k<=n-1}[op]
                        expected=sum((v for k,v in enumerate(probabilities)
                                      if matches(k)),Fraction(0))
                        self.assertEqual(Fraction(*binomial.binomial_exact_event(n,p,event)),
                                         expected,(n,p,event))

    def test_tail_uses_one_complement_term_and_no_per_count_dispatch(self):
        original=binomial.ncr
        with patch.object(c,'event_match',side_effect=AssertionError('Per-count dispatch')), \
             patch.object(binomial,'ncr',wraps=original) as combinations:
            actual=binomial.binomial_exact_event(1000,(1,20),('>=',1,0))
        self.assertEqual(Fraction(*actual),1-Fraction(19,20)**1000)
        self.assertEqual(combinations.call_args_list,[unittest.mock.call(1000,0)])

    def test_small_upper_tail_starts_at_first_included_count(self):
        original=binomial.ncr
        with patch.object(binomial,'ncr',wraps=original) as combinations:
            actual=binomial.binomial_exact_event(1000,(1,2),('>=',999,0))
        self.assertEqual(Fraction(*actual),Fraction(1001,2**1000))
        self.assertEqual(combinations.call_args_list,[unittest.mock.call(1000,999)])

    def test_work_reuses_parameter_text_across_all_rows(self):
        with patch.object(work,'num',wraps=work.num) as formatted:
            rows=work.work(100,(1,20),('<=',90,0),(1,2))
            list(rows)
        self.assertEqual(formatted.call_count,3)


if __name__=='__main__':
    unittest.main()
