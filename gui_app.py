import tkinter as tk
from tkinter import messagebox
from task_manager import TaskManager

tm = TaskManager()

def add_task():
    name = entry_name.get()
    burst = entry_burst.get()
    deadline = entry_deadline.get()
    priority = entry_priority.get()

    if name == "" or burst == "" or deadline == "" or priority == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    tm.add_task(name, int(burst), int(deadline), int(priority))
    messagebox.showinfo("Success", f"Task '{name}' added successfully!")

    entry_name.delete(0, tk.END)
    entry_burst.delete(0, tk.END)
    entry_deadline.delete(0, tk.END)
    entry_priority.delete(0, tk.END)


def show_schedule():
    algo = algo_var.get()
    tq = 1
    if algo == "RR":
        try:
            tq = int(entry_quantum.get())
        except:
            messagebox.showerror("Error", "Invalid Time Quantum")
            return

    schedule, energy = tm.get_schedule(algorithm=algo, time_quantum=tq)
    result = f"Execution Order: {schedule}\nTotal Energy Used: {energy}"
    messagebox.showinfo("Schedule Result", result)


# --- GUI WINDOW ---
window = tk.Tk()
window.title("Energy-Efficient CPU Scheduler")
window.geometry("400x450")

title = tk.Label(window, text="CPU Energy Efficient Scheduler", font=("Arial", 16))
title.pack(pady=10)

tk.Label(window, text="Task Name").pack()
entry_name = tk.Entry(window)
entry_name.pack()

tk.Label(window, text="Burst Time").pack()
entry_burst = tk.Entry(window)
entry_burst.pack()

tk.Label(window, text="Deadline").pack()
entry_deadline = tk.Entry(window)
entry_deadline.pack()

tk.Label(window, text="Priority").pack()
entry_priority = tk.Entry(window)
entry_priority.pack()

# --- Algorithm Selection ---
tk.Label(window, text="Scheduling Algorithm").pack(pady=5)
algo_var = tk.StringVar(value="Energy")
algo_menu = tk.OptionMenu(window, algo_var, "Energy", "FCFS", "SRTF", "STF", "RR")
algo_menu.pack()

# Time quantum for RR
tk.Label(window, text="Time Quantum (RR only)").pack()
entry_quantum = tk.Entry(window)
entry_quantum.insert(0, "1")
entry_quantum.pack()

btn_add = tk.Button(window, text="Add Task", command=add_task, bg="lightgreen")
btn_add.pack(pady=10)

btn_show = tk.Button(window, text="Show Schedule", command=show_schedule, bg="lightblue")
btn_show.pack(pady=10)

window.mainloop()

