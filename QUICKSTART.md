## ITI Django Application - Quick Start Guide

### 🚀 Starting the Server

1. **Open PowerShell/Command Prompt**

2. **Navigate to project folder:**
   ```powershell
   cd e:\_iti_project\iti_application
   ```

3. **Activate virtual environment:**
   ```powershell
   .venv/Scripts/activate
   ```

4. **Start Django development server:**
   ```powershell
   python manage.py runserver
   ```

   You should see:
   ```
   Starting development server at http://127.0.0.1:8000/
   ```

### 📱 Access the Application

Once the server is running, open your browser and visit:

| Page | URL | Description |
|------|-----|-------------|
| **Admin Panel** | http://127.0.0.1:8000/admin/ | Add/edit data (login required) |
| **Instructors** | http://127.0.0.1:8000/instructors/ | View all instructors |
| **Courses** | http://127.0.0.1:8000/courses/ | View all courses |
| **Students** | http://127.0.0.1:8000/students/ | View all students |

### 🔐 Admin Login Credentials

- **Username:** `admin`
- **Password:** `admin123`

### 📊 Adding Data

1. Go to **Admin Panel**: http://127.0.0.1:8000/admin/
2. **Login** with the credentials above
3. Click on **Courses** → **Add Course**
4. Fill in:
   - Course Name: `e.g., Python Programming`
   - Course Code: `e.g., PYTHON101`
   - Number of Hours: `e.g., 48`
   - Image: (optional - upload an image)
5. **Save**

#### Repeat for Students:
1. Click on **Students** → **Add Student**
2. Fill in:
   - Name: `e.g., Ahmed Mohamed`
   - Age: `e.g., 22`
   - Photo: (optional)
   - **Courses:** Select the courses they're enrolled in (use Ctrl+Click to select multiple)
3. **Save**

#### Repeat for Instructors:
1. Click on **Instructors** → **Add Instructor**
2. Fill in:
   - Name: `e.g., Dr. Fatima Hassan`
   - Age: `e.g., 35`
   - Image: (optional)
   - **Courses:** Select the courses they teach
3. **Save**

### 🔗 Navigation Flow

Once you have data, you can navigate:

```
Home
├─ Instructors (navbar link)
│  ├─ Click any instructor card
│  └─ See their courses (Courses Taught section)
│     └─ Click any course
│        └─ See ALL STUDENTS in that course ✓ (KEY FEATURE)
│
├─ Courses (navbar link)
│  ├─ Click any course card
│  └─ See all students enrolled in that course ✓ (KEY FEATURE)
│     └─ Click on student
│        └─ See student's profile & courses
│
└─ Students (navbar link)
   ├─ Click any student card
   └─ See their enrolled courses
      └─ Click on course
         └─ See course details
```

### 🎨 Features

- ✅ **Responsive Design** - Works on mobile and desktop
- ✅ **Image Upload** - Upload photos for courses, students, and instructors
- ✅ **Global Navigation** - NavBar on every page
- ✅ **Breadcrumbs** - Easy navigation back to lists
- ✅ **Beautiful Cards** - Modern card layout with images
- ✅ **Many-to-Many Relationships** - Students and Instructors can have multiple courses

### ⚠️ To Stop the Server

Press **Ctrl + C** in the terminal where the server is running.

### 🐛 Troubleshooting

**Server won't start?**
- Make sure you're in the correct directory: `e:\_iti_project\iti_application`
- Make sure virtual environment is activated: You should see `(.venv)` in your terminal

**Port 8000 already in use?**
```powershell
python manage.py runserver 8001
```
Then visit http://127.0.0.1:8001/

**Forgot admin password?**
```powershell
python manage.py changepassword admin
```

**Database issues?**
```powershell
python manage.py migrate
```

### 📁 Project Structure

```
iti_application/
├── iti/                    # Main project settings
├── students/              # Students app
├── courses/               # Courses app
├── instructors/           # Instructors app
├── templates/             # HTML templates
├── media/                 # Uploaded images
├── db.sqlite3            # Database
├── manage.py
└── README.md             # Full documentation
```

### 🎓 What You Can Do

1. **View Instructors** - See all instructors with their photos
2. **View Their Courses** - Click instructor → see courses they teach
3. **View Course Details** - Click course → see ALL students in that course ✓
4. **View Students** - See all students with their photos
5. **View Student Courses** - Click student → see courses they're enrolled in

### 📝 Example Data to Add

Add these for testing:

**Course:**
- Name: Python Programming
- Code: PYTHON101
- Hours: 48

**Student 1:**
- Name: Fatma Ahmed
- Age: 20
- Courses: Python Programming

**Student 2:**
- Name: Ali Hassan
- Age: 22
- Courses: Python Programming

**Instructor:**
- Name: Dr. Mohammad
- Age: 40
- Courses: Python Programming

Then navigate: Instructors → Dr. Mohammad → Python Programming → See Fatma & Ali!

---

**Need Help?** Check the README.md file for more detailed documentation.
