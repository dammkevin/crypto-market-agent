"""Preview the daily recap offline with fictional USD prices."""
from config import WATCHLIST

# Each pair contains the price 24 hours ago and the latest price.
SAMPLE = {
    "BTC": (90000, 91800),
    "ETH": (3000, 2970),
    "HYPE": (30, 31.5),
    "ZEC": (250, 245),
    "PUMP": (0.003, 0.003045),
}


def format_quote(symbol, prices):
    if not prices:
        return f"{symbol:<6}Unavailable"
    previous, current = prices
    if previous is None or previous <= 0 or current is None or current < 0:
        return f"{symbol:<6}Unavailable"
    price = f"${current:,.2f}" if current >= 1 else f"${current:.8f}"
    change = (current / previous - 1) * 100
    return f"{symbol:<6}{price:>14}  {change:+7.2f}%"


def report(quotes):
    lines = ["DEMO | Fictional prices", "Coin       Price USD       24h"]
    for symbol in WATCHLIST:
        lines.append(format_quote(symbol, quotes.get(symbol)))
    return "\n".join(lines)


if __name__ == "__main__":
    print(report(SAMPLE))
