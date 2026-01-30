# Feature 3: Concentration Risk

from typing import Dict


def assess_risk(percent: float) -> Dict[str, str]:
    """
    Returns risk level and explanation based on sector percentage.
    """
    if percent > 40:
        return {
            "risk": "High Risk",
            "reason": (
                "Too much of your portfolio depends on one sector. "
                "If this sector performs poorly, your overall portfolio can drop sharply."
            )
        }
    elif 30 <= percent <= 40:
        return {
            "risk": "Moderate Risk",
            "reason": (
                "This sector has a large share of your portfolio. "
                "Diversification could reduce potential downside."
            )
        }
    else:
        return {
            "risk": "Low Risk",
            "reason": "This sector is well-balanced within your portfolio."
        }


def analyze_concentration_risk(
    current_allocation: Dict[str, float],
    projected_allocation: Dict[str, float]
) -> Dict[str, Dict]:
    """
    Compares current and projected sector allocations and flags concentration risk.
    """

    result = {}

    for sector, projected_pct in projected_allocation.items():
        risk_info = assess_risk(projected_pct)

        # Only surface Moderate / High risks (Phase-1 clarity rule)
        if risk_info["risk"] != "Low Risk":
            result[sector] = {
                "current_pct": round(current_allocation.get(sector, 0), 2),
                "projected_pct": round(projected_pct, 2),
                "risk": risk_info["risk"],
                "reason": risk_info["reason"]
            }

    return result