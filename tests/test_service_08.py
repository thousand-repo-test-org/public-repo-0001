from src.service_08 import Record08, Processor08, build_report_08


def test_total_08():
    r = Record08(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_08():
    p = Processor08()
    r = Record08(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_08():
    recs = [Record08(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_08(recs)
