
# ✈️ AeroOps 360 – Flight Intelligence Dashboard

AeroOps 360 is a web-based aviation analytics platform designed to monitor flight operations, analyse delays, and compare airline performance through an interactive dashboard.

## 🚀 Features

- Flight performance dashboard with KPI cards.
- Total flights, delayed flights and average delay statistics.
- Airline performance comparison.
- Interactive airline delay chart.
- Search flights by airline, flight number and route.
- Filter flights by airline, status and date.
- Sort flights by departure delay.
- Upload flight datasets using CSV files.
- CSV validation and SQLite database integration.
- Dark navy-blue aviation dashboard theme.
- Docker container deployment.

## 🛠️ Technologies Used

- Python
- Flask
- SQLite
- SQL
- HTML
- CSS
- JavaScript
- Chart.js
- Docker
- Git and GitHub

## 📁 Project Structure

```text
AeroOps-360/
│
├── backend/
│   ├── app.py
│   ├── init_db.py
│   └── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── data/
│   ├── flights.csv
│   └── flights.db
│
├── sql/
├── docs/
├── Dockerfile
├── README.md
└── .gitignore
```

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Abinanthanaa/AeroOps-360.git
cd AeroOps-360
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 5. Initialize the database

```bash
python backend/init_db.py
```

### 6. Start the application

```bash
python backend/app.py
```

Open your browser:

http://127.0.0.1:5000/

## 🐳 Run Using Docker

### Pull the Docker image

```bash
docker pull abinanthanaa/aeroops360:latest
```

### Run the container

```bash
docker run -d -p 5000:5000 --name aeroops360-container abinanthanaa/aeroops360:latest
```

Open:

http://localhost:5000/

## 🔗 Project Links

- GitHub: https://github.com/Abinanthanaa/AeroOps-360
- Docker Hub: https://hub.docker.com/r/abinanthanaa/aeroops360

## 📊 Dataset

The project uses a sample flight dataset containing airline details, flight numbers, routes, dates, departure delays and flight status.

The included records are fictional practice data and do not represent live airline operations.

## 🎯 Project Objective

To develop an aviation-focused analytics platform that helps users understand flight delays, compare airline performance and explore flight operational data through an interactive dashboard.

---

**Developed by Abinanthanaa**
