from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    due_date: str | None = None
    created_at: str = ""

    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().isoformat(timespec="seconds")

    def to_dict(self) -> dict:
        return asdict(self)
