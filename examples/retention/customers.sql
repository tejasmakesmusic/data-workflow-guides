-- One row per customer: their first order, everything since, and the two years to compare.
CREATE OR REPLACE TABLE customers AS
SELECT
    customer_id,
    arg_min(amount, order_id) AS first_order,
    sum(amount) AS total,
    coalesce(sum(amount) FILTER (WHERE year(ordered_on) = 2024), 0) AS last_year,
    coalesce(sum(amount) FILTER (WHERE year(ordered_on) = 2025), 0) AS this_year
FROM read_csv('data/orders.csv')
GROUP BY customer_id;
