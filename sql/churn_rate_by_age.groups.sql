-- Churn rate by age groups to evaluate demographic vulnerability
SELECT 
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
GROUP BY age_group
ORDER BY churn_rate_percentage DESC;

/* OBSERVATIONS 
1 Churn is relatively well-distributed age groups, between 18% and 22%.
2 Age is not the primary differentiator for churn; consistency and experience level are far more critical.
*/