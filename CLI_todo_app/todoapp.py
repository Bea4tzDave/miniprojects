import json
from datetime import datetime
import os
import shutil
from json import JSONDecodeError


DATA_FILE = "task.json"
try:
    with open("tasks.json", "r") as f:
        data : list = json.load(f)
        if data:
            while True:
                choicee = input("We found some old data would you like to keep it? (y/n): ").strip().lower()
                if choicee == "yes":
                    break
                if choicee == "no":
                    data = []
                    with open("tasks.json", "w") as f:
                        json.dump([], f)
                    break
                else:
                    print("Invalid input.")

except (JSONDecodeError, FileNotFoundError):
    with open("tasks.json", "w") as f:
        json.dump([], f)
    data : list = []


class TodoApp:
    task: dict = {}
    functions: list[str] = ["search", "add", "delete", "list", "manual" , "help"]

    @staticmethod
    def manual():
        print("This is your manual for the TodoApp \n1 or Add : To add task \n2 or Search : To Search for a task\n3 or Del : To delete a task\n4 or list : To list all tasks")
        print("Help or Manual : To see the manual")

    @staticmethod
    def store(list_for_file : list, dictionary: dict| None = None):
        if dictionary:
            list_for_file.append(dictionary)
        with open("tasks.json", "w") as f:
            json.dump(list_for_file, f)

    @staticmethod
    def get_description(prompt):
        while True:
            description_gd : str = input(prompt).lower().strip()
            if len(description_gd) == 0:
                print("Please enter a description.")
                continue
            if description_gd.isnumeric():
                print("Please description should consist of only letters.")
                continue
            else:
                break
        return description_gd

    @staticmethod
    def get_matches_for_description(list_for_file: list, description: str, for_del_tasks: bool = False):
        matches_for_search: list[dict] = [task for task in list_for_file if
                                           description in task["Description"].lower().strip()]
        if matches_for_search:
            print(f"{len(matches_for_search)} {'matches' if len(matches_for_search) > 1 else 'match' } found for description '{description}'.")
            for index, task in enumerate(matches_for_search, start=1):
                TodoApp.print_task(task["Description"], task["Time"], index)
            if for_del_tasks:
                return matches_for_search
        else:
            print(f"No matches found for description '{description}'.")


    @staticmethod
    def check(list_for_file: list, is_empty: bool = False):
        if not list_for_file:
            is_empty = True
        return is_empty




    @staticmethod
    def print_task(description: str, time: str, index: int | None = 0):
        print(f"{'1' if not index >= 1 else f'{index}' }. Description: {description.capitalize()} | Time: {time}")


    @classmethod
    def add_task(cls):
        task_description: str = TodoApp.get_description("Enter the description of what you want to do: ")
        while True:
            try:
                task_time: str = input("Enter the time (HH:MM): ").strip()
                datetime.strptime(task_time, "%H:%M")
            except ValueError:
                print("Please enter a valid time.")
                continue
            break
        cls.task = {"Description": task_description, "Time": task_time}
        TodoApp.store(data, cls.task)
        print("Task added.")
        TodoApp.print_task(cls.task["Description"], cls.task["Time"])


    @classmethod
    def search_task(cls):
        empty = TodoApp.check(data)
        if not empty:
            search_description: str = TodoApp.get_description("Enter the description of what you want to search: ")
            TodoApp.get_matches_for_description(data, search_description)
        else:
            print("No tasks has been made. Input 1 or Add to add a new task.")

    @classmethod
    def list_tasks(cls):
        if data:
            for index, task in enumerate(data, start=1):
                TodoApp.print_task(task["Description"], task["Time"], index)
            return
        print("No tasks has been made. Input 1 or Add to add a new task.")

    @classmethod
    def delete_task(cls):
        empty = TodoApp.check(data)

        if not empty:
            delete_description = TodoApp.get_description("Enter the description of what you want to delete: ")
            matches = TodoApp.get_matches_for_description(data, delete_description, for_del_tasks=True)

            if not matches:
                return

            if len(matches) > 1:
                choice = input("Which one do you want to delete? (Enter number or 'all'): ").strip().lower()

                if choice == "all":
                    data[:] = [task for task in data if task not in matches]
                    print(f"All tasks matching '{delete_description}' deleted.")

                elif choice.isdigit():
                    index = int(choice) - 1
                    if 0 <= index < len(matches):
                        target = matches[index]
                        data.remove(target)
                        print(f"Task {choice} deleted.")
                    else:
                        print(f"Invalid number. Enter a number between 1 and {len(matches)}.")

                else:
                    print("Invalid input. Enter a number or 'all'.")

            elif len(matches) == 1:
                choice = input("Do you want to delete this task? (y/n): ").strip().lower()

                if choice in ("y", "yes"):
                    target = matches[0]
                    print(f"Description: {target['Description']} | Time: {target['Time']} has been deleted.")
                    data.remove(target)

                elif choice in ("n", "no"):
                    print("This task is not deleted")

                else:
                    print("Invalid input.")
            TodoApp.store(data)

        else:
            print("No tasks has been made. Input 1 or Add to add a new task.")

    def __getitem__(self, item):
        mapping : dict = {
            self.add_task: ("1", "add"),
            self.search_task: ("2", "search"),
            self.delete_task: ("3", "delete"),
            self.list_tasks: ("4", "list"),
            TodoApp.manual: ("help", "manual")
        }
        for function , commands in mapping.items():
            for command in commands:
                if item == command:
                    return function()
        else:
            for func in self.functions:
                if item in func:
                    return f"Key '{item}' not found. Perhaps you meant '{func.capitalize()}'?\nInput 'help or manual' to see the manual"
            return f"Key '{item}' not found."



todo_app = TodoApp()
TodoApp.manual()
while True:
    key: str = input("Enter your key: ").strip().lower()
    print(todo_app[key])