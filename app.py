# from flask import Flask, jsonify, request
# from flask_cors import CORS
# import psutil

# app = Flask(__name__)
# CORS(app)

# # -----------------------------
# # Scheduler Algorithms
# # -----------------------------

# def fcfs(tasks):
#     """First Come First Serve"""
#     return sorted(tasks, key=lambda x: x["id"])

# def srtf(tasks):
#     """Shortest Remaining Time First"""
#     return sorted(tasks, key=lambda x: x["burst_time"])

# def stf(tasks):
#     """Shortest Task First (by burst time)"""
#     return sorted(tasks, key=lambda x: x["burst_time"])

# def rr(tasks, time_quantum=1):
#     """Round Robin Scheduling"""
#     scheduled = []
#     queue = tasks.copy()
#     while queue:
#         task = queue.pop(0)
#         if task["burst_time"] > time_quantum:
#             task_copy = task.copy()
#             task_copy["burst_time"] = time_quantum
#             scheduled.append(task_copy)
#             task["burst_time"] -= time_quantum
#             queue.append(task)
#         else:
#             scheduled.append(task)
#     return scheduled

# def energy_efficient_scheduler(tasks):
#     """Energy-Efficient Scheduler"""
#     for task in tasks:
#         bt = task["burst_time"]
#         pr = task["priority"]
#         dl = task["deadline"]
#         task["energy_score"] = (bt * 0.4) + (pr * 0.3) + (dl * 0.3)
#     return sorted(tasks, key=lambda x: x["energy_score"])

# # -----------------------------
# # Routes
# # -----------------------------

# @app.route("/schedule", methods=["POST"])
# def schedule_tasks():
#     data = request.json
#     tasks = data.get("tasks", [])
#     algo = data.get("algorithm", "Energy")
#     tq = int(data.get("time_quantum", 1))

#     if algo == "FCFS":
#         scheduled = fcfs(tasks)
#     elif algo == "SRTF":
#         scheduled = srtf(tasks)
#     elif algo == "STF":
#         scheduled = stf(tasks)
#     elif algo == "RR":
#         scheduled = rr(tasks, tq)
#     else:  # default Energy
#         scheduled = energy_efficient_scheduler(tasks)

#     return jsonify({"scheduled_order": scheduled})


# @app.route("/cpu", methods=["GET"])
# def cpu_usage():
#     cpu_percent = psutil.cpu_percent(interval=1)
#     freq = psutil.cpu_freq()
#     return jsonify({
#         "cpu_usage": cpu_percent,
#         "cpu_frequency": freq.current
#     })


# @app.route("/", methods=["GET"])
# def home():
#     return jsonify({"message": "Energy Efficient CPU Scheduler API Running"})


# @app.route("/processes")
# def list_processes():
#     processes = []
#     for p in psutil.process_iter(['pid', 'name', 'cpu_percent']):
#         try:
#             info = p.info
#             processes.append({
#                 "pid": info["pid"],
#                 "name": info["name"],
#                 "cpu": info["cpu_percent"]
#             })
#         except:
#             continue
#     return jsonify(processes)


# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5500)




# -----------------------NEW CODE BY PERPEXILTY



# from flask import Flask, jsonify, request
# from flask_cors import CORS
# import psutil

# app = Flask(__name__)
# CORS(app)


# # -----------------------------
# # Scheduler Algorithms
# # -----------------------------

# def fcfs(tasks):
#     """First Come First Serve"""
#     tasks_sorted = sorted(tasks, key=lambda x: x["id"])
#     time = 0
#     scheduled = []
#     for t in tasks_sorted:
#         start = time
#         finish = time + t["burst_time"]
#         waiting = start
#         turnaround = finish
#         time = finish
#         scheduled.append({
#             **t,
#             "start": start,
#             "finish": finish,
#             "waiting": waiting,
#             "turnaround": turnaround
#         })
#     avg_wait = sum(p["waiting"] for p in scheduled) / len(scheduled)
#     avg_tat = sum(p["turnaround"] for p in scheduled) / len(scheduled)
#     return scheduled, avg_wait, avg_tat


# def srtf(tasks):
#     """Shortest Remaining Time First"""
#     tasks_sorted = sorted(tasks, key=lambda x: x["burst_time"])
#     time = 0
#     scheduled = []
#     for t in tasks_sorted:
#         start = time
#         finish = time + t["burst_time"]
#         waiting = start
#         turnaround = finish
#         time = finish
#         scheduled.append({
#             **t,
#             "start": start,
#             "finish": finish,
#             "waiting": waiting,
#             "turnaround": turnaround
#         })
#     avg_wait = sum(p["waiting"] for p in scheduled) / len(scheduled)
#     avg_tat = sum(p["turnaround"] for p in scheduled) / len(scheduled)
#     return scheduled, avg_wait, avg_tat


# def stf(tasks):
#     """Shortest Task First"""
#     return srtf(tasks)


# def rr(tasks, time_quantum=1):
#     """Round Robin Scheduling"""
#     scheduled = []
#     queue = [t.copy() for t in tasks]
#     time = 0
#     while queue:
#         task = queue.pop(0)
#         if task["burst_time"] > time_quantum:
#             task_copy = task.copy()
#             task_copy["burst_time"] = time_quantum
#             task_copy["start"] = time
#             task_copy["finish"] = time + time_quantum
#             task_copy["waiting"] = task_copy["start"]
#             task_copy["turnaround"] = task_copy["finish"]
#             scheduled.append(task_copy)
#             task["burst_time"] -= time_quantum
#             time += time_quantum
#             queue.append(task)
#         else:
#             task["start"] = time
#             task["finish"] = time + task["burst_time"]
#             task["waiting"] = task["start"]
#             task["turnaround"] = task["finish"]
#             scheduled.append(task)
#             time += task["burst_time"]
#     avg_wait = sum(p["waiting"] for p in scheduled) / len(scheduled)
#     avg_tat = sum(p["turnaround"] for p in scheduled) / len(scheduled)
#     return scheduled, avg_wait, avg_tat


# def energy_dvfs_scheduler(tasks):
#     """Energy-Efficient Scheduler with DVFS"""
#     # Frequencies and power model
#     freqs = [0.5, 0.75, 1.0]
#     power_factor = 1.0  # Adjust as needed

#     scheduled_tasks = []
#     current_time = 0
#     total_energy = 0.0

#     for task in sorted(tasks, key=lambda t: (t['deadline'], -t['priority'])):
#         slack = task['deadline'] - current_time - task['burst_time']
#         # DVFS frequency decision
#         if slack <= 0 or task['priority'] >= 8:
#             freq = 1.0
#         elif slack < task['burst_time']:
#             freq = 0.75
#         else:
#             freq = 0.5

#         exec_time = task['burst_time'] / freq
#         energy = power_factor * (freq ** 3) * exec_time

#         task_entry = {
#             'id': task['id'],
#             'name': task.get('name', f'Task{task["id"]}'),
#             'burst_time': task['burst_time'],
#             'deadline': task['deadline'],
#             'priority': task['priority'],
#             'start': current_time,
#             'finish': current_time + exec_time,
#             'waiting': current_time,
#             'turnaround': current_time + exec_time,
#             'freq': freq,
#             'energy': energy
#         }

#         scheduled_tasks.append(task_entry)
#         current_time += exec_time
#         total_energy += energy

#     avg_waiting = sum(t['waiting'] for t in scheduled_tasks) / len(scheduled_tasks)
#     avg_turnaround = sum(t['turnaround'] for t in scheduled_tasks) / len(scheduled_tasks)

#     return scheduled_tasks, total_energy, avg_waiting, avg_turnaround


# # -----------------------------
# # Routes
# # -----------------------------

# @app.route("/schedule", methods=["POST"])
# def schedule_tasks():
#     data = request.json
#     tasks = data.get("tasks", [])
#     algo = data.get("algorithm", "Energy")
#     tq = int(data.get("time_quantum", 1))

#     if algo == "FCFS":
#         scheduled, avg_wait, avg_tat = fcfs(tasks)
#         total_energy = 0
#     elif algo == "SRTF":
#         scheduled, avg_wait, avg_tat = srtf(tasks)
#         total_energy = 0
#     elif algo == "STF":
#         scheduled, avg_wait, avg_tat = stf(tasks)
#         total_energy = 0
#     elif algo == "RR":
#         scheduled, avg_wait, avg_tat = rr(tasks, tq)
#         total_energy = 0
#     else:  # Energy-Efficient with DVFS
#         scheduled, total_energy, avg_wait, avg_tat = energy_dvfs_scheduler(tasks)

#     return jsonify({
#         "scheduled_order": scheduled,
#         "total_energy": total_energy,
#         "avg_waiting_time": avg_wait,
#         "avg_turnaround_time": avg_tat
#     })


# @app.route("/cpu", methods=["GET"])
# def cpu_usage():
#     cpu_percent = psutil.cpu_percent(interval=1)
#     freq = psutil.cpu_freq()
#     return jsonify({
#         "cpu_usage": cpu_percent,
#         "cpu_frequency": freq.current
#     })


# @app.route("/", methods=["GET"])
# def home():
#     return jsonify({"message": "Energy Efficient CPU Scheduler API Running"})


# @app.route("/processes")
# def list_processes():
#     processes = []
#     for p in psutil.process_iter(['pid', 'name', 'cpu_percent']):
#         try:
#             info = p.info
#             processes.append({
#                 "pid": info["pid"],
#                 "name": info["name"],
#                 "cpu": info["cpu_percent"]
#             })
#         except:
#             continue
#     return jsonify(processes)


# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5500)


# ----------------------------3 third new CODE BY PERPEXITY

from flask import Flask, jsonify, request
from flask_cors import CORS
import psutil

app = Flask(__name__)
CORS(app)

POWER_FACTOR = 1.0      # for energy model
FIXED_FREQ = 1.0        # fixed freq for non-energy algorithms


# -----------------------------
# Helper: energy at given freq
# -----------------------------
def compute_energy(burst_time, freq):
    exec_time = burst_time / freq
    power = POWER_FACTOR * (freq ** 3)
    return power * exec_time, exec_time


# -----------------------------
# Scheduler Algorithms
# -----------------------------

def fcfs(tasks):
    """First Come First Serve with fixed frequency energy"""
    tasks_sorted = sorted(tasks, key=lambda x: x["id"])
    time = 0
    scheduled = []
    for t in tasks_sorted:
        energy, exec_time = compute_energy(t["burst_time"], FIXED_FREQ)

        start = time
        finish = time + exec_time
        waiting = start
        turnaround = finish
        time = finish

        scheduled.append({
            **t,
            "start": start,
            "finish": finish,
            "waiting": waiting,
            "turnaround": turnaround,
            "freq": FIXED_FREQ,
            "energy": energy
        })

    avg_wait = sum(p["waiting"] for p in scheduled) / len(scheduled)
    avg_tat = sum(p["turnaround"] for p in scheduled) / len(scheduled)
    total_energy = sum(p["energy"] for p in scheduled)
    return scheduled, avg_wait, avg_tat, total_energy


def srtf(tasks):
    """Shortest Remaining Time First (non-preemptive approx) with fixed frequency"""
    tasks_sorted = sorted(tasks, key=lambda x: x["burst_time"])
    time = 0
    scheduled = []
    for t in tasks_sorted:
        energy, exec_time = compute_energy(t["burst_time"], FIXED_FREQ)

        start = time
        finish = time + exec_time
        waiting = start
        turnaround = finish
        time = finish

        scheduled.append({
            **t,
            "start": start,
            "finish": finish,
            "waiting": waiting,
            "turnaround": turnaround,
            "freq": FIXED_FREQ,
            "energy": energy
        })

    avg_wait = sum(p["waiting"] for p in scheduled) / len(scheduled)
    avg_tat = sum(p["turnaround"] for p in scheduled) / len(scheduled)
    total_energy = sum(p["energy"] for p in scheduled)
    return scheduled, avg_wait, avg_tat, total_energy


def stf(tasks):
    """Shortest Task First (same as SRTF non-preemptive here)"""
    return srtf(tasks)


def rr(tasks, time_quantum=1):
    """Round Robin Scheduling with fixed frequency energy"""
    scheduled = []
    queue = [t.copy() for t in tasks]
    time = 0

    while queue:
        task = queue.pop(0)
        if task["burst_time"] > time_quantum:
            # slice of tq
            slice_bt = time_quantum
            energy, exec_time = compute_energy(slice_bt, FIXED_FREQ)

            task_copy = {
                **task,
                "burst_time": slice_bt,
                "start": time,
                "finish": time + exec_time,
                "waiting": time,          # simple model: arrival=0
                "turnaround": time + exec_time,
                "freq": FIXED_FREQ,
                "energy": energy
            }
            scheduled.append(task_copy)

            task["burst_time"] -= time_quantum
            time += exec_time
            queue.append(task)
        else:
            # last slice
            slice_bt = task["burst_time"]
            energy, exec_time = compute_energy(slice_bt, FIXED_FREQ)

            task_final = {
                **task,
                "burst_time": slice_bt,
                "start": time,
                "finish": time + exec_time,
                "waiting": time,
                "turnaround": time + exec_time,
                "freq": FIXED_FREQ,
                "energy": energy
            }
            scheduled.append(task_final)
            time += exec_time

    avg_wait = sum(p["waiting"] for p in scheduled) / len(scheduled)
    avg_tat = sum(p["turnaround"] for p in scheduled) / len(scheduled)
    total_energy = sum(p["energy"] for p in scheduled)
    return scheduled, avg_wait, avg_tat, total_energy


# def energy_dvfs_scheduler(tasks):
#     """Energy-Efficient Scheduler with DVFS"""
#     scheduled_tasks = []
#     current_time = 0
#     total_energy = 0.0

#     # Sort by (deadline, -priority)
#     for task in sorted(tasks, key=lambda t: (t['deadline'], -t['priority'])):
#         bt = task["burst_time"]
#         dl = task["deadline"]
#         pr = task["priority"]

#         slack = dl - current_time - bt

#         # DVFS policy
#         if slack <= 0 or pr >= 8:
#             freq = 1.0
#         elif slack < bt:
#             freq = 0.75
#         else:
#             freq = 0.5

#         energy, exec_time = compute_energy(bt, freq)

#         start = current_time
#         finish = current_time + exec_time
#         waiting = start
#         turnaround = finish
#         current_time = finish
#         total_energy += energy

#         scheduled_tasks.append({
#             **task,
#             "start": start,
#             "finish": finish,
#             "waiting": waiting,
#             "turnaround": turnaround,
#             "freq": freq,
#             "energy": energy
#         })

#     avg_waiting = sum(t['waiting'] for t in scheduled_tasks) / len(scheduled_tasks)
#     avg_turnaround = sum(t['turnaround'] for t in scheduled_tasks) / len(scheduled_tasks)
#     return scheduled_tasks, avg_waiting, avg_turnaround, total_energy


def energy_dvfs_scheduler(tasks):
    """Energy-Efficient Scheduler with DVFS + deadline miss + utilization"""
    scheduled_tasks = []
    current_time = 0
    total_energy = 0.0
    deadline_misses = 0

    # Sort by (deadline, -priority)
    for task in sorted(tasks, key=lambda t: (t['deadline'], -t['priority'])):
        bt = task["burst_time"]
        dl = task["deadline"]
        pr = task["priority"]

        slack = dl - current_time - bt

        # DVFS policy
        if slack <= 0 or pr >= 8:
            freq = 1.0
        elif slack < bt:
            freq = 0.75
        else:
            freq = 0.5

        energy, exec_time = compute_energy(bt, freq)

        start = current_time
        finish = current_time + exec_time
        waiting = start
        turnaround = finish
        current_time = finish
        total_energy += energy

        if finish > dl:
            deadline_misses += 1

        scheduled_tasks.append({
            **task,
            "start": start,
            "finish": finish,
            "waiting": waiting,
            "turnaround": turnaround,
            "freq": freq,
            "energy": energy
        })

    avg_waiting = sum(t['waiting'] for t in scheduled_tasks) / len(scheduled_tasks)
    avg_turnaround = sum(t['turnaround'] for t in scheduled_tasks) / len(scheduled_tasks)

    miss_ratio = deadline_misses / len(scheduled_tasks) if scheduled_tasks else 0.0
    makespan = current_time
    busy_time = sum(t["burst_time"] for t in tasks)
    cpu_util = (busy_time / makespan) * 100 if makespan > 0 else 0.0

    return scheduled_tasks, avg_waiting, avg_turnaround, total_energy, miss_ratio, cpu_util



# -----------------------------
# Routes
# -----------------------------

# @app.route("/schedule", methods=["POST"])
# def schedule_tasks():
#     data = request.json
#     tasks = data.get("tasks", [])
#     algo = data.get("algorithm", "Energy")
#     tq = int(data.get("time_quantum", 1))

#     if algo == "FCFS":
#         scheduled, avg_wait, avg_tat, total_energy = fcfs(tasks)
#     elif algo == "SRTF":
#         scheduled, avg_wait, avg_tat, total_energy = srtf(tasks)
#     elif algo == "STF":
#         scheduled, avg_wait, avg_tat, total_energy = stf(tasks)
#     elif algo == "RR":
#         scheduled, avg_wait, avg_tat, total_energy = rr(tasks, tq)
#     else:  # Energy-Efficient with DVFS
#         scheduled, avg_wait, avg_tat, total_energy = energy_dvfs_scheduler(tasks)

#     return jsonify({
#         "scheduled_order": scheduled,
#         "total_energy": total_energy,
#         "avg_waiting_time": avg_wait,
#         "avg_turnaround_time": avg_tat
#     })

# ---------------------UPDATED CODE OF ROUTES
# ----------------ROUTES

@app.route("/schedule", methods=["POST"])
def schedule_tasks():
    data = request.json
    tasks = data.get("tasks", [])
    algo = data.get("algorithm", "Energy")
    tq = int(data.get("time_quantum", 1))

    miss_ratio = 0.0
    cpu_util = 0.0

    if algo == "FCFS":
        scheduled, avg_wait, avg_tat, total_energy = fcfs(tasks)
    elif algo == "SRTF":
        scheduled, avg_wait, avg_tat, total_energy = srtf(tasks)
    elif algo == "STF":
        scheduled, avg_wait, avg_tat, total_energy = stf(tasks)
    elif algo == "RR":
        scheduled, avg_wait, avg_tat, total_energy = rr(tasks, tq)
    else:  # Energy-Efficient with DVFS
        scheduled, avg_wait, avg_tat, total_energy, miss_ratio, cpu_util = \
            energy_dvfs_scheduler(tasks)

    return jsonify({
        "scheduled_order": scheduled,
        "total_energy": total_energy,
        "avg_waiting_time": avg_wait,
        "avg_turnaround_time": avg_tat,
        "deadline_miss_ratio": miss_ratio,
        "cpu_utilization": cpu_util
    })





@app.route("/cpu", methods=["GET"])
def cpu_usage():
    cpu_percent = psutil.cpu_percent(interval=1)
    freq = psutil.cpu_freq()
    return jsonify({
        "cpu_usage": cpu_percent,
        "cpu_frequency": freq.current
    })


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
