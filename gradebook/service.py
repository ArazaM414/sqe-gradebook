"""Application services for managing students and their grades."""

from .models import Student, validate_score
from .storage import JsonStudentStorage


class GradebookService:
    """Business logic separated from the command-line interface."""

    def __init__(self, storage: JsonStudentStorage) -> None:
        self.storage = storage
        self.students = storage.load()

    def _save(self) -> None:
        self.storage.save(self.students)

    def add_student(self, student_id: str, name: str) -> Student:
        if self.find_student(student_id) is not None:
            raise ValueError(f"Student ID '{student_id}' already exists.")
        student = Student(student_id, name)
        self.students.append(student)
        self._save()
        return student

    def list_students(self) -> list[Student]:
        return sorted(self.students, key=lambda item: item.student_id.casefold())

    def find_student(self, student_id: str) -> Student | None:
        target = student_id.strip().casefold()
        return next(
            (student for student in self.students
             if student.student_id.casefold() == target),
            None,
        )

    def add_score(self, student_id: str, subject: str, score: float) -> Student:
        student = self.find_student(student_id)
        if student is None:
            raise ValueError(f"No student found with ID '{student_id}'.")
        subject = subject.strip()
        if not subject:
            raise ValueError("Subject name cannot be empty.")
        student.scores[subject] = validate_score(score)
        self._save()
        return student

    def delete_student(self, student_id: str) -> None:
        student = self.find_student(student_id)
        if student is None:
            raise ValueError(f"No student found with ID '{student_id}'.")
        self.students.remove(student)
        self._save()

    def class_average(self) -> float:
        graded = [student.average for student in self.students if student.scores]
        return round(sum(graded) / len(graded), 2) if graded else 0.0
