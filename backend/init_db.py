import csv
import sqlite3
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent.parent

CSV_FILE = PROJECT_FOLDER / "data" / "flights.csv"
DATABASE_FILE = PROJECT_FOLDER / "data" / "flights.db"

REQUIRED_COLUMNS = [
    "flight_id",
    "airline",
    "flight_number",
    "origin",
    "destination",
    "flight_date",
    "departure_delay_min",
    "status"
]

# Read CSV safely
with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:

    clean_lines = [line for line in file if line.strip()]

    reader = csv.DictReader(clean_lines, skipinitialspace=True)

    if not reader.fieldnames:
        raise ValueError("CSV file is empty or has no header.")

    reader.fieldnames = [
        name.strip() for name in reader.fieldnames
    ]

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in reader.fieldnames
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}. "
            f"Found columns: {reader.fieldnames}"
        )

    flights = []

    for row in reader:
        flights.append({
            column: (row.get(column) or "").strip()
            for column in REQUIRED_COLUMNS
        })


# Create database and table
connection = sqlite3.connect(DATABASE_FILE)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS flights (
    flight_id INTEGER PRIMARY KEY,
    airline TEXT,
    flight_number TEXT,
    origin TEXT,
    destination TEXT,
    flight_date TEXT,
    departure_delay_min INTEGER,
    status TEXT
)
""")

# Replace old records with CSV records
cursor.execute("DELETE FROM flights")

for flight in flights:
    cursor.execute("""
        INSERT INTO flights VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        int(flight["flight_id"]),
        flight["airline"],
        flight["flight_number"],
        flight["origin"],
        flight["destination"],
        flight["flight_date"],
        int(flight["departure_delay_min"]),
        flight["status"]
    ))

connection.commit()

total = cursor.execute(
    "SELECT COUNT(*) FROM flights"
).fetchone()[0]

connection.close()

print(f"SUCCESS! Total flights stored: {total}")
