import csv
from typing import Dict

def load_sector_map(csv_path: str) -> Dict[str, str]:
    """
    CSV format:
    ticker,sector
    TCS,IT
    HDFCBANK,Finance
    """
    sector_map: Dict[str, str] = {}
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ticker = row.get("ticker")
            sector = row.get("sector")
            if not ticker or not sector:
                continue
            sector_map[ticker.strip().upper()] = sector.strip()
    return sector_map
# Present we dont use database for sector mapping, so this module is simple.
