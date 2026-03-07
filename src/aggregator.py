from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, List, Tuple

from .models import SaleRow


@dataclass(frozen=True)
class StoreSummary:
    store: str
    total_qty: int
    total_amount: int


def filter_by_month(rows: List[SaleRow], month: str) -> List[SaleRow]:
    # month: "YYYY-MM"
    y = int(month[:4])
    m = int(month[5:7])

    out: List[SaleRow] = []
    for r in rows:
        if r.date.year == y and r.date.month == m:
            out.append(r)
    return out


def summarize_by_store(rows: List[SaleRow]) -> Tuple[List[StoreSummary], int, int]:
    qty_map: Dict[str, int] = defaultdict(int)
    amount_map: Dict[str, int] = defaultdict(int)

    for r in rows:
        qty_map[r.store] += r.qty
        amount_map[r.store] += r.amount

    summaries: List[StoreSummary] = []
    for store in sorted(qty_map.keys()):
        summaries.append(
            StoreSummary(
                store=store,
                total_qty=qty_map[store],
                total_amount=amount_map[store],
            )
        )

    grand_qty = sum(s.total_qty for s in summaries)
    grand_amount = sum(s.total_amount for s in summaries)
    return summaries, grand_qty, grand_amount