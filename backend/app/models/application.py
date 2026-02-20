from app import db
from datetime import datetime, timezone

class Application(db.Model):
    """Job application model"""
    __tablename__ = 'applications'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    
    # Application Information
    cover_letter = db.Column(db.Text)
    status = db.Column(db.String(50), default='pending')  # 'pending', 'reviewing', 'shortlisted', 'rejected', 'accepted'
    
    # Dates
    applied_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    reviewed_date = db.Column(db.DateTime)
    
    # Notes
    company_notes = db.Column(db.Text)
    admin_notes = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    
    # Unique constraint: one application per student per job
    __table_args__ = (db.UniqueConstraint('student_id', 'job_id', name='_student_job_uc'),)
    
    def to_dict(self, include_student=False, include_job=False):
        """Convert application to dictionary"""
        data = {
            'id': self.id,
            'student_id': self.student_id,
            'job_id': self.job_id,
            'cover_letter': self.cover_letter,
            'status': self.status,
            'applied_date': self.applied_date.isoformat() + 'Z' if self.applied_date else None,
            'reviewed_date': self.reviewed_date.isoformat() + 'Z' if self.reviewed_date else None,
            'company_notes': self.company_notes,
            'admin_notes': self.admin_notes,
            'created_at': self.created_at.isoformat() + 'Z' if self.created_at else None,
            'updated_at': self.updated_at.isoformat() + 'Z' if self.updated_at else None
        }
        
        if include_student and self.student:
            data['student'] = self.student.to_dict()
        
        if include_job and self.job:
            data['job'] = self.job.to_dict(include_company=True)
        
        return data
    
    def __repr__(self):
        return f'<Application {self.id} - Student: {self.student_id} - Job: {self.job_id}>'
