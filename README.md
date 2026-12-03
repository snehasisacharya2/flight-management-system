# Flight Management System

A Django class project that models a flight booking workflow. Visitors can browse flights, and signed-in users can make bookings and see their own booking history. Staff can manage flights and bookings through Django admin.

Built with Python, Django, SQLite, Django templates, and CSS.

## Screenshots

**Available flights**

![QuickSky Flights listing showing the route, departure date and time, price, and Book Now button](docs/available-flights.png)

**Add a flight in Django admin**

![Django admin form for creating a flight with route, schedule, and price fields](docs/admin-add-flight.png)

## Run locally

With Python 3.14 installed, open PowerShell in the repository folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
cd myproject
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py loaddata demo_flights
..\.venv\Scripts\python.exe manage.py runserver
```

Open `http://127.0.0.1:8000/`, create an account, and book the sample flight using fictional passenger details. Open **History** to see your booking. To explore Django admin, run `..\.venv\Scripts\python.exe manage.py createsuperuser` from the directory containing `manage.py` and sign in at `/admin/`.

Run `..\.venv\Scripts\python.exe manage.py test` to check booking validation and account isolation. The local demo supports password changes for signed-in users.
