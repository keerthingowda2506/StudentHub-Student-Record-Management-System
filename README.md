# 🎓 StudentHub – Student Record Management System

**A Web-Based Student Information and Academic Record Management Application**

StudentHub is a web-based Student Record Management System developed using **Python, Flask, and SQLite**. It provides an organized platform for administrators to manage student information, maintain academic records, monitor student performance, and perform data operations efficiently.

The application features a user-friendly dashboard, secure administrator authentication, complete student record management, search and sorting capabilities, data import/export functionality, and academic performance reports.

---

## 🚀 Key Features

### 🔐 Administrator Authentication
- Secure administrator login and logout.
- Password hashing for safer credential storage.
- Protected application routes using Flask-Login.
- One-time administrator account setup.

### 📊 Interactive Dashboard
- Overview of total registered students.
- Total number of courses.
- Average student marks.
- Recently added student records.
- Organized dashboard navigation.

### 👨‍🎓 Student Record Management
- Add new student records.
- View all registered students.
- Update existing student information.
- Delete student records.
- Store student details, including ID, name, email, phone, gender, age, course, academic year, address, and marks.

### 🔎 Search, Sorting & Pagination
- Search students by name or student ID.
- Sort records by name.
- Sort students by highest or lowest marks.
- Navigate through student records using pagination.
- Select the number of records displayed per page.

### 📁 Data Import & Export
- Import student records using CSV files.
- Import student records using JSON files.
- Export student information to CSV format.
- Export student information to JSON format.
- Validate imported records and handle duplicate entries.

### 📈 Academic Reports
- Calculate highest, lowest, and average marks.
- Display course-wise student statistics.
- Categorize students based on academic performance.
- Visualize student performance using charts.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Flask-SQLAlchemy | Database integration and ORM |
| SQLite | Database management |
| Flask-Login | Administrator authentication |
| HTML5 | Web page structure |
| CSS3 | User interface and styling |
| JavaScript | Client-side functionality |
| Chart.js | Data visualization |

---

## 📂 Project Structure

```text
Student_Record_Management_System/
│
├── app.py
├── models.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── setup_admin.html
│   ├── dashboard.html
│   ├── add_student.html
│   ├── edit_student.html
│   ├── view_students.html
│   ├── import_students.html
│   └── reports.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── utils/
│   ├── export.py
│   └── import_data.py
│
├── instance/
│
├── exports/
│
└── venv/
```

---

## ⚙️ Installation and Setup

Follow these steps to run StudentHub on your local machine.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Student_Record_Management_System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Access the Application

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

Follow the application's administrator setup process if no administrator account exists.

---

## 🗄️ Database Design

StudentHub uses **SQLite** as its database and Flask-SQLAlchemy for database operations.

The application maintains two primary database models:

**1. Admin**
- Administrator ID
- Username
- Email
- Hashed password

**2. Student**
- Student ID
- Full Name
- Email
- Phone Number
- Gender
- Age
- Course
- Academic Year
- Address
- Marks
- Record Creation Date

---

## 🔒 Security and Validation

- Passwords are stored using password hashing.
- Login-protected routes restrict unauthorized access.
- Required fields are validated before saving records.
- Duplicate student IDs and email addresses are checked.
- Marks are validated within the range of 0–100.
- File extensions are checked during data import.

---

## 🎯 Project Objectives

- Develop a centralized platform for managing student information.
- Reduce manual work involved in maintaining student records.
- Improve the organization and accessibility of academic information.
- Simplify student record searching and updating.
- Generate useful academic performance statistics.
- Demonstrate practical implementation of Python web development and database management.

---

## 🔮 Future Enhancements

- Student profile image management.
- Role-based access for administrators and faculty.
- Advanced academic analytics and reporting.
- Email notifications.
- Cloud database integration.
- Student self-service portal.

---

## 👩‍💻 Developed By

**BCA – Computer Applications**

**Project Name:** StudentHub – Student Record Management System

**Project Type:** Academic Web Development Project

**Primary Language:** Python

---

## 📜 License

This project was developed for academic and educational purposes. You may use it as a reference for learning Python, Flask, database integration, and web application development.