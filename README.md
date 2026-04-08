# 🏫 Project Overview
StafWeb is a Django-based web application tailored for managing the educational offerings of G-TEC Education. It provides a structured internal dashboard and portal to easily catalog, view, filter, and calculate the cost breakdown for various software, accounting, and multimedia courses, alongside an integrated certificate gallery and WhatsApp brochure sharing functionality.

# 🚀 Tech Stack
Based on the project's imports, configuration, and template files:
* **Backend:** Python, Django 6.0.2
* **Database:** SQLite (`db.sqlite3`)
* **Frontend:** Django Base HTML Templates, Tailwind CSS (for layout and responsive utility styling)
* **Frontend Scripting:** Vanilla JavaScript (Search, filtering, Web Share API integration)
* **Icons:** Font Awesome

# ✨ Features
* **Custom Authentication System:** Dedicated registration and login flows operating on email as the primary credential.
* **Course Catalog Management:** Handles diverse course details including syllabuses, career paths, internships, durations, and targeted departments (Software, Multimedia, Accounting).
* **Smart Filter & Search:** Client-side JavaScript powered dynamic search (by course name) and category dropdown filtering.
* **Dynamic Fee & Discount Calculator:** Backend models auto-calculate the total fees and dynamically inject discount percentages and final prices into the views.
* **Integrated WhatsApp Sharing:** Leverages the native Web Share browser API allowing staff to distribute complete course details (including prices and graphic brochures) directly through WhatsApp. 
* **Certificate Gallery:** Built-in viewer tracking and displaying certificate images and descriptions.

# 📁 Project Structure
```text
Gtec/
│
├── venv/                     # Python Virtual Environment
└── StafWeb/                  # Main Project Directory
    ├── manage.py             # Django management script
    ├── db.sqlite3            # SQLite database
    ├── media/                # Uploaded Media / Static files (Certificates, Brochures)
    ├── StafWeb/              # Project configuration folder
    │   ├── settings.py       
    │   ├── urls.py           # Root URL Configuration
    │   ├── wsgi.py
    │   └── asgi.py
    └── Course_details/       # Core App handling all features
        ├── models.py         # Models: Course, Department, Scheme, Brochure, Certificate
        ├── views.py          # Class-Based Views handling Auth & Catalog logic
        ├── forms.py          # Data validation schemas (CourseForm, LoginForm, RegisterForm)
        ├── admin.py          # Admin panel configurations
        └── templates/        # UI Views (login.html, read.html, specific.html, etc.)
```

# ⚙️ Installation & Setup
These are standard Django setup instructions based on the application's environment structure:

```bash
# 1. Clone or download the repository, then navigate to the root directory
cd Gtec/

# 2. Activate the pre-configured virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 3. Enter the Django application folder
cd StafWeb/

# 4. Install Django (if not already cached or listed in a requirements file)
pip install django

# 5. Run database migrations to structure the SQLite DB
python manage.py migrate

# 6. Create a superuser for accessing /admin settings (Optional)
python manage.py createsuperuser

# 7. Start the local development server
python manage.py runserver
```

# 🔐 Auth info
Authentication is handled entirely via custom Class-Based Views (`RegisterView`, `LoginView`, `LogoutView`) utilizing `django.contrib.auth`. The platform relies on simple session-based authentication replacing standard usernames with emails for logging in. The system tracks active users directly in the default `User` model, serving authenticated sessions tailored towards staff administration accessibility.

# 💳 Payment info
*There is no active payment gateway code (e.g., Razorpay, Stripe, or PayPal) integrated into this application.* The system solely handles pricing calculation and display (Base Fees, Miscellaneous charges, Discounts, and Totals) for manual informational purposes.

# 👨💻 Developer
👨💻 Developer — Mohammed Rinshin
