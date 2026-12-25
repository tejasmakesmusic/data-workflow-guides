-- UPI by month: added up from days where we have them, the official total where we don't.
-- Months differ in length, so everything is shown per day.
SELECT
    strftime(c.month, '%Y-%m')                                        AS month,
    c.days_in_month                                                   AS days,
    coalesce(sum(d.upi_vol), max(o.upi_volume_lakh)) / c.days_in_month AS volume_per_day,
    coalesce(sum(d.upi_val), max(o.upi_value_crore)) / c.days_in_month AS value_per_day,
    c.days_present > 0                                                AS has_days,
    max(o.source)                                                     AS source
FROM coverage AS c
LEFT JOIN daily AS d ON date_trunc('month', d.day) = c.month
LEFT JOIN official AS o ON o.month = c.month
GROUP BY c.month, c.days_in_month, c.days_present
ORDER BY c.month;
