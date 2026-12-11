from flask import Flask, jsonify, request
import time

app = Flask(__name__)
START_TIME = time.time()
REQUEST_COUNT = 0
TASKS = [{"id": 1, "title": "Setup DevOps Pipeline", "done": True}]


@app.before_request
def count_requests():
    global REQUEST_COUNT
    REQUEST_COUNT += 1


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
    body = (
        f"# HELP app_requests_total Total HTTP requests\n"
        f"# TYPE app_requests_total counter\n"
        f"app_requests_total {REQUEST_COUNT}\n"
        f"# HELP app_uptime_seconds Application uptime in seconds\n"
        f"# TYPE app_uptime_seconds gauge\n"
        f"app_uptime_seconds {uptime}\n"
        f"# HELP app_tasks_total Total tasks stored\n"
        f"# TYPE app_tasks_total gauge\n"
        f"app_tasks_total {len(TASKS)}\n"
    )
    return body, 200, {"Content-Type": "text/plain; charset=utf-8"}


@app.route("/api/tasks", methods=["GET", "POST"])
def tasks():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        title = data.get("title", "").strip()
        if not title:
            return jsonify({"error": "title is required"}), 400
        task = {"id": len(TASKS) + 1, "title": title, "done": False}
        TASKS.append(task)
        return jsonify(task), 201
    return jsonify({"tasks": TASKS}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
