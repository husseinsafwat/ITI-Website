# ITI Django Application

A comprehensive Django-based Educational Management System with three main applications: Students, Courses, and Instructors.

## Project Structure

```
iti_application/
├── iti/                 # Main project settings
├── students/           # Students app
├── courses/            # Courses app
├── instructors/        # Instructors app
├── templates/          # Global templates
│   ├── base.html
│   ├── students/
│   ├── courses/
│   └── instructors/
├── media/              # User uploads (images, photos)
├── manage.py
└── db.sqlite3
```

## Models Overview

### Course Model
- **course_name**: Name of the course
- **course_code**: Unique course identifier
- **image_course**: Course image/banner
- **number_hours_session**: Duration of the course in hours
- **Relationship**: One-to-Many with Students (via ManyToMany)

### Student Model
- **students_name**: Name of the student
- **student_age**: Age of the student
- **student_photo**: Student's profile photo
- **courses**: ManyToMany relationship with Course

### Instructor Model
- **instructor_name**: Name of the instructor
- **age**: Age of the instructor
- **instructor_image**: Instructor's profile image
- **courses**: ManyToMany relationship with Course

## Navigation Flow

1. **Instructors View** (`/instructors/`)
   - Shows list of all instructors with their photos and course count
   - Click on an instructor to view their details

2. **Instructor Detail** (`/instructors/<id>/`)
   - Shows instructor information
   - Lists all courses taught by this instructor
   - Click on any course to view course details

3. **Course View** (`/courses/`)
   - Shows list of all courses with images and basic info
   - Click on a course to view details

4. **Course Detail** (`/courses/<id>/`)
   - Shows complete course information
   - **Displays ALL students enrolled in this course**
   - Click on a student to view their profile

5. **Students View** (`/students/`)
   - Shows list of all students with their photos and course count
   - Click on a student to view their profile

6. **Student Detail** (`/students/<id>/`)
   - Shows student information
   - Lists all courses the student is enrolled in
   - Click on any course to view course details

## Installation & Setup

### Prerequisites
- Python 3.11+
- pip (Python package manager)

### Step 1: Navigate to Project Directory
```bash
cd e:\_iti_project\iti_application
```

### Step 2: Activate Virtual Environment
```bash
.venv/Scripts/activate
```

### Step 3: Install Dependencies (if not already installed)
```bash
pip install django pillow
```

### Step 4: Apply Migrations (Already done, but run if needed)
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create a Superuser (Already created)
Credentials for admin:
- **Username**: admin
- **Password**: admin123
- **Email**: admin@example.com

To create another superuser:
```bash
python manage.py createsuperuser
```

## Running the Development Server

### Start the Server
```bash
python manage.py runserver
```

The server will start at: `http://127.0.0.1:8000/`

### Access the Application
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Instructors**: http://127.0.0.1:8000/instructors/
- **Courses**: http://127.0.0.1:8000/courses/
- **Students**: http://127.0.0.1:8000/students/

## Adding Data via Admin Panel

1. Go to http://127.0.0.1:8000/admin/
2. Login with credentials: admin / admin123
3. Add Courses, Instructors, and Students
4. Use the filter_horizontal fields to assign courses to instructors and students

### Example Data to Add:

**Course 1:**
- Course Name: Python Programming
- Course Code: PYTHON101
- Hours: 48
- Image: (optional - upload an image)

**Student 1:**
- Name: Ahmed Mohamed
- Age: 22
- Photo: (optional)
- Courses: Select Python Programming

**Instructor 1:**
- Name: Dr. Fatima Hassan
- Age: 35
- Image: (optional)
- Courses: Select Python Programming

## Features

✅ **Responsive Design** - Mobile-friendly interface
✅ **Image Support** - Upload and display images for courses, students, and instructors
✅ **Many-to-Many Relationships** - Students and Instructors can have multiple courses
✅ **Navigation System** - Easy navigation between entities
✅ **Admin Interface** - Django admin for data management
✅ **Global Templates** - Shared base template with consistent styling

## File Structure

```
iti_application/
├── iti/
│   ├── settings.py       # Project settings (configured with apps & templates)
│   ├── urls.py           # Main URL configuration
│   ├── asgi.py
│   └── wsgi.py
├── students/
│   ├── models.py         # Student model with ManyToMany courses
│   ├── views.py          # List and detail views
│   ├── admin.py          # Admin registration
│   ├── urls.py           # URL patterns
│   └── migrations/
├── courses/
│   ├── models.py         # Course model
│   ├── views.py          # List and detail views
│   ├── admin.py          # Admin registration
│   ├── urls.py           # URL patterns
│   └── migrations/
├── instructors/
│   ├── models.py         # Instructor model with ManyToMany courses
│   ├── views.py          # List and detail views
│   ├── admin.py          # Admin registration
│   ├── urls.py           # URL patterns
│   └── migrations/
├── templates/
│   ├── base.html
│   ├── students/
│   │   ├── student_list.html
│   │   └── student_detail.html
│   ├── courses/
│   │   ├── course_list.html
│   │   └── course_detail.html
│   └── instructors/
│       ├── instructor_list.html
│       └── instructor_detail.html
├── media/                # User uploads
├── manage.py
└── db.sqlite3           # SQLite database
```

## CSS & Styling

The application includes beautiful, modern CSS styling with:
- Gradient header with purple/blue theme
- Responsive card grid layout
- Hover effects and transitions
- Mobile-friendly design
- Clean typography and spacing
- Profile images with fallback emoji icons

## Database

SQLite3 database (`db.sqlite3`) is automatically created when you run migrations.

## Troubleshooting

### Database Issues
If you encounter database errors, reset the database:
```bash
# Delete db.sqlite3 and run migrations again
python manage.py migrate
```

### Port Already in Use
If port 8000 is already in use, specify a different port:
```bash
python manage.py runserver 8001
```

### Image Upload Issues
Ensure the `media/` directory exists. If it doesn't, create it:
```bash
mkdir media
```

## Next Steps

- Add sample data through the admin interface
- Customize CSS in `templates/base.html`
- Extend the views with filtering and search functionality
- Add more features like email notifications or course grades

## Support

For any issues or questions, please refer to Django documentation:
- https://docs.djangoproject.com/en/5.2/

---

**Created**: 2024
**Django Version**: 5.2.12
**Python Version**: 3.11.9
