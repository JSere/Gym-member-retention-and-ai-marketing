-- Churn rate by workout type to find the riskiest class modality
SELECT 
    workout_type,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage
FROM gym_members
GROUP BY workout_type
ORDER BY churn_rate_percentage DESC;

-- Churn rate by weekly frequency to check the consistency threshold
SELECT 
    "workout_frequency_(days/week)" AS days_per_week,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage
FROM gym_members
GROUP BY "workout_frequency_(days/week)"
ORDER BY days_per_week ASC;

/* OBSERVATIONS 
1 Endurance classes show the highest churn risk (24.71%). Focus retention efforts here.
2 Weekly frequency is the ultimate tipping point: 
      a- Members training 2 days or less face extreme dropout rates.
      b- Members committing to 3+ days/week show a strong retention pattern (100).
*/




