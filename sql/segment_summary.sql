-- Example query for a table loaded from generated outputs/customer_scores.csv.
-- No real client table names, identifiers, values or business thresholds.
SELECT customer_segment,
       COUNT(*) AS customers,
       ROUND(SUM(revenue_12m), 2) AS total_revenue,
       ROUND(AVG(value_score), 2) AS avg_value_score,
       ROUND(AVG(loyalty_score), 2) AS avg_loyalty_score
FROM customer_scores
GROUP BY customer_segment
ORDER BY customers DESC;
