"""Demo tools for architectures (no external APIs)."""


def get_stock_price(symbol: str) -> str:
    return f"The current price of {symbol.upper()} is $172.35."


def mock_headline_search(query: str) -> str:
    return (
        "HEADLINE: AAPL beats earnings expectations; guidance cautious for next quarter "
        f"(mock result for: {query})"
    )


def mock_revenue(symbol: str) -> str:
    prices = {"AAPL": "94.9B", "MSFT": "62.0B"}
    return f"{symbol.upper()} latest quarter revenue: {prices.get(symbol.upper(), 'unknown')}"


def query_graph_hops(source: str, target: str) -> str:
    if source == "CompanyA" and target == "CompanyC":
        return "PATH: CompanyA -ACQUIRED-> CompanyB -ACQUIRED-> CompanyC (2 hops)"
    return "PATH: not found"
