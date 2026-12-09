"""Helpers for reading and writing CSV files."""

import csv

def read_csv(path):
    """Return the rows of a CSV file, or an empty list if it is missing."""
    try:
        with open(path, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []

def write_csv(path, fields, rows):
    """Write a list of dictionaries to a CSV file."""
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
