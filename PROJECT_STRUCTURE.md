## ITI Django Project - Complete File Structure & Documentation

### 📦 Project Root: `e:\_iti_project\iti_application`

```
iti_application/
│
├── .venv/                      # Virtual environment (Python packages isolated here)
│
├── iti/                        # MAIN PROJECT SETTINGS
│   ├── __init__.py
│   ├── settings.py             # ✅ CONFIGURED: Added apps, templates, media paths
│   ├── urls.py                 # ✅ CONFIGURED: Main URL routing (includes app URLs)
│   ├── asgi.py
│   └── wsgi.py
│
├── students/                   # STUDENTS APP
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py     # ✅ Database migrations
│   ├── __init__.py
│   ├── admin.py                # ✅ REGISTERED: Student model in admin
│   ├── apps.py
│   ├── models.py               # ✅ CREATED: Student model
│   ├── tests.py
│   ├── urls.py                 # ✅ CREATED: URL patterns for students app
│   └── views.py                # ✅ CREATED: Views for list and detail
│
├── courses/                    # COURSES APP
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py     # ✅ Database migrations
│   ├── __init__.py
│   ├── admin.py                # ✅ REGISTERED: Course model in admin
│   ├── apps.py
│   ├── models.py               # ✅ CREATED: Course model
│   ├── tests.py
│   ├── urls.py                 # ✅ CREATED: URL patterns for courses app
│   └── views.py                # ✅ CREATED: Views for list and detail
│
├── instructors/                # INSTRUCTORS APP
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py     # ✅ Database migrations
│   ├── __init__.py
│   ├── admin.py                # ✅ REGISTERED: Instructor model in admin
│   ├── apps.py
│   ├── models.py               # ✅ CREATED: Instructor model
│   ├── tests.py
│   ├── urls.py                 # ✅ CREATED: URL patterns for instructors app
│   └── views.py                # ✅ CREATED: Views for list and detail
│
├── templates/                  # GLOBAL TEMPLATES
│   ├── base.html               # ✅ CREATED: Global template with styling & navbar
│   ├── instructors/
│   │   ├── instructor_list.html    # ✅ CREATED: Shows all instructors
│   │   └── instructor_detail.html  # ✅ CREATED: Shows instructor & their courses
│   ├── courses/
│   │   ├── course_list.html        # ✅ CREATED: Shows all courses
│   │   └── course_detail.html      # ✅ CREATED: Shows course + ALL STUDENTS ✓
│   └── students/
│       ├── student_list.html       # ✅ CREATED: Shows all students
│       └── student_detail.html     # ✅ CREATED: Shows student & their courses
│
├── media/                      # User uploads (auto-created when you upload)
│   ├── courses/                # Course images
│   ├── students/               # Student photos
│   └── instructors/            # Instructor images
│
├── db.sqlite3                  # ✅ CREATED: SQLite database with all tables
├── manage.py                   # Django management command
├── README.md                   # ✅ CREATED: Full documentation
└── QUICKSTART.md               # ✅ CREATED: Quick start guide
```

---

## 🔧 Models Created

### 1. **Course Model** (`courses/models.py`)
```python
- course_name (CharField)
- course_code (CharField - unique)
- image_course (ImageField)
- number_hours_session (IntegerField)
- created_at (DateTimeField)
```

### 2. **Student Model** (`students/models.py`)
```python
- students_name (CharField)
- student_age (IntegerField)
- student_photo (ImageField)
- courses (ManyToManyField → Course)
- created_at (DateTimeField)
```

### 3. **Instructor Model** (`instructors/models.py`)
```python
- instructor_name (CharField)
- age (IntegerField)
- instructor_image (ImageField)
- courses (ManyToManyField → Course)
- created_at (DateTimeField)
```

---

## 🌐 URLs & Views Created

### Instructors:
- `GET /instructors/` → `instructor_list` view → `instructor_list.html`
- `GET /instructors/<id>/` → `instructor_detail` view → `instructor_detail.html`

### Courses:
- `GET /courses/` → `course_list` view → `course_list.html`
- `GET /courses/<id>/` → `course_detail` view → `course_detail.html` ✓

### Students:
- `GET /students/` → `student_list` view → `student_list.html`
- `GET /students/<id>/` → `student_detail` view → `student_detail.html`

---

## 📄 All Templates Inherit From `base.html`

### base.html Features:
✅ Global navigation bar with links to all apps
✅ Beautiful CSS styling (gradient header, cards, responsive design)
✅ Media query support for mobile devices
✅ Footer
✅ Block system for extending template

### Child Templates:
All templates extend `base.html` and override the `{% block content %}` section

---

## 🎓 Navigation & Features

### Key Feature Implemented: ✓
**View Instructors → Click Course → See ALL Students in Course**

1. User visits `/instructors/`
2. Sees list of all instructors with photos
3. Clicks on an instructor
4. Sees that instructor's courses in the "Courses Taught" section
5. Clicks on a course
6. **Sees ALL STUDENTS enrolled in that course** ← KEY REQUIREMENT

### Secondary Flows:
- Instructors → Detail → Courses → Course Detail → Students
- Courses → Detail → Students (direct access)
- Students → Detail → Courses → Course Detail
- Course Detail → Students → Student Detail

---

## 🚀 How to Use

### 1. Start Server:
```bash
cd e:\_iti_project\iti_application
.venv/Scripts/activate
python manage.py runserver
```

### 2. Admin Panel:
- Go to: http://127.0.0.1:8000/admin/
- Login: admin / admin123
- Add courses, students, and instructors
- Assign courses to students and instructors

### 3. View Application:
- Instructors: http://127.0.0.1:8000/instructors/
- Courses: http://127.0.0.1:8000/courses/
- Students: http://127.0.0.1:8000/students/

---

## 📋 Settings Modifications Made

### `iti/settings.py` changes:

1. **Added Apps to INSTALLED_APPS:**
   ```python
   'students',
   'courses',
   'instructors',
   ```

2. **Updated TEMPLATES DIRS:**
   ```python
   "DIRS": [BASE_DIR / "templates"],
   ```

3. **Added MEDIA settings:**
   ```python
   MEDIA_URL = "/media/"
   MEDIA_ROOT = BASE_DIR / "media"
   ```

4. **Updated main urls.py:**
   - Added includes for app URLs
   - Added media file serving in DEBUG mode

---

## 🗄️ Database

- **Type:** SQLite3
- **File:** `db.sqlite3`
- **Tables Created:** 
  - students_student
  - courses_course
  - instructors_instructor
  - students_student_courses (junction table for ManyToMany)
  - instructors_instructor_courses (junction table for ManyToMany)
  - Django built-in tables (auth, admin, etc.)

---

## 📦 Dependencies Installed

- Django 5.2.12
- Pillow (for image handling)

---

## ✅ Checklist - All Requirements Met

- ✅ Django project "iti" created
- ✅ 3 applications: students, courses, instructors
- ✅ Models with specified fields:
  - ✅ Course: course_name, course_code, image_course, number_hours_session
  - ✅ Student: students_name, student_age, student_photo
  - ✅ Instructor: instructor_name, age, instructor_image
- ✅ Relationships:
  - ✅ Student → ManyToMany → Course
  - ✅ Instructor → ManyToMany → Course
- ✅ Global templates created (in `templates/` folder)
- ✅ Navigation: View instructors app
- ✅ When click on course, must show course details
- ✅ When click on course inside instructor detail, must show ALL students in that course ✓

---

## 🎨 Styling Features

- Gradient purple/blue header
- Responsive card grid layout
- Hover effects on cards
- Modern typography
- Mobile-friendly design
- Emoji fallbacks for missing images
- Breadcrumb navigation
- Clean spacing and padding

---

## 📞 Support Files

1. **README.md** - Comprehensive documentation of the entire project
2. **QUICKSTART.md** - Easy step-by-step guide to get started
3. **This File** - Project structure and file documentation

---

**Project Status:** ✅ COMPLETE AND READY TO USE

Run `python manage.py runserver` and start using the application!
