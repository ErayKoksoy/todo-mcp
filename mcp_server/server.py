import sys
from pathlib import Path
import logging

# Bepaal de root van het project
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Voeg de projectroot toe aan Python's zoekpaden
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
    """Voeg een nieuwe taak toe aan de todo-lijst.

        Args:
            title: Korte omschrijving van de taak.
            due_date: deadline in formaat DD-MM-JJJJ (optioneel).
    """
    task = storage.add_task(title, due_date)
    logging.info(f'Taak toegevoegd: {task.to_dict()}')  # Logging toegevoegd
    return task.to_dict()

@mcp.tool()
def list_tasks(status: str = "all") -> list[dict]:
    """Lijst alle taken op basis van hun status.

        Args:
            status: "all", "open" of "done".
    """
    tasks = storage.list_tasks(status)
    logging.info(f'Taken opgevraagd met status "{status}": {len(tasks)} gevonden.')  # Logging toegevoegd
    return [t.to_dict() for t in tasks]

@mcp.tool()
def toggle_task(task_id: int) -> dict | None:
    """Wijzig de status van een taak (open <-> gedaan) op basis van zijn ID.

        Args:
            task_id: ID van de taak waarvan de status gewijzigd moet worden.
    """
    task = storage.toggle_task(task_id)
    if task:
        logging.info(f'Taak gewijzigd: {task.to_dict()}')  # Logging toegevoegd
    else:
        logging.warning(f'Taak met ID {task_id} niet gevonden voor wijziging.')  # Logging toegevoegd
    return task.to_dict() if task else None

@mcp.tool()
def get_task(task_id: int) -> dict | None:
    """Haal een taak op basis van zijn ID.

        Args:
            task_id: ID van de taak die opgehaald moet worden.
    """
    tasks = storage.list_tasks()
    for t in tasks:
        if t.id == task_id:
            logging.info(f'Taak opgehaald: {t.to_dict()}')  # Logging toegevoegd
            return t.to_dict()
    logging.warning(f'Taak met ID {task_id} niet gevonden.')  # Logging toegevoegd
    return None

@mcp.tool()
def delete_task(task_id: int) -> bool:
    """Verwijder een taak op basis van zijn ID.

        Args:
            task_id: ID van de taak die verwijderd moet worden.
    """
    success = storage.delete_task(task_id)
    if success:
        logging.info(f'Taak met ID {task_id} verwijderd.')  # Logging toegevoegd
    else:
        logging.warning(f'Taak met ID {task_id} niet gevonden voor verwijdering.')  # Logging toegevoegd
    return success

if __name__ == "__main__":
    mcp.run(transport="stdio")