from pathlib import Path

from src.config_loader import load_config
from src.logger_setup import setup_logger
from src.normalizer import load_and_normalize_csv
from src.aggregator import filter_by_month, summarize_by_store
from src.reporter import write_store_report_csv
from src.notifier import notify_slack


def main():
    cfg = load_config("config.yaml")
    logger = setup_logger(Path("logs"))

    logger.info("start monthly report")
    logger.info(f"target month={cfg.month}")

    # input フォルダのCSVを全部読む（複数あってもOK）
    if not cfg.input_dir.exists():
        raise FileNotFoundError(f"input_dir not found: {cfg.input_dir}")

    csv_files = sorted(cfg.input_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"{cfg.input_dir} にCSVがありません")

    all_rows = []
    all_errors = []

    for p in csv_files:
        rows, errors = load_and_normalize_csv(p)
        all_rows.extend(rows)
        all_errors.extend(errors)
        logger.info(f"loaded {p.name}: ok={len(rows)} err={len(errors)}")

    # 対象月に絞る
    month_rows = filter_by_month(all_rows, cfg.month)
    logger.info(f"rows in month={len(month_rows)}")

    summaries, grand_qty, grand_amount = summarize_by_store(month_rows)
    out_path = write_store_report_csv(cfg.output_dir, cfg.month, summaries, grand_qty, grand_amount)
    logger.info(f"report written: {out_path}")

    # エラーがあったらログにまとめて出す（CSVは止めずに完走）
    if all_errors:
        logger.warning(f"errors={len(all_errors)} (show first 5)")
        for e in all_errors[:5]:
            logger.warning(e)

    # Slack通知（設定がある時だけ）
    text = f"月次レポート生成完了 {cfg.month}\n出力: {out_path.name}\n合計金額: {grand_amount}円"
    status = notify_slack(cfg.slack_webhook_url, text)
    if status:
        logger.info(f"slack notified: status={status}")

    logger.info("done")


if __name__ == "__main__":
    main()