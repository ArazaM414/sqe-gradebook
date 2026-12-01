"""Domain models and grade rules for the GradeBook application."""

from dataclasses import dataclass, field


def validate_score(score: float) -> float:
    """Return a normalized score, rejecting values outside 0..100."""
    try:
        value = float(score)
    except (TypeError, ValueError) as exc:
        raise ValueError("Score must be a number.") from exc
    if not 0 <= value <= 100:
        raise ValueError("Score must be between 0 and 100.")
    return round(value, 2)


@dataclass
class Student:
    """A student and their marks for individual subjects or assessments."""

    student_id: str
    name: str
    scores: dict[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.student_id = self.student_id.strip()
        self.name = self.name.strip()
        if not self.student_id:
            raise ValueError("Student ID cannot be empty.")
        if not self.name:
            raise ValueError("Student name cannot be empty.")
        cleaned: dict[str, float] = {}
        for subject, score in self.scores.items():
            subject_name = subject.strip()
            if not subject_name:
                raise ValueError("Subject name cannot be empty.")
            cleaned[subject_name] = validate_score(score)
        self.scores = cleaned

    @property
    def average(self) -> float:
        """Calculate the average score, or zero when no marks are recorded."""
        if not self.scores:
            return 0.0
        return round(sum(self.scores.values()) / len(self.scores), 2)

    @property
    def grade(self) -> str:
        """Convert the average into a letter grade."""
        if not self.scores:
            return "N/A"
        if self.average >= 90:
            return "A"
        if self.average >= 80:
            return "B"
        if self.average >= 70:
            return "C"
        if self.average >= 60:
            return "D"
        return "F"

    def to_dict(self) -> dict:
        return {"student_id": self.student_id, "name": self.name, "scores": self.scores}

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(data["student_id"], data["name"], data.get("scores", {}))
