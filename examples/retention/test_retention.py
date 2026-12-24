import run


def test_by_hand():
    db = run.duckdb.connect()
    db.execute("""CREATE TABLE customers AS SELECT * FROM (VALUES
        ('grew', 100, 600, 200, 300),
        ('left', 100, 100, 100, 0),
        ('new',   50,  50,   0, 50)) AS t(customer_id, first_order, total, last_year, this_year)""")
    expansion, net, gross, kept = run.measure(db)
    assert expansion == 750 / 250
    assert net == 100  # 300 now against 300 before, even though half the customers left
    assert round(gross, 1) == 66.7  # 200 of 300
    assert kept == 50


def test_order_totals_are_not_lost():
    db = run.build()
    raw, grouped = db.execute("SELECT (SELECT sum(amount) FROM read_csv('data/orders.csv')), (SELECT sum(total) FROM customers)").fetchone()
    assert raw == grouped


def test_gross_retention_never_beats_100_or_net():
    db = run.build()
    for count in range(6):
        _, net, gross, _ = run.measure(db, run.biggest(db, count))
        assert gross <= 100 and gross <= net


def test_one_customer_hides_the_shrinking():
    db = run.build()
    assert run.measure(db)[1] > 100 > run.measure(db, run.biggest(db, 1))[1]
