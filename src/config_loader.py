from dataclasses import dataclass
from pathlib import Path
import yaml


@dataclass(frozen=True)
class AppConfig:
    input_dir: Path
    output_dir: Path
    month: str  # YYYY-MM
    slack_webhook_url: str


def load_config(path: str = "config.yaml") -> AppConfig:
    p = Path(path)
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}

    input_dir = Path(data.get("input_dir", "input"))
    output_dir = Path(data.get("output_dir", "output"))
    month = data.get("month", "")
    slack = data.get("slack_webhook_url", "") or ""

    if not month or len(month) != 7 or month[4] != "-":
        raise ValueError("config.yaml の month は 'YYYY-MM' 形式で指定してください。例: 2026-01")

    return AppConfig(
        input_dir=input_dir,
        output_dir=output_dir,
        month=month,
        slack_webhook_url=slack,
    )