"""JSON file persistence for GradeBook records."""

import json
from pathlib import Path

from .models import Student


class StorageError(Exception):
    """Raised when student data cannot be read or written."""


class JsonStudentStorage:
    """Load and save student records in a human-readable JSON file."""

    def __init__(self, file_path: str | Path = "data/students.json") -> None:
        self.file_path = Path(file_path)

    def load(self) -> list[Student]:
        if not self.file_path.exists():
            return []
        try:
            raw_data = json.loads(self.file_path.read_text(encoding="utf-8"))
            if not isinstance(raw_data, list):
                raise ValueError("The data file must contain a JSON list.")
            return [Student.from_dict(item) for item in raw_data]
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            raise StorageError(f"Could not load student data: {exc}") from exc

    def save(self, students: list[Student]) -> None:
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            payload = [student.to_dict() for student in students]
            self.file_path.write_text(
                json.dumps(payload, indent=4, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except OSError as exc:
            raise StorageError(f"Could not save student data: {exc}") from exc
