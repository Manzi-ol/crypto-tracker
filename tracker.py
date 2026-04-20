"""
crypto-tracker — Real-time cryptocurrency price tracker using
                 CoinGecko's free public API (no key required).

Usage:
    python tracker.py                          # default top-10 coins
    python tracker.py --coins bitcoin,ethereum,solana
    python tracker.py --watch --interval 30   # refresh every 30 seconds
    python tracker.py --save                  # save prices to CSV
"""

import argparse
import csv
import os
import time
from datetime import datetime

import requests

API_BASE = "https://api.coingecko.com/api/v3"
DEFAULT_COINS = "bitcoin,ethereum,binancecoin,solana,ripple,cardano,dogecoin,polkadot,litecoin,chainlink"


def fetch_prices(coin_ids: str, currency: str = "usd") -> list[dict]:
    resp = requests.get(
        f"{API_BASE}/coins/markets",
        params={
            "vs_currency": currency,
            "ids": coin_ids,
            "order": "market_cap_desc",
            "sparkline": False,
            "price_change_percentage": "1h,24h,7d",
        },
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()


def format_change(pct: float | None) -> str:
    if pct is None:
        return "   N/A"
    arrow = "▲" if pct >= 0 else "▼"
    return f"{arrow} {abs(pct):>5.2f}%"


def display(coins: list[dict], currency: str = "USD"):
    print(f"\n  Crypto Prices ({currency.upper()}) — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  {'#':<4} {'Coin':<14} {'Price':>14} {'1h':>10} {'24h':>10} {'7d':>10} {'Market Cap':>16}")
    print("  " + "-" * 82)
    for i, c in enumerate(coins, 1):
        price = f"{c['current_price']:,.4f}" if c['current_price'] < 1 else f"{c['current_price']:,.2f}"
        mcap = f"{c['market_cap']:,.0f}" if c.get('market_cap') else "N/A"
        h1   = format_change(c.get("price_change_percentage_1h_in_currency"))
        h24  = format_change(c.get("price_change_percentage_24h_in_currency"))
        d7   = format_change(c.get("price_change_percentage_7d_in_currency"))
        print(f"  {i:<4} {c['name']:<14} {price:>14} {h1:>10} {h24:>10} {d7:>10} {mcap:>16}")
    print()


def save_to_csv(coins: list[dict], currency: str = "usd"):
    os.makedirs("data", exist_ok=True)
    path = f"data/prices_{datetime.now().strftime('%Y%m%d')}.csv"
    file_exists = os.path.isfile(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "name", "symbol", "price", "change_24h", "market_cap"])
        if not file_exists:
            writer.writeheader()
        ts = datetime.now().isoformat()
        for c in coins:
            writer.writerow({
                "timestamp": ts,
                "name": c["name"],
                "symbol": c["symbol"].upper(),
                "price": c["current_price"],
                "change_24h": c.get("price_change_percentage_24h_in_currency", ""),
                "market_cap": c.get("market_cap", ""),
            })
    print(f"  Saved to {path}")


def main():
    parser = argparse.ArgumentParser(description="Crypto Price Tracker (CoinGecko)")
    parser.add_argument("--coins",    default=DEFAULT_COINS, help="Comma-separated CoinGecko IDs")
    parser.add_argument("--currency", default="usd",         help="Fiat currency (default: usd)")
    parser.add_argument("--watch",    action="store_true",   help="Refresh continuously")
    parser.add_argument("--interval", type=int, default=60,  help="Refresh interval in seconds")
    parser.add_argument("--save",     action="store_true",   help="Save prices to CSV")
    args = parser.parse_args()

    while True:
        try:
            coins = fetch_prices(args.coins, args.currency)
            display(coins, args.currency)
            if args.save:
                save_to_csv(coins, args.currency)
            if not args.watch:
                break
            print(f"  Refreshing in {args.interval}s …  (Ctrl+C to quit)")
            time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\n  Stopped.")
            break
        except requests.RequestException as e:
            print(f"  API error: {e}")
            break


if __name__ == "__main__":
    main()
