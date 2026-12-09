"""Worksheet task access, numerical work and graph presentation regressions."""
import contextlib
import io
import sys
import unittest
from unittest.mock import patch

import STCORE as c


class Presentation(unittest.TestCase):
    def test_native_answer_frame_keeps_title_without_losing_eight_rows(self):
        import STVDISP
        output=io.StringIO()
        with patch.object(c,'HAS_KEYS',True),patch.object(c,'cls'),patch.object(c,'wait_key',return_value='esc'),contextlib.redirect_stdout(output):
            STVDISP.view('EXPECTED CATEGORY COUNTS',[str(i)for i in range(15)],False,0,True)
        lines=output.getvalue().splitlines()
        self.assertEqual(lines[0],'EXPECTED CATEGORY COUNTS')
        self.assertEqual(lines[1:9],[str(i)for i in range(8)])
        self.assertEqual(lines[9],'1-8/15 5WORK <BACK >NEXT')
        self.assertEqual(len(lines),10)  # Plus the native cursor row:11, not12.

    def test_wrapped_menu_page_fits_with_heading_and_input_cursor(self):
        import STVMENU
        items=[('1','LONG CATEGORY NAME FOR GROUP 1'),('2','LONG CATEGORY NAME FOR GROUP 2'),('3','THREE'),('4','FOUR'),('5','FIVE')]
        output=io.StringIO()
        with patch.object(c,'read_choice',return_value='0'),patch.object(c,'cls'),patch.object(c,'HAS_KEYS',True),contextlib.redirect_stdout(output):
            STVMENU.menu('WRAPPED LABELS',items)
        self.assertLessEqual(len(output.getvalue().splitlines()),10)

    def test_survey_model_retains_supplied_proportions_names_and_total(self):
        import STCHI,STCHRES,STCHROW
        inputs=['survey','.05','3','102','304','594','Asian','Other','White','10.2%','30.4%','59.4%']
        stream=io.StringIO()
        with patch.object(c,'menu',side_effect=['1','4','3']),patch('builtins.input',side_effect=inputs),contextlib.redirect_stdout(stream):
            data=STCHI.session(display=False)
        self.assertEqual(data[6],[102,304,594])
        self.assertEqual(data[8],2)
        self.assertEqual(data[11],0)
        self.assertIn('SURVEY SIZE n=1000',stream.getvalue())
        rows=STCHRES.expected_rows(data)
        self.assertIn('Asian: O=102',rows)
        self.assertIn('E=1000*(0.102)=102',rows)
        self.assertTrue(any('Asian: O=102; E=1000*(0.102)=102' in x for x in STCHROW.Rows(data)))

    def test_expected_counts_only_needs_n_and_model(self):
        import STCHI
        seen=[]
        with patch('builtins.input',side_effect=['1000','6','10.2%','8.2%','15.5%','.6%','59.4%','6.1%']),patch.object(c,'results',side_effect=lambda *a,**kw:seen.append(a)),contextlib.redirect_stdout(io.StringIO()):
            STCHI.expected_session()
        self.assertEqual([e for label,e in seen[0][1]],[(102,1),(82,1),(155,1),(6,1),(594,1),(61,1)])
        self.assertIn('CATEGORY 1: E=1000*(0.102)=102',seen[0][2])

    def test_chi_direct_review_and_graphs_do_not_force_a_work_stream(self):
        import STCHISH
        data=(True,'age and recycling','PASS',.05,2,[10,20,30,40],[12,18,28,42],50/63,1,.37299848,3.8414588,0,[30,70],[40,60])
        pages=[]
        with patch.object(c,'view',side_effect=lambda title,rows:pages.append((title,list(rows)))),patch.object(c,'menu',side_effect=['2','1','3','6','7','4','5','0']),patch.object(c,'show_graph')as graphs:
            STCHISH.show(data)
        self.assertEqual([p[0]for p in pages],['CHI INDEPENDENCE ANSWER','CHI-SQUARE: EXPECTED COUNTS','CHI-SQUARE: HYPOTHESES','CHI-SQUARE: TEST STATISTIC','CHI-SQUARE: CONCLUSION','CHI-SQUARE: SHOW WORK'])
        self.assertIn('ROW 1: 12, 18',pages[1][1])
        self.assertEqual(graphs.call_count,2)
        self.assertEqual([a.args[0][2][-1]for a in graphs.call_args_list],['1','2'])

    def test_show_work_shortcut_returns_to_same_scroll_position(self):
        from STGLINES import Chain
        content=Chain(['answer']*30);content.work=['numeric substitution']
        with patch('STVDISP.view',side_effect=[('work',7),None,None])as display:
            c.view('ANSWER',content)
        self.assertEqual(display.call_args_list[1].args[:2],('SHOW WORK',['numeric substitution']))
        self.assertEqual(display.call_args_list[2].args[3],7)

    def test_native_and_text_work_keys(self):
        with patch.object(c,'HAS_KEYS',True),patch.object(c,'KEY_STYLE','scan'),patch.object(c,'read_raw_key',return_value=83):
            self.assertEqual(c.wait_key(),'5')
        with patch.object(c,'HAS_KEYS',False),patch('builtins.input',return_value='5'):
            self.assertEqual(c.wait_key(),'5')

    def test_moment_products_do_not_use_probability_percent_scale(self):
        import STAFMT
        self.assertEqual(STAFMT.answer_rows([('x=2 P',(1,4)),('x=2 xP',(1,2)),('x=2 x^2P',(1,1))],'P',2),['x=2 P=25.00%','x=2 xP=0.50','x=2 x^2P=1.00'])

    def test_usual_work_substitutes_numbers(self):
        import STNOBS
        with patch.object(c,'results')as result:
            STNOBS.observation_report((2,1),(10,1),(2,1))
        work=result.call_args.args[2]
        for line in ('z=(2-10)/2=-4','LOW=10-2*(2)=6','HIGH=10+2*(2)=14','2<6: UNUSUALLY LOW'):
            self.assertIn(line,work)

    def test_saved_observations_outside_three_sd_have_visible_marks(self):
        import STNORM4
        points=[(2,1)]*15+[(18,1)]*15
        with patch.object(c,'view')as view:
            STNORM4.show_axes('MARK VALUES',(10,1),(2,1),points)
        rows=view.call_args.args[1]
        self.assertIn('z: -5 TO -3',rows)
        self.assertIn('z: 3 TO 5',rows)
        self.assertEqual(sum('*'in line for line in rows),2)

    def test_boxplot_conventions_and_legends_preserve_positions(self):
        import STGBOX
        from test_graph_expansion import Plot
        boxes=((((1,2,4,6,20,1,6)),(20,)*5),)
        plot=Plot()
        with patch.dict(sys.modules,ti_plotlib=plot),patch('STGBOX.ink',wraps=STGBOX.__dict__.get('ink',lambda *a:None),create=True):
            # ink is imported within paint; capture through its actual provider.
            with patch('STGPEN.ink')as ink:
                STGBOX.paint(boxes)
        labels=' '.join(str(x)for x in plot.labels)
        self.assertIn('MODIFIED BOXPLOT',labels)
        self.assertIn('RED OUTLIERS A=5; REPEATS OVERLAP',labels)
        self.assertTrue(any('W 1..6 Q1 2 M 4 Q3 6'in call.args[1]for call in ink.call_args_list))
        plot=Plot()
        with patch.dict(sys.modules,ti_plotlib=plot):STGBOX.paint(boxes,False)
        self.assertIn('WHISKERS = MIN AND MAX',str(plot.labels))
        self.assertNotIn('RED DOTS',str(plot.labels))

    def test_f_one_numerator_df_has_visible_correct_right_tail(self):
        import STGANOV
        from test_graph_expansion import Plot
        plot=Plot();cv=3.8888529
        with patch.dict(sys.modules,ti_plotlib=plot),patch.object(c,'call',return_value='next'):
            STGANOV.show(0,1,198,.05,1,cv,'1')
        blue=[coords for color,coords in plot.lines if color==(0,100,210)]
        high=1.6*cv
        self.assertTrue(blue)
        self.assertGreater(max(p[3]-p[1]for p in blue),50)
        self.assertTrue(all((p[0]-26)*high/280>=cv-1e-9 for p in blue))
        self.assertIn('TAIL SCALED / DENSITY CAPPED',str(plot.labels))

    def test_histogram_labels_every_small_class_boundary(self):
        import STGDATA
        from test_graph_expansion import Plot
        plot=Plot()
        with patch.dict(sys.modules,ti_plotlib=plot),patch.object(STGDATA,'wait',return_value='next'),patch.object(STGDATA,'ink')as ink:
            STGDATA.show([(.5,2.5,10),(2.5,4.5,20),(4.5,6.5,10)],'classes')
        for edge in('.5','2.5','4.5','6.5'):
            self.assertTrue(any(float(call.args[1])==float(edge)for call in ink.call_args_list))

    def test_menu_wrapping_preserves_labels_and_reachable_last_choice(self):
        import STVMENU
        items=[(str(i),'LONG CATEGORY NAME FOR GROUP '+str(i))for i in range(1,11)]
        output=io.StringIO()
        with patch.object(c,'read_choice',side_effect=['N','N','N','10']),patch.object(c,'cls'),contextlib.redirect_stdout(output):
            self.assertEqual(STVMENU.menu('CATEGORIES',items),'10')
        self.assertIn('MENU 4 OF 4',output.getvalue())
        self.assertIn('10 LONG CATEGORY NAME FOR',output.getvalue())


if __name__=='__main__':unittest.main()
