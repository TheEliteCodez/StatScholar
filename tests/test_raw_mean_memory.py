import statistics
import unittest
from unittest.mock import patch

import STCORE as c
import STCIMEAN as ci
from test_worked_substitutions import flow


class RawMeanMemory(unittest.TestCase):
    def test_numeric_list_choice_preserves_list(self):
        import types
        import sys
        import STMEANIN
        values=[4,7,13,8]
        original=values[:]
        fake=types.ModuleType('ti_system')
        fake.recall_list=unittest.mock.Mock(return_value=values)
        with patch.dict(sys.modules,{'ti_system':fake}),patch('builtins.input',side_effect=['0','1']),patch.object(c,'heading'):
            mean,sd,n=STMEANIN.read_raw('GROUP 1 MEASUREMENTS')
        fake.recall_list.assert_called_once_with('1')
        self.assertEqual(values,original)
        self.assertEqual(n,4)
        self.assertAlmostEqual(mean,statistics.mean(values))
        self.assertAlmostEqual(sd,statistics.stdev(values))

    def test_interval_avoids_full_descriptive_engine(self):
        original=c.call
        def call(module,function,*args):
            self.assertNotIn(module,('STDMATH','STDMATH1','STPAIRMD'))
            return original(module,function,*args)
        with patch.object(c,'call',side_effect=call):
            text=flow(ci._one_mean,['2','10','63.9','88','64.3','68.4','64.3','68.4','64.3','69','64.3','73.5','95%',''])
        self.assertIn('x-bar=68.8400',text)
        self.assertIn('STANDARD ERROR=2.3478',text)

    def test_list_import_and_large_offset_accuracy(self):
        import types
        import sys
        import STHYPR
        values=[1000000+i/10 for i in range(100)]
        fake=types.ModuleType('ti_system')
        fake.recall_list=lambda name:values if name=='6' else None
        with patch.dict(sys.modules,{'ti_system':fake}),patch('builtins.input',return_value='L6'),patch.object(c,'heading'):
            mean,sd,n=STHYPR.read_raw('MEASUREMENTS')
        self.assertEqual(n,100)
        self.assertAlmostEqual(mean,statistics.mean(values),places=7)
        self.assertAlmostEqual(sd,statistics.stdev(values),places=7)


if __name__=='__main__': unittest.main()
