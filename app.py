
import os

from datetime import datetime

from flask import (
    Flask,
    render_template,
    jsonify,
    request,
    redirect,
    url_for,
    flash,
    send_file
)

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)
from sqlalchemy import func

from models import db, Admin, Student

from utils.export import (
    export_students_csv,
    export_students_json
)
from utils.import_data import (
    import_students_csv,
    import_students_json
)


# Initialize Flask application
app = Flask(__name__)


# Application configuration
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "studenthub-development-secret-key"
)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# Initialize database
db.init_app(app)


# Initialize login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


# Load logged-in administrator
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(Admin, int(user_id))


# Home page
@app.route("/")
def home():
    return redirect(url_for("login"))


# Health check
@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "message": "StudentHub application is running"
    })


# Student dashboard
@app.route("/dashboard")
@login_required
def dashboard():

    total_students = Student.query.count()

    total_courses = db.session.query(
        func.count(func.distinct(Student.course))
    ).scalar() or 0

    average_marks = db.session.query(
        func.avg(Student.marks)
    ).scalar() or 0

    recent_students = Student.query.order_by(
        Student.id.desc()
    ).limit(5).all()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        total_courses=total_courses,
        average_marks=round(average_marks, 2),
        recent_students=recent_students
    )

# View all students

# View all students
@app.route("/students")
@login_required
def view_students():

    # Get search, sorting, page and page-size values
    search = request.args.get("search", "").strip()
    sort = request.args.get("sort", "newest")
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)

    # Allow only these page sizes
    if per_page not in [5, 10, 15, 20]:
        per_page = 5

    # Start student query
    query = Student.query

    # Search students by name or student ID
    if search:
        query = query.filter(
            db.or_(
                Student.name.ilike(f"%{search}%"),
                Student.student_id.ilike(f"%{search}%")
            )
        )

    # Sort students
    if sort == "name":
        query = query.order_by(Student.name.asc())

    elif sort == "marks_high":
        query = query.order_by(Student.marks.desc())

    elif sort == "marks_low":
        query = query.order_by(Student.marks.asc())

    else:
        query = query.order_by(Student.id.desc())

    # Apply pagination
    students = query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    # Send data to HTML page
    return render_template(
        "view_students.html",
        students=students,
        search=search,
        sort=sort,
        per_page=per_page
    )


    # Search students
    if search:
        query = query.filter(
            db.or_(
                Student.name.ilike(f"%{search}%"),
                Student.student_id.ilike(f"%{search}%")
            )
        )

    # Sort students
    if sort == "name":
        query = query.order_by(Student.name.asc())

    elif sort == "marks_high":
        query = query.order_by(Student.marks.desc())

    elif sort == "marks_low":
        query = query.order_by(Student.marks.asc())

    else:
        query = query.order_by(Student.id.desc())

    # Pagination: 5 students per page
    students = query.paginate(
        page=page,
        per_page=5,
        error_out=False
    )

    return render_template(
        "view_students.html",
        students=students,
        search=search,
        sort=sort
    )

# Add a new student
@app.route("/students/add", methods=["GET", "POST"])
@login_required
def add_student():

    if request.method == "POST":

        student_id = request.form.get("student_id", "").strip()
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        gender = request.form.get("gender", "").strip()
        course = request.form.get("course", "").strip()
        year = request.form.get("year", "").strip()
        address = request.form.get("address", "").strip()

        try:
            age = int(request.form.get("age", ""))
            marks = float(request.form.get("marks", ""))

            if age <= 0 or not 0 <= marks <= 100:
                raise ValueError

        except ValueError:
            flash("Please enter valid age and marks.", "error")
            return redirect(url_for("add_student"))

        if not all([
            student_id, name, email, phone,
            gender, course, year, address
        ]):
            flash("All fields are required.", "error")
            return redirect(url_for("add_student"))

        existing_student = Student.query.filter(
            (Student.student_id == student_id) |
            (Student.email == email)
        ).first()

        if existing_student:
            flash("Student ID or email already exists.", "error")
            return redirect(url_for("add_student"))

        new_student = Student(
            student_id=student_id,
            name=name,
            email=email,
            phone=phone,
            gender=gender,
            age=age,
            course=course,
            year=year,
            address=address,
            marks=marks
        )

        try:
            db.session.add(new_student)
            db.session.commit()
            flash("Student added successfully!", "success")

        except Exception:
            db.session.rollback()
            flash("Unable to save student record.", "error")

        return redirect(url_for("view_students"))

    return render_template("add_student.html")


# Update student record
@app.route("/students/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_student(id):

    student = Student.query.get_or_404(id)

    if request.method == "POST":

        student_id = request.form.get("student_id", "").strip()
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        gender = request.form.get("gender", "").strip()
        course = request.form.get("course", "").strip()
        year = request.form.get("year", "").strip()
        address = request.form.get("address", "").strip()

        try:
            age = int(request.form.get("age", ""))
            marks = float(request.form.get("marks", ""))

            if age <= 0 or not 0 <= marks <= 100:
                raise ValueError

        except ValueError:
            flash("Please enter valid age and marks.", "error")
            return redirect(url_for("edit_student", id=id))

        if not all([
            student_id, name, email, phone,
            gender, course, year, address
        ]):
            flash("All fields are required.", "error")
            return redirect(url_for("edit_student", id=id))

        duplicate = Student.query.filter(
            Student.id != id,
            (
                (Student.student_id == student_id) |
                (Student.email == email)
            )
        ).first()

        if duplicate:
            flash("Student ID or email already exists.", "error")
            return redirect(url_for("edit_student", id=id))

        student.student_id = student_id
        student.name = name
        student.email = email
        student.phone = phone
        student.gender = gender
        student.age = age
        student.course = course
        student.year = year
        student.address = address
        student.marks = marks

        try:
            db.session.commit()
            flash("Student updated successfully!", "success")
            return redirect(url_for("view_students"))

        except Exception:
            db.session.rollback()
            flash("Unable to update student record.", "error")

    return render_template(
        "edit_student.html",
        student=student
    )


# Delete student record
@app.route("/students/delete/<int:id>", methods=["POST"])
@login_required
def delete_student(id):

    student = Student.query.get_or_404(id)

    try:
        db.session.delete(student)
        db.session.commit()
        flash("Student deleted successfully!", "success")

    except Exception:
        db.session.rollback()
        flash("Unable to delete student record.", "error")

    return redirect(url_for("view_students"))


# Export students to CSV
@app.route("/students/export/csv")
@login_required
def export_csv():

    students = Student.query.order_by(
        Student.id.asc()
    ).all()

    file_path = os.path.join(
        app.root_path,
        "exports",
        f"students_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    )

    export_students_csv(students, file_path)

    return send_file(
        file_path,
        as_attachment=True,
        download_name="students.csv",
        mimetype="text/csv"
    )


# Export students to JSON
@app.route("/students/export/json")
@login_required
def export_json():

    students = Student.query.order_by(
        Student.id.asc()
    ).all()

    file_path = os.path.join(
        app.root_path,
        "exports",
        f"students_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    )

    export_students_json(students, file_path)

    return send_file(
        file_path,
        as_attachment=True,
        download_name="students.json",
        mimetype="application/json"
    )


# Import students from CSV or JSON
@app.route("/students/import", methods=["GET", "POST"])
@login_required
def import_students():

    if request.method == "POST":

        uploaded_file = request.files.get("file")

        if not uploaded_file or not uploaded_file.filename:
            flash("Please select a file.", "error")
            return redirect(url_for("import_students"))

        filename = uploaded_file.filename.lower()

        try:
            if filename.endswith(".csv"):
                student_records = import_students_csv(uploaded_file)

            elif filename.endswith(".json"):
                student_records = import_students_json(uploaded_file)

            else:
                flash("Only CSV and JSON files are allowed.", "error")
                return redirect(url_for("import_students"))

        except ValueError as error:
            flash(str(error), "error")
            return redirect(url_for("import_students"))

        existing_ids = {
            student.student_id
            for student in Student.query.all()
        }

        existing_emails = {
            student.email.lower()
            for student in Student.query.all()
        }

        imported_count = 0
        skipped_count = 0

        for record in student_records:

            try:
                student_id = str(record.get("student_id", "")).strip()
                name = str(record.get("name", "")).strip()
                email = str(record.get("email", "")).strip().lower()
                phone = str(record.get("phone", "")).strip()
                gender = str(record.get("gender", "")).strip()
                course = str(record.get("course", "")).strip()
                year = str(record.get("year", "")).strip()
                address = str(record.get("address", "")).strip()

                age = int(record.get("age", ""))
                marks = float(record.get("marks", ""))

                if not all([
                    student_id, name, email, phone,
                    gender, course, year, address
                ]):
                    skipped_count += 1
                    continue

                if age <= 0 or not 0 <= marks <= 100:
                    skipped_count += 1
                    continue

                if (
                    student_id in existing_ids
                    or email in existing_emails
                ):
                    skipped_count += 1
                    continue

                new_student = Student(
                    student_id=student_id,
                    name=name,
                    email=email,
                    phone=phone,
                    gender=gender,
                    age=age,
                    course=course,
                    year=year,
                    address=address,
                    marks=marks
                )

                db.session.add(new_student)

                existing_ids.add(student_id)
                existing_emails.add(email)

                imported_count += 1

            except (ValueError, TypeError, AttributeError):
                skipped_count += 1

        try:
            db.session.commit()

            flash(
                f"{imported_count} students imported successfully. "
                f"{skipped_count} records skipped.",
                "success"
            )

        except Exception:
            db.session.rollback()
            flash("Unable to import student records.", "error")

        return redirect(url_for("view_students"))

    return render_template("import_students.html")

# Student performance reports
@app.route("/reports")
@login_required
def reports():

    total_students = Student.query.count()

    highest_marks = db.session.query(
        func.max(Student.marks)
    ).scalar() or 0

    lowest_marks = db.session.query(
        func.min(Student.marks)
    ).scalar() or 0

    average_marks = db.session.query(
        func.avg(Student.marks)
    ).scalar() or 0

    course_data = db.session.query(
        Student.course,
        func.count(Student.id)
    ).group_by(Student.course).all()

    performance_data = [
        {
            "category": "Excellent (80-100)",
            "count": Student.query.filter(
                Student.marks >= 80
            ).count()
        },
        {
            "category": "Good (60-79)",
            "count": Student.query.filter(
                Student.marks >= 60,
                Student.marks < 80
            ).count()
        },
        {
            "category": "Average (40-59)",
            "count": Student.query.filter(
                Student.marks >= 40,
                Student.marks < 60
            ).count()
        },
        {
            "category": "Below Average (0-39)",
            "count": Student.query.filter(
                Student.marks < 40
            ).count()
        }
    ]

    return render_template(
        "reports.html",
        total_students=total_students,
        highest_marks=round(highest_marks, 2),
        lowest_marks=round(lowest_marks, 2),
        average_marks=round(average_marks, 2),
        course_data=course_data,
        performance_data=performance_data
    )
# First-time Admin Account Setup
@app.route("/setup-admin", methods=["GET", "POST"])
def setup_admin():

    # Allow setup only if no admin account exists
    if Admin.query.first():
        flash("Admin account already exists. Please log in.", "error")
        return redirect(url_for("login"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not email or not password:
            flash("Please fill in all required fields.", "error")

        elif password != confirm_password:
            flash("Passwords do not match.", "error")

        elif len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")

        else:
            admin = Admin(
                username=username,
                email=email,
                password=generate_password_hash(password)
            )

            db.session.add(admin)
            db.session.commit()

            flash("Admin account created successfully. Please log in.", "success")
            return redirect(url_for("login"))

    return render_template("setup_admin.html")


# Admin Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        admin = Admin.query.filter_by(username=username).first()

        if admin and check_password_hash(admin.password, password):

            login_user(admin)

            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))

        else:
            flash("Invalid username or password.", "error")

    return render_template("login.html")


# Admin Logout
@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("You have been logged out.", "success")
    return redirect(url_for("login"))
# Create database tables
with app.app_context():
    db.create_all()


# Run application
if __name__ == "__main__":
    app.run(debug=True)
