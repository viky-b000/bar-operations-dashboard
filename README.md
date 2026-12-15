# Bar Operations Dashboard

Using POS-style transaction data from a busy airport bar, find when the bar makes money, what sells, and where staffing/timing could improve — then present it as a Power BI dashboard backed by documented SQL.

> **Data note:** All data in this repo is **synthetic**, modeled on a high-volume airport bar. No real employer, customer, or employee data is used. Employee IDs are stand-ins only — no real names.

## Business questions
1. Which hours and days drive the most revenue and transactions? (peak staffing windows)
2. Which menu categories and items drive revenue vs. just volume?
3. How does average check size vary by daypart, day of week, and party/payment type?
4. How do tips vary by shift, daypart, and check size?
5. Are there slow periods where labor is likely over-scheduled relative to sales?

## Tech
- SQL / MySQL — cleaning and analysis queries in `sql/`
- Power BI Desktop — dashboard in `dashboard/`
- Python — synthetic data generator in `data/`

## Repo structure
```
bar-operations-dashboard/
  README.md
  data/            # dataset or generation script + data dictionary
  sql/             # numbered .sql files, one question per file
  dashboard/       # .pbix + screenshots
  docs/            # notes, metric definitions, assumptions
```

## Metrics
- Revenue = sum of `total` (after cleaning out refunds and duplicates)
- Average check = revenue / transaction count
- Tip % = tip_amount / subtotal
- Revenue per labor hour = revenue / scheduled shift hours
- Peak hour = hour with the highest revenue

## Status
- [x] Session 1: Power BI installed, schema planned (5 tables)
- [ ] Session 2: Load data, clean duplicates/refunds, SQL for questions 1–3
- [ ] Session 3: SQL for questions 4–5, build Power BI dashboard
- [ ] Session 4: README findings, screenshots, publish

Built by Viktoryia Belina — B.S. Computer Science, Salem State University.
