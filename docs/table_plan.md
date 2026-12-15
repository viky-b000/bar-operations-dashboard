# Dashboard Table Plan — Draft

Status: DRAFT, prepared for Session 1 (Dec 13, 2026). Extends the project plan — it does not replace it.
All data is **synthetic**, modeled on a high-volume airport bar. No real employer, customer, or employee data.

## How the tables fit together

```
employees  1 ──<  shifts  1 ──<  transactions  1 ──<  transaction_items  >──  menu_items
               (employee_id)   (shift_id)         (transaction_id)              (item_id)
```

- One employee works many shifts. One shift covers many transactions.
- One transaction has many items. One menu item appears in many transactions.
- `transactions.employee_id` and `shifts.employee_id` both point at `employees.employee_id`, so tips and revenue can be cut by person without ever storing a real name.

## Tables

### 1. employees
One row per staff member. IDs only — no real names.

| Field | Type | Key | Meaning | Example |
|---|---|---|---|---|
| employee_id | text | Primary key | Stand-in ID for a staff member | E01 |
| role | text | — | bartender or server | bartender |

### 2. shifts
One row per employee per shift.

| Field | Type | Key | Meaning | Example |
|---|---|---|---|---|
| shift_id | integer | Primary key | Shift number | 1 |
| employee_id | text | Foreign key → employees | Who worked it | E01 |
| shift_date | date | — | Day of the shift | 2026-09-04 |
| shift_start | time | — | Shift start | 05:00 |
| shift_end | time | — | Shift end | 13:00 |
| role | text | — | Role worked that shift | bartender |

### 3. menu_items
One row per item on the menu.

| Field | Type | Key | Meaning | Example |
|---|---|---|---|---|
| item_id | integer | Primary key | Item number | 1 |
| item_name | text | — | Name as it appears on the POS | IPA |
| category | text | — | Alcohol, Food, or Non-alcohol | Alcohol |
| subcategory | text | — | Beer, Cocktails, Wine, Entrees, Sandwiches, Salads, Breakfast, Hot drinks, Soft drinks | Beer |
| list_price | decimal | — | Menu price (draft — correct in the assumptions sheet) | 11.00 |
| cost_estimate | decimal | — | Rough cost, for margin thinking only | 3.50 |

### 4. transactions
One row per check. This is the fact table — almost every dashboard number comes from here.

| Field | Type | Key | Meaning | Example |
|---|---|---|---|---|
| transaction_id | integer | Primary key | Check number | 1001 |
| transaction_datetime | datetime | — | When the check was rung up | 2026-09-04 12:40 |
| shift_id | integer | Foreign key → shifts | Which shift it belongs to | 2 |
| employee_id | text | Foreign key → employees | Who served it | E04 |
| payment_type | text | — | card or cash | card |
| guest_count | integer | — | Guests on the check | 2 |
| subtotal | decimal | — | Food + drink before tax and tip | 50.00 |
| tax | decimal | — | Tax charged (6.25% draft) | 3.12 |
| tip_amount | decimal, nullable | — | Tip recorded in the POS; blank means no tip recorded (common for cash) | 9.57 |
| total | decimal | — | subtotal + tax + tip | 62.69 |

### 5. transaction_items
One row per item on a check. Joins transactions to menu_items.

| Field | Type | Key | Meaning | Example |
|---|---|---|---|---|
| transaction_id | integer | Foreign key → transactions | Which check | 1001 |
| item_id | integer | Foreign key → menu_items | Which item | 2 |
| quantity | integer | — | How many of that item | 2 |
| unit_price | decimal | — | Price at time of sale | 10.00 |
| line_total | decimal | — | quantity × unit_price | 20.00 |

## Which question each table answers

| Dashboard question | Tables used |
|---|---|
| 1. Which hours and days drive the most revenue and transactions? | transactions (datetime, total) |
| 2. Which menu categories and items drive revenue vs. just volume? | transaction_items + menu_items + transactions |
| 3. How does average check vary by daypart, day of week, and payment type? | transactions (guest_count, payment_type, total) |
| 4. How do tips vary by shift, daypart, and check size? | transactions (tip_amount, subtotal, shift_id) |
| 5. Are there slow periods where labor is likely over-scheduled? | transactions + shifts (revenue per scheduled hour) |

## Locked metric definitions

- Revenue = sum of `total` (after cleaning out refunds and duplicates)
- Transaction count = count of `transaction_id` in transactions (after de-duplication)
- Average check = revenue / transaction count
- Items per transaction = rows in transaction_items / transactions
- Tip % = tip_amount / subtotal
- Revenue per labor hour = revenue / scheduled shift hours
- Peak hour = hour with the highest revenue (check transaction count too — they can differ)

## Cleaning the sample is supposed to find (Session 2)

- 1 duplicate transaction row — de-duplicate before counting
- 1 refund row with a negative total — filter or flag before summing revenue
- Some cash transactions with a blank tip — decide: treat as 0, or exclude from tip %?

## Sample data check (run Dec 13, 2026)

The generator produced a 3-day sample matching this plan exactly:
employees 6 rows · shifts 18 rows · menu_items 12 rows · transactions 45 rows (43 real + 1 duplicate + 1 refund) · transaction_items 96 rows.
Every `transaction_id` in transaction_items exists in transactions, and every `item_id` exists in menu_items.
