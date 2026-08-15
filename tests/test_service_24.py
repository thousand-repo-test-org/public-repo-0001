from src.service_24 import Record24, Processor24, build_report_24


def test_total_24():
    r = Record24(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_24():
    p = Processor24()
    r = Record24(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_24():
    recs = [Record24(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_24(recs)
