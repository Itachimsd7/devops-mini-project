import time
import urllib.request
import json

HEALTH_URL = "http://127.0.0.1:5000/health"
METRICS_URL = "http://127.0.0.1:5000/metrics"


def check_once():
    try:
        with urllib.request.urlopen(HEALTH_URL, timeout=3) as resp:
            health = json.loads(resp.read().decode())
        with urllib.request.urlopen(METRICS_URL, timeout=3) as resp:
            metrics = resp.read().decode()
        reqs = [line for line in metrics.splitlines() if line.startswith("app_requests_total")]
        print(f"[OK] status={health['status']} uptime={health['uptime_seconds']}s {reqs[0] if reqs else ''}")
        return True
    except Exception as exc:
        print(f"[ALERT] Service unreachable: {exc}")
        return False


if __name__ == "__main__":
    print("Starting TaskFlow basic monitor (3 checks, 1s interval)...")
    for _ in range(3):
        check_once()
        time.sleep(1)
