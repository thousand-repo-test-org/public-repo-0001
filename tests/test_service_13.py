from src.service_13 import Record13, Processor13, build_report_13


def test_total_13():
    r = Record13(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_13():
    p = Processor13()
    r = Record13(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_13():
    recs = [Record13(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_13(recs)
