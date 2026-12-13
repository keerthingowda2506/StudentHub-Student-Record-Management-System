
import csv
import json
import os

from datetime import datetime


def export_students_csv(students, file_path):

    fieldnames = [
        "student_id",
        "name",
        "email",
        "phone",
        "gender",
        "age",
        "course",
        "year",
        "address",
        "marks",
        "created_at"
    ]

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for student in students:

            writer.writerow({
                "student_id": student.student_id,
                "name": student.name,
                "email": student.email,
                "phone": student.phone,
                "gender": student.gender,
                "age": student.age,
                "course": student.course,
                "year": student.year,
                "address": student.address,
                "marks": student.marks,
                "created_at": (
                    student.created_at.isoformat()
                    if student.created_at else ""
                )
            })


def export_students_json(students, file_path):

    student_data = []

    for student in students:

        student_data.append({
            "student_id": student.student_id,
            "name": student.name,
            "email": student.email,
            "phone": student.phone,
            "gender": student.gender,
            "age": student.age,
            "course": student.course,
            "year": student.year,
            "address": student.address,
            "marks": student.marks,
            "created_at": (
                student.created_at.isoformat()
                if student.created_at else ""
            )
        })

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(student_data, file, indent=4)
