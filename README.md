# Christmas Day Bitcoin Call — Scenario-Weighted BTC Forecast

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![owner](https://img.shields.io/badge/owner-Rahulboss7788-green)](https://github.com/Rahulboss7788)

Entry for the make.fun bounty **"Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"**
(`u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`).

## Angle

Scenario-weighted forecast: three explicit paths to Christmas Day 2026 —
base (50%), bull (25%) and bear (25%) — each with its own price, weighted
into one headline call of **$52,500**, with a range of $44,000–$62,000 and
55% confidence. The case is anchored on two verified facts: the flow
shock (US spot ETFs lost $1.8bn in the week to 4 Dec 2026, IBIT $1.54bn
of it, after $6.2bn left in November) and fixed post-halving supply
(April 2024 halving: 3.125 BTC per block, ~450 new BTC a day, 20.12m of
21m mined). The Fed decision on 9 Dec 2026 and November CPI on 10 Dec
are the named near-term catalysts; the call names what would prove it
wrong (another $1bn+ weekly ETF outflow, or BTC breaking $40,000).

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes the authored outlook text to `/output/entry.txt` (1–800
characters, UTF-8).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
