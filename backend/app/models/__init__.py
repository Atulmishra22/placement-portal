# Import models for easier access
from app.models.user import User
from app.models.student import Student
from app.models.company import Company
from app.models.job import Job
from app.models.application import Application

__all__ = ['User', 'Student', 'Company', 'Job', 'Application']
