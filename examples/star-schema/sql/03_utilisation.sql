-- How busy are the bikes?
SELECT
    -- Wrong: only looks at days when a bike went out
    100.0 * sum(hired_hours) FILTER (WHERE hired_hours > 0)
          / sum(open_hours) FILTER (WHERE hired_hours > 0) AS without_idle_days,
    -- Right: every day the bike could have been hired
    100.0 * sum(hired_hours) / sum(open_hours) AS with_idle_days
FROM fact_bike_day;
