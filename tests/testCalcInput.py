import unittest
from unittest.mock import patch
import io
import sys
from utils import Calc

class TestCalcInput(unittest.TestCase):
    def setUp(self):
        self.calc = Calc()

    @patch('builtins.input')
    def test_get_inputs_value_error_message(self, mock_input):
        mock_input.side_effect = ["abc", "10", "5"]
        
        captured_output = io.StringIO()
        sys.stdout = captured_output

        try:
            self.calc.get_inputs()
            
            output = captured_output.getvalue()
            
            self.assertIn("Erreur : Vous devez saisir des nombres entiers !", output)
            
        finally:
            sys.stdout = sys.__stdout__

if __name__ == '__main__':
    unittest.main()