import csv
from pathlib import Path
from typing import List

from .aggregator import StoreSummary


def write_store_report_csv(
    output_dir: Path,
    month: str,
    summaries: List[StoreSummary],
    grand_qty: int,
    grand_amount: int,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / f"report_{month}.csv"

    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month", month])
        w.writerow([])
        w.writerow(["store", "total_qty", "total_amount"])

        for s in summaries:
            w.writerow([s.store, s.total_qty, s.total_amount])

        w.writerow([])
        w.writerow(["TOTAL", grand_qty, grand_amount])

    return out_path