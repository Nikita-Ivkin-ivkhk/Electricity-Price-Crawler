import json
import requests
import os
from dotenv import load_dotenv

load_dotenv()

LOKI_URL = os.getenv("LOKI_URL")

def to_loki_logs(periods):
    logs = []

    for p in periods:
        logs.append({
            "stream": "electricity",
            "values": [
                [
                    str(p["start"] * 1_000_000_000),
                    json.dumps({
                        "start": p["start"],
                        "end": p["end"],
                        "prices": p["prices"],
                        "min": min(p["prices"]),
                        "max": max(p["prices"]),
                        "avg": sum(p["prices"]) / len(p["prices"])
                    })
                ]
            ]
        })

    return logs


def push_to_loki(periods):
    if periods is None:
        print("Periods not found")
        return

    payload = {
        "streams": to_loki_logs(periods)
    }

    r = requests.post(LOKI_URL, json=payload)
    print(r.status_code, r.text)