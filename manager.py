class Manager:

    def __init__(self):
        self.todo_list = []

    def add_task(self, task):
        for todo in self.todo_list:
            if todo.task == task:
                print(f"'{task}' Already Added.")
                return

        self.todo_list.append(task)
        print(f"'{task}' Added.")

    def delete_task(self, task):
        for todo in self.todo_list:
            if todo.task == task:
                self.todo_list.remove(todo)
                print(f"'{task}' Removed.")
                return

        print(f"'{task}' Not Found.")

    def view_all_tasks(self):
        if len(self.todo_list) == 0:
            print("No Task/s")
            return

        for index, todo in enumerate(self.todo_list, start=1):
            status = "Done" if todo.status else "Not Done"

            print(f"{index}| {todo} : {status}")

    def mark_task_done(self, task):
        for todo in self.todo_list:
            if todo.task == task:
                if not todo.status:
                    todo.mark_task_done()
                    print(f"'{task}' Marked as Done")
                    return

                if todo.status:
                    print(f"'{task}' Already Marked Done")
                    return

        print(f"'{task}' Not Found.")

    def mark_task_not_done(self, task):
        for todo in self.todo_list:
            if todo.task == task:
                if todo.status:
                    todo.mark_task_not_done()
                    print(f"'{task}' Marked as Not Done")
                    return

                if not todo.status:
                    print(f"'{task}' Already Marked Not Done")
                    return

        print(f"'{task}' Not Found.")
