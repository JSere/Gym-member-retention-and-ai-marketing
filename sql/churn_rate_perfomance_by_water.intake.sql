-- Churn rate and performance by water intake groups
SELECT 
    CASE 
        WHEN "water_intake_(liters)" < 2.0 THEN 'Under 2.0L'
        WHEN "water_intake_(liters)" BETWEEN 2.0 AND 2.5 THEN '2.0 - 2.5L'
        WHEN "water_intake_(liters)" BETWEEN 2.5 AND 3.0 THEN '2.5 - 3.0L'
        ELSE 'Above 3.0L'
    END AS water_group,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage,
    ROUND(CAST(AVG(calories_burned) AS NUMERIC), 2) AS avg_calories
FROM gym_members
GROUP BY water_group
ORDER BY churn_rate_percentage DESC;

/* 
OBSERVATIONS
1 Hydration correlates with member retention and training intensity:
   a- Members with lower water intake (< 2.5L) show higher churn rates (~23-24%).
   b- Members consuming >= 2.5L display higher calorie expenditure (> 950 kcal) and lower churn (~15-18%).
2  Takeaway: Hydration level serves as an indirect indicator of training engagement and athletic discipline rather than an isolated cause of churn.
*/