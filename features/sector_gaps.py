# Feature 5: Sector Gaps

from typing import Dict, List

# Phase 1 constants (easy to tweak later)
GAP_THRESHOLD = 10.0

MAJOR_INDIAN_SECTORS = [
    "IT",
    "Finance",
    "FMCG",
    "Pharma",
    "Auto",
    "Energy",
    "Metals",
    "Realty",
    "Healthcare",
    "Consumer Durables"
]

EXCLUDED_SECTORS = {
    "Utilities"
}


def identify_sector_gaps(
    sector_allocation: Dict[str, float]
) -> Dict[str, List[Dict[str, float]]]:
    """
    Identify underweight sectors (<10%) based on current allocation.
    Returns sectors that are either missing (0%) or underweight (<10%).
    """

    gaps = []

    for sector in MAJOR_INDIAN_SECTORS:
        if sector in EXCLUDED_SECTORS:
            continue

        allocation = sector_allocation.get(sector, 0.0)

        if allocation < GAP_THRESHOLD:
            gaps.append({
                "sector": sector,
                "allocation_percent": round(allocation, 2)
            })

    # Sort by smallest exposure first
    gaps.sort(key=lambda x: x["allocation_percent"])

    return {
        "sector_gaps": gaps
    }