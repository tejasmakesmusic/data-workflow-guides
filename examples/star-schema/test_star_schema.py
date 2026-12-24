import run


def problems(db):
    return {name for name, count in run.ask(db, "02_checks") if count}


def test_clean_tables_pass_every_check():
    assert problems(run.build()) == set()


def test_each_check_catches_its_mistake():
    broken = {
        "INSERT INTO dim_bike SELECT * FROM dim_bike LIMIT 1": "Each bike appears once",
        "INSERT INTO fact_hire SELECT * FROM fact_hire LIMIT 1": "Each hire appears once",
        "INSERT INTO fact_bike_day SELECT * FROM fact_bike_day LIMIT 1": "One row per bike per day",
        "INSERT INTO fact_cost SELECT * FROM fact_cost LIMIT 1": "One row per bike per month of cost",
        "INSERT INTO fact_cost VALUES ('B999', DATE '2025-01-01', 1)": "Every cost belongs to a known bike",
        "UPDATE fact_bike_day SET hired_hours = 11 WHERE bike_id = 'B001' AND day = DATE '2025-12-01'": "No bike is hired for longer than the shop is open",
        "DELETE FROM fact_hire WHERE hire_id = (SELECT min(hire_id) FROM fact_hire)": "No hires were lost on the way",
        "UPDATE fact_hire SET hours = hours + 1 WHERE hire_id = (SELECT min(hire_id) FROM fact_hire)": "Hired hours agree in both fact tables",
    }
    for mistake, check in broken.items():
        db = run.build()
        db.execute(mistake)
        assert check in problems(db), check


def test_bad_rows_are_removed_and_counted():
    db = run.build()
    assert db.execute("SELECT count(*) FROM rejected_hire").fetchone() == (6,)
    raw, kept = db.execute("SELECT (SELECT count(*) FROM read_csv('data/hires.csv')), (SELECT count(*) FROM fact_hire)").fetchone()
    assert raw - kept == 40 + 6


def test_only_the_cost_is_inflated_by_the_join():
    wrong, right = run.ask(run.build(), "04_profit")
    assert abs(wrong[1] - right[1]) < 0.01
    assert wrong[2] > right[2] * 10
