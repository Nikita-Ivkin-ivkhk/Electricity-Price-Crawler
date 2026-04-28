import json
import requests
import os
from dotenv import load_dotenv

load_dotenv()

LOKI_URL = os.getenv("LOKI_URL")

def to_loki_logs(periods):
    streams = []

    for p in periods:
        values = []

        for point in p["prices"]:
            log_line = json.dumps({
                "price": point["price"],
                "timestamp": point["timestamp"],
                "period_start": p["start"],
                "period_end": p["end"]
            })

            # Loki требует nanoseconds
            values.append([
                str(point["timestamp"] * 1_000_000_000),
                log_line
            ])

        streams.append({
            "stream": {
                "job": "electricity"
            },
            "values": values
        })

    return streams


def push_to_loki(periods):
    if periods is None:
        print("Periods not found")
        return

    payload = {
        "streams": to_loki_logs(periods)
    }
    print("Pushing to Loki...")

    try:
        r = requests.post(LOKI_URL, json=payload)
        print(r.status_code, r.text)
    except Exception as e:
        print("Error pushing to Loki:", e)
