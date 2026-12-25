-- One row per day. The portal's file has 50 columns; these are the ones the dashboard uses.
CREATE OR REPLACE TABLE daily AS
SELECT
    CAST(date AS DATE)       AS day,
    upi_vol,  upi_val,
    imps_vol, imps_val,
    netc_vol AS fastag_vol,  netc_val AS fastag_val,
    nfs_through_atms_vol AS atm_vol,  nfs_through_atms_val AS atm_val
FROM read_csv('data/daily.csv', header = true)
ORDER BY day;

-- One row per month: official totals, typed in by hand with their source.
CREATE OR REPLACE TABLE official AS
SELECT
    CAST(month || '-01' AS DATE) AS month,
    upi_volume_lakh,
    upi_value_crore,
    source
FROM read_csv('data/monthly_totals.csv', header = true, types = {'month': 'VARCHAR'});

-- Every month from the first to the last, and how many of its days we actually have.
CREATE OR REPLACE TABLE coverage AS
WITH months AS (
    SELECT unnest(generate_series(
        (SELECT date_trunc('month', min(day)) FROM daily),
        (SELECT max(month) FROM official),
        INTERVAL 1 MONTH
    ))::DATE AS month
)
SELECT
    m.month,
    day(last_day(m.month)) AS days_in_month,
    count(d.day)           AS days_present
FROM months AS m
LEFT JOIN daily AS d ON date_trunc('month', d.day) = m.month
GROUP BY m.month;
