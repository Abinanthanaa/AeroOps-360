
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import io
import csv
from pathlib import Path

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

app.secret_key = "aeroops360-demo-key"

DATABASE_FILE = Path(__file__).resolve().parent.parent / "data" / "flights.db"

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


def get_database_connection():
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
@app.route("/search")
def home():

    connection = get_database_connection()

    all_flights = [
        dict(flight)
        for flight in connection.execute(
            "SELECT * FROM flights"
        ).fetchall()
    ]

    connection.close()

    flights = all_flights.copy()

    # Search flights
    search_query = request.args.get("search", "").strip().lower()

    if search_query:
        flights = [
            flight for flight in flights
            if search_query in flight["airline"].lower()
            or search_query in flight["flight_number"].lower()
            or search_query in flight["origin"].lower()
            or search_query in flight["destination"].lower()
        ]

    # Filter by status
    status_filter = request.args.get("status", "").strip()

    if status_filter in ["On Time", "Delayed"]:
        flights = [
            flight for flight in flights
            if flight["status"] == status_filter
        ]

    # Filter by airline
    airline_filter = request.args.get("airline", "").strip()

    if airline_filter:
        flights = [
            flight for flight in flights
            if flight["airline"] == airline_filter
        ]

    # Filter by date
    date_filter = request.args.get("flight_date", "").strip()

    if date_filter:
        flights = [
            flight for flight in flights
            if flight["flight_date"] == date_filter
        ]

    # Sort flights by delay
    sort_filter = request.args.get("sort", "").strip()

    if sort_filter == "highest":
        flights.sort(
            key=lambda flight: int(flight["departure_delay_min"]),
            reverse=True
        )

    elif sort_filter == "lowest":
        flights.sort(
            key=lambda flight: int(flight["departure_delay_min"])
        )

    # Airline dropdown
    airline_names = sorted(set(
        flight["airline"] for flight in all_flights
    ))

    # Dashboard statistics
    total_flights = len(all_flights)

    delayed_flights = sum(
        1 for flight in all_flights
        if flight["status"] == "Delayed"
    )

    on_time_flights = total_flights - delayed_flights

    average_delay = round(
        sum(int(flight["departure_delay_min"]) for flight in all_flights)
        / total_flights, 1
    ) if total_flights else 0

    on_time_percentage = round(
        (on_time_flights / total_flights) * 100, 1
    ) if total_flights else 0

    delayed_percentage = round(
        (delayed_flights / total_flights) * 100, 1
    ) if total_flights else 0

    # Airline performance
    airline_delays = {}

    for flight in all_flights:
        airline = flight["airline"]
        delay = int(flight["departure_delay_min"])

        if airline not in airline_delays:
            airline_delays[airline] = []

        airline_delays[airline].append(delay)

    airline_performance = []

    for airline, delays in airline_delays.items():
        airline_performance.append({
            "airline": airline,
            "average_delay": round(sum(delays) / len(delays), 1)
        })

    airline_performance.sort(
        key=lambda item: item["average_delay"]
    )

    return render_template(
        "index.html",
        total_flights=total_flights,
        delayed_flights=delayed_flights,
        on_time_flights=on_time_flights,
        average_delay=average_delay,
        on_time_percentage=on_time_percentage,
        delayed_percentage=delayed_percentage,
        airline_performance=airline_performance,
        flights=flights,
        status_filter=status_filter,
        sort_filter=sort_filter,
        airline_filter=airline_filter,
        airline_names=airline_names,
        date_filter=date_filter
    )


@app.route("/upload", methods=["POST"])
def upload_csv():

    uploaded_file = request.files.get("file")

    if not uploaded_file or uploaded_file.filename == "":
        flash("Please select a CSV file.")
        return redirect(url_for("home"))

    if not uploaded_file.filename.lower().endswith(".csv"):
        flash("Only CSV files are allowed.")
        return redirect(url_for("home"))

    try:
        content = uploaded_file.read().decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(content))

        if not reader.fieldnames or not set(REQUIRED_COLUMNS).issubset(reader.fieldnames):
            raise ValueError("CSV is missing required columns.")

        new_flights = []

        for row in reader:
            flight = {
                column: (row.get(column) or "").strip()
                for column in REQUIRED_COLUMNS
            }

            if not all(flight.values()):
                raise ValueError("Every field must have a value.")

            if flight["status"] not in ["On Time", "Delayed"]:
                raise ValueError("Status must be On Time or Delayed.")

            if not flight["departure_delay_min"].isdigit():
                raise ValueError("Delay must be a non-negative whole number.")

            new_flights.append(flight)

        if not new_flights:
            raise ValueError("The CSV contains no flight records.")

        flight_ids = [flight["flight_id"] for flight in new_flights]

        if len(flight_ids) != len(set(flight_ids)):
            raise ValueError("Flight IDs must be unique.")

        connection = get_database_connection()

        try:
            connection.execute("DELETE FROM flights")

            connection.executemany("""
                INSERT INTO flights (
                    flight_id,
                    airline,
                    flight_number,
                    origin,
                    destination,
                    flight_date,
                    departure_delay_min,
                    status
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, [
                (
                    int(flight["flight_id"]),
                    flight["airline"],
                    flight["flight_number"],
                    flight["origin"],
                    flight["destination"],
                    flight["flight_date"],
                    int(flight["departure_delay_min"]),
                    flight["status"]
                )
                for flight in new_flights
            ])

            connection.commit()

        except sqlite3.Error:
            connection.rollback()
            raise

        finally:
            connection.close()

        flash(f"Successfully uploaded {len(new_flights)} flights into the SQL database!")

    except (UnicodeDecodeError, csv.Error, ValueError, sqlite3.Error) as error:
        flash(f"Upload failed: {error}")

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
