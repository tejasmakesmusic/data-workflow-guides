-- UPI keeps growing, so raw averages would make later days look special.
-- Each day is compared with the average day of its own month (100 = average).
WITH compared AS (
    SELECT
        day,
        100 * upi_val / avg(upi_val) OVER (PARTITION BY date_trunc('month', day)) AS money,
        100 * upi_vol / avg(upi_vol) OVER (PARTITION BY date_trunc('month', day)) AS payments
    FROM daily
)
SELECT
    dayname(day)           AS weekday,
    round(avg(payments))   AS payments,
    round(avg(money))      AS money
FROM compared
GROUP BY weekday, isodow(day)
ORDER BY isodow(day);
