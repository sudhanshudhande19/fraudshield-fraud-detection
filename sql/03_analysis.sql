USE fraudshield;

-- 1. Total transactions and fraud percentage
SELECT COUNT(*) AS total, SUM(is_fraud) AS frauds,
       ROUND(AVG(is_fraud) * 100, 2) AS fraud_percent
FROM transactions;

-- 2. Fraud by category
SELECT category, SUM(is_fraud) AS frauds,
       ROUND(AVG(is_fraud) * 100, 2) AS fraud_percent
FROM transactions
GROUP BY category
ORDER BY fraud_percent DESC;

-- 3. Fraud by hour of day
SELECT HOUR(trans_time) AS hour_of_day, SUM(is_fraud) AS frauds
FROM transactions
GROUP BY HOUR(trans_time)
ORDER BY hour_of_day;

-- 4. Average amount: normal vs fraud
SELECT is_fraud, ROUND(AVG(amt), 2) AS avg_amount
FROM transactions
GROUP BY is_fraud;

-- 5. Top 10 states by money lost
SELECT state, SUM(amt) AS fraud_amount
FROM transactions
WHERE is_fraud = 1
GROUP BY state
ORDER BY fraud_amount DESC
LIMIT 10;
