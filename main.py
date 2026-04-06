import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
from dotenv import load_dotenv
from src.utils import settings
from datetime import datetime
from src.agent import Agent
from src.backtest.backtester import Backtester
from src.models import Portfolio

load_dotenv()

if __name__ == "__main__":

    if settings.mode == "backtest":
        backtester = Backtester(
            primary_interval=settings.primary_interval,
            intervals=settings.signals.intervals,
            tickers=settings.signals.tickers,
            start_date=settings.start_date,
            end_date=settings.end_date,
            initial_capital=settings.initial_cash,
            strategies=settings.signals.strategies,
            show_agent_graph=settings.show_agent_graph,
            show_reasoning=settings.show_reasoning,
            model_name=settings.model.name,
            model_provider=settings.model.provider,
            model_base_url=settings.model.base_url,
        )
        print("Starting backtest...")
        performance_metrics = backtester.run_backtest()
        performance_df = backtester.analyze_performance()

    else:
        portfolio = Portfolio.create_empty(
            tickers=settings.signals.tickers,
            initial_capital=settings.initial_cash,
            initial_margin_requirement=settings.margin_requirement,
        )

        agent = Agent(
            intervals=settings.signals.intervals,
            strategies=settings.signals.strategies,
            show_agent_graph=settings.show_agent_graph,
        )

        result = agent.run(
            primary_interval=settings.primary_interval,

            tickers=settings.signals.tickers,
            end_date=datetime.now(),
            portfolio=portfolio,

            show_reasoning=settings.show_reasoning,

            model_name=settings.model.name,
            model_provider=settings.model.provider,
            model_base_url=settings.model.base_url
        )
        # print(result)
        print(result.get('decisions'))
