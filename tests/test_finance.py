import unittest
from decimal import Decimal
from src.finance import calculate, validate_amount, AnalysisService, ProfitStrategy, MarginStrategy, ReportService


class RepositoryStub:
    def load(self, period):
        if period != '2026-01':
            raise KeyError(period)
        return dict(revenue=100, cost=70, tax_rate='0.15')


class FinanceTests(unittest.TestCase):
    def test_profit(self):
        self.assertEqual(calculate(100, 70, '.15')['net'], Decimal('25.50'))

    def test_loss(self):
        result = calculate(100, 120, '.15')
        self.assertEqual(result['tax'], 0)
        self.assertEqual(result['net'], -20)

    def test_zero_revenue(self):
        self.assertIsNone(calculate(0, 0, '.15')['margin'])

    def test_negative_revenue(self):
        with self.assertRaises(ValueError):
            calculate(-1, 0, 0)

    def test_negative_cost(self):
        with self.assertRaises(ValueError):
            calculate(0, -1, 0)

    def test_rate_boundaries(self):
        self.assertEqual(calculate(100, 0, 0)['net'], 100)
        self.assertEqual(calculate(100, 0, 1)['net'], 0)
        for rate in ['-.01', '1.01']:
            with self.assertRaises(ValueError):
                calculate(100, 0, rate)

    def test_nonfinite(self):
        for value in ['NaN', 'Infinity', '-Infinity']:
            with self.assertRaises(ValueError):
                calculate(value, 0, 0)

    def test_decimal_accuracy(self):
        self.assertEqual(calculate('.30', '.10', 0)['net'], Decimal('.20'))

    def test_amount_paths(self):
        for value, expected in [('NaN','non-finite'), ('-.01','negative'),
                                ('1000000000000.01','too-large'),
                                ('0.001','precision'), ('0','valid')]:
            self.assertEqual(validate_amount(value), expected)

    def test_amount_boundaries(self):
        for value in ['0', '.01', '999999999999.99', '1000000000000']:
            self.assertEqual(validate_amount(value), 'valid')

    def test_strategy(self):
        self.assertEqual(AnalysisService(ProfitStrategy()).analyse(100,70), 30)
        self.assertEqual(AnalysisService(MarginStrategy()).analyse(100,70), Decimal('.3'))

    def test_repository_stub(self):
        self.assertEqual(ReportService(RepositoryStub()).build('2026-01')['net'], Decimal('25.50'))

    def test_missing_period(self):
        with self.assertRaises(KeyError):
            ReportService(RepositoryStub()).build('2027-01')


if __name__ == '__main__':
    unittest.main(verbosity=2)
