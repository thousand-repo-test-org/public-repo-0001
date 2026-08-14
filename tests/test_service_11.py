from src.service_11 import Record11, Processor11, build_report_11


def test_total_11():
    r = Record11(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_11():
    p = Processor11()
    r = Record11(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_11():
    recs = [Record11(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_11(recs)
