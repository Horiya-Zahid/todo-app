"""Command-line user interface for todo application."""

from .manager import TaskManager
from .models import Task
from .validators import validate_task_id


def display_menu() -> None:
    """Display the main menu with all available operations."""
    print("\n=== Todo Manager ===")
    print("1. Add new task")
    print("2. View all tasks")
    print("3. Update task")
    print("4. Mark task complete")
    print("5. Mark task incomplete")
    print("6. Delete task")
    print("7. Exit")


def get_menu_choice() -> int:
    """Get and validate menu choice from user.

    Returns:
        Valid menu choice (1-7)

    Note:
        Re-prompts user until valid input is provided
    """
    while True:
        try:
            choice = input("\nEnter your choice: ").strip()
            choice_num = int(choice)
            if 1 <= choice_num <= 7:
                return choice_num
            else:
                print("Invalid choice. Please select a valid option (1-7).")
        except ValueError:
            print("Invalid choice. Please select a valid option (1-7).")


def get_task_input() -> tuple[str, str]:
    """Prompt user for task title and description.

    Returns:
        Tuple of (title, description)

    Note:
        Re-prompts user if validation fails
    """
    while True:
        try:
            title = input("Enter task title: ")
            description = input("Enter task description (optional): ")
            return title, description
        except ValueError as e:
            print(f"Error: {e}")


def display_tasks(tasks: list[Task]) -> None:
    """Display all tasks with their details.

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("\nNo tasks exist.")
        return

    print("\n=== Your Tasks ===")
    for task in tasks:
        status = "[✓]" if task.completed else "[ ]"
        print(f"\n{status} Task ID: {task.id}")
        print(f"Title: {task.title}")
        if task.description:
            print(f"Description: {task.description}")


def get_task_id() -> int:
    """Prompt user for task ID and validate.

    Returns:
        Valid task ID as integer

    Note:
        Re-prompts user until valid input is provided
    """
    while True:
        try:
            task_id_input = input("Enter task ID: ").strip()
            task_id = validate_task_id(task_id_input)
            return task_id
        except ValueError as e:
            print(f"Error: {e}")


def get_update_input() -> tuple[int, str | None, str | None]:
    """Prompt user for task update information.

    Returns:
        Tuple of (task_id, new_title or None, new_description or None)

    Note:
        Re-prompts user if validation fails
    """
    task_id = get_task_id()

    print("Leave blank to keep current value.")

    title_input = input("Enter new title (or press Enter to skip): ").strip()
    title = title_input if title_input else None

    description_input = input("Enter new description (or press Enter to skip): ")
    description = description_input if description_input else None

    if title is None and description is None:
        print("No changes specified.")
        return task_id, None, None

    return task_id, title, description


def display_success(message: str) -> None:
    """Display success message to user.

    Args:
        message: Success message to display
    """
    print(f"\n✓ {message}")


def display_error(message: str) -> None:
    """Display error message to user.

    Args:
        message: Error message to display
    """
    print(f"\n✗ Error: {message}")


def run_app() -> None:
    """Main application loop.

    Manages the todo application lifecycle including:
    - Creating TaskManager instance
    - Displaying menu
    - Getting user input
    - Executing operations
    - Handling errors
    """
    manager = TaskManager()
    running = True

    print("Welcome to Todo Manager!")

    while running:
        display_menu()
        choice = get_menu_choice()

        try:
            if choice == 1:
                # Add new task
                title, description = get_task_input()
                task = manager.add_task(title, description)
                display_success(f"Task added successfully with ID {task.id}.")

            elif choice == 2:
                # View all tasks
                tasks = manager.get_all_tasks()
                display_tasks(tasks)

            elif choice == 3:
                # Update task
                task_id, title, description = get_update_input()
                if title is not None or description is not None:
                    task = manager.update_task(task_id, title, description)
                    display_success(f"Task {task_id} updated successfully.")

            elif choice == 4:
                # Mark task complete
                task_id = get_task_id()
                task = manager.mark_complete(task_id)
                display_success(f"Task {task_id} marked as complete.")

            elif choice == 5:
                # Mark task incomplete
                task_id = get_task_id()
                task = manager.mark_incomplete(task_id)
                display_success(f"Task {task_id} marked as incomplete.")

            elif choice == 6:
                # Delete task
                task_id = get_task_id()
                if manager.delete_task(task_id):
                    display_success(f"Task {task_id} deleted successfully.")
                else:
                    display_error(f"Task with ID {task_id} does not exist.")

            elif choice == 7:
                # Exit
                print("\nGoodbye! Your tasks will not be saved.")
                running = False

        except ValueError as e:
            display_error(str(e))
        except Exception as e:
            display_error(f"An unexpected error occurred: {e}")
