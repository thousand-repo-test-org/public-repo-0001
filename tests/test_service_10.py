from src.service_10 import Record10, Processor10, build_report_10


def test_total_10():
    r = Record10(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_10():
    p = Processor10()
    r = Record10(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_10():
    recs = [Record10(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_10(recs)
