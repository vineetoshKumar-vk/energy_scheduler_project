from energy_scheduler import Job

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, burst, deadline, priority):
        task = Job(name, burst, deadline, priority)
        self.tasks.append(task)

    def get_schedule(self, algorithm="Energy", time_quantum=1):
        if algorithm == "FCFS":
            scheduled = sorted(self.tasks, key=lambda x: x.id)
        elif algorithm == "SRTF":
            scheduled = sorted(self.tasks, key=lambda x: x.burst_time)
        elif algorithm == "STF":
            scheduled = sorted(self.tasks, key=lambda x: x.burst_time)
        elif algorithm == "RR":
            scheduled = self.round_robin(self.tasks.copy(), time_quantum)
        else:  # Energy-Efficient
            scheduled = sorted(self.tasks, key=lambda x: x.energy_score())

        total_energy = sum(t.energy_score() for t in scheduled)
        schedule_names = [t.name for t in scheduled]

        return schedule_names, total_energy

    def round_robin(self, tasks, tq):
        """Round Robin scheduler"""
        scheduled = []
        queue = tasks.copy()
        while queue:
            task = queue.pop(0)
            if task.burst_time > tq:
                task_copy = Job(task.name, tq, task.deadline, task.priority)
                scheduled.append(task_copy)
                task.burst_time -= tq
                queue.append(task)
            else:
                scheduled.append(task)
        return scheduled
