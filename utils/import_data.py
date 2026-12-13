
import csv
import json


def import_students_csv(file):

    try:
        content = file.stream.read().decode("utf-8-sig")

        rows = csv.DictReader(content.splitlines())

        return list(rows)

    except (UnicodeDecodeError, csv.Error):
        raise ValueError("Invalid CSV file or encoding.")


def import_students_json(file):

    try:
        content = file.stream.read().decode("utf-8-sig")

        data = json.loads(content)

        if not isinstance(data, list):
            raise ValueError("JSON file must contain a list of students.")

        if not all(isinstance(item, dict) for item in data):
            raise ValueError("Each student record must be an object.")

        return data

    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("Invalid JSON file.")
