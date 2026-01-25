🎓 School Management System (SMS) — Python CLI

A School Management System built in Python using a command-line interface (CLI).
This project is designed for learning and practice, focusing on clean structure, modular design, and database interaction.

📌 Project Overview

The School Management System allows an admin to manage:

Students
Teachers
Workers (non-teaching staff)
Courses
Enrollments
Notices (optional)
The system is menu-driven and runs entirely in the terminal.

🛠️ Tech Stack

Language: Python 3.8+
Interface: CLI (Command Line Interface)
Database: MySQL (default)
Connector: mysql-connector-python
Environment: Virtual Environment (venv)

✨ Features

Role-based menus:
Admin
Teacher
Student
Worker
CRUD operations for all entities
Course creation and assignment
Student enrollment in courses
Marks and attendance tracking
Noticeboard system (optional)
Modular folder structure (models + menus)

🗂️ Project Structure
SMS/
│
├── venv/                     # Virtual environment
├── db_config.py              # Database connection configuration
├── main.py                   # Application entry point
├── requirements.txt          # Python dependencies
│
├── models/
│   ├── admin_model.py
│   ├── teacher_model.py
│   ├── student_model.py
│   ├── worker_model.py
│   ├── course_model.py
│   └── enrollment_model.py
│
└── menus/
    ├── admin_menu.py
    ├── teacher_menu.py
    ├── student_menu.py
    ├── worker_menu.py
    ├── course_menu.py
    ├── enrollment_menu.py
    └── noticeboard_menu.py

🧩 Database Design
Main Tables

Admin
Teacher
Student
Worker
Course
Enrollment
Noticeboard (optional)
Relationships

One Admin → Many Teachers / Students / Workers
One Teacher → Many Courses
Many Students ↔ Many Courses (via Enrollment)

🗄️ Database Setup (MySQL)
Create the database:
CREATE DATABASE school_ms;


Update your db_config.py:
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="school_ms"
    )


⚠️ Make sure MySQL is installed and running on your system.
🚀 Setup & Run (Windows PowerShell)
# create virtual environment
python -m venv venv

# activate virtual environment
.\venv\Scripts\Activate.ps1

# install dependencies
pip install -r requirements.txt


Run the application:
python main.py

🧪 Purpose of This Project
This project was built to practice:
Python fundamentals
Modular programming
CLI application design
Database integration
Real-world entity relationships
This is not a production system, but a solid learning project.