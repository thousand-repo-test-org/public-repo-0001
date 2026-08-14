"""Service module 20: order/inventory processing with intentional variety for review."""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Record20:
    id: int
    name: str
    qty: int = 0
    price_cents: int = 0
    tags: list = field(default_factory=list)

    def total(self) -> int:
        return self.qty * self.price_cents


class Processor20:
    def __init__(self, tax_rate: float = 0.0825):
        self.tax_rate = tax_rate
        self._cache: dict = {}

    def apply_discount(self, record: Record20, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("pct out of range")
        base = record.total()
        return int(base - base * (pct / 100.0))

    def with_tax(self, amount_cents: int) -> int:
        return int(amount_cents * (1 + self.tax_rate))

    def summarize(self, records: list) -> dict:
        out = {"count": 0, "gross": 0, "net": 0}
        for r in records:
            out["count"] += 1
            out["gross"] += r.total()
            out["net"] += self.with_tax(r.total())
            self._cache[r.id] = r
        return out

    def find(self, rid: int) -> Optional[Record20]:
        return self._cache.get(rid)


def build_report_20(records: list) -> str:
    p = Processor20()
    s = p.summarize(records)
    return f"records={s['count']} gross={s['gross']} net={s['net']}"
