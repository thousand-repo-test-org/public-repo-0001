from src.service_19 import Record19, Processor19, build_report_19


def test_total_19():
    r = Record19(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_19():
    p = Processor19()
    r = Record19(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_19():
    recs = [Record19(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_19(recs)
