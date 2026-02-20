from app import db
from datetime import datetime, timezone

class Job(db.Model):
    """Job posting model"""
    __tablename__ = 'jobs'
    
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)
    
    # Job Information
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    requirements = db.Column(db.Text)
    responsibilities = db.Column(db.Text)
    
    # Job Details
    job_type = db.Column(db.String(50))  # 'full-time', 'internship', 'contract'
    location = db.Column(db.String(200))
    work_mode = db.Column(db.String(50))  # 'on-site', 'remote', 'hybrid'
    
    # Compensation
    salary_min = db.Column(db.Float)
    salary_max = db.Column(db.Float)
    currency = db.Column(db.String(10), default='INR')
    
    # Eligibility
    min_cgpa = db.Column(db.Float)
    eligible_courses = db.Column(db.Text)  # JSON string of courses
    eligible_departments = db.Column(db.Text)  # JSON string of departments
    eligible_batch_years = db.Column(db.Text)  # JSON string of batch years
    
    # Dates
    application_deadline = db.Column(db.DateTime)
    posted_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    
    # Status
    is_active = db.Column(db.Boolean, default=True)
    total_positions = db.Column(db.Integer)
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    
    # Relationships
    applications = db.relationship('Application', backref='job', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self, include_company=False):
        """Convert job to dictionary"""
        data = {
            'id': self.id,
            'company_id': self.company_id,
            'title': self.title,
            'description': self.description,
            'requirements': self.requirements,
            'responsibilities': self.responsibilities,
            'job_type': self.job_type,
            'location': self.location,
            'work_mode': self.work_mode,
            'salary_min': self.salary_min,
            'salary_max': self.salary_max,
            'currency': self.currency,
            'min_cgpa': self.min_cgpa,
            'eligible_courses': self.eligible_courses,
            'eligible_departments': self.eligible_departments,
            'eligible_batch_years': self.eligible_batch_years,
            'application_deadline': self.application_deadline.isoformat() + 'Z' if self.application_deadline else None,
            'posted_date': self.posted_date.isoformat() + 'Z' if self.posted_date else None,
            'is_active': self.is_active,
            'total_positions': self.total_positions,
            'created_at': self.created_at.isoformat() + 'Z' if self.created_at else None,
            'updated_at': self.updated_at.isoformat() + 'Z' if self.updated_at else None
        }
        
        if include_company and self.company:
            data['company'] = self.company.to_dict()
        
        return data
    
    def __repr__(self):
        return f'<Job {self.title}>'
