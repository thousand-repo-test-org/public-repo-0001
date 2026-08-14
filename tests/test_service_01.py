from src.service_01 import Record01, Processor01, build_report_01


def test_total_01():
    r = Record01(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_01():
    p = Processor01()
    r = Record01(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_01():
    recs = [Record01(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_01(recs)
