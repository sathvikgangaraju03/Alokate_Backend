#Feature-2: Projected Allocation.
from typing import List, Dict, Any
from features.current_allocation import calculate_current_allocation, AllocationError

def calculate_projected_allocation(
    holdings: List[Dict[str, Any]],
    new_stock: Dict[str, Any],
    sector_map: Dict[str, str],
) -> Dict[str, Any]:
    """
    Calculate projected sector allocation after adding new_stock.
    Returns allocation with percent change from current allocation.
    """
    if not new_stock:
        raise AllocationError("New stock data is required")

    #Step 1: Current allocation
    current_result = calculate_current_allocation(holdings, sector_map)
    current_allocation_map = {a["sector"]: a["percent"] for a in current_result["allocation"]}

    #Step 2: Combine holdings + new_stock
    combined_holdings = holdings + [new_stock]

    #Step 3: Calculate new allocation
    projected_result = calculate_current_allocation(combined_holdings, sector_map)
    projected_allocation = []

    for a in projected_result["allocation"]:
        sector = a["sector"]
        new_percent = a["percent"]
        old_percent = current_allocation_map.get(sector, 0.0)
        change = round(new_percent - old_percent, 2)
        projected_allocation.append({
            "sector": sector,
            "percent": new_percent,
            "change": change
        })

    return {
        "total_invested_value": projected_result["total_invested_value"],
        "allocation": projected_allocation
    }