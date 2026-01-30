import sys
import os

# Add project root (Alokate/) to Python path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ROOT_DIR)

from backend.orchestrator import run_portfolio_analysis


if __name__ == "__main__":
    sample_portfolio = [
        {"ticker": "TCS.NS", "quantity": 10, "buy_price": 3200},
        {"ticker": "HDFCBANK.NS", "quantity": 5, "buy_price": 1500},
        {"ticker": "SUNPHARMA.NS", "quantity": 8, "buy_price": 1000},
    ]

    proposed_stock = {
        "ticker": "INFY.NS",
        "investment": 10000
    }

    result = run_portfolio_analysis(
        portfolio=sample_portfolio,
        new_stock=proposed_stock
    )

    print("\n=== FINAL ANALYSIS OUTPUT ===")
    for key, value in result.items():
        print(f"\n{key.upper()}:")
        print(value)