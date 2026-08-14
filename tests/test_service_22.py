from src.service_22 import Record22, Processor22, build_report_22


def test_total_22():
    r = Record22(1, "a", qty=3, price_cents=100)
    assert r.total() == 300


def test_discount_22():
    p = Processor22()
    r = Record22(2, "b", qty=2, price_cents=500)
    assert p.apply_discount(r, 10) == 900


def test_report_22():
    recs = [Record22(i, str(i), qty=i, price_cents=100) for i in range(1, 5)]
    assert "records=4" in build_report_22(recs)
