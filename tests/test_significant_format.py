import unittest
import STAFMT as fmt

class SignificantFormat(unittest.TestCase):
    def test_significant_digits_keep_zeros_without_alternate_format_flag(self):
        for value,places,expected in [
            (1,3,'1.00'),(-1,2,'-1.0'),(0,3,'0.00'),(-0.0,2,'-0.0'),
            (.01,3,'0.0100'),(-.001,2,'-0.0010'),(.00001,3,'1.00e-05'),
            (1000,3,'1.00e+03'),(999.9,3,'1.00e+03'),(123,3,'123.'),
            (12.3456,4,'12.35'),(1.23,2,'1.2')]:
            with self.subTest(value=value,places=places):
                self.assertEqual(fmt.significant(value,places),expected)

    def test_answer_formatter_preserves_exact_inputs_and_special_values(self):
        self.assertEqual(fmt._answer_text((1,4),'S',3),'0.250')
        self.assertEqual(fmt._answer_text('DNE','S',3),'DNE')
        self.assertEqual(fmt.significant(float('inf'),3),'inf')
        self.assertEqual(fmt.significant(float('-inf'),3),'-inf')
        self.assertEqual(fmt.significant(float('nan'),3),'nan')
