# Movie Ticket Booking System (Backend)

##Overview

A Django REST API for managing movies, shows, and seat bookings with JWT authentication and Swagger documentation.
Built as part of the Backend Developer Intern Assignment to demonstrate backend architecture, API design, and business rule enforcement.

## Tech Stack

Python 3.12+

Django 5+

Django REST Framework

JWT Authentication (djangorestframework-simplejwt)

Swagger Docs (drf-yasg)

⚙️ Setup Instructions
1️. Clone the repository
git clone <your_repo_url>
cd movie_booking_system

2️. Create a virtual environment
python -m venv venv
venv\Scripts\activate

3️. Install dependencies
pip install -r requirements.txt

4️. Run database migrations
python manage.py makemigrations
python manage.py migrate

5️. Create a superuser (for Django admin)
python manage.py createsuperuser

6️. Start the server
python manage.py runserver


The server will start at:
- http://127.0.0.1:8000/

Swagger UI available at:
- http://127.0.0.1:8000/swagger/

# Authentication (JWT)

All booking-related APIs require authentication.

Use the /login/ endpoint to get your JWT Access Token and authorize Swagger UI:

Click Authorize button in Swagger (top-right corner)

Type: Bearer <access_token>

Click Authorize

# API Endpoints
-Method	Endpoint	Description	Auth Required
-POST	/signup/	Register new user	
-POST	/login/	Obtain JWT token	
-GET	/movies/	List all movies	
-GET	/movies/<id>/shows/	List all shows for a movie	
-POST	/shows/<id>/book/	Book a seat	
-POST	/bookings/<id>/cancel/	Cancel a booking	
-GET	/my-bookings/	View all user bookings	

## Example API Flow

# Signup

POST /signup/
{
  "username": "ankita@34",
  "password": "football"
}


2️⃣ Login

POST /login/
{
  "username": "ankita@34",
  "password": ""football
}


Response:

{
  "refresh": "<token>",
  "access": "<token>"
}


# Authorize using Bearer <access_token> in Swagger or Postman.

# Book a Seat

POST /shows/1/book/
{
  "seat_number": 12
}

# View My Bookings

GET /my-bookings/

# Cancel a Booking

POST /bookings/1/cancel/

# Business Rules Implemented

-Prevents double booking (same seat for same show)

-Prevents overbooking (seat number > total_seats)

-Cancelling a booking frees up the seat

-Secure: user cannot cancel another user’s booking

-Input validation for seat numbers and missing fields

-Retry logic for concurrent booking attempts

# Bonus Features

-Atomic transactions to handle concurrent bookings safely

-Graceful error messages via try/except

-Data validation to prevent invalid inputs

-JWT integration with Swagger UI

-Clean modular code with serializers, views, and models separated

# Swagger Documentation

Once the server is running, open:
👉 http://127.0.0.1:8000/swagger/

-Here you can:

--Authorize with JWT token

--Try all endpoints interactively

--See request/response schemas automatically generated

# Folder Structure
movie_booking/
│
├── backend/
│   ├── settings.py
│   ├── urls.py
│
├── booking/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│
├── manage.py
├── requirements.txt
└── README.md

# Admin Access

-Go to: http://127.0.0.1:8000/admin/

-Use your superuser credentials to:

--Add movies

--Add shows

--View and manage bookings

# Future Improvements

-Add seat layout mapping per screen

-Add payment integration for bookings

-Add movie ratings & user reviews

-Containerize with Docker
