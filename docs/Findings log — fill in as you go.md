# Bar Operations Dashboard — Findings Log

Fill this in as run each query in DBeaver. One line per result is enough.
These numbers go into the README in Session 4.

## Cleaning checks (03)
Run: 2026-12-15
- Row counts: employees 6, menu_items 19, shifts 540, transactions 22775, transaction_items 56826
  - Expected: 6, 19, 540, 22,775, 56,826
- Date range: ___ to ___ 2026-09-01 06:05:00	2026-11-29 20:55:00
  - Expected: 2026-09-01 to 2026-11-29
- Duplicates: ___ transaction_ids, each ___ copies (yes, i put a limit 10 on it, so it only shows the 1st 10 copies)
  - Expected: 112 ids, 2 copies each

- Refunds: ___ rows, total $___
112 -4912.53
  - Expected: 112 rows, -$4,912.53

- Blank tips: card ___, cash ___
cash	4520	2205
card	18255	91
  - Expected: card 91, cash 2,205

- Orphan items: ___
0
  - Expected: 0

- Clean view rows (03b): ___
22439
  - Expected: 22,439

## Q1 — Peak hours / days (04)
- Top hour by revenue: ___ ($___)
- Top day of week by revenue: ___ ($___)
- Does the peak hour move day to day? Yes / No
- One-sentence finding:

## Q2 — Menu mix (05)
- Top category by revenue: ___ ($___)
- Top category by units: ___
- Top item by revenue: ___ ($___)
- Top item by units: ___
- AM top 3: ___, ___, ___
- PM top 3: ___, ___, ___
- One-sentence finding:

## Q3 — Average check (06)
- Avg check AM: $___  PM: $___
- Avg check solo AM: $___  solo PM: $___
- Avg check group of 2 AM: $___  group of 2 PM: $___
- Highest avg-check weekday: ___
- Avg check card: $___  cash: $___
- One-sentence finding:

## Q4 — Tips (07)
- Avg tip % AM: ___%  PM: ___%
- Avg tip % by check band: under $20 ___%, $20–34 ___%, $35–49 ___%, $50+ ___%
- One-sentence finding:

## Q5 — Labour (08)
- Lowest revenue-per-staff hour: ___ at $___
- Highest revenue-per-staff hour: ___ at $___
- One-sentence finding:

## Overall — 3 to 5 findings for the README
1.
2.
3.
4.
5.
