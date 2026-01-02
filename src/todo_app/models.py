"""Data models for todo application."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique positive integer identifier
        title: Task title (1-200 characters, non-empty after stripping)
        description: Optional task description (0-1000 characters)
        completed: Whether the task is completed (defaults to False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate task attributes after initialization.

        Raises:
            ValueError: If validation fails
        """
        if self.id <= 0:
            raise ValueError("Task ID must be a positive integer")
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty")
        if len(self.title) > 200:
            raise ValueError("Title too long (max 200 characters)")
        if len(self.description) > 1000:
            raise ValueError("Description too long (max 1000 characters)")
