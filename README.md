# Crypto Price Tracker

> Real-time cryptocurrency prices in your terminal — powered by **CoinGecko's free API**. No API key needed.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![CoinGecko](https://img.shields.io/badge/CoinGecko_API-8DC63F?style=flat)

---

## Preview

```
  Crypto Prices (USD) — 2026-04-20 20:15:32
  #    Coin              Price         1h        24h         7d       Market Cap
  ────────────────────────────────────────────────────────────────────────────────
   1   Bitcoin        67,432.00   ▲  0.12%  ▲  2.34%  ▲  5.67%  1,323,456,000,000
   2   Ethereum        3,521.80   ▼  0.08%  ▲  1.12%  ▲  3.21%    422,891,000,000
   3   BNB               598.40   ▲  0.21%  ▼  0.45%  ▲  2.10%     89,345,000,000
```

---

## Install & Run

```bash
git clone https://github.com/Manzi-ol/crypto-tracker
cd crypto-tracker
pip install -r requirements.txt

python tracker.py                         # Top 10 coins
python tracker.py --coins bitcoin,solana  # Specific coins
python tracker.py --watch --interval 30  # Refresh every 30s
python tracker.py --save                 # Save to CSV
```

---

## Features

- Live prices for any CoinGecko-listed coin
- 1h / 24h / 7d percentage change with up/down arrows
- Market cap display
- `--watch` mode — auto-refresh at any interval
- `--save` flag — appends prices to a daily CSV file
- No API key required

---

## Tech Stack

- **requests** — CoinGecko API
- Standard library only (no other deps)

---

*Part of [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol) · Project #19*

## Install

```bash
pip install manzi-crypto-tracker
crypto-tracker --help
```

Prebuilt wheels and sdists are attached to every GitHub Release. `publish.yml` ships the package to PyPI via Trusted Publishing (no API token).
