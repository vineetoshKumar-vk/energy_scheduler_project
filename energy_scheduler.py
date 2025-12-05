from flask import Flask, jsonify, request
from flask_cors import CORS
import psutil

app = Flask(__name__)
CORS(app)

# -----------------------------
# Scheduler Algorithms
# -----------------------------

def fcfs(tasks):
    """First Come First Serve"""
    return sorted(tasks, key=lambda x: x["id"])

def srtf(tasks):
    """Shortest Remaining Time First"""
    return sorted(tasks, key=lambda x: x["burst_time"])

def stf(tasks):
    """Shortest Task First (by burst time)"""
    return sorted(tasks, key=lambda x: x["burst_time"])

def rr(tasks, time_quantum=1):
    """Round Robin Scheduling"""
    scheduled = []
    queue = tasks.copy()
    while queue:
        task = queue.pop(0)
        if task["burst_time"] > time_quantum:
            task_copy = task.copy()
            task_copy["burst_time"] = time_quantum
            scheduled.append(task_copy)
            task["burst_time"] -= time_quantum
            queue.append(task)
        else:
            scheduled.append(task)
    return scheduled

def energy_efficient_scheduler(tasks):
    """Energy-Efficient Scheduler"""
    for task in tasks:
        bt = task["burst_time"]
        pr = task["priority"]
        dl = task["deadline"]
        task["energy_score"] = (bt * 0.4) + (pr * 0.3) + (dl * 0.3)
    return sorted(tasks, key=lambda x: x["energy_score"])

# -----------------------------
# Routes
# -----------------------------

@app.route("/schedule", methods=["POST"])
def schedule_tasks():
    data = request.json
    tasks = data.get("tasks", [])
    algo = data.get("algorithm", "Energy")
    tq = int(data.get("time_quantum", 1))

    if algo == "FCFS":
        scheduled = fcfs(tasks)
    elif algo == "SRTF":
        scheduled = srtf(tasks)
    elif algo == "STF":
        scheduled = stf(tasks)
    elif algo == "RR":
        scheduled = rr(tasks, tq)
    else:  # default Energy
        scheduled = energy_efficient_scheduler(tasks)

    return jsonify({"scheduled_order": scheduled})


@app.route("/cpu", methods=["GET"])
def cpu_usage():
    cpu_percent = psutil.cpu_percent(interval=1)
    freq = psutil.cpu_freq()
    return jsonify({
        "cpu_usage": cpu_percent,
        "cpu_frequency": freq.current
    })





    import threading

load_running = False

def cpu_load():
    while load_running:
        for i in range(20_000_000):
            _ = i * i



@app.route("/start_load")
def start_load():
    global load_running
    load_running = True
    threading.Thread(target=cpu_load).start()
    return {"status": "started"}

@app.route("/stop_load")
def stop_load():
    global load_running
    load_running = False
    return {"status": "stopped"}




@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Energy Efficient CPU Scheduler API Running"})


@app.route("/processes")
def list_processes():
    processes = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            info = p.info
            processes.append({
                "pid": info["pid"],
                "name": info["name"],
                "cpu": info["cpu_percent"]
            })
        except:
            continue
    return jsonify(processes)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5500)
