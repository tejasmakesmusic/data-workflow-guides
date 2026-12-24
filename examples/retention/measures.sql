-- Four measures that often get mixed up.
SELECT
    -- Everything bought, divided by first orders. It can only go up, and it ignores who left.
    sum(total) / sum(first_order) AS expansion,

    -- This year's spend from last year's customers, against what they spent last year.
    100.0 * sum(this_year) FILTER (WHERE last_year > 0) / sum(last_year) AS net_retention,

    -- The same, but nobody counts for more than they spent last year.
    100.0 * sum(least(this_year, last_year)) / sum(last_year) AS gross_retention,

    -- How many of last year's customers bought anything this year.
    100.0 * count(*) FILTER (WHERE last_year > 0 AND this_year > 0)
          / count(*) FILTER (WHERE last_year > 0) AS customers_kept
FROM customers
WHERE customer_id NOT IN (SELECT unnest(?::VARCHAR[]));
