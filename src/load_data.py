"""
import csv


def load_data():
    with open("data/source.scv", "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return data


if __name__ == "__main__":
    data = load_data()

    print("Количество записей:", len(data))
    print("Первая запись:", data[0])
"""

import csv
from pathlib import Path


def load_data():
    project_dir = Path(__file__).resolve().parent.parent
    file_path = project_dir / "data" / "source.csv"

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)