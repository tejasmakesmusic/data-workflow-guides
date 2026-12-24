-- What does an hour of hire bring in?
WITH by_shop AS (
    SELECT s.shop_name, sum(h.amount) AS revenue, sum(h.hours) AS hours,
           sum(h.amount) / sum(h.hours) AS per_hour
    FROM fact_hire AS h
    JOIN dim_bike AS b USING (bike_id)
    JOIN dim_shop AS s USING (shop_id)
    GROUP BY s.shop_name
)
SELECT
    avg(per_hour) AS average_of_averages,          -- Wrong: a tiny shop counts as much as a big one
    sum(revenue) / sum(hours) AS from_the_totals   -- Right
FROM by_shop;
