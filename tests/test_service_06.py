from src.service_06 import Record06, Processor06, build_report_06


def test_total_06():
    r = Record06(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_06():
    p = Processor06()
    r = Record06(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_06():
    recs = [Record06(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_06(recs)
