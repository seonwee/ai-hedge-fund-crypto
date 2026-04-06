import unittest

from models import Portfolio


class TestPortfolioModel(unittest.TestCase):
    def test_round_trip(self):
        initial = {
            "cash": 1000.0,
            "margin_requirement": 0.5,
            "margin_used": 100.0,
            "positions": {
                "BTCUSDT": {
                    "long": 1.0,
                    "short": 0.0,
                    "long_cost_basis": 50000.0,
                    "short_cost_basis": 0.0,
                    "short_margin_used": 0.0,
                }
            },
            "realized_gains": {
                "BTCUSDT": {
                    "long": 10.0,
                    "short": -2.0,
                }
            },
        }

        model = Portfolio.from_data(initial)
        output = model.to_dict()

        self.assertEqual(output["cash"], 1000.0)
        self.assertEqual(output["positions"]["BTCUSDT"]["long"], 1.0)
        self.assertEqual(output["realized_gains"]["BTCUSDT"]["long"], 10.0)

    def test_create_empty(self):
        portfolio = Portfolio.create_empty(
            tickers=["BTCUSDT", "ETHUSDT"],
            initial_capital=5000.0,
            initial_margin_requirement=0.4,
        )

        self.assertEqual(portfolio.cash, 5000.0)
        self.assertEqual(portfolio.margin_requirement, 0.4)
        self.assertEqual(portfolio.positions["BTCUSDT"].long, 0.0)
        self.assertEqual(portfolio.realized_gains["ETHUSDT"].short, 0.0)


if __name__ == "__main__":
    unittest.main()
