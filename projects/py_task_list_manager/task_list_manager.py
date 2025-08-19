import sys
import uuid
import json

PRIORITY_LEVELS = ["high", "medium", "low"]
STATUS_GROUP = ["done", "to do"]

def save_data(task_list):
    with open("tasks.json", "w") as file:
        json.dump(task_list, file, indent=4)

def load_data(filename="tasks.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except Exception as e:
        print(f"Error loading data: {e}")
        return {}

def add_task(name, priority, status, task_list):
    task_id = str(uuid.uuid4())
    task_list[task_id] = {"name": name, "priority": priority, "status": status}
    return task_list

def remove_task(task_id, task_list):
    if task_id in task_list:
        del task_list[task_id]
    return task_list

def mark_task(task_id, task_list):
    if task_id not in task_list:
        print("Task not found.")
        return task_list
    task_list[task_id]["status"] = "done"
    return task_list

def change_priority(task_id, task_list):
    if task_id not in task_list:
        print("Task not found.")
        return task_list
    while True:
        new_priority = input("Enter new priority (high, medium, low): ")
        if new_priority in PRIORITY_LEVELS:
            task_list[task_id]["priority"] = new_priority
            break
        else:
            print("Invalid input.")
    return task_list

def change_name(task_id, task_list):
    if task_id not in task_list:
        print("Task not found.")
        return task_list
    while True:
        new_name = input("Enter new task name: ").strip()
        if new_name:
            task_list[task_id]["name"] = new_name
            break
        else:
            print("Name cannot be empty.")
    return task_list

def show_tasks(task_list):
    print("\n{:<36} {:<20} {:<10} {:<10}".format("Task ID", "Name", "Priority", "Status"))
    print("=" * 80)
    for task_id, data in task_list.items():
        print("{:<36} {:<20} {:<10} {:<10}".format(task_id, data["name"], data["priority"], data["status"]))

def filter_tasks(status=None, priority=None, task_list=None):
    return {
        task_id: data
        for task_id, data in task_list.items()
        if (not status or data["status"] == status) and (not priority or data["priority"] == priority)
    }

def show_filtered(filtered_tasks):
    if filtered_tasks:
        print("\nFiltered Tasks:")
        for tid, data in filtered_tasks.items():
            print(f"{tid}: {data['name']} - {data['priority']} - {data['status']}")
    else:
        print("No matching tasks.")

def main():
    task_list = load_data()

    while True:
        print("\n1. Add task")
        print("2. Remove task")
        print("3. Mark task as done")
        print("4. Show all tasks")
        print("5. Save and exit")
        print("6. Change task priority")
        print("7. Change task name")
        print("8. Filter tasks")

        choice = input("Choose an option: ")
        error_clock = 0

        if choice == "1":
            name = input("Task name: ")
            while True:
                priority = input("Priority (high, medium, low): ")
                if priority in PRIORITY_LEVELS:
                    break
                print("Invalid priority.")
            task_list = add_task(name, priority, "to do", task_list)

        elif choice == "2":
            task_id = input("Task ID to remove: ")
            while task_id not in task_list:
                error_clock += 1
                if error_clock >= 3:
                    print("Too many errors. Exiting removal.")
                    break
                task_id = input("Invalid ID. Try again: ")
            else:
                task_list = remove_task(task_id, task_list)
                print("Task removed.")

        elif choice == "3":
            task_id = input("Task ID to mark as done: ")
            while task_id not in task_list:
                error_clock += 1
                if error_clock >= 3:
                    print("Too many errors. Exiting.")
                    break
                task_id = input("Invalid ID. Try again: ")
            else:
                task_list = mark_task(task_id, task_list)
                print("Task marked as done.")

        elif choice == "4":
            show_tasks(task_list)

        elif choice == "5":
            save_data(task_list)
            print("Saved. Exiting.")
            sys.exit()

        elif choice == "6":
            task_id = input("Task ID: ")
            task_list = change_priority(task_id, task_list)

        elif choice == "7":
            task_id = input("Task ID: ")
            task_list = change_name(task_id, task_list)

        elif choice == "8":
            filter_input = input("Filter by (e.g. 'done high'): ").lower().strip()
            status = priority = None
            for word in filter_input.split():
                if word in STATUS_GROUP:
                    status = word
                elif word in PRIORITY_LEVELS:
                    priority = word
            filtered = filter_tasks(status, priority, task_list)
            show_filtered(filtered)

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
