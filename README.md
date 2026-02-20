# Placement Portal

A full-stack placement management system built with Flask and Vue.js, featuring an **Editorial Brutalism** design aesthetic with cyan accents and dark theme.

## 📋 Overview

A comprehensive campus placement management system designed for educational institutions to streamline the recruitment process. The platform connects students, companies, and administrators in a unified portal with role-based access control and modern UI/UX.

### Key Highlights

- 🎨 **Distinctive Design**: Editorial Brutalism aesthetic with dark theme and cyan accents
- 🔐 **Secure Authentication**: JWT-based auth with role-based access control
- 📊 **Real-time Dashboards**: Live statistics and activity feeds for all user roles
- 💼 **Full CRUD Operations**: Complete management of users, jobs, and applications
- 📝 **Rich Application Flow**: Cover letters, company notes, and admin oversight
- 🎯 **Eligibility Management**: Set and display detailed job requirements
- ⚡ **Modern Stack**: Vue 3 + Flask with clean architecture

## Tech Stack

### Backend

- **Flask**: Web framework
- **Flask-SQLAlchemy**: ORM for database interactions
- **Flask-Login**: User session management
- **Flask-CORS**: Cross-Origin Resource Sharing
- **Flask-Migrate**: Database migrations
- **SQLite**: Default database (PostgreSQL/MySQL supported)
- **JWT**: Token-based authentication

### Frontend

- **Vue 3**: Progressive JavaScript framework with Composition API
- **Vite**: Build tool and dev server
- **Vue Router**: Client-side routing
- **Pinia**: State management
- **Axios**: HTTP client
- **Teleport**: For modal management

### Design System

- **Editorial Brutalism** aesthetic
- Dark theme with cyan (#00ffff) accents
- JetBrains Mono monospace font
- Gradient backgrounds and backdrop blur effects
- Smooth animations and micro-interactions

## Project Structure

```
placement_portal/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Application factory
│   │   ├── config.py            # Configuration settings
│   │   ├── models/              # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── user.py          # User authentication model
│   │   │   ├── student.py       # Student profile model
│   │   │   ├── company.py       # Company profile model
│   │   │   ├── job.py           # Job posting model
│   │   │   └── application.py   # Application model
│   │   ├── routes/              # API endpoints
│   │   │   ├── __init__.py
│   │   │   ├── auth.py          # Authentication routes
│   │   │   ├── students.py      # Student profile routes
│   │   │   ├── companies.py     # Company profile routes
│   │   │   ├── jobs.py          # Job posting routes
│   │   │   ├── applications.py  # Application routes
│   │   │   └── admin.py         # Admin management routes
│   │   └── utils/               # Utility functions
│   │       ├── __init__.py
│   │       └── auth.py          # JWT auth helpers
│   ├── instance/                # Instance folder (contains SQLite DB)
│   ├── seed_data.py             # Test data seeding script (optional)
│   ├── run.py                   # Application entry point
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example             # Environment variables template
│   ├── .gitignore
│   └── README.md
│
└── frontend/
    ├── public/                  # Static assets
    ├── src/
    │   ├── assets/             # Images, fonts, styles
    │   ├── components/         # Reusable Vue components
    │   ├── views/              # Page components
    │   │   ├── Home.vue
    │   │   ├── Login.vue
    │   │   ├── Register.vue
    │   │   ├── Dashboard.vue           # Student dashboard
    │   │   ├── CompanyDashboard.vue    # Company dashboard
    │   │   ├── AdminDashboard.vue      # Admin dashboard
    │   │   ├── StudentProfile.vue
    │   │   ├── CompanyProfile.vue
    │   │   ├── Jobs.vue                # Job listings
    │   │   ├── JobDetails.vue          # Single job view
    │   │   ├── PostJob.vue             # Job posting form
    │   │   └── Applications.vue        # Applications management
    │   ├── router/             # Vue Router configuration
    │   │   └── index.js
    │   ├── stores/             # Pinia state management
    │   │   ├── auth.js         # Authentication store
    │   │   ├── student.js      # Student data store
    │   │   ├── company.js      # Company data store
    │   │   ├── job.js          # Job listings store
    │   │   └── application.js  # Applications store
    │   ├── services/           # API integration
    │   │   └── api.js          # Axios instance & interceptors
    │   ├── utils/              # Helper functions
    │   │   ├── constants.js    # App constants
    │   │   └── helpers.js      # Utility functions
    │   ├── App.vue             # Root component
    │   ├── main.js             # Application entry point
    │   └── style.css           # Global styles
    ├── index.html              # HTML template
    ├── vite.config.js          # Vite configuration
    ├── jsconfig.json           # JavaScript config
    ├── package.json            # Node dependencies
    ├── .env.example            # Environment variables template
    ├── .gitignore
    └── README.md
```

## Quick Start

### Prerequisites

- Python 3.8+ installed
- Node.js 16+ and npm installed
- Git (optional)

### Setup Steps

1. **Clone or download the repository**

2. **Backend Setup:**

   ```bash
   cd backend
   python -m venv venv

   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate

   pip install -r requirements.txt
   python run.py
   ```

   Backend will be running at `http://localhost:5000`
   Default admin account (admin@placement.com / admin123) is auto-created.

   **Optional:** Run `python seed_data.py` to add test students, companies, and jobs.

3. **Frontend Setup (in a new terminal):**

   ```bash
   cd frontend
   npm install
   npm run dev
   ```

   Frontend will be running at `http://localhost:5173`

4. **Access the application:**
   Open `http://localhost:5173` in your browser

### Test Credentials

**Admin Account (Auto-created on first run):**

- Email: `admin@placement.com`
- Password: `admin123`

**Test Students (Created by `seed_data.py` - Password for all: `password123`):**

- `john.doe@student.com` - CS, CGPA 8.5
- `jane.smith@student.com` - IT, CGPA 9.0
- `alex.johnson@student.com` - CS, CGPA 7.8

**Test Companies (Created by `seed_data.py` - Password for all: `password123`):**

- `hr@techcorp.com` - TechCorp Solutions (Verified)
- `careers@innovate.com` - Innovate Systems (Verified)
- `jobs@datawise.com` - DataWise Analytics (Unverified)

---

### Backend Setup

1. **Navigate to backend directory:**

   ```bash
   cd backend
   ```

2. **Create virtual environment:**

   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment:**

   Windows:

   ```bash
   venv\Scripts\activate
   ```

   Linux/Mac:

   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

5. **Setup environment variables (optional):**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` with your configuration (default values work for local development).

6. **Run the backend server:**

   ```bash
   python run.py
   ```

   Backend will run on `http://localhost:5000`

   On first run, database tables and default admin account are automatically created.

7. **[Optional] Seed test data:**
   ```bash
   python seed_data.py    # Adds test students, companies, and jobs
   ```

### Frontend Setup

1. **Navigate to frontend directory:**

   ```bash
   cd frontend
   ```

2. **Install dependencies:**

   ```bash
   npm install
   ```

3. **Setup environment variables (optional):**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` if backend is not on `http://localhost:5000`.

4. **Run the development server:**

   ```bash
   npm run dev
   ```

   Frontend will run on `http://localhost:5173`

5. **Login with test credentials:**
   - Admin: `admin@placement.com` / `admin123`
   - Student: `john.doe@student.com` / `password123`
   - Company: `hr@techcorp.com` / `password123`

---

## Features & Access Control

- **Students**: Browse jobs, apply with cover letters, track applications, manage profile
- **Companies**: Post jobs with eligibility criteria, review applications with notes, manage candidates
- **Admins**: Full system control with analytics dashboard, user/company management, application oversight

### Student Features

- **Profile Management**
  - Complete academic information (enrollment, department, course, CGPA, batch year)
  - Upload resume and add portfolio links (LinkedIn, GitHub)
  - Skills management
- **Job Search & Application**
  - Browse available job postings with filters
  - View detailed job descriptions with eligibility criteria
  - Submit applications with optional cover letters
  - Track application status in real-time
- **Dashboard**
  - Application statistics (total, pending, accepted)
  - Recent activity feed with timestamps
  - Quick access to profile and applications

### Company Features

- **Profile Management**
  - Company information and branding
  - Industry, location, and contact details
  - Verification status tracking
- **Job Posting**
  - Create detailed job listings with rich descriptions
  - Set eligibility criteria (min CGPA, courses, departments, batch years)
  - Define salary ranges and job types
  - Set application deadlines
  - Manage job status (active/inactive)
- **Application Management**
  - Receive and review student applications
  - View student profiles with academic details
  - Read cover letters from applicants
  - Update application status (pending, shortlisted, accepted, rejected)
  - Add private company notes to applications
  - Filter applications by status
- **Dashboard**
  - Job posting statistics
  - Application overview with recent activity
  - Quick actions for application review

### Admin Features

- **Comprehensive Dashboard**
  - Real-time statistics (students, companies, jobs, applications)
  - Verification queue for pending companies
  - System health monitoring
- **User Management**
  - View all users with role-based filtering
  - Activate/deactivate user accounts
  - Delete users with cascade cleanup (CRUD operations)
  - Search users by email
- **Company Management**
  - Verify or unverify companies
  - View detailed company profiles
  - Delete companies and associated data
  - Filter by verification status
- **Job Oversight**
  - Monitor all job postings (active and inactive)
  - View job details and company information
  - Search jobs by title or company
- **Application Monitoring**
  - View all applications with full details
  - Add private admin notes to applications
  - Edit and manage admin notes with modal interface
  - Filter by application status
  - Access student and job information

### Technical Features

- **Authentication & Authorization**
  - JWT-based token authentication
  - Role-based access control (RBAC)
  - Secure password hashing
  - Session management with auto-logout
- **Data Management**
  - UTC timezone handling for all dates
  - Cascade deletion for data integrity
  - Eager loading with SQLAlchemy for performance
  - Proper foreign key relationships
- **UI/UX**
  - Responsive design for all screen sizes
  - Modal-based workflows for cover letters and notes
  - Real-time status updates
  - Loading states and error handling
  - Form validation
  - Smooth animations and transitions
  - Color-coded status badges
  - Confirmation dialogs for destructive actions
- **API Design**
  - RESTful endpoints
  - JSON responses
  - Proper HTTP status codes
  - Error handling with meaningful messages
  - CORS configuration for local development

## API Endpoints

### Authentication (`/api/auth`)

- `POST /register` - Register new user (student, company, or admin)
- `POST /login` - User login with JWT token
- `POST /logout` - User logout
- `GET /me` - Get current authenticated user with profile

### Students (`/api/students`)

- `GET /` - List all students (admin only)
- `GET /:id` - Get student profile details
- `POST /` - Create student profile
- `PUT /:id` - Update student profile
- `DELETE /:id` - Delete student (admin only)

### Companies (`/api/companies`)

- `GET /` - List all companies
- `GET /:id` - Get company details
- `POST /` - Create/update company profile
- `PUT /:id` - Update company profile
- `DELETE /:id` - Delete company (admin only)

### Jobs (`/api/jobs`)

- `GET /` - List all active jobs
- `GET /:id` - Get job details with eligibility criteria
- `POST /` - Create job posting (company only)
- `PUT /:id` - Update job (company only)
- `DELETE /:id` - Delete job (company only)
- `GET /company` - Get jobs posted by current company

### Applications (`/api/applications`)

- `GET /` - List applications (role-based filtering)
- `GET /:id` - Get application details
- `POST /` - Submit job application with cover letter
- `PUT /:id/status` - Update application status with company notes
- `DELETE /:id` - Delete application
- `GET /company-applications` - Get applications for company's jobs (with eager loading)

### Admin (`/api/admin`)

- `GET /stats` - Dashboard statistics (users, companies, jobs, applications)
- `GET /users` - List all users with profiles
- `GET /users/:id` - Get detailed user information
- `PUT /users/:id/toggle-active` - Activate/deactivate user account
- `DELETE /users/:id` - Delete user and cascade related data
- `GET /companies` - List all companies with verification status
- `PUT /companies/:id/verify` - Verify/unverify company
- `DELETE /companies/:id` - Delete company and related data
- `GET /jobs` - List all jobs (including inactive)
- `GET /applications` - List all applications with student and job details
- `PUT /applications/:id/notes` - Update admin notes for application

### Authentication Headers

All protected endpoints require:

```
Authorization: Bearer <JWT_TOKEN>
```

## Database Models

### User

- **Fields**: id, email, password_hash, role, is_active, created_at, updated_at
- **Relationships**: One-to-one with Student or Company
- **Roles**: student, company, admin

### Student

- **Fields**: id, user_id, first_name, last_name, phone, date_of_birth, gender, enrollment_number, department, course, batch_year, cgpa, resume_url, skills, linkedin_url, github_url, created_at, updated_at
- **Relationships**: Belongs to User, has many Applications
- **Cascade**: Deletes applications when deleted

### Company

- **Fields**: id, user_id, name, description, industry, website, logo_url, contact_person, contact_email, contact_phone, address, city, state, country, is_verified, created_at, updated_at
- **Relationships**: Belongs to User, has many Jobs
- **Cascade**: Deletes jobs (and their applications) when deleted

### Job

- **Fields**: id, company_id, title, description, requirements, responsibilities, job_type, location, work_mode, salary_min, salary_max, currency, min_cgpa, eligible_courses, eligible_departments, eligible_batch_years, application_deadline, posted_date, is_active, total_positions, created_at, updated_at
- **Relationships**: Belongs to Company, has many Applications
- **Cascade**: Deletes applications when deleted

### Application

- **Fields**: id, student_id, job_id, cover_letter, status, applied_date, reviewed_date, company_notes, admin_notes, created_at, updated_at
- **Relationships**: Belongs to Student and Job
- **Status Values**: pending, reviewing, shortlisted, rejected, accepted
- **Unique Constraint**: One application per student per job

## UI/Design System

### Editorial Brutalism Aesthetic

The application features a distinctive **Editorial Brutalism** design language that combines:

- Dark navy/midnight blue background (#0a0e1a, #1a1f3a)
- Cyan accent color (#00ffff) for interactive elements
- JetBrains Mono monospace font for that technical, editorial feel
- Strong grid-based layouts with clear visual hierarchy

### Key Design Elements

- **Typography**: Monospace fonts for a technical, authentic feel
- **Color Palette**:
  - Primary: Cyan (#00ffff)
  - Background: Dark gradient (navy to midnight)
  - Text: Light gray (#e0e6ed)
  - Accents: Green (success), Red (danger/delete), Orange (company), Blue (student)
- **Effects**:
  - Backdrop blur on cards and modals
  - Gradient backgrounds with transparency
  - Smooth animations with staggered reveals
  - Box shadows with color-matched glows
- **Components**:
  - Modal overlays with Teleport
  - Status badges with color coding
  - Action buttons with hover states
  - Data tables with grid layouts
  - Cards with border accents

### Responsive Design

- Desktop-first approach with mobile breakpoints
- Grid layouts that adapt to screen size
- Touch-friendly button sizes on mobile
- Collapsible navigation on smaller screens

## Development

### Development Workflow

**Adding a new backend model:**

1. Create model file in `backend/app/models/`
2. Import in `backend/app/models/__init__.py`
3. Model will auto-create on next app run via `db.create_all()`

**Adding a new backend route:**

1. Create blueprint file in `backend/app/routes/`
2. Register blueprint in `backend/app/__init__.py`
3. Use `@role_required('role_name')` decorator for protected routes

**Adding a new frontend page:**

1. Create Vue component in `frontend/src/views/`
2. Add route in `frontend/src/router/index.js`
3. Add navigation link if needed
4. Use route meta for role-based access: `meta: { requiresAuth: true, role: 'student' }`

**Adding a new Pinia store:**

1. Create store in `frontend/src/stores/`
2. Follow pattern: state (ref), actions (functions), getters (computed)
3. Import and use in components with `const store = useStoreName()`

### Running Tests (Backend)

```bash
cd backend
pytest
```

### Building for Production

**Backend:**

```bash
cd backend
# Use production WSGI server
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 'app:create_app()'
```

**Frontend:**

```bash
cd frontend
npm run build
# Outputs to dist/ folder - serve with nginx or static hosting
```

### Useful Commands

**Backend:**

```bash
# Run development server
python run.py

# Open Python shell with app context
flask shell

# Check installed packages
pip list
```

**Frontend:**

```bash
# Development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Install new package
npm install package-name
```

## Deployment

### Backend Production Setup

1. **Use environment variables:**
   - Set `FLASK_ENV=production`
   - Use strong `SECRET_KEY` and `JWT_SECRET_KEY`
   - Consider PostgreSQL or MySQL instead of SQLite

2. **Use WSGI server (Gunicorn):**

   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 'app:create_app()'
   ```

3. **Use reverse proxy (Nginx/Apache):**
   ```nginx
   location /api {
       proxy_pass http://localhost:5000;
       proxy_set_header Host $host;
       proxy_set_header X-Real-IP $remote_addr;
   }
   ```

### Frontend Production Setup

1. **Build the application:**

   ```bash
   npm run build
   ```

2. **Update API URL:**
   Set `VITE_API_BASE_URL` to production backend URL in `.env`

3. **Serve static files:**
   - Use Nginx, Apache, or CDN
   - Point to `dist/` folder
   - Configure for SPA routing (redirect all to index.html)

### Running Tests (Backend)

```bash
cd backend
pytest
```

### Building for Production (Frontend)

```bash
cd frontend
npm run build
```

## Environment Variables

### Backend (.env)

```
FLASK_ENV=development
FLASK_APP=run.py
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
DATABASE_URL=sqlite:///placement_portal.db
CORS_ORIGINS=http://localhost:5173
```

### Frontend (.env)

```
VITE_API_BASE_URL=http://localhost:5000
```

## Key Features & Improvements

### Recent Enhancements

- ✅ **UTC Timezone Handling**: All dates properly serialized with 'Z' suffix for consistent timezone display
- ✅ **Cascade Deletion**: Proper foreign key relationships with ON DELETE CASCADE for data integrity
- ✅ **Eager Loading**: SQLAlchemy joinedload() for optimized queries
- ✅ **Role-Based Modals**: Context-aware UI for students vs companies vs admins
- ✅ **Cover Letter Collection**: Optional cover letters with character count in application flow
- ✅ **Company Notes System**: Private notes for internal application tracking
- ✅ **Admin Notes System**: Administrative oversight with editable notes
- ✅ **CRUD Operations**: Full create, read, update, delete for users and companies (admin)
- ✅ **Confirmation Dialogs**: Safety measures for destructive actions with warning modals
- ✅ **Status Management**: Multi-status application workflow (pending → reviewing → shortlisted/rejected/accepted)
- ✅ **Eligibility Criteria**: Detailed job requirements display (CGPA, courses, departments, batch years)
- ✅ **Real-time Dashboards**: Live statistics and activity feeds for all user roles
- ✅ **Inline Actions**: Improved admin UI with side-by-side action buttons

### Security Features

- JWT-based authentication with secure token storage
- Password hashing with werkzeug
- Protected routes with role-based middleware
- CORS configuration for secure API access
- SQL injection prevention through ORM
- XSS protection in Vue templates

### Performance Optimizations

- Lazy loading for relationships in SQLAlchemy
- Eager loading where appropriate (joins)
- Vue Composition API for better reactivity
- Pinia for centralized state management
- Vite for fast development builds
- Production-ready bundle optimization

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **Design Inspiration**: Editorial Brutalism aesthetic
- **Fonts**: JetBrains Mono (monospace)
- **Framework**: Flask (Backend), Vue 3 (Frontend)
- **Icons**: Custom SVG icons throughout the interface

## Project Status

🟢 **Active Development** - This project is actively maintained and accepting contributions.

### Version

Current Version: 1.0.0

### Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)

## Troubleshooting

### Backend Issues

- **Port 5000 already in use:** Change port in `backend/run.py`
- **Database errors:** Delete `backend/instance/placement_portal.db` and restart `run.py` (tables auto-recreate)
- **Module not found:** Ensure virtual environment is activated and dependencies installed

### Frontend Issues

- **Connection refused:** Ensure backend is running on port 5000
- **CORS errors:** Check backend `.env` has `CORS_ORIGINS=http://localhost:5173`
- **Port 5173 in use:** Vite will auto-increment to 5174, 5175, etc.

### General

- **Login fails:** Ensure `seed_data.py` was run to create test users
- **400/401 errors:** Check JWT token expiration, try logging out and back in

## Support & Contact

- 📫 For bugs and feature requests, create an issue in the repository
- 📖 Check the individual README files in `/backend` and `/frontend` for component-specific documentation
- 💬 For questions, review the code comments and docstrings

---

**Built with ❤️ using Flask & Vue.js**
