# Tire Management API

REST API developed with Django REST Framework for tire and vehicle management.

## Features

- Tire CRUD
- Vehicle management
- Relationship between vehicles and tires
- Filtering tires by vehicle
- JSON API responses

## Technologies

- Python
- Django
- Django REST Framework
- SQLite

## Endpoints

### Tires

GET all tires:

```http
/tires/
```

GET tire by ID:

```http
/tires/1/
```

Filter by vehicle:

```http
/tires/?vehicle=1
```

### Vehicles

```http
/tires/vehicles/
```

## Installation

```bash
git clone <repo-url>
cd tire-management-api

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```
