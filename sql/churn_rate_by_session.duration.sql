-- Churn rate by workout session duration and calories burned
-- Analyzing how physical output and time commitment affect retention

SELECT 
    CASE 
        WHEN "session_duration_(hours)" <= 1.04 THEN 'Short (< 1.04h)'
        WHEN "session_duration_(hours)" <= 1.46 THEN 'Medium (1.04h - 1.46h)'
        ELSE 'Long (> 1.46h)'
    END AS session_duration_group,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage
FROM gym_members
GROUP BY session_duration_group
ORDER BY churn_rate_percentage DESC;

/* OBSERVATIONS 
1 Members with shorter sessions (< 1.04 hours) exhibit a high churn risk (~43.7%).
2 Longer sessions strongly correlate with better member retention.
   medium(1.04h - 1.46h)
*/
