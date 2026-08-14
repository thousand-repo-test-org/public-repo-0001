from src.service_03 import Record03, Processor03, build_report_03


def test_total_03():
    r = Record03(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_03():
    p = Processor03()
    r = Record03(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_03():
    recs = [Record03(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_03(recs)
