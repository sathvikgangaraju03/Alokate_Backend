#Feature-1: Current Allocation.
from typing import List, Dict, Any

PERCENT_TOLERANCE = 1.0  # Increased from 0.01 to 1.0 to handle rounding errors

class AllocationError(Exception):
    pass

def calculate_current_allocation(
    portfolio: List[Dict[str, Any]],
    sector_map: Dict[str, str],
    prices=None
) -> Dict[str, Any]:
    if not portfolio:
        raise AllocationError("Portfolio is empty")

    sector_values: Dict[str, float] = {}
    total_invested_value = 0.0

    for h in portfolio:
        ticker = str(h.get("ticker", "")).upper()
        quantity = h.get("quantity")
        buy_price = h.get("buy_price")

        if not ticker or quantity is None or buy_price is None:
            raise AllocationError(f"Missing fields for holding: {h}")

        if quantity <= 0 or buy_price <= 0:
            raise AllocationError(f"Invalid quantity/buy_price for {ticker}")

        # Try exact match first, then try without exchange suffix (.NS, .BO, etc.)
        base_ticker = ticker.split('.')[0]  # Remove .NS, .BO, etc.
        
        if ticker in sector_map:
            sector = sector_map[ticker]
        elif base_ticker in sector_map:
            sector = sector_map[base_ticker]
        else:
            raise AllocationError(f"Sector not found for ticker {ticker} (also tried {base_ticker})")

        stock_value = float(quantity) * float(buy_price)

        sector_values[sector] = sector_values.get(sector, 0.0) + stock_value
        total_invested_value += stock_value

    if total_invested_value <= 0:
        raise AllocationError("Total invested value must be greater than zero")

    allocation = []
    for sector, value in sector_values.items():
        percent = round((value / total_invested_value) * 100, 2)
        allocation.append({"sector": sector, "percent": percent})

    # Calculate sum and normalize to exactly 100%
    percent_sum = sum(a["percent"] for a in allocation)
    
    # Normalize percentages to sum to exactly 100%
    if percent_sum > 0 and len(allocation) > 0:
        # Recalculate percentages to ensure they sum to 100%
        for a in allocation:
            a["percent"] = round((a["percent"] / percent_sum) * 100, 2)
        
        # After rounding, check if sum is exactly 100, if not adjust largest sector
        new_sum = sum(a["percent"] for a in allocation)
        if new_sum != 100.0:
            allocation.sort(key=lambda x: x["percent"], reverse=True)
            allocation[0]["percent"] = round(allocation[0]["percent"] + (100.0 - new_sum), 2)

    allocation.sort(key=lambda x: x["percent"], reverse=True)

    return {
        "total_invested_value": round(total_invested_value, 2),
        "allocation": allocation,
    }