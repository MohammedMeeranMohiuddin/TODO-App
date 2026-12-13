
import json
import os
from pathlib import Path

if os.name == "nt":
    APP_DATA = Path(os.environ.get("APPDATA") or Path.home()) / "TODO-App"
else:
    APP_DATA = Path.home() / "Library" / "Application Support" / "TODO-App"
APP_DATA.mkdir(parents=True, exist_ok=True)

DATA_FILE = APP_DATA / "data.json"
CLEAR_COMMAND = "cls" if os.name == "nt" else "clear"


class TODO_App:
    def __init__(self) -> None:
        self.options = [
            'View Tasks',
            'Add Task',
            'Mark As Complete',
            'Remove Tasks',
            'Exit'
        ]

        self.running = True
        self.user_input = None
        self.tasks = self.get_tasks()

        self.task_dict = {
            'task': None,
            'completed': False
        }

    def get_tasks(self):
        try:
            with open(DATA_FILE, "r") as data:
                return json.load(data)

        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def print_tasks(self):
        '''Prints the tasks'''

        print('\n---------------------------------------------')
        print('-------------------Tasks---------------------\n')

        if not self.tasks:
            print('No tasks available.')

        for index, task in enumerate(self.tasks):
            print(f"{index + 1}. {task['task']} | Completed = {task['completed']}")

        print('----------------------------------------------')

    def add_task(self):
        '''Adds tasks to the list'''

        while True:
            user_input = input('Enter The Task: ').strip()

            if user_input:
                break

            print('Enter A Valid Task')

        task = self.task_dict.copy()
        task['task'] = user_input

        self.tasks.append(task)
        self.save_data()

    def save_data(self):
        '''Saves the data'''

        with open(DATA_FILE, 'w') as data:
            json.dump(self.tasks, data, indent=4)

    def get_task_index(self):
        '''Gets and validates the task index'''

        if not self.tasks:
            print('No tasks available.')
            return None

        while True:
            try:
                loc_input = int(input('Enter The Task Number: '))

                if 1 <= loc_input <= len(self.tasks):
                    return loc_input - 1

                print(f'Enter A Number Between 1 and {len(self.tasks)}')

            except ValueError:
                print('Enter A Valid Number')

    def mark_as_complete(self):
        '''Marks a task as complete'''

        self.print_tasks()

        loc_input = self.get_task_index()

        if loc_input is not None:
            self.tasks[loc_input]['completed'] = True
            self.save_data()
            print('Task marked as complete!')

    def remove_task(self):
        '''Removes a task'''

        self.print_tasks()

        loc_input = self.get_task_index()

        if loc_input is not None:
            self.tasks.pop(loc_input)
            self.save_data()
            print('Task removed!')

    def run(self):
        while self.running:
            print('---------------------------------------------')

            for index, option in enumerate(self.options):
                print(f'{index + 1}. {option}')

            print('---------------------------------------------')

            try:
                self.user_input = int(input('Enter An Option Number: ')) - 1

                match self.user_input:
                    case 0:
                        os.system(CLEAR_COMMAND)
                        self.print_tasks()

                    case 1:
                        os.system(CLEAR_COMMAND)
                        self.add_task()

                    case 2:
                        os.system(CLEAR_COMMAND)
                        self.mark_as_complete()

                    case 3:
                        os.system(CLEAR_COMMAND)
                        self.remove_task()

                    case 4:
                        os.system(CLEAR_COMMAND)
                        self.running = False

                    case _:
                        os.system(CLEAR_COMMAND)
                        print('Enter A Valid Input')

            except ValueError:
                os.system(CLEAR_COMMAND)
                print('Enter A Valid Number')


App = TODO_App()
App.run()
