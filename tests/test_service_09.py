from src.service_09 import Record09, Processor09, build_report_09


def test_total_09():
    r = Record09(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_09():
    p = Processor09()
    r = Record09(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_09():
    recs = [Record09(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_09(recs)
