from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class SaleRow:
    date: date
    store: str
    item: str
    qty: int
    price: int  # 1個あたりの単価（円）

    @property
    def amount(self) -> int:
        return self.qty * self.price