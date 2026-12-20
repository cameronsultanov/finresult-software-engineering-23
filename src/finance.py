from decimal import Decimal


def calculate(revenue, cost, tax_rate):
    revenue = Decimal(str(revenue))
    cost = Decimal(str(cost))
    tax_rate = Decimal(str(tax_rate))
    if not all(x.is_finite() for x in (revenue, cost, tax_rate)):
        raise ValueError('finite numbers required')
    if revenue < 0:
        raise ValueError('negative revenue')
    if cost < 0:
        raise ValueError('negative cost')
    if not 0 <= tax_rate <= 1:
        raise ValueError('tax rate outside [0,1]')
    profit = revenue - cost
    tax = max(profit, Decimal(0)) * tax_rate
    net = profit - tax
    margin = None if revenue == 0 else net / revenue
    return {'profit': profit, 'tax': tax, 'net': net, 'margin': margin}


class ProfitStrategy:
    def compute(self, revenue, cost):
        return revenue - cost


class MarginStrategy:
    def compute(self, revenue, cost):
        return None if revenue == 0 else (revenue - cost) / revenue


class AnalysisService:
    def __init__(self, strategy):
        self.strategy = strategy

    def analyse(self, revenue, cost):
        return self.strategy.compute(Decimal(str(revenue)), Decimal(str(cost)))


class ReportService:
    def __init__(self, repository):
        self.repository = repository

    def build(self, period):
        row = self.repository.load(period)
        return calculate(row['revenue'], row['cost'], row['tax_rate'])


def validate_amount(value):
    amount = Decimal(str(value))
    if not amount.is_finite():
        return 'non-finite'
    if amount < 0:
        return 'negative'
    if amount > Decimal('1000000000000'):
        return 'too-large'
    if amount.as_tuple().exponent < -2:
        return 'precision'
    return 'valid'
