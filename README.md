# SmartWAY AK - Transport Booking System

A Django-based transport booking system with a customized admin dashboard.

## Project Structure

| App | Responsibility |
|-----|----------------|
| accounts | Authentication & users (Passenger/Admin) |
| routes | Routes & schedule |
| vehicles | Vehicle management |
| bookings | Seat booking logic |
| payments | Payment records |
| notifications | Alerts & confirmations |
| dashboard | Custom admin panel |

## Setup

1. Create and activate virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

4. Create admin user (for dashboard login):
   ```bash
   python manage.py createsuperuser
   ```
   Superusers can access the custom dashboard. To create an Admin-role user, use Django admin at `/admin/` after creating superuser.

5. Run development server:
   ```bash
   python manage.py runserver
   ```

## Access

- **Passenger Website** (Home): http://127.0.0.1:8000/
  - Register, Login, View Routes, Book Seats, My Bookings, Profile
- **Custom Admin Dashboard**: http://127.0.0.1:8000/dashboard/
- **Django Admin**: http://127.0.0.1:8000/admin/

## User Roles

- **Passengers**: Register at /register/, login at /login/. Can view routes, book seats, cancel bookings.
- **Admins**: Login at /dashboard/login/ (superusers or users with Admin role).

## Theme

Royal Blue + White + Light Gray:
- Primary: #1E3A8A
- Secondary: #3B82F6
- Background: #F3F4F6
- Cards: #FFFFFF
- Text: #1F2937
- Success: #10B981
- Danger: #EF4444
