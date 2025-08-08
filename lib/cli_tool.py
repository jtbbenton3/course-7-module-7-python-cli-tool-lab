# lib/cli_tool.py
import argparse
from lib.models import Task, User

# In-memory store for this process
users = {}

def add_task(args):
    user = users.get(args.user)
    if user is None:
        user = User(args.user)
        users[args.user] = user
    task = Task(args.title)
    user.add_task(task)

def complete_task(args):
    user = users.get(args.user)
    if not user:
        print("❌ User not found.")
        return
    for task in user.tasks:
        if task.title == args.title:
            task.complete()
            return
    print("❌ Task not found.")

def build_parser():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command")

    # add-task
    add_parser = subparsers.add_parser("add-task", help="Add a new task")
    add_parser.add_argument("user")
    add_parser.add_argument("title")
    add_parser.set_defaults(func=add_task)

    # complete-task (not used by the test, but included for completeness)
    complete_parser = subparsers.add_parser("complete-task", help="Complete a task")
    complete_parser.add_argument("user")
    complete_parser.add_argument("title")
    complete_parser.set_defaults(func=complete_task)

    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()