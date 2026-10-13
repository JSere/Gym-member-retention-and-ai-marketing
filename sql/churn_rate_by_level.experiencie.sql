-- Churn rate by experience level to identify vulnerable segments
SELECT 
    experience_level,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage
FROM gym_members
GROUP BY experience_level
ORDER BY experience_level ASC;

/* OBSERVATIONS 
1 Experience Level 1 (Beginners) accounts for 100% of the total churned members, showing an alarming 52.39% dropout rate.
2 Levels 2 and 3 show 0% churn, indicating strong retention once members pass the onboarding/novice phase.
*/