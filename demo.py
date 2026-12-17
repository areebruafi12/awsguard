"""Read-only AWSGuard portfolio API. Every event is synthetic."""
import json
from collections import Counter
from pathlib import Path

from fastapi import FastAPI

app = FastAPI(title="AWSGuard | Portfolio Demo")
EVENTS = json.loads(Path(__file__).with_name("sample_events.json").read_text(encoding="utf-8"))


@app.get("/status")
def status():
    return {"mode": "synthetic", "aws_connected": False, "poller_running": False}


@app.get("/events")
def events():
    return {"synthetic": True, "events": EVENTS[:10]}


@app.get("/threat-summary")
def threat_summary():
    recent = EVENTS[:50]
    counts = Counter(event["mitre_tactic"] for event in recent)
    return {
        "synthetic": True,
        "top_tactics": [{"tactic": tactic, "count": count} for tactic, count in counts.most_common(5)],
        "top_actors": [],
        "max_active_level": max((event["active_level"] for event in recent), default=0),
        "total_events": len(recent),
    }
