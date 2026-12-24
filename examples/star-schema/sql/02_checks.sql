-- Every check counts problems, so every answer should be 0.
SELECT 'Each bike appears once' AS check_name,
       count(*) - count(DISTINCT bike_id) AS problems
FROM dim_bike
UNION ALL
SELECT 'Each hire appears once', count(*) - count(DISTINCT hire_id) FROM fact_hire
UNION ALL
SELECT 'One row per bike per day', count(*) - count(DISTINCT (bike_id, day)) FROM fact_bike_day
UNION ALL
SELECT 'One row per bike per month of cost', count(*) - count(DISTINCT (bike_id, month)) FROM fact_cost
UNION ALL
SELECT 'Every cost belongs to a known bike', count(*)
FROM fact_cost WHERE bike_id NOT IN (SELECT bike_id FROM dim_bike)
UNION ALL
SELECT 'No bike is hired for longer than the shop is open', count(*)
FROM fact_bike_day WHERE hired_hours > open_hours
UNION ALL
SELECT 'No hires were lost on the way', abs(
    (SELECT count(DISTINCT hire_id) FROM read_csv('data/hires.csv'))
    - (SELECT count(*) FROM fact_hire)
    - (SELECT count(*) FROM rejected_hire))
UNION ALL
SELECT 'Hired hours agree in both fact tables', abs(
    (SELECT sum(hours) FROM fact_hire) - (SELECT sum(hired_hours) FROM fact_bike_day));
