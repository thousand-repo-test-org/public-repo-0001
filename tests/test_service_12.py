from src.service_12 import Record12, Processor12, build_report_12


def test_total_12():
    r = Record12(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_12():
    p = Processor12()
    r = Record12(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_12():
    recs = [Record12(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_12(recs)
