"""Unit tests for GradeBook domain logic and persistence."""

import tempfile
import unittest
from pathlib import Path

from gradebook.models import Student, validate_score
from gradebook.service import GradebookService
from gradebook.storage import JsonStudentStorage


class StudentModelTests(unittest.TestCase):
    def test_average_and_grade_are_calculated(self):
        student = Student("S01", "Ayesha", {"Math": 90, "Science": 80})
        self.assertEqual(student.average, 85.0)
        self.assertEqual(student.grade, "B")

    def test_student_without_scores_has_no_grade(self):
        student = Student("S02", "Bilal")
        self.assertEqual(student.average, 0.0)
        self.assertEqual(student.grade, "N/A")

    def test_invalid_score_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_score(101)

    def test_empty_student_name_is_rejected(self):
        with self.assertRaises(ValueError):
            Student("S03", "  ")


class GradebookServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        data_file = Path(self.temp_dir.name) / "students.json"
        self.service = GradebookService(JsonStudentStorage(data_file))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_find_student(self):
        self.service.add_student("S10", "Sara")
        self.assertEqual(self.service.find_student("S10").name, "Sara")

    def test_duplicate_student_id_is_rejected(self):
        self.service.add_student("S10", "Sara")
        with self.assertRaises(ValueError):
            self.service.add_student("S10", "Another Student")

    def test_scores_are_saved_and_loaded(self):
        self.service.add_student("S11", "Hamza")
        self.service.add_score("S11", "English", 88)
        reloaded = GradebookService(self.service.storage)
        self.assertEqual(reloaded.find_student("S11").average, 88.0)

    def test_unknown_student_cannot_receive_score(self):
        with self.assertRaises(ValueError):
            self.service.add_score("missing", "Math", 70)

    def test_delete_student(self):
        self.service.add_student("S12", "Noor")
        self.service.delete_student("S12")
        self.assertIsNone(self.service.find_student("S12"))

    def test_class_average_ignores_students_without_scores(self):
        self.service.add_student("S13", "Ali")
        self.service.add_student("S14", "Mina")
        self.service.add_score("S14", "Math", 80)
        self.assertEqual(self.service.class_average(), 80.0)


if __name__ == "__main__":
    unittest.main()
