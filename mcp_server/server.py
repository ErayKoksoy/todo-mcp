import sys
from pathlib import Path
import logging

# Determine the project root.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Add the project root to Python's module search path.
sys.path.insert(0, str(PROJECT_ROOT))

LOG_FILE = PROJECT_ROOT / "mcp_debug.log"

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

from mcp.server.fastmcp import FastMCP
from todo_core import storage

mcp = FastMCP("todo")


@mcp.tool()
def add_task(title: str, due_date: str | None = None) -> dict:
    """Add a new task to the to-do list.

    Args:
        title: A short description of the task.
        due_date: Optional deadline in DD-MM-YYYY format.
    """
    task = storage.add_task(title, due_date)
    logging.info("Task added: %s", task.to_dict())
    return task.to_dict()


@mcp.tool()
def list_tasks(status: str = "all") -> list[dict]:
    """List tasks filtered by their status.

    Args:
        status: "all", "open", or "done".
    """
    tasks = storage.list_tasks(status)
    logging.info('Tasks requested with status "%s": %d found.', status, len(tasks))
    return [task.to_dict() for task in tasks]


@mcp.tool()
def toggle_task(task_id: int) -> dict | None:
    """Toggle a task's status between open and done.

    Args:
        task_id: ID of the task to update.
    """
    task = storage.toggle_task(task_id)
    if task:
        logging.info("Task updated: %s", task.to_dict())
    else:
        logging.warning("Task with ID %s not found.", task_id)
    return task.to_dict() if task else None


@mcp.tool()
def get_task(task_id: int) -> dict | None:
    """Get a task by its ID.

    Args:
        task_id: ID of the task to retrieve.
    """
    tasks = storage.list_tasks()
    for task in tasks:
        if task.id == task_id:
            logging.info("Task retrieved: %s", task.to_dict())
            return task.to_dict()

    logging.warning("Task with ID %s not found.", task_id)
    return None


@mcp.tool()
def delete_task(task_id: int) -> bool:
    """Delete a task by its ID.

    Args:
        task_id: ID of the task to delete.
    """
    success = storage.delete_task(task_id)
    if success:
        logging.info("Task with ID %s deleted.", task_id)
    else:
        logging.warning("Task with ID %s not found.", task_id)
    return success


if __name__ == "__main__":
    mcp.run(transport="stdio")