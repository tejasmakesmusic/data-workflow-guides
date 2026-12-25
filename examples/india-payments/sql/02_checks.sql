-- Every check counts problems, so every answer should be 0.
SELECT 'Each day appears once' AS check_name, count(*) - count(DISTINCT day) AS problems FROM daily
UNION ALL
SELECT 'No day has zero or missing UPI', count(*) FROM daily WHERE coalesce(upi_vol, 0) <= 0 OR coalesce(upi_val, 0) <= 0
UNION ALL
SELECT 'No month is half there', count(*) FROM coverage WHERE days_present NOT IN (0, days_in_month)
UNION ALL
SELECT 'Every month without days has an official total', count(*)
FROM coverage AS c
LEFT JOIN official AS o USING (month)
WHERE c.days_present = 0 AND o.month IS NULL
UNION ALL
-- Where we have both, the days must add up to the official figure.
SELECT 'Daily figures add up to the official month', count(*)
FROM (
    SELECT o.month
    FROM official AS o
    JOIN daily AS d ON date_trunc('month', d.day) = o.month
    GROUP BY o.month, o.upi_volume_lakh, o.upi_value_crore
    HAVING abs(sum(d.upi_vol) - o.upi_volume_lakh) > 0.05
        OR abs(sum(d.upi_val) - o.upi_value_crore) > 1
);
