"""Input validation functions for todo application."""


def validate_title(title: str) -> str:
    """Validate and normalize task title.

    Args:
        title: The title string to validate

    Returns:
        Normalized title (stripped of leading/trailing whitespace)

    Raises:
        ValueError: If title is empty after stripping or exceeds 200 characters
    """
    normalized = title.strip()
    if not normalized:
        raise ValueError("Title cannot be empty")
    if len(normalized) > 200:
        raise ValueError("Title too long (max 200 characters)")
    return normalized


def validate_description(description: str) -> str:
    """Validate task description.

    Args:
        description: The description string to validate

    Returns:
        Description unchanged (no stripping to preserve formatting)

    Raises:
        ValueError: If description exceeds 1000 characters
    """
    if len(description) > 1000:
        raise ValueError("Description too long (max 1000 characters)")
    return description


def validate_task_id(task_id_input: str) -> int:
    """Validate and parse task ID from user input.

    Args:
        task_id_input: The task ID string from user input

    Returns:
        Task ID as positive integer

    Raises:
        ValueError: If input is not a valid positive integer
    """
    try:
        task_id = int(task_id_input)
        if task_id <= 0:
            raise ValueError
        return task_id
    except ValueError:
        raise ValueError("Invalid ID. Please enter a valid task number.")
