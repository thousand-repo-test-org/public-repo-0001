from src.service_21 import Record21, Processor21, build_report_21


def test_total_21():
    r = Record21(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_21():
    p = Processor21()
    r = Record21(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_21():
    recs = [Record21(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_21(recs)
