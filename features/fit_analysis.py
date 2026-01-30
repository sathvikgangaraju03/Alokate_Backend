#Feature-6: Fit Analysis.
from typing import Dict, List

CONCENTRATION_LIMIT = 35.0
NEUTRAL_CHANGE_THRESHOLD = 2.0


def analyze_fit(
    current_allocation: Dict[str, float],
    projected_allocation: Dict[str, float],
    sector_gaps: List[str],
    new_stock_sector: str
) -> Dict:
    """
    Analyzes how well a new stock fits into the portfolio.
    
    Returns actionable advice with specific sector suggestions from identified gaps.
    """
    changes = {}

    for sector, new_pct in projected_allocation.items():
        old_pct = current_allocation.get(sector, 0.0)
        changes[sector] = round(new_pct - old_pct, 2)

    # Get top 3 suggested sectors from gaps
    suggested_sectors = sector_gaps[:3] if sector_gaps else []

    # Rule: Adds Risk
    for sector, change in changes.items():
        if (
            projected_allocation[sector] > CONCENTRATION_LIMIT
            and change > 0
        ):
            reason = (
                f"Adding this stock increases {sector} sector concentration "
                f"to {projected_allocation[sector]:.2f}%, which may increase portfolio risk."
            )
            
            # Add actionable suggestion if we have gaps
            if suggested_sectors:
                reason += f" Consider stocks in underweight sectors instead: {', '.join(suggested_sectors)}."
            
            return {
                "verdict": "Adds Risk",
                "reason": reason,
                "suggested_sectors": suggested_sectors
            }

    # Rule: Fits Well
    if new_stock_sector in sector_gaps:
        return {
            "verdict": "Fits Well",
            "reason": (
                f"This stock adds exposure to the underrepresented {new_stock_sector} sector, "
                "improving portfolio balance."
            ),
            "suggested_sectors": []  # No suggestions needed when fit is good
        }

    # Rule: Neutral
    significant_changes = [
        abs(change) for change in changes.values()
        if abs(change) >= NEUTRAL_CHANGE_THRESHOLD
    ]

    if not significant_changes:
        reason = "This addition does not significantly change your sector allocation."
        
        # Still provide suggestions if there are gaps
        if suggested_sectors:
            reason += f" For better diversification, consider: {', '.join(suggested_sectors)}."
        
        return {
            "verdict": "Neutral",
            "reason": reason,
            "suggested_sectors": suggested_sectors
        }

    # Default fallback
    return {
        "verdict": "Neutral",
        "reason": "The portfolio impact is mixed and does not materially improve or worsen balance.",
        "suggested_sectors": suggested_sectors
    }