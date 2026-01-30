#features-9 total_holdings
from typing import List, Optional, Dict

HOLDING_LIMIT = 20


def count_total_holdings(
    current_tickers: List[str],
    proposed_ticker: Optional[str] = None
) -> Dict:
    """
    Counts unique stock holdings and flags only if holdings exceed 20.
    """

    current_unique = set(current_tickers)
    current_count = len(current_unique)

    projected_unique = set(current_unique)
    if proposed_ticker:
        projected_unique.add(proposed_ticker)

    projected_count = len(projected_unique)

    response = {
        "current": {
            "count": current_count,
            "flag": False
        },
        "projected": {
            "count": projected_count,
            "flag": projected_count > HOLDING_LIMIT
        }
    }

    if projected_count > HOLDING_LIMIT:
        response["projected"]["message"] = (
            "Adding this stock increases your holdings beyond 20, "
            "which may make your portfolio harder to manage."
        )

    return response