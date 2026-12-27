import os
import re

import requests


def _serverchan_url(sendkey: str) -> str:
    key = sendkey.strip()
    if key.startswith("scx-"):
        match = re.match(r"^scx-([1-9][0-9]{0,19})-(.+)$", key)
        if not match:
            raise ValueError("invalid ServerChan Max sendkey")
        return f"https://{match.group(1)}.max.ft07.com/{key}.send"
    if key.startswith("sctp"):
        match = re.match(r"^sctp(\d+)t", key)
        if not match:
            raise ValueError("invalid ServerChan3 sendkey")
        return f"https://{match.group(1)}.push.ft07.com/send/{key}.send"
    return f"https://sctapi.ftqq.com/{key}.send"


def send_serverchan(title: str, desp: str) -> bool:
    """Send a ServerChan notification; skip when SERVER3_SEND_KEY is unset."""
    sendkey = os.getenv("SERVER3_SEND_KEY", "").strip()
    if not sendkey:
        return False

    try:
        url = _serverchan_url(sendkey)
        response = requests.post(
            url,
            json={"title": title, "desp": desp},
            headers={"Content-Type": "application/json;charset=utf-8"},
            timeout=20,
        )
        response.raise_for_status()
        result = response.json()
        if result.get("code") not in (0, None):
            raise RuntimeError(f"ServerChan code={result.get('code')}")
        print("ServerChan notification sent")
        return True
    except Exception as exc:  # noqa: BLE001
        # Do not log the request URL or exception text: they contain the SendKey.
        if isinstance(exc, requests.HTTPError) and exc.response is not None:
            print(f"ServerChan notification failed: HTTP {exc.response.status_code}")
        else:
            print(f"ServerChan notification failed: {type(exc).__name__}")
        return False
