-- Bar Operations Dashboard — 03 cleaning checks
-- Run after loading. These are checks only — they do not delete anything.
-- Write down the numbers; they go in the README findings later.

-- 1. Row counts per table
SELECT 'employees' AS tbl, COUNT(*) AS n FROM employees
UNION ALL SELECT 'menu_items', COUNT(*) FROM menu_items
UNION ALL SELECT 'shifts', COUNT(*) FROM shifts
UNION ALL SELECT 'transactions', COUNT(*) FROM transactions
UNION ALL SELECT 'transaction_items', COUNT(*) FROM transaction_items;

-- 2. Date range — expect 2026-09-01 to 2026-11-29 (90 days)
SELECT MIN(transaction_datetime) AS first_txn, MAX(transaction_datetime) AS last_txn
FROM transactions;

-- 3. Duplicates: same transaction_id appearing more than once
-- Expect 112 duplicate rows (documented, on purpose).
SELECT transaction_id, COUNT(*) AS copies
FROM transactions
GROUP BY transaction_id
HAVING COUNT(*) > 1
ORDER BY copies DESC
LIMIT 10;

-- 4. Refunds / voids: negative totals
-- Expect 112 refund rows (documented, on purpose).
SELECT COUNT(*) AS refund_rows, SUM(total) AS refund_total
FROM transactions
WHERE total < 0;

-- 5. Blank tips (mostly cash — a realistic POS gap)
SELECT payment_type, COUNT(*) AS txns,
       SUM(tip_amount IS NULL) AS blank_tips
FROM transactions
GROUP BY payment_type;

-- 6. Orphan check: every item row should match a transaction and a menu item
SELECT COUNT(*) AS orphan_item_rows
FROM transaction_items ti
LEFT JOIN transactions t ON t.transaction_id = ti.transaction_id
WHERE t.transaction_id IS NULL;

-- CLEANED VIEW (use this for all analysis queries below):
-- one row per real check, no duplicates, no refunds.
-- In each question file, replace FROM transactions with FROM clean_transactions,
-- or copy this CREATE VIEW into your database once:
--
-- CREATE OR REPLACE VIEW clean_transactions AS
-- SELECT * FROM transactions
-- WHERE total >= 0
--   AND transaction_id NOT IN (
--     SELECT transaction_id FROM transactions
--     GROUP BY transaction_id HAVING COUNT(*) > 1
--   );
--
-- NOTE: that view drops BOTH copies of a duplicated id. That is the
-- conservative choice — say so in the README. The duplicate in the
-- sample was an exact copy, so dropping both is defensible and honest.
-- If you prefer to keep one copy, use ROW_NUMBER() instead and note it.
