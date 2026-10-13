-- Churn rate by weight groups to evaluate physical metrics impact
SELECT 
    CASE 
        WHEN "weight_(kg)" < 60 THEN 'Under 60 kg'
        WHEN "weight_(kg)" BETWEEN 60 AND 75 THEN '60 - 75 kg'
        WHEN "weight_(kg)" BETWEEN 75 AND 90 THEN '75 - 90 kg'
        ELSE '90+ kg'
    END AS weight_group,
    COUNT(*) AS total_members,
    SUM(is_churned) AS churned_members,
    ROUND(CAST(SUM(is_churned) AS NUMERIC) / COUNT(*) * 100, 2) AS churn_rate_percentage
FROM gym_members
GROUP BY weight_group
ORDER BY churn_rate_percentage DESC;

-- Observations
-- Weight categories reveal distinct churn patterns; 
-- members over 90 kg face the highest churn (~29.8%), while the 75-90 kg bracket shows peak retention (~10.7%).