class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, description):
        task = {"description": description, "completed": False}
        self.tasks.append(task)
        return task

    def list_tasks(self):
        return self.tasks

    def complete_task(self, index):
        if index < 0 or index >= len(self.tasks):
            raise IndexError("Task index out of range")
        self.tasks[index]["completed"] = True

    def remove_task(self, index):
        if index < 0 or index >= len(self.tasks):
            raise IndexError("Task index out of range")
        return self.tasks.pop(index)


if __name__ == "__main__":
    todo = TodoList()

    while True:
        print("\n1. Add task\n2. List tasks\n3. Complete task\n4. Remove task\n5. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            desc = input("Task description: ").strip()
            todo.add_task(desc)
            print("Task added.")
        elif choice == "2":
            tasks = todo.list_tasks()
            if not tasks:
                print("No tasks.")
            for i, task in enumerate(tasks):
                status = "x" if task["completed"] else " "
                print(f"[{status}] {i}: {task['description']}")
        elif choice == "3":
            index = int(input("Task index to complete: "))
            todo.complete_task(index)
            print("Task marked complete.")
        elif choice == "4":
            index = int(input("Task index to remove: "))
            todo.remove_task(index)
            print("Task removed.")
        elif choice == "5":
            break
