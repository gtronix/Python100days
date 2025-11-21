#!/usr/bin/env python3

import sys

class ToDoApp:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        if task:
            self.tasks.append(task)
            print(f'Task added: {task}')
        else:
            print('Task cannot be empty.')

    def list_tasks(self):
        if self.tasks:
            print('To-Do List:')
            for index, task in enumerate(self.tasks, start=1):
                print(f'{index}. {task}')
        else:
            print('No tasks in the to-do list.')

    def remove_task(self, task_number):
        if 1 <= task_number <= len(self.tasks):
            removed_task = self.tasks.pop(task_number - 1)
            print(f'Task removed: {removed_task}')
        else:
            print('Invalid task number.')

    def run(self):
        while True:
            print('\nOptions:')
            print('1. Add task')
            print('2. List tasks')
            print('3. Remove task')
            print('4. Exit')
            choice = input('Choose an option: ')

            if choice == '1':
                task = input('Enter the task: ')
                self.add_task(task)
            elif choice == '2':
                self.list_tasks()
            elif choice == '3':
                try:
                    task_number = int(input('Enter the task number to remove: '))
                    self.remove_task(task_number)
                except ValueError:
                    print('Please enter a valid number.')
            elif choice == '4':
                print('Exiting the ToDo application.')
                break
            else:
                print('Invalid option. Please try again.')

if __name__ == '__main__':
    app = ToDoApp()
    app.run()
