"""Command-line interface for the GradeBook application."""

import argparse
import sys

from .service import GradebookService
from .storage import JsonStudentStorage, StorageError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gradebook",
        description="Manage student records and calculate academic grades.",
    )
    parser.add_argument(
        "--data", default="data/students.json",
        help="path to the JSON data file (default: data/students.json)",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="register a student")
    add.add_argument("--id", required=True, dest="student_id")
    add.add_argument("--name", required=True)

    commands.add_parser("list", help="list all students")

    show = commands.add_parser("show", help="show one student's details")
    show.add_argument("--id", required=True, dest="student_id")

    score = commands.add_parser("score", help="add or update a subject score")
    score.add_argument("--id", required=True, dest="student_id")
    score.add_argument("--subject", required=True)
    score.add_argument("--score", required=True, type=float)

    delete = commands.add_parser("delete", help="remove a student")
    delete.add_argument("--id", required=True, dest="student_id")

    commands.add_parser("report", help="show class performance summary")
    return parser


def _print_student(student) -> None:
    print(f"ID: {student.student_id}")
    print(f"Name: {student.name}")
    if student.scores:
        print("Scores:")
        for subject, score in sorted(student.scores.items()):
            print(f"  - {subject}: {score:.2f}")
    else:
        print("Scores: No scores recorded")
    print(f"Average: {student.average:.2f}")
    print(f"Grade: {student.grade}")


def run(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        service = GradebookService(JsonStudentStorage(args.data))
        if args.command == "add":
            student = service.add_student(args.student_id, args.name)
            print(f"Student '{student.name}' registered successfully.")
        elif args.command == "list":
            students = service.list_students()
            if not students:
                print("No student records found.")
            else:
                print(f"{'ID':<14} {'NAME':<24} {'AVERAGE':>9} {'GRADE':>7}")
                print("-" * 58)
                for student in students:
                    average = f"{student.average:.2f}" if student.scores else "-"
                    print(f"{student.student_id:<14} {student.name:<24} {average:>9} {student.grade:>7}")
        elif args.command == "show":
            student = service.find_student(args.student_id)
            if student is None:
                raise ValueError(f"No student found with ID '{args.student_id}'.")
            _print_student(student)
        elif args.command == "score":
            student = service.add_score(args.student_id, args.subject, args.score)
            print(f"Score saved. Current average: {student.average:.2f} ({student.grade})")
        elif args.command == "delete":
            service.delete_student(args.student_id)
            print(f"Student '{args.student_id}' deleted successfully.")
        elif args.command == "report":
            students = service.list_students()
            graded = [student for student in students if student.scores]
            print(f"Total students: {len(students)}")
            print(f"Students with grades: {len(graded)}")
            print(f"Class average: {service.class_average():.2f}")
            if graded:
                top = max(graded, key=lambda student: student.average)
                print(f"Top student: {top.name} ({top.student_id}) - {top.average:.2f}")
        return 0
    except (ValueError, StorageError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
