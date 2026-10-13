-- Churn rate by gender and age group combination
SELECT 
    gender,
    CASE 
        WHEN age < 25 THEN 'Under 25'
        WHEN age BETWEEN 25 AND 34 THEN '25-34'
        WHEN age BETWEEN 35 AND 44 THEN '35-44'
        ELSE '45+' 
    END AS age_group,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage
FROM gym_members
GROUP BY gender, age_group
ORDER BY gender, age_group;

-- OBSERVATIONS
-- Combined age and gender segments maintain stable churn rates (~17-24%),
-- confirming that demographic combinations do not drive member retention.