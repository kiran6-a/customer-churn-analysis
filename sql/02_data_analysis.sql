-- Total customers
SELECT COUNT(*) FROM customer_churn;

-- Churn distribution
SELECT churn, COUNT(*) 
FROM customer_churn
GROUP BY churn;

-- Churn rate
SELECT ROUND(AVG(churn) * 100, 2) AS churn_rate_percentage
FROM customer_churn;

-- Churn by gender
SELECT gender, ROUND(AVG(churn) * 100, 2) AS churn_rate
FROM customer_churn
GROUP BY gender;

-- Churn by subscription length
SELECT subscription_length_months,
       ROUND(AVG(churn) * 100, 2) AS churn_rate
FROM customer_churn
GROUP BY subscription_length_months
ORDER BY subscription_length_months;
