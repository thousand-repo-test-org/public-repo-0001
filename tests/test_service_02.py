from src.service_02 import Record02, Processor02, build_report_02


def test_total_02():
    r = Record02(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_02():
    p = Processor02()
    r = Record02(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_02():
    recs = [Record02(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_02(recs)
