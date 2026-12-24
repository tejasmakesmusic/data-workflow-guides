-- Does the shop make money?
WITH wrong AS (
    -- One cost row joins to every hire that month, so the cost is counted again and again
    SELECT sum(h.amount) AS revenue, sum(c.amount) AS cost
    FROM fact_hire AS h
    JOIN fact_cost AS c
      ON c.bike_id = h.bike_id AND c.month = date_trunc('month', h.hired_on)
),
right_way AS (
    -- Add up each table on its own first, then put the totals side by side
    SELECT
        (SELECT sum(amount) FROM fact_hire) AS revenue,
        (SELECT sum(amount) FROM fact_cost) AS cost
)
SELECT 'Joined first' AS method, revenue, cost, revenue - cost AS profit FROM wrong
UNION ALL
SELECT 'Added up first', revenue, cost, revenue - cost FROM right_way;
