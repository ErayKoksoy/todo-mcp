import json
from pathlib import Path

from .models import Task

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


def _load() -> list[Task]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return [Task(**item) for item in json.load(f)]


def _save(tasks: list[Task]) -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in tasks], f, indent=2, ensure_ascii=False)


def add_task(title: str, due_date: str | None = None) -> Task:
    tasks = _load()
    new_id = max((t.id for t in tasks), default=0) + 1
    task = Task(id=new_id, title=title.strip(), due_date=due_date or None)
    tasks.append(task)
    _save(tasks)
    return task


def list_tasks(status: str = "all") -> list[Task]:
    tasks = _load()
    if status == "open":
        return [t for t in tasks if not t.done]
    if status == "done":
        return [t for t in tasks if t.done]
    return tasks


def toggle_task(task_id: int) -> Task | None:
    tasks = _load()
    for t in tasks:
        if t.id == task_id:
            t.done = not t.done
            _save(tasks)
            return t
    return None


def delete_task(task_id: int) -> bool:
    tasks = _load()
    remaining = [t for t in tasks if t.id != task_id]
    if len(remaining) == len(tasks):
        return False
    _save(remaining)
    return True
