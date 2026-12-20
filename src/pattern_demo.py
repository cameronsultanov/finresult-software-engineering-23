from decimal import Decimal
from typing import Protocol


class MetricStrategy(Protocol):
    def compute(self, revenue, cost):
        ...


class ProfitStrategy:
    def compute(self, revenue, cost):
        return revenue - cost


class MarginStrategy:
    def compute(self, revenue, cost):
        if revenue == 0:
            return None
        return (revenue - cost) / revenue


class AnalysisService:
    def __init__(self, strategy: MetricStrategy):
        self.strategy = strategy

    def analyse(self, revenue, cost):
        return self.strategy.compute(
            Decimal(str(revenue)), Decimal(str(cost)))


if __name__ == '__main__':
    service = AnalysisService(ProfitStrategy())
    print('Profit:', service.analyse(100, 70))
    service.strategy = MarginStrategy()
    print('Margin:', service.analyse(100, 70))
    print('Zero revenue:', service.analyse(0, 10))
    assert service.analyse(100, 70) == Decimal('.3')
    assert service.analyse(0, 10) is None
