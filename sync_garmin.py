from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

from garminconnect import Garmin

TODAY = date.today()
YESTERDAY = TODAY - timedelta(days=1)
OUT = Path("output")
OUT.mkdir(exist_ok=True)


def safe_call(client, method_name, *args):
    method = getattr(client, method_name, None)
    if method is None:
        return {"unavailable": f"Client method not found: {method_name}"}
    try:
        return method(*args)
    except Exception as exc:
        return {"error": f"{type(exc).__name__}: {exc}"}


def main():
    client = Garmin()
    client.login()

    report = {
        "date": TODAY.isoformat(),
        "activity_date": YESTERDAY.isoformat(),
        "daily_summary": safe_call(client, "get_user_summary", TODAY.isoformat()),
        "heart_rates": safe_call(client, "get_heart_rates", TODAY.isoformat()),
        "sleep": safe_call(client, "get_sleep_data", YESTERDAY.isoformat()),
        "hrv": safe_call(client, "get_hrv_data", YESTERDAY.isoformat()),
        "body_battery": safe_call(client, "get_body_battery", YESTERDAY.isoformat()),
        "activities": safe_call(
            client, "get_activities_by_date",
            YESTERDAY.isoformat(), YESTERDAY.isoformat()
        ),
        "training_status": safe_call(client, "get_training_status", TODAY.isoformat()),
    }

    path = OUT / f"{TODAY.isoformat()}.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str) + "\n")
    print(f"Created {path}")


if __name__ == "__main__":
    main()
