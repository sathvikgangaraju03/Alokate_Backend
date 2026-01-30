from services.price_service import get_live_prices
from services.sector_loader import load_sector_map
SECTOR_CSV_PATH = "data/sector_map.csv"
from features.current_allocation import calculate_current_allocation
from features.projected_allocation import calculate_projected_allocation
from features.concentration_risk import analyze_concentration_risk
from features.diversification import analyze_diversification
from features.sector_gaps import identify_sector_gaps
from features.fit_analysis import analyze_fit
from features.impact_summary import generate_impact_summary
from features.portfolio_value import calculate_portfolio_value
from features.total_holdings import count_total_holdings


def run_portfolio_analysis(portfolio, new_stock=None):
    # 1. Load sector data
    sector_map = load_sector_map(SECTOR_CSV_PATH)

    # 2. Collect tickers
    tickers = [p["ticker"] for p in portfolio]
    if new_stock:
        tickers.append(new_stock["ticker"])

    # 3. Fetch prices
    price_data = get_live_prices(list(set(tickers)))

    # 4. Current allocation
    current_alloc = calculate_current_allocation(
        portfolio=portfolio,
        sector_map=sector_map,
        prices=price_data["prices"]
    )

    # 5. Projected allocation - only if new_stock is provided
    projected_alloc = None
    new_stock_holding = None
    
    if new_stock:
        # Convert new_stock from investment format to holding format
        ticker = new_stock["ticker"]
        investment = new_stock.get("investment", 0)
        
        # Get current price for the new stock
        current_price = price_data["prices"].get(ticker)
        
        if current_price and current_price > 0 and investment > 0:
            # Calculate quantity that can be bought with investment amount
            quantity = investment / current_price
            
            # Create a holding-format version of new_stock
            new_stock_holding = {
                "ticker": ticker,
                "quantity": quantity,
                "buy_price": current_price
            }
            
            projected_alloc = calculate_projected_allocation(
                holdings=portfolio,
                new_stock=new_stock_holding,
                sector_map=sector_map
            )

    # 6. Calculate portfolio value with correct parameters
    portfolio_value = calculate_portfolio_value(
        holdings=portfolio,
        live_prices=price_data["prices"],
        price_timestamp=price_data["timestamp"],
        proposed_stock=new_stock_holding  # Use the converted holding format
    )

    # Extract tickers for total_holdings calculation
    current_tickers = [h["ticker"] for h in portfolio]
    proposed_ticker = new_stock["ticker"] if new_stock else None
    
    result = {
        "current_allocation": current_alloc,
        "portfolio_value": portfolio_value,
        "total_holdings": count_total_holdings(
            current_tickers, proposed_ticker
        )
    }

    # Only add these features if new_stock is provided
    if new_stock and projected_alloc:
        # Convert allocation arrays to dicts for analysis functions
        current_alloc_dict = {
            item["sector"]: item["percent"] 
            for item in current_alloc["allocation"]
        }
        projected_alloc_dict = {
            item["sector"]: item["percent"] 
            for item in projected_alloc["allocation"]
        }
        
        # Get sector gaps using dict format
        sector_gaps_result = identify_sector_gaps(current_alloc_dict)
        sector_gaps_list = sector_gaps_result.get("sector_gaps", [])
        # Extract just the sector names from the gap objects
        sector_gap_names = [gap["sector"] for gap in sector_gaps_list]
        
        # Get the sector of the new stock
        new_stock_ticker = new_stock["ticker"]
        base_ticker = new_stock_ticker.split('.')[0].upper()
        new_stock_sector = sector_map.get(new_stock_ticker) or sector_map.get(base_ticker, "Unknown")
        
        result.update({
            "projected_allocation": projected_alloc,
            "concentration_risk": analyze_concentration_risk(
                current_alloc_dict, projected_alloc_dict
            ),
            "diversification_status": analyze_diversification(
                portfolio, new_stock
            ),
            "sector_gaps": sector_gaps_result,
            "fit_analysis": analyze_fit(
                current_alloc_dict, 
                projected_alloc_dict,
                sector_gap_names,
                new_stock_sector
            ),
            "impact_summary": generate_impact_summary(
                current_alloc_dict, projected_alloc_dict
            )
        })
    else:
        # If no new_stock, still analyze current portfolio
        current_alloc_dict = {
            item["sector"]: item["percent"] 
            for item in current_alloc["allocation"]
        }
        result.update({
            "sector_gaps": identify_sector_gaps(current_alloc_dict)
        })

    return result