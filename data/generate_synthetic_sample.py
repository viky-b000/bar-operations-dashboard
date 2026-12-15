#!/usr/bin/env python3
"""
Synthetic POS sample generator — bar operations dashboard (Session 1 starter pack).

SYNTHETIC DATA ONLY. Modeled on a high-volume airport bar. No real employer,
customer, or employee data is used anywhere in this file or its output.
Every output file is labeled synthetic in its header comment / filename.

What it does
------------
Generates a small, clearly labeled sample (3 days, ~40 transactions) that
matches the draft table plan in docs/table_plan.md:
  employees, shifts, menu_items, transactions, transaction_items.

How to run
----------
    python3 generate_synthetic_sample.py

Output goes to data/sample/ next to this script. Re-running with the same
seed produces the same rows, so results are reproducible.

Before generating the full 90-day dataset (Session 2), correct the
assumptions in docs/synthetic_sales_assumptions.xlsx from real airport-bar
experience, then update the ASSUMPTIONS values at the top of this file.
"""

import csv
import os
import random
from datetime import date, time, timedelta

# ---------------------------------------------------------------------------
# Assumptions (draft — correct these in the assumptions sheet first)
# ---------------------------------------------------------------------------
SEED = 20261213
SAMPLE_DAYS = [date(2026, 9, 4), date(2026, 9, 5), date(2026, 9, 6)]
OPEN_HOUR = 5          # bar opens 5:00 AM
CLOSE_HOUR = 23         # last transaction hour is 22:00-23:00
TRANSACTIONS_PER_DAY = (12, 16)   # small sample range; full dataset is 150-350/day
TIP_PCT_CARD = (0.15, 0.22)       # most card tips land in this range
TAX_RATE = 0.0625

# Hour weights: peaks at late morning, mid-afternoon, early evening;
# quiet mid-morning and late evening. Weights are relative, not counts.
HOUR_WEIGHTS = {
    5: 2, 6: 4, 7: 6, 8: 5, 9: 3, 10: 4, 11: 8, 12: 9, 13: 7,
    14: 8, 15: 9, 16: 10, 17: 10, 18: 9, 19: 7, 20: 5, 21: 3, 22: 2,
}

MENU = [
    # item_id, name, category, subcategory, list_price, cost_estimate
    (1, "IPA", "Alcohol", "Beer", 11.00, 3.50),
    (2, "Lager", "Alcohol", "Beer", 10.00, 3.00),
    (3, "Old Fashioned", "Alcohol", "Cocktails", 16.00, 4.50),
    (4, "House Margarita", "Alcohol", "Cocktails", 15.00, 4.00),
    (5, "House Wine", "Alcohol", "Wine", 14.00, 4.50),
    (6, "Burger", "Food", "Entrees", 19.00, 7.00),
    (7, "Wings", "Food", "Entrees", 17.00, 6.00),
    (8, "Club Sandwich", "Food", "Sandwiches", 16.00, 5.50),
    (9, "Garden Salad", "Food", "Salads", 14.00, 4.00),
    (10, "Coffee", "Non-alcohol", "Hot drinks", 5.00, 1.00),
    (11, "Breakfast Sandwich", "Food", "Breakfast", 12.00, 4.00),
    (12, "Soda", "Non-alcohol", "Soft drinks", 4.00, 0.75),
]

EMPLOYEES = [
    # employee_id, role (IDs only — no real names)
    ("E01", "bartender"),
    ("E02", "bartender"),
    ("E03", "bartender"),
    ("E04", "server"),
    ("E05", "server"),
    ("E06", "server"),
]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample")


def pick_hour(rng):
    hours = list(HOUR_WEIGHTS)
    weights = [HOUR_WEIGHTS[h] for h in hours]
    return rng.choices(hours, weights=weights, k=1)[0]


def main():
    rng = random.Random(SEED)
    os.makedirs(OUT_DIR, exist_ok=True)

    menu_by_id = {m[0]: m for m in MENU}

    # --- employees -------------------------------------------------------
    with open(os.path.join(OUT_DIR, "employees.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["# SYNTHETIC DATA — modeled on a high-volume airport bar; no real people"])
        w.writerow(["employee_id", "role"])
        for emp_id, role in EMPLOYEES:
            w.writerow([emp_id, role])

    # --- menu_items ------------------------------------------------------
    with open(os.path.join(OUT_DIR, "menu_items.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["# SYNTHETIC DATA — modeled on a high-volume airport bar; prices are draft assumptions"])
        w.writerow(["item_id", "item_name", "category", "subcategory", "list_price", "cost_estimate"])
        for row in MENU:
            w.writerow(row)

    # --- shifts: two per day (morning + evening), staffed from employees --
    shifts = []
    shift_id = 1
    for day in SAMPLE_DAYS:
        for start_hour, end_hour, staff in ((5, 13, ["E01", "E04", "E05"]),
                                             (13, 23, ["E02", "E03", "E06"])):
            for emp_id in staff:
                shifts.append({
                    "shift_id": shift_id,
                    "employee_id": emp_id,
                    "shift_date": day.isoformat(),
                    "shift_start": time(start_hour, 0).strftime("%H:%M"),
                    "shift_end": time(end_hour, 0).strftime("%H:%M"),
                    "role": dict(EMPLOYEES)[emp_id],
                })
                shift_id += 1

    with open(os.path.join(OUT_DIR, "shifts.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["# SYNTHETIC DATA — modeled on a high-volume airport bar"])
        w.writerow(["shift_id", "employee_id", "shift_date", "shift_start", "shift_end", "role"])
        for s in shifts:
            w.writerow([s["shift_id"], s["employee_id"], s["shift_date"],
                        s["shift_start"], s["shift_end"], s["role"]])

    # --- transactions + transaction_items --------------------------------
    transactions = []
    items_rows = []
    txn_id = 1001
    for day in SAMPLE_DAYS:
        n = rng.randint(*TRANSACTIONS_PER_DAY)
        day_shifts = [s for s in shifts if s["shift_date"] == day.isoformat()]
        for _ in range(n):
            hour = pick_hour(rng)
            minute = rng.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
            shift = rng.choice([s for s in day_shifts
                                if int(s["shift_start"][:2]) <= hour < int(s["shift_end"][:2])]
                               or day_shifts)
            payment = rng.choices(["card", "cash"], weights=[80, 20], k=1)[0]
            guests = rng.choices([1, 2, 3, 4], weights=[45, 35, 12, 8], k=1)[0]
            n_items = rng.choices([1, 2, 3, 4], weights=[35, 35, 20, 10], k=1)[0]
            chosen = rng.sample(MENU, k=min(n_items, len(MENU)))
            subtotal = 0.0
            for item in chosen:
                qty = 1 if item[2] != "Alcohol" else rng.choices([1, 2], weights=[70, 30], k=1)[0]
                qty = min(qty, guests + 1)
                line_total = round(item[4] * qty, 2)
                subtotal += line_total
                items_rows.append([txn_id, item[0], qty, f"{item[4]:.2f}", f"{line_total:.2f}"])
            subtotal = round(subtotal, 2)
            tax = round(subtotal * TAX_RATE, 2)
            if payment == "card":
                tip = round(subtotal * rng.uniform(*TIP_PCT_CARD), 2)
            else:
                # Cash tips are sometimes unrecorded in the POS: a realistic
                # data-quality issue, documented in the assumptions sheet.
                tip = round(subtotal * rng.uniform(0.10, 0.20), 2) if rng.random() < 0.5 else None
            total = round(subtotal + tax + (tip or 0.0), 2)
            transactions.append([
                txn_id,
                f"{day.isoformat()} {hour:02d}:{minute:02d}",
                shift["shift_id"], shift["employee_id"], payment,
                guests, f"{subtotal:.2f}", f"{tax:.2f}",
                "" if tip is None else f"{tip:.2f}", f"{total:.2f}",
            ])
            txn_id += 1

    # Deliberate, documented data-quality issues (small amounts, for the
    # Session 2 cleaning step — see the assumptions sheet):
    # 1) one duplicate transaction row, 2) one null tip is already possible
    # above for cash; add one explicit void/refund row with a negative total.
    if transactions:
        transactions.append(list(transactions[0]))  # duplicate row
        refund = list(transactions[1])
        refund[0] = txn_id
        refund[6] = f"{-float(refund[6]):.2f}"
        refund[7] = f"{-float(refund[7]):.2f}"
        refund[8] = ""
        refund[9] = f"{-float(refund[9]):.2f}"
        transactions.append(refund)

    with open(os.path.join(OUT_DIR, "transactions.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["# SYNTHETIC DATA — modeled on a high-volume airport bar; includes 1 duplicate row and 1 refund row on purpose"])
        w.writerow(["transaction_id", "transaction_datetime", "shift_id", "employee_id",
                    "payment_type", "guest_count", "subtotal", "tax", "tip_amount", "total"])
        w.writerows(transactions)

    with open(os.path.join(OUT_DIR, "transaction_items.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["# SYNTHETIC DATA — modeled on a high-volume airport bar"])
        w.writerow(["transaction_id", "item_id", "quantity", "unit_price", "line_total"])
        w.writerows(items_rows)

    print(f"Generated {len(transactions)} transaction rows "
          f"({len(transactions) - 2} real + 1 duplicate + 1 refund) "
          f"and {len(items_rows)} item rows across {len(SAMPLE_DAYS)} days.")
    print(f"Files written to {OUT_DIR}/")


if __name__ == "__main__":
    main()
