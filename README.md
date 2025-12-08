# mobile-game-analytics-peak
Solutions and implementation for the One Day @Peak Data Science Workshop. Analyzing retention, ROI, and matchmaking mechanics using Python &amp; SQL.

1. Prerequisites
Docker & Docker Compose installed.

Python 3.x installed.

2. Clone the Repository
Bash

git clone https://github.com/aus20/peak-data-science-case.git
cd peak-data-science-case

3. Set Up Virtual Environment and Install Dependencies
Bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

4. Start PostgreSQL Database with Docker
Bash
docker compose up -d
# veya
docker-compose up -d

5. Import Data into PostgreSQL
Bash
python import_data.py

6. Use dbeaver or  other database client to connect to the database and run queries.
Use the following connection details:
Host: localhost
Port: 5470
Database: peak_db
Username: peak_user
Password: peak_password


