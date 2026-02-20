"""
Seed script to populate database with test data
Run this to create sample students, companies, and jobs for testing
"""
from app import create_app, db
from app.models.user import User
from app.models.student import Student
from app.models.company import Company
from app.models.job import Job
from datetime import datetime, timedelta, timezone
import os

def seed_database():
    """Populate database with test data"""
    app = create_app(os.environ.get('FLASK_ENV', 'development'))
    
    with app.app_context():
        print('🌱 Starting database seeding...\n')
        
        # Check/create admin user (note: admin is auto-created when running run.py)
        print('Checking admin user...')
        admin = User.query.filter_by(email='admin@placement.com').first()
        if not admin:
            admin = User(email='admin@placement.com', role='admin', is_active=True)
            admin.set_password('admin123')
            db.session.add(admin)
            print('✅ Admin created (admin@placement.com / admin123)')
        else:
            print('ℹ️  Admin already exists (auto-created by app)')
        
        # Create test students
        print('\nCreating test students...')
        students_data = [
            {
                'email': 'john.doe@student.com',
                'password': 'password123',
                'first_name': 'John',
                'last_name': 'Doe',
                'enrollment_number': 'CS2021001',
                'department': 'Computer Science',
                'course': 'B.Tech',
                'batch_year': 2021,
                'cgpa': 8.5,
                'phone': '9876543210'
            },
            {
                'email': 'jane.smith@student.com',
                'password': 'password123',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'enrollment_number': 'IT2021002',
                'department': 'Information Technology',
                'course': 'B.Tech',
                'batch_year': 2021,
                'cgpa': 9.0,
                'phone': '9876543211'
            },
            {
                'email': 'alex.johnson@student.com',
                'password': 'password123',
                'first_name': 'Alex',
                'last_name': 'Johnson',
                'enrollment_number': 'CS2022003',
                'department': 'Computer Science',
                'course': 'B.Tech',
                'batch_year': 2022,
                'cgpa': 7.8,
                'phone': '9876543212'
            }
        ]
        
        created_students = []
        for student_data in students_data:
            user = User.query.filter_by(email=student_data['email']).first()
            if not user:
                user = User(email=student_data['email'], role='student', is_active=True)
                user.set_password(student_data['password'])
                db.session.add(user)
                db.session.flush()
                
                student = Student(
                    user_id=user.id,
                    first_name=student_data['first_name'],
                    last_name=student_data['last_name'],
                    enrollment_number=student_data['enrollment_number'],
                    department=student_data['department'],
                    course=student_data['course'],
                    batch_year=student_data['batch_year'],
                    cgpa=student_data.get('cgpa'),
                    phone=student_data.get('phone')
                )
                db.session.add(student)
                created_students.append(student)
                print(f' Student created: {student_data["first_name"]} {student_data["last_name"]} ({student_data["email"]})')
            else:
                print(f' Student already exists: {student_data["email"]}')
        
        # Create test companies
        print('\nCreating test companies...')
        companies_data = [
            {
                'email': 'hr@techcorp.com',
                'password': 'password123',
                'name': 'TechCorp Solutions',
                'contact_person': 'Sarah Williams',
                'industry': 'Information Technology',
                'website': 'https://techcorp.com',
                'description': 'Leading software development company specializing in enterprise solutions.',
                'is_verified': True
            },
            {
                'email': 'careers@innovate.com',
                'password': 'password123',
                'name': 'Innovate Systems',
                'contact_person': 'Michael Brown',
                'industry': 'Software',
                'website': 'https://innovate.com',
                'description': 'Innovative startup building cutting-edge AI solutions.',
                'is_verified': True
            },
            {
                'email': 'jobs@datawise.com',
                'password': 'password123',
                'name': 'DataWise Analytics',
                'contact_person': 'Emily Davis',
                'industry': 'Data Science',
                'website': 'https://datawise.com',
                'description': 'Data analytics and business intelligence consulting firm.',
                'is_verified': False
            }
        ]
        
        created_companies = []
        for company_data in companies_data:
            user = User.query.filter_by(email=company_data['email']).first()
            if not user:
                user = User(email=company_data['email'], role='company', is_active=True)
                user.set_password(company_data['password'])
                db.session.add(user)
                db.session.flush()
                
                company = Company(
                    user_id=user.id,
                    name=company_data['name'],
                    contact_person=company_data['contact_person'],
                    contact_email=company_data['email'],
                    industry=company_data.get('industry'),
                    website=company_data.get('website'),
                    description=company_data.get('description'),
                    is_verified=company_data.get('is_verified', False)
                )
                db.session.add(company)
                created_companies.append(company)
                print(f'Company created: {company_data["name"]} ({company_data["email"]})')
            else:
                company = user.company
                if company:
                    created_companies.append(company)
                print(f' Company already exists: {company_data["email"]}')
        
        db.session.commit()
        
        # Create test jobs (only if companies were created)
        if created_companies:
            print('\nCreating test job postings...')
            jobs_data = [
                {
                    'company_idx': 0,
                    'title': 'Software Development Intern',
                    'description': 'Exciting opportunity for students to work on real-world projects using modern technologies.',
                    'requirements': 'Programming skills in Java/Python, Strong problem-solving abilities, Good communication skills',
                    'responsibilities': 'Develop and maintain software applications, Collaborate with senior developers, Participate in code reviews',
                    'job_type': 'internship',
                    'location': 'Bangalore, India',
                    'work_mode': 'hybrid',
                    'salary_min': 15000,
                    'salary_max': 25000,
                    'min_cgpa': 7.0,
                    'eligible_courses': 'B.Tech, MCA',
                    'eligible_departments': 'Computer Science, Information Technology',
                    'eligible_batch_years': '2021, 2022, 2023',
                    'total_positions': 5,
                    'deadline_days': 30
                },
                {
                    'company_idx': 0,
                    'title': 'Full Stack Developer',
                    'description': 'Join our dynamic team to build scalable web applications using cutting-edge technologies.',
                    'requirements': 'Strong knowledge of React, Node.js, and databases, Experience with RESTful APIs, Git proficiency',
                    'responsibilities': 'Design and develop web applications, Write clean, maintainable code, Deploy and maintain applications',
                    'job_type': 'full-time',
                    'location': 'Mumbai, India',
                    'work_mode': 'on-site',
                    'salary_min': 500000,
                    'salary_max': 800000,
                    'min_cgpa': 7.5,
                    'eligible_courses': 'B.Tech, B.E., MCA',
                    'eligible_departments': 'Computer Science, Information Technology, Electronics',
                    'eligible_batch_years': '2021, 2022',
                    'total_positions': 3,
                    'deadline_days': 45
                },
                {
                    'company_idx': 1,
                    'title': 'AI/ML Research Intern',
                    'description': 'Work on cutting-edge AI projects with our research team.',
                    'requirements': 'Strong foundation in Machine Learning algorithms, Python programming, Familiarity with TensorFlow/PyTorch',
                    'responsibilities': 'Implement ML models, Conduct experiments and analyze results, Document research findings',
                    'job_type': 'internship',
                    'location': 'Hyderabad, India',
                    'work_mode': 'remote',
                    'salary_min': 20000,
                    'salary_max': 35000,
                    'min_cgpa': 8.0,
                    'eligible_courses': 'B.Tech, M.Tech',
                    'eligible_departments': 'Computer Science, Data Science',
                    'eligible_batch_years': '2022, 2023',
                    'total_positions': 2,
                    'deadline_days': 20
                },
                {
                    'company_idx': 2,
                    'title': 'Data Analyst',
                    'description': 'Help businesses make data-driven decisions through insightful analysis.',
                    'requirements': 'Strong analytical skills, Proficiency in SQL and Excel, Knowledge of Python/R for data analysis',
                    'responsibilities': 'Analyze business data, Create visualizations and reports, Identify trends and insights',
                    'job_type': 'full-time',
                    'location': 'Pune, India',
                    'work_mode': 'hybrid',
                    'salary_min': 450000,
                    'salary_max': 650000,
                    'min_cgpa': 7.0,
                    'eligible_courses': 'B.Tech, BCA, MCA',
                    'eligible_departments': 'Computer Science, Information Technology, Mathematics',
                    'eligible_batch_years': '2021, 2022',
                    'total_positions': 4,
                    'deadline_days': 25
                }
            ]
            
            for job_data in jobs_data:
                company = created_companies[job_data['company_idx']]
                
                job = Job(
                    company_id=company.id,
                    title=job_data['title'],
                    description=job_data['description'],
                    requirements=job_data['requirements'],
                    responsibilities=job_data['responsibilities'],
                    job_type=job_data['job_type'],
                    location=job_data['location'],
                    work_mode=job_data['work_mode'],
                    salary_min=job_data['salary_min'],
                    salary_max=job_data['salary_max'],
                    min_cgpa=job_data['min_cgpa'],
                    eligible_courses=job_data['eligible_courses'],
                    eligible_departments=job_data['eligible_departments'],
                    eligible_batch_years=job_data['eligible_batch_years'],
                    total_positions=job_data['total_positions'],
                    application_deadline=datetime.now(timezone.utc) + timedelta(days=job_data['deadline_days']),
                    is_active=True
                )
                db.session.add(job)
                print(f'Job posted: {job_data["title"]} at {company.name}')
            
            db.session.commit()
        
        print('\n Database seeding completed successfully!')
        print('\n Test Credentials:')
        print('\n Admin:')
        print('   Email: admin@placement.com')
        print('   Password: admin123')
        print('\n Students (Password for all: password123):')
        print('   john.doe@student.com')
        print('   jane.smith@student.com')
        print('   alex.johnson@student.com')
        print('\n Companies (Password for all: password123):')
        print('   hr@techcorp.com')
        print('   careers@innovate.com')
        print('   jobs@datawise.com')

if __name__ == '__main__':
    seed_database()
