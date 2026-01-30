import yfinance as yf
from datetime import datetime

def get_live_prices(tickers: list[str]) -> dict:
    """
    Fetch live prices for given tickers.
    Returns None for failed fetches, which should be handled by caller.
    """
    prices = {}
    timestamp = datetime.utcnow().isoformat()

    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period="1d")
            
            if not hist.empty and "Close" in hist.columns:
                price = hist["Close"].iloc[-1]
                prices[ticker] = float(price)
            else:
                # Try 5 day history as fallback
                hist = stock.history(period="5d")
                if not hist.empty and "Close" in hist.columns:
                    price = hist["Close"].iloc[-1]
                    prices[ticker] = float(price)
                else:
                    print(f"Warning: Could not fetch price for {ticker}")
                    prices[ticker] = None
        except Exception as e:
            print(f"Error fetching price for {ticker}: {e}")
            prices[ticker] = None

    return {
        "prices": prices,
        "timestamp": timestamp
    }