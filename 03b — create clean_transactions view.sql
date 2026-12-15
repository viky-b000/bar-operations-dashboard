-- Bar Operations Dashboard — 03b create the cleaned view
-- Run AFTER 03_cleaning_checks.sql, once you have confirmed the numbers.
-- This is the same view that was commented out at the bottom of 03,
-- here as a ready-to-run file so you do not have to uncomment anything.
--
-- What it does:
--   * drops the 112 refund rows (total < 0)
--   * drops BOTH copies of the 112 duplicated transaction_ids
--     (conservative choice — the duplicates are exact copies, so
--     keeping one would be a guess about which copy is "real")
-- Expected result: 22,439 rows in clean_transactions
--   22,775 loaded - 112 refunds - 224 duplicate copies = 22,439
-- All Q1–Q5 queries use clean_transactions, never raw transactions.

USE bar_operations;

CREATE OR REPLACE VIEW clean_transactions AS
SELECT * FROM transactions
WHERE total >= 0
  AND transaction_id NOT IN (
    SELECT transaction_id FROM transactions
    GROUP BY transaction_id HAVING COUNT(*) > 1
  );

-- Check it worked:
SELECT COUNT(*) AS clean_rows FROM clean_transactions;
-- Expect 22439
