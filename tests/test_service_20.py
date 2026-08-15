from src.service_20 import Record20, Processor20, build_report_20


def test_total_20():
    r = Record20(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_20():
    p = Processor20()
    r = Record20(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_20():
    recs = [Record20(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_20(recs)
