from src.service_14 import Record14, Processor14, build_report_14


def test_total_14():
    r = Record14(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_14():
    p = Processor14()
    r = Record14(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_14():
    recs = [Record14(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_14(recs)
