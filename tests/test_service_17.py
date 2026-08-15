from src.service_17 import Record17, Processor17, build_report_17


def test_total_17():
    r = Record17(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_17():
    p = Processor17()
    r = Record17(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_17():
    recs = [Record17(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_17(recs)
