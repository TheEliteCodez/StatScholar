import STAT1
import unittest
from test_expansion import flow
import STCIMEAN
import STTDIST


class CriticalInputs(unittest.TestCase):
    def test_home_critical_routes_release_confidence_menu_before_calculation(self):
        from pathlib import Path
        import subprocess,sys
        code=r'''
import builtins,contextlib,io,sys
import STAT1,STCORE as c
original=c.call;seen=[]
def guarded(module,function,*args):
 if module=='STCRTIN' and function=='critical_session':
  assert 'STCIMEAN' not in sys.modules,'Critical calculation retained the confidence menu'
  seen.append(args[0])
 return original(module,function,*args)
c.call=guarded;c.wait_key=lambda:'right'
for inputs,value in [(['14','1','.95','1','9','0','0'],'2.262157'),(['13','1','.95','0','0'],'1.959964'),(['8','4','1','.95','1','9','0','0','0'],'2.262157'),(['1','9','1','.95','0','0','0'],'1.959964')]:
 pending=iter(inputs);builtins.input=lambda prompt='':next(pending)
 with contextlib.redirect_stdout(io.StringIO()) as output:STAT1.main()
 assert not list(pending) and value in output.getvalue()
 assert not c.topic_modules() and not c._call_depth
assert seen==['t','z','t','z'],seen
print('LIGHTWEIGHT_CRITICAL_ROUTES_PASS')
'''
        run=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parent.parent,capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout[-2000:]+run.stderr)
        self.assertIn('LIGHTWEIGHT_CRITICAL_ROUTES_PASS',run.stdout)

    def test_estimate_and_se_produce_margin_interval_and_work(self):
        output,_=flow(STAT1.main,['13','1','95%','1','100','3','0'])
        for text in ('POINT ESTIMATE=100.000000','MARGIN OF ERROR E=5.879892',
                     'E=abs(CRITICAL)*SE','ENDS=(94.120108, 105.879892)',
                     'LEFT=(1+C)/2'):
            self.assertIn(text,output)

    def test_interval_endpoints_produce_midpoint_margin_and_se(self):
        output,_=flow(STAT1.main,['13','1','95%','3','.12','.20','0'])
        for text in ('POINT ESTIMATE=0.160000','MARGIN OF ERROR E=0.040000',
                     'STANDARD ERROR=0.020409','POINT ESTIMATE=(LOW+HIGH)/2',
                     'E=(HIGH-LOW)/2'):
            self.assertIn(text,output)

    def test_given_estimate_and_margin_recover_se(self):
        output,_=flow(STAT1.main,['13','1','95%','2','.6','.05','0'])
        self.assertIn('STANDARD ERROR=0.025511',output)
        self.assertIn('ENDS=(0.550000, 0.650000)',output)

    def test_one_sided_uses_bound_instead_of_two_sided_interval(self):
        output,_=flow(STAT1.main,['13','5','95%','2','1','100','3','0'])
        self.assertIn('LOWER ONE-SIDED BOUND',output)
        self.assertIn('BOUND=95.065439',output)
        self.assertNotIn('ENDS=(',output)

    def test_equivalent_inputs_give_same_z_and_t(self):
        methods=[['1','95%'],['2','.05'],['3','.025'],['4','.975'],
                 ['5','.975','2'],['6','.475','2']]
        for home,expected,df in [('13','1.959964',[]),('14','2.262157',['1','9'])]:
            for method in methods:
                with self.subTest(home=home,method=method):
                    output,_=flow(STAT1.main,[home]+method+df+['0','0'])
                    self.assertIn(expected,output)
                    self.assertIn('AREA TO LEFT=0.975000',output)

    def test_lower_cutoffs_are_signed_and_use_left_tail(self):
        for method in (['4','.025'],['5','97.5%','1'],['6','.475','1']):
            output,_=flow(STAT1.main,['13']+method+['0','0'])
            self.assertIn('SIGNED CRITICAL CUTOFF=-1.959964',output)
            self.assertIn('AREA TO LEFT=0.025000',output)

    def test_sample_size_and_direct_df_agree(self):
        for df in (['1','9'],['2','10']):
            output,_=flow(STAT1.main,['14','1','95%']+df+['0','0'])
            self.assertIn('df=9.0000',output)
            self.assertIn('CRITICAL VALUES=+/-2.262157',output)

    def test_fractional_df_is_supported(self):
        output,_=flow(STAT1.main,['14','4','.5','1','8.5','0','0'])
        self.assertIn('df=8.5000',output)
        self.assertIn('SIGNED CRITICAL CUTOFF=0.000000',output)

    def test_shading_matches_requested_area(self):
        from unittest.mock import patch
        import STGLINES
        for method,shade in [(['1','95%'],'3'),
                             (['2','.05'],'outside'),
                             (['3','.025'],'2'),
                             (['4','.025'],'1'),
                             (['6','.475','1'],'3')]:
            with patch.object(STGLINES,'attach',wraps=STGLINES.attach) as attach:
                output,_=flow(STAT1.main,['13']+method+['0','0'])
            graph=next(call.args[3] for call in attach.call_args_list if call.args[1]=='STGCPLOT')
            self.assertEqual(graph[3],shade)
            self.assertIn('CV=',output)
            self.assertNotIn('SHADE ',output)

    def test_existing_t_distribution_menu_opens_other_input_methods(self):
        output,_=flow(STTDIST.t_menu,['4','2','5%','2','10','0','0'])
        self.assertIn('CRITICAL VALUES=+/-2.262157',output)

    def test_sample_size_df_rule_is_labeled_for_one_sample_or_pairs(self):
        output,_=flow(STAT1.main,['14','1','95%','2','10','0','0'])
        self.assertIn('ONE-SAMPLE / PAIRED: ENTER n',output)

    def test_one_sided_95_percent_differs_from_two_sided(self):
        output,_=flow(STAT1.main,['13','5','95%','2','0','0'])
        self.assertIn('SIGNED CRITICAL CUTOFF=1.644854',output)
        self.assertIn('ONE-SIDED alpha=0.050000',output)
