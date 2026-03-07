import csv
from datetime import datetime
from pathlib import Path
from typing import List, Tuple

from .models import SaleRow


def _to_int(value: str) -> int:
    """
    "150" や "1,200" みたいな文字列を int にする。
    空なら 0 にする（実験用）
    """
    s = (value or "").strip().replace(",", "").replace('"', "")
    if s == "":
        return 0
    return int(s)


def _to_date(value: str):
    s = (value or "").strip()
    return datetime.strptime(s, "%Y-%m-%d").date()


def load_and_normalize_csv(csv_path: Path) -> Tuple[List[SaleRow], List[str]]:
    """
    returns:
      - 正常に読めた行のリスト
      - エラー行の説明（文字列）
    """
    rows: List[SaleRow] = []
    errors: List[str] = []

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for i, raw in enumerate(reader, start=2):  # ヘッダが1行目なので2から
            try:
                d = _to_date(raw.get("date", ""))
                store = (raw.get("store", "") or "").strip()
                item = (raw.get("item", "") or "").strip()
                qty = _to_int(raw.get("qty", ""))
                price = _to_int(raw.get("price", ""))

                # 必須チェック
                if not store:
                    raise ValueError("store が空")
                if not item:
                    raise ValueError("item が空")
                # if qty <= 0:
                #     raise ValueError("qty は1以上")
                # if price <= 0:
                #     raise ValueError("price は1以上")

                rows.append(SaleRow(date=d, store=store, item=item, qty=qty, price=price))

            except Exception as e:
                errors.append(f"{csv_path.name}:{i} 行目 -> {e} / raw={raw}")

    return rows, errors