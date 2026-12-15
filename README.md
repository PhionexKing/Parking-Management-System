# 🚗 Parking Management System

A web-based Parking Management System developed using Django and MySQL to manage parking categories, vehicle entries, departures, parking charges, and reports.

## 📌 Project Overview

The Parking Management System simplifies parking operations by providing an admin interface to manage parking areas, track parked vehicles, record departures, and monitor parking revenue.

## ✨ Features

- Admin Login and Authentication
- Dashboard with parking statistics
- Category Management
- Vehicle Entry Management
- Vehicle Departure Tracking
- Parking Charges Management
- Vehicle Search by Number or Receipt
- Parking Reports
- Account Settings

## 🛠️ Technologies Used

- Python
- Django
- MySQL / MariaDB
- HTML5
- CSS3
- Bootstrap
- JavaScript
- Font Awesome

## 📂 Project Structure

```text
ParkingManagement/
├── parking/
├── parking_app/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── templates/
├── static/
│   └── css/
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd ParkingManagement
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

Create a MySQL database named:

```sql
CREATE DATABASE parking_management_db;
```

Configure database credentials in Django settings.

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Create Admin Account

```bash
python manage.py createsuperuser
```

### 8. Run the Application

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## 🔐 Authentication

The application provides administrator authentication for accessing the parking management dashboard and administrative functions.

## 🎯 Project Objective

To develop a centralized and user-friendly parking management application that improves parking record maintenance, vehicle tracking, and parking administration.

## 👨‍💻 Developer

Developed as a Django Full Stack Development project.

---

*This project is developed for educational and practical learning purposes.*
