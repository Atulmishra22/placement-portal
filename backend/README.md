# Placement Portal - Backend

Flask-based backend for the Placement Portal application.

## Tech Stack

- **Flask**: Web framework
- **Flask-SQLAlchemy**: ORM for database interactions
- **Flask-Login**: User session management
- **Flask-CORS**: Cross-Origin Resource Sharing
- **Flask-Migrate**: Database migrations

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

### 5. Initialize Database

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 6. Run the Application

```bash
python run.py
```

The server will start at `http://localhost:5000`

**Default Admin Account (Auto-created):**

- Email: `admin@placement.com`
- Password: `admin123`

⚠️ **Important:** Change the admin password after first login!

### 7. [Optional] Seed Test Data

To add sample students, companies, and jobs for testing:

```bash
python seed_data.py
```

This will create:

- 3 Test students with profiles and skills
- 3 Test companies (2 verified, 1 unverified)
- 4 Test job postings with various eligibility criteria

## Project Structure

```
backend/
├── app/
│   ├── __init__.py          # Application factory
│   ├── config.py            # Configuration classes
│   ├── models/              # Database models
│   │   ├── user.py
│   │   ├── student.py
│   │   ├── company.py
│   │   ├── job.py
│   │   └── application.py
│   ├── routes/              # API endpoints
│   │   ├── auth.py
│   │   ├── students.py
│   │   ├── companies.py
│   │   ├── jobs.py
│   │   ├── applications.py
│   │   └── admin.py
│   └── utils/               # Utility functions
│       └── auth.py
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
└── .env                     # Environment variables
```

## API Endpoints

### Authentication

- POST `/auth/register` - Register new user
- POST `/auth/login` - User login
- POST `/auth/logout` - User logout

### Students

- GET `/students` - List all students
- GET `/students/<id>` - Get student details
- POST `/students` - Create student profile
- PUT `/students/<id>` - Update student profile

### Companies

- GET `/companies` - List all companies
- GET `/companies/<id>` - Get company details
- POST `/companies` - Register company
- PUT `/companies/<id>` - Update company profile

### Jobs

- GET `/jobs` - List all jobs
- GET `/jobs/<id>` - Get job details
- POST `/jobs` - Post a job
- PUT `/jobs/<id>` - Update job
- DELETE `/jobs/<id>` - Delete job

### Applications

- GET `/applications` - List applications
- POST `/applications` - Submit application
- PUT `/applications/<id>` - Update application status

### Admin

- GET `/admin/dashboard` - Admin dashboard stats
- GET `/admin/users` - Manage users
