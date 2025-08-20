# Paleontology Database Management System

A Python + MySQL CLI project to manage paleontology research data.
This project demonstrates how to integrate Python with MySQL for database-driven applications, using a menu-based interface for CRUD operations and search functionality.
---
# Features
- Add fossils and paleontologists into the database
- View all fossils and paleontologists
- Search fossils by age period
- Search paleontologists by specialty
- MySQL database backend with relationships

---

# Tech Stack
Python 3.13.7, MySQL, mysql-connector-python
---
# Project Structure
Paleontology-DBMS/
│── paleo_dbms.py         # Main Python script (menu-driven CLI)
│── mysqlschema.txt            # Database schema (SQL commands in text file)
│── requirements.txt      # Python dependencies
│── README.md             # Project documentation
---

# Setup Instructions
1) Download The Project
- Click the green Code button → Download ZIP → Extract it.

2) Install Dependencies
- Run this in terminal/command prompt:
- pip install -r requirements.txt

3) Setup MySQL Database
- Open MySQL (Workbench or CLI).
- Copy the contents of schema.txt
- Paste and run them inside MySQL to create the database + tables.

4) Run The Project
- python paleo_dbms.py
---

# Sample Menu
--- MENU ---
1. Add Fossil
2. Add Paleontologist
3. View Fossils
4. View Paleontologists
5. Search Fossils by Age Period
6. Search Paleontologists by Specialty
7. Exit
---

# Future Improvements
- Add error handling (invalid input, connection issues)
- Export data to CSV/Excel
- Build a simple GUI (Tkinter/Flask)
- Add more fossil–paleontologist relationships
---

# Author
# Manav Shah
Jaipur, India
