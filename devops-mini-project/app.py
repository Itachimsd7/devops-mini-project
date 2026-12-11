from collections import defaultdict
import time
from flask import Flask, jsonify, request, g

app = Flask(__name__)
START_TIME = time.time()
REQUEST_COUNT = 0
ENDPOINT_COUNTS = defaultdict(int)
ENDPOINT_LATENCY_SUM = defaultdict(float)
TASKS = [{"id": 1, "title": "Setup DevOps Pipeline", "done": True}]
NEXT_ID = 2


@app.before_request
def before_req():
    g.start_time = time.perf_counter()


@app.after_request
def after_req(response):
    global REQUEST_COUNT
    REQUEST_COUNT += 1
    endpoint = request.endpoint or "unknown"
    key = f"{request.method}:{endpoint}"
    ENDPOINT_COUNTS[key] += 1
    if hasattr(g, "start_time"):
        ENDPOINT_LATENCY_SUM[key] += time.perf_counter() - g.start_time
    return response


@app.route("/")
def index():
    return (
        "<h1>DevOps Mini Project - TaskFlow API</h1>"
        "<p>Status: Running | <a href='/health'>/health</a> | "
        "<a href='/metrics'>/metrics</a> | <a href='/api/tasks'>/api/tasks</a></p>"
    )


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "uptime_seconds": round(time.time() - START_TIME, 2)}), 200


@app.route("/metrics")
def metrics():
    uptime = round(time.time() - START_TIME, 2)
    lines = [
        "# HELP app_requests_total Total HTTP requests",
        "# TYPE app_requests_total counter",
        f"app_requests_total {REQUEST_COUNT}",
        "# HELP app_uptime_seconds Application uptime in seconds",
        "# TYPE app_uptime_seconds gauge",
        f"app_uptime_seconds {uptime}",
        "# HELP app_tasks_total Total tasks stored",
        "# TYPE app_tasks_total gauge",
        f"app_tasks_total {len(TASKS)}",
        "# HELP app_endpoint_requests_total Requests per method and endpoint",
        "# TYPE app_endpoint_requests_total counter",
    ]
    for key, count in sorted(ENDPOINT_COUNTS.items()):
        method, ep = key.split(":", 1)
        lines.append(f'app_endpoint_requests_total{{method="{method}",endpoint="{ep}"}} {count}')
    lines.extend([
        "# HELP app_endpoint_latency_seconds_sum Cumulative request latency in seconds",
        "# TYPE app_endpoint_latency_seconds_sum counter",
    ])
    for key, lat in sorted(ENDPOINT_LATENCY_SUM.items()):
        method, ep = key.split(":", 1)
        lines.append(f'app_endpoint_latency_seconds_sum{{method="{method}",endpoint="{ep}"}} {lat:.6f}')
    return "\n".join(lines) + "\n", 200, {"Content-Type": "text/plain; charset=utf-8"}


@app.route("/api/tasks", methods=["GET", "POST"])
def tasks_collection():
    global NEXT_ID
    if request.method == "POST":
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "Invalid JSON body"}), 400
        title = str(data.get("title", "")).strip()
        if not title:
            return jsonify({"error": "title is required"}), 400
        done = bool(data.get("done", False))
        task = {"id": NEXT_ID, "title": title, "done": done}
        NEXT_ID += 1
        TASKS.append(task)
        return jsonify(task), 201
    return jsonify({"tasks": TASKS}), 200


@app.route("/api/tasks/<int:task_id>", methods=["GET", "PUT", "DELETE"])
def task_item(task_id):
    task = next((t for t in TASKS if t["id"] == task_id), None)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    if request.method == "GET":
        return jsonify(task), 200

    if request.method == "PUT":
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "Invalid JSON body"}), 400
        if "title" in data:
            title = str(data["title"]).strip()
            if not title:
                return jsonify({"error": "title cannot be empty"}), 400
            task["title"] = title
        if "done" in data:
            task["done"] = bool(data["done"])
        return jsonify(task), 200

    TASKS.remove(task)
    return jsonify({"deleted": task_id}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
