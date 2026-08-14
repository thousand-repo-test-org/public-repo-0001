from src.service_16 import Record16, Processor16, build_report_16


def test_total_16():
    r = Record16(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_16():
    p = Processor16()
    r = Record16(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_16():
    recs = [Record16(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_16(recs)
