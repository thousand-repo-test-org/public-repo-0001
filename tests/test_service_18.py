from src.service_18 import Record18, Processor18, build_report_18


def test_total_18():
    r = Record18(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_18():
    p = Processor18()
    r = Record18(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_18():
    recs = [Record18(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_18(recs)
