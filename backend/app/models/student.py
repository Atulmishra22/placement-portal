from app import db
from datetime import datetime, timezone

class Student(db.Model):
    """Student profile model"""
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    
    # Personal Information
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    phone = db.Column(db.String(15))
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.String(10))
    
    # Academic Information
    enrollment_number = db.Column(db.String(50), unique=True, index=True)
    department = db.Column(db.String(100))
    course = db.Column(db.String(100))
    batch_year = db.Column(db.Integer)
    cgpa = db.Column(db.Float)
    
    # Additional Information
    resume_url = db.Column(db.String(255))
    skills = db.Column(db.Text)  # JSON string of skills
    linkedin_url = db.Column(db.String(255))
    github_url = db.Column(db.String(255))
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    
    # Relationships
    applications = db.relationship('Application', backref='student', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert student to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': f'{self.first_name} {self.last_name}',
            'phone': self.phone,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'gender': self.gender,
            'enrollment_number': self.enrollment_number,
            'department': self.department,
            'course': self.course,
            'batch_year': self.batch_year,
            'cgpa': self.cgpa,
            'resume_url': self.resume_url,
            'skills': self.skills,
            'linkedin_url': self.linkedin_url,
            'github_url': self.github_url,
            'created_at': self.created_at.isoformat() + 'Z' if self.created_at else None,
            'updated_at': self.updated_at.isoformat() + 'Z' if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<Student {self.enrollment_number}>'
