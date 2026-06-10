from manager import Manager
from todo import Todo


def menu():
    print("=-=-=-Todo App-=-=-=")
    print("1. Add task")
    print("2. Delete task")
    print("3. View All tasks")
    print("4. Mark Task Done")
    print("5. Mark Task Not Done")
    print("6. Exit")


def main():

    manager = Manager()

    while True:
        menu()
        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                add_task = input("Enter Task: ").capitalize()
                print()
                task = Todo(add_task)
                manager.add_task(task)

            case 2:
                task = input("Enter Task: ").capitalize()
                manager.delete_task(task)
                print()

            case 3:
                print()
                print("=-=-=-Todo List-=-=-=")
                manager.view_all_tasks()
                print()

            case 4:
                print("=-=-=-Marks Task Done-=-=-=")
                manager.view_all_tasks()
                print()
                task = input("Enter Task: ").capitalize()
                manager.mark_task_done(task)
                print()

            case 5:
                print("=-=-=-Mark Task Not Done-=-=-=")
                manager.view_all_tasks()
                print()
                task = input("Enter Task: ").capitalize()
                manager.mark_task_not_done(task)
                print()

            case 6:
                print("=-=-=-Exiting Program-=-=-=")
                break


if __name__ == "__main__":
    main()
