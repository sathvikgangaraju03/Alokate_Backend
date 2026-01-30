#feature-7 impact summary
from typing import Dict, List

# Clear threshold: Changes >= 3% are considered significant
# This means if a sector moves from 20% to 23% (or 20% to 17%), it's significant
SIGNIFICANT_CHANGE_THRESHOLD = 3.0

# Show top 3 sector changes
MAX_CHANGES = 3


def generate_impact_summary(
    current_allocation: Dict[str, float],
    projected_allocation: Dict[str, float]
) -> Dict[str, any]:
    """
    Generates a summary of how the new stock impacts sector allocation.
    
    A change is considered "significant" if the absolute change is >= 3.0%.
    For example:
    - IT: 20% → 25% = +5% change (significant)
    - Finance: 30% → 31% = +1% change (not significant)
    - Pharma: 15% → 13% = -2% change (not significant)
    """
    changes = []

    for sector, projected_pct in projected_allocation.items():
        current_pct = current_allocation.get(sector, 0.0)
        delta = round(projected_pct - current_pct, 2)

        if delta == 0:
            continue

        is_significant = abs(delta) >= SIGNIFICANT_CHANGE_THRESHOLD

        changes.append({
            "sector": sector,
            "direction": "up" if delta > 0 else "down",
            "absolute_change": delta,
            "from": round(current_pct, 2),
            "to": round(projected_pct, 2),
            "significant": is_significant
        })

    # Sort by magnitude of change
    changes.sort(key=lambda x: abs(x["absolute_change"]), reverse=True)

    return {
        "impact_summary": changes[:MAX_CHANGES],
        "threshold_note": f"Changes >= {SIGNIFICANT_CHANGE_THRESHOLD}% are marked as significant"
    }