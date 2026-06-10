class Todo:

    def __init__(self, task):
        self.task = task
        self.status = False

    def mark_task_done(self):
        self.status = True

    def mark_task_not_done(self):
        self.status = False

    def __str__(self):
        return f"{self.task}"
