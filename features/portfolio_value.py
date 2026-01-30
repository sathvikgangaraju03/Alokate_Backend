#feature-8 portfolio value
from typing import List, Dict, Optional
from datetime import datetime
import math


def calculate_portfolio_value(
    holdings: List[Dict],
    live_prices: Dict[str, float],
    price_timestamp: str,
    proposed_stock: Optional[Dict] = None
) -> Dict:
    """
    Calculates current and projected portfolio value using LIVE MARKET PRICES.
    Also shows total invested amount and gains/losses.
    
    Uses current market prices (live_prices), not buy_price.
    Users want to know what their portfolio is worth TODAY, not what they paid for it.
    """

    current_market_value = 0.0
    total_invested = 0.0
    missing_prices = []
    used_buy_price_fallback = []

    for holding in holdings:
        ticker = holding["ticker"]
        quantity = holding["quantity"]
        buy_price = holding.get("buy_price", 0)
        
        # Track how much was invested
        total_invested += quantity * buy_price

        # Try to use live market price first
        if ticker in live_prices and live_prices[ticker] is not None:
            # Use CURRENT MARKET PRICE (what it's worth today)
            current_market_value += live_prices[ticker] * quantity
        else:
            # Fallback to buy_price only if live price unavailable
            missing_prices.append(ticker)
            if buy_price > 0:
                current_market_value += buy_price * quantity
                used_buy_price_fallback.append(ticker)
            else:
                raise ValueError(f"Live price missing for {ticker} and no buy_price available")

    projected_market_value = current_market_value
    projected_invested = total_invested

    if proposed_stock:
        ticker = proposed_stock["ticker"]
        quantity = proposed_stock["quantity"]
        buy_price = proposed_stock.get("buy_price", 0)
        
        # Track additional investment
        projected_invested += quantity * buy_price

        # For new stock, use live price or buy_price
        if ticker in live_prices and live_prices[ticker] is not None:
            projected_market_value += live_prices[ticker] * quantity
        elif buy_price > 0:
            projected_market_value += buy_price * quantity
            used_buy_price_fallback.append(ticker)
        else:
            raise ValueError(f"Live price missing for proposed stock {ticker} and no buy_price available")

    # Calculate gains/losses
    current_gain_loss = current_market_value - total_invested
    current_gain_loss_pct = (current_gain_loss / total_invested * 100) if total_invested > 0 else 0
    
    projected_gain_loss = projected_market_value - projected_invested
    projected_gain_loss_pct = (projected_gain_loss / projected_invested * 100) if projected_invested > 0 else 0

    result = {
        "current_value": round(current_market_value, 2),
        "current_invested": round(total_invested, 2),
        "current_gain_loss": round(current_gain_loss, 2),
        "current_gain_loss_pct": round(current_gain_loss_pct, 2),
        "projected_value": round(projected_market_value, 2),
        "projected_invested": round(projected_invested, 2),
        "projected_gain_loss": round(projected_gain_loss, 2),
        "projected_gain_loss_pct": round(projected_gain_loss_pct, 2),
        "price_timestamp": price_timestamp
    }
    
    # Add warnings if fallbacks were used
    if used_buy_price_fallback:
        result["warning"] = f"Using buy_price as fallback for: {', '.join(set(used_buy_price_fallback))}"
    
    return result