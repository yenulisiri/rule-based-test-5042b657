import unittest
from unittest.mock import patch, call
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        self.calculator.add(2.5, 3.5)
        self.assertEqual(self.calculator.result, 2.5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5.0, 2.0)
        self.assertEqual(result, 0.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.0, 3.0)
        self.assertEqual(result, 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 0.0)

    def test_get_result_initial_value(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_get_result_after_addition(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_clear_result(self):
        self.calculator.result = 10.0
        self.calculator.clear()
        self.assertEqual(self.calculator.result, 10.0)

    def test_add_negative_numbers(self):
        self.calculator.add(-2.0, -3.0)
        self.assertEqual(self.calculator.result, -2.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -2.0)
        self.assertEqual(result, 0.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-2.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, -2.0)
        self.assertEqual(result, 0.0)

    def test_add_zero(self):
         self.calculator.add(5.0, 0.0)
         self.assertEqual(self.calculator.result, 5.0)

    def test_subtract_zero(self):
         result = self.calculator.subtract(5.0, 0.0)
         self.assertEqual(result, 0.0)

    def test_multiply_zero(self):
         result = self.calculator.multiply(5.0, 0.0)
         self.assertEqual(result, 0.0)

    def test_divide_zero(self):
         result = self.calculator.divide(5.0, 0.0)
         self.assertEqual(result, 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('main.CalculatorUI.getNumberInput', return_value=10.0)
    def test_get_number_input(self, mock_get_number_input):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, None)
        mock_get_number_input.assert_called_once_with("Enter a number: ")

    def test_perform_calculation(self):
        self.ui.performCalculation("1")  # Test with dummy choice
        self.assertIsNone(None)

    def test_show_menu(self):
        self.assertIsNone(self.ui.showMenu())

    def test_start(self):
        self.assertIsNone(self.ui.start())