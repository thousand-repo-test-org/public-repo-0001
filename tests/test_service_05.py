from src.service_05 import Record05, Processor05, build_report_05


def test_total_05():
    r = Record05(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_05():
    p = Processor05()
    r = Record05(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_05():
    recs = [Record05(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_05(recs)
