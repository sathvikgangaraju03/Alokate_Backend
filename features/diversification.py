#Feature-4: Diversification Analysis
from typing import Dict, List, Optional

# Improved diversification thresholds
HIGHLY_CONCENTRATED_MAX = 5
UNDER_DIVERSIFIED_MAX = 14
WELL_DIVERSIFIED_MAX = 20


def analyze_diversification(
    current_holdings: List[Dict],
    proposed_stock: Optional[Dict] = None
) -> Dict:
    """
    Analyzes portfolio diversification based on number of holdings.
    
    Thresholds:
    - 1-5 stocks: Highly concentrated (significant risk)
    - 6-14 stocks: Under-diversified (consider adding more)
    - 15-20 stocks: Well-diversified (optimal range)
    - 20+ stocks: Over-diversified (diminishing returns)
    """
    
    current_count = len(current_holdings)
    projected_count = current_count + (1 if proposed_stock else 0)
    
    def get_status_and_message(count: int) -> tuple:
        """Returns (status, message) based on stock count."""
        if count <= HIGHLY_CONCENTRATED_MAX:
            return (
                "Highly Concentrated",
                f"Your portfolio has only {count} stock{'s' if count > 1 else ''}. "
                "This creates significant risk - a single stock's poor performance can heavily impact your portfolio. "
                "Consider diversifying across 10-15 stocks."
            )
        elif count <= UNDER_DIVERSIFIED_MAX:
            return (
                "Under-diversified",
                f"Your portfolio has {count} stocks. "
                "Adding more stocks (aim for 15-20) can help reduce concentration risk and smooth out returns."
            )
        elif count <= WELL_DIVERSIFIED_MAX:
            return (
                "Well-diversified",
                f"Your portfolio has {count} stocks, which is a healthy level of diversification. "
                "This balances risk reduction with manageability."
            )
        else:
            return (
                "Over-diversified",
                f"Your portfolio has {count} stocks, which may be excessive. "
                "Too many holdings can dilute returns and make portfolio management difficult. "
                "Consider consolidating to 15-20 high-conviction positions."
            )
    
    current_status, current_message = get_status_and_message(current_count)
    projected_status, projected_message = get_status_and_message(projected_count)
    
    return {
        "current": {
            "count": current_count,
            "status": current_status,
            "message": current_message
        },
        "projected": {
            "count": projected_count,
            "status": projected_status,
            "message": projected_message
        }
    }