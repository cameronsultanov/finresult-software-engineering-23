import unittest
from decimal import Decimal


def original_margin(revenue, cost):
    return (revenue - cost) / revenue


class BugReproduction(unittest.TestCase):
    def test_zero_revenue(self):
        self.assertIsNone(original_margin(Decimal(0), Decimal(0)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
