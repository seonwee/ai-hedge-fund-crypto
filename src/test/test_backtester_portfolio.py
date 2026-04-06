import unittest
from datetime import datetime

from src.backtest.backtester import Backtester
from src.utils.constants import Interval


class TestBacktesterPortfolioModel(unittest.TestCase):
    def setUp(self):
        self.backtester = Backtester(
            primary_interval=Interval.HOUR_1,
            intervals=[Interval.HOUR_1],
            tickers=["BTCUSDT"],
            start_date=datetime(2024, 1, 1),
            end_date=datetime(2024, 1, 2),
            initial_capital=1000.0,
            initial_margin_requirement=0.5,
            strategies=["my_strategy"],
            show_agent_graph=False,
        )

    def test_buy_and_sell_updates_portfolio(self):
        bought = self.backtester.execute_trade("BTCUSDT", "buy", 1.0, 100.0)
        sold = self.backtester.execute_trade("BTCUSDT", "sell", 0.4, 120.0)

        self.assertEqual(bought, 1.0)
        self.assertEqual(sold, 0.4)
        self.assertAlmostEqual(self.backtester.portfolio.positions["BTCUSDT"].long, 0.6)
        self.assertGreater(self.backtester.portfolio.realized_gains["BTCUSDT"].long, 0.0)

    def test_short_and_cover_updates_margin(self):
        shorted = self.backtester.execute_trade("BTCUSDT", "short", 1.0, 100.0)
        margin_used_after_short = self.backtester.portfolio.margin_used
        covered = self.backtester.execute_trade("BTCUSDT", "cover", 0.5, 90.0)

        self.assertEqual(shorted, 1.0)
        self.assertEqual(covered, 0.5)
        self.assertGreater(margin_used_after_short, self.backtester.portfolio.margin_used)
        self.assertGreaterEqual(self.backtester.portfolio.positions["BTCUSDT"].short, 0.0)


if __name__ == "__main__":
    unittest.main()
