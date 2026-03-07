from typing import Optional
import json
import urllib.request


def notify_slack(webhook_url: str, text: str) -> Optional[int]:
    if not webhook_url:
        return None

    payload = {"text": text}
    data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        webhook_url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.status