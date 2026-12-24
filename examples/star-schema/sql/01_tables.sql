-- One sentence per table: what is one row?

-- One row per shop.
CREATE TABLE dim_shop AS
SELECT shop_id, shop_name FROM read_csv('data/shops.csv');

-- One row per bike.
CREATE TABLE dim_bike AS
SELECT bike_id, bike_type, shop_id, bought_on FROM read_csv('data/bikes.csv');

-- One row per day.
CREATE TABLE dim_date AS
SELECT
    CAST(day AS DATE) AS day,
    CAST(date_trunc('month', day) AS DATE) AS month
FROM generate_series(DATE '2025-01-01', DATE '2025-12-31', INTERVAL 1 DAY) AS days(day);

-- One row per hire. Repeated rows are dropped, and hires of unknown bikes are kept aside.
CREATE TABLE stg_hire AS
SELECT DISTINCT hire_id, bike_id, hired_on, hours, amount
FROM read_csv('data/hires.csv');

CREATE TABLE rejected_hire AS
SELECT * FROM stg_hire WHERE bike_id NOT IN (SELECT bike_id FROM dim_bike);

CREATE TABLE fact_hire AS
SELECT * FROM stg_hire WHERE bike_id IN (SELECT bike_id FROM dim_bike);

-- One row per bike per day, including the days nobody hired it.
CREATE TABLE fact_bike_day AS
SELECT
    b.bike_id,
    d.day,
    10 AS open_hours,
    coalesce(sum(h.hours), 0) AS hired_hours
FROM dim_bike AS b
JOIN dim_date AS d ON d.day >= b.bought_on
LEFT JOIN fact_hire AS h ON h.bike_id = b.bike_id AND h.hired_on = d.day
GROUP BY b.bike_id, d.day;

-- One row per bike per month.
CREATE TABLE fact_cost AS
SELECT bike_id, month, amount FROM read_csv('data/costs.csv');
