class Status:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Status(name={self.name})"
    
class TaskStatus:
    TODO = "To Do"
    IN_PROGRESS = "In Progress"
    DONE = "Done"

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    def __repr__(self):
        return f"User(username={self.username}, email={self.email})"
    
class Task:
    def __init__(self, title, description, status: Status = TaskStatus.TODO, assignee: User = None):
        self.title = title
        self.description = description
        self.status = status
        self.assignee = assignee

    def __repr__(self):
        return f"Task(title={self.title}, description={self.description}, status={self.status})"
    
class Project:
    def __init__(self, name):
        self.name = name
        self.tasks = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def task_count(self):
        return len(self.tasks)
    
    def get_tasks_by_status(self, status_name: str):
        return [task for task in self.tasks if task.status.name == "todo"]
    
    def get_all_statuses(self):
        return list(set(task.status.name for task in self.tasks))
    
    def get_all_users(self):
        return list(set(task.assignee for task in self.tasks if task.assignee is not None))
    
    def get_all_tasks_for_user(self, username: str):
        return [task for task in self.tasks if task.assignee and task.assignee.username == username]

    def __repr__(self):
        return f"Project(name={self.name}, tasks={self.tasks})"