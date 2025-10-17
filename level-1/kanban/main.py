from typing import Dict
from . import models


STATUSES = [models.TaskStatus.TODO, models.TaskStatus.IN_PROGRESS, models.TaskStatus.DONE]


def show_board(project: models.Project):
    print(f"\n=== {project.name} ===")
    for s in STATUSES:
        print(f"\n{s}:")
        tasks = project.get_tasks_by_status(s)
        if not tasks:
            print("  (no tasks)")
            continue
        for i, t in enumerate(tasks, 1):
            ass = f" @ {t.assignee.username}" if t.assignee else ""
            print(f"  [{i}] {t.title}{ass} - {t.description}")


def pick_from_list(items):
    for i, it in enumerate(items, 1):
        print(f"  {i}. {it}")
    choice = input("Choose number (or empty to cancel): ").strip()
    if not choice:
        return None
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(items):
            return idx
    except Exception:
        pass
    print("Invalid choice.")
    return None


def main_loop():
    users: Dict[str, models.User] = {}
    project = models.Project("Kanban")

    MENU = {
        "1": "Show board",
        "2": "Add user",
        "3": "Remove user",
        "4": "Add task",
        "5": "Move task",
        "6": "Assign task",
        "7": "Remove task",
        "8": "Quit",
    }

    while True:
        print("\n--- Kanban menu ---")
        for k, v in MENU.items():
            print(f"{k}. {v}")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            show_board(project)

        elif choice == "2":
            uname = input("Username: ").strip()
            if not uname:
                print("Username cannot be empty")
                continue
            if uname in users:
                print("User already exists")
                continue
            email = input("Email (optional): ").strip()
            users[uname] = models.User(uname, email)
            print(f"Added user {uname}")

        elif choice == "3":
            if not users:
                print("No users to remove")
                continue
            names = list(users.keys())
            idx = pick_from_list([f"{n} ({users[n].email})" for n in names])
            if idx is not None:
                uname = names[idx]
                # unassign tasks
                for t in project.tasks:
                    if t.assignee and t.assignee.username == uname:
                        t.assignee = None
                users.pop(uname, None)
                print(f"Removed {uname} and unassigned their tasks")

        elif choice == "4":
            title = input("Task title: ").strip()
            if not title:
                print("Title required")
                continue
            desc = input("Description (optional): ").strip()
            print("Select status:")
            sidx = pick_from_list(STATUSES)
            if sidx is None:
                sidx = 0
            status = models.Status(STATUSES[sidx])
            assignee = None
            if users:
                print("Assign to user? (choose or empty to skip)")
                names = list(users.keys())
                aidx = pick_from_list([f"{n} ({users[n].email})" for n in names])
                if aidx is not None:
                    assignee = users[names[aidx]]
            task = models.Task(title, desc, status, assignee)
            project.add_task(task)
            print("Task added")

        elif choice == "5":
            if not project.tasks:
                print("No tasks to move")
                continue
            t_idx = pick_from_list([f"[{t.status}] {t.title}" for t in project.tasks])
            if t_idx is None:
                continue
            print("Choose new status:")
            sidx = pick_from_list(STATUSES)
            if sidx is None:
                continue
            project.tasks[t_idx].status = models.Status(STATUSES[sidx])
            print("Task moved")

        elif choice == "6":
            if not project.tasks:
                print("No tasks to assign")
                continue
            if not users:
                print("No users to assign to")
                continue
            t_idx = pick_from_list([f"[{t.status}] {t.title}" for t in project.tasks])
            if t_idx is None:
                continue
            names = list(users.keys())
            aidx = pick_from_list([f"{n} ({users[n].email})" for n in names])
            if aidx is None:
                continue
            project.tasks[t_idx].assignee = users[names[aidx]]
            print("Task assigned")

        elif choice == "7":
            if not project.tasks:
                print("No tasks to remove")
                continue
            t_idx = pick_from_list([f"[{t.status}] {t.title}" for t in project.tasks])
            if t_idx is None:
                continue
            removed = project.tasks.pop(t_idx)
            print(f"Removed task: {removed.title}")

        elif choice == "8":
            print("Exiting...")
            break

        else:
            print("Unknown option")


if __name__ == "__main__":
    main_loop()
