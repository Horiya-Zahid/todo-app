"""Task management business logic."""

from .models import Task
from .validators import validate_title, validate_description


class TaskManager:
    """Manages todo tasks with CRUD operations.

    Attributes:
        _tasks: Internal storage mapping task IDs to Task objects
        _next_id: Counter for generating unique task IDs
    """

    def __init__(self) -> None:
        """Initialize TaskManager with empty task storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task with given title and description.

        Args:
            title: Task title (will be validated and stripped)
            description: Optional task description (defaults to empty string)

        Returns:
            The newly created Task object

        Raises:
            ValueError: If validation fails
        """
        validated_title = validate_title(title)
        validated_description = validate_description(description)

        task = Task(
            id=self._next_id,
            title=validated_title,
            description=validated_description,
            completed=False
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The task ID to look up

        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks in storage.

        Returns:
            List of all Task objects (empty list if no tasks)
        """
        return list(self._tasks.values())

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> Task:
        """Update title and/or description of an existing task.

        Args:
            task_id: ID of the task to update
            title: New title (if provided, will be validated)
            description: New description (if provided, will be validated)

        Returns:
            The updated Task object

        Raises:
            ValueError: If task not found or validation fails
        """
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist.")

        if title is not None:
            validated_title = validate_title(title)
            task.title = validated_title

        if description is not None:
            validated_description = validate_description(description)
            task.description = validated_description

        return task

    def delete_task(self, task_id: int) -> bool:
        """Permanently remove a task from storage.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as completed.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            The updated Task object

        Raises:
            ValueError: If task not found
        """
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist.")
        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark incomplete

        Returns:
            The updated Task object

        Raises:
            ValueError: If task not found
        """
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist.")
        task.completed = False
        return task
