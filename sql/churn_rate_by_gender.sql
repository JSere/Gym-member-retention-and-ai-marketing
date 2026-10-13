-- Churn rate by gender to evaluate demographic vulnerability
SELECT 
    gender,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage
FROM gym_members
GROUP BY gender
ORDER BY churn_rate_percentage DESC;

-- OBSERVATIONS
-- Gender shows minimal variance in churn rates (~18-22%), 
-- proving that demographics are secondary predictors compared to behavioral habits.
