from flask import Blueprint, request, jsonify
from app import db
from app.models.application import Application
from app.models.job import Job
from app.models.student import Student
from app.models.company import Company
from app.utils.auth import token_required, role_required
from datetime import datetime, timezone
from sqlalchemy.orm import joinedload

bp = Blueprint('applications', __name__, url_prefix='/api/applications')

@bp.route('', methods=['POST'])
@token_required
@role_required('student')
def create_application(current_user_data):
    """Submit a job application"""
    student = current_user_data.student
    if not student:
        return jsonify({
            'message': 'Student profile not found. Please complete your profile first.',
            'debug': f'User ID: {current_user_data.id}, Role: {current_user_data.role}'
        }), 404
    
    # Check if profile is complete enough to apply
    if not all([student.first_name, student.last_name, student.department, student.course]):
        missing_fields = []
        if not student.first_name: missing_fields.append('first_name')
        if not student.last_name: missing_fields.append('last_name')
        if not student.department: missing_fields.append('department')
        if not student.course: missing_fields.append('course')
        return jsonify({
            'message': 'Please complete your profile before applying',
            'missing_fields': missing_fields
        }), 400
    
    data = request.get_json()
    job_id = data.get('job_id')
    
    if not job_id:
        return jsonify({'message': 'Job ID is required'}), 400
    
    # Check if job exists and is active
    job = Job.query.get_or_404(job_id)
    if not job.is_active:
        return jsonify({'message': 'Job is no longer active'}), 400
    
    # Check if deadline has passed
    if job.application_deadline:
        # Make deadline timezone-aware if it's naive
        deadline = job.application_deadline
        if deadline.tzinfo is None:
            deadline = deadline.replace(tzinfo=timezone.utc)
        if deadline < datetime.now(timezone.utc):
            return jsonify({'message': 'Application deadline has passed'}), 400
    
    # Check if already applied
    existing = Application.query.filter_by(student_id=student.id, job_id=job_id).first()
    if existing:
        return jsonify({'message': 'Already applied to this job'}), 400
    
    try:
        application = Application(
            student_id=student.id,
            job_id=job_id,
            cover_letter=data.get('cover_letter')
        )
        
        db.session.add(application)
        db.session.commit()
        
        return jsonify({
            'message': 'Application submitted successfully',
            'application': application.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        import traceback
        error_trace = traceback.format_exc()
        print(f"Application error: {error_trace}")
        return jsonify({'message': f'Application failed: {str(e)}'}), 500

@bp.route('/my-applications', methods=['GET'])
@token_required
@role_required('student')
def get_my_applications(current_user_data):
    """Get current student's applications"""
    student = current_user_data.student
    if not student:
        return jsonify({'message': 'Student profile not found'}), 404
    
    applications = Application.query.filter_by(student_id=student.id).order_by(Application.applied_date.desc()).all()
    
    return jsonify({
        'applications': [app.to_dict(include_job=True) for app in applications]
    }), 200

@bp.route('/company-applications', methods=['GET'])
@token_required
@role_required('company')
def get_company_applications(current_user_data):
    """Get all applications for all jobs posted by the company"""
    company = current_user_data.company
    if not company:
        return jsonify({'message': 'Company profile not found'}), 404
    
    # Get all jobs posted by this company
    company_jobs = Job.query.filter_by(company_id=company.id).all()
    job_ids = [job.id for job in company_jobs]
    
    if not job_ids:
        return jsonify({
            'applications': []
        }), 200
    
    # Get all applications for these jobs with eager loading
    applications = Application.query.options(
        joinedload(Application.student),
        joinedload(Application.job).joinedload(Job.company)
    ).filter(
        Application.job_id.in_(job_ids)
    ).order_by(Application.applied_date.desc()).all()
    
    return jsonify({
        'applications': [app.to_dict(include_student=True, include_job=True) for app in applications]
    }), 200

@bp.route('/<int:application_id>', methods=['GET'])
@token_required
def get_application(current_user_data, application_id):
    """Get application by ID"""
    application = Application.query.get_or_404(application_id)
    
    # Check permissions
    if current_user_data.role == 'student':
        if application.student_id != current_user_data.student.id:
            return jsonify({'message': 'Permission denied'}), 403
    elif current_user_data.role == 'company':
        if application.job.company_id != current_user_data.company.id:
            return jsonify({'message': 'Permission denied'}), 403
    
    return jsonify(application.to_dict(include_student=True, include_job=True)), 200

@bp.route('/<int:application_id>/status', methods=['PUT'])
@token_required
@role_required('company', 'admin')
def update_application_status(current_user_data, application_id):
    """Update application status"""
    application = Application.query.get_or_404(application_id)
    
    # Check if company owns this job
    if current_user_data.role == 'company' and application.job.company_id != current_user_data.company.id:
        return jsonify({'message': 'Permission denied'}), 403
    
    data = request.get_json()
    status = data.get('status')
    
    if not status:
        return jsonify({'message': 'Status is required'}), 400
    
    valid_statuses = ['pending', 'reviewing', 'shortlisted', 'rejected', 'accepted']
    if status not in valid_statuses:
        return jsonify({'message': f'Invalid status. Must be one of: {", ".join(valid_statuses)}'}), 400
    
    try:
        application.status = status
        application.reviewed_date = datetime.now(timezone.utc)
        
        if 'company_notes' in data:
            application.company_notes = data['company_notes']
        if 'admin_notes' in data and current_user_data.role == 'admin':
            application.admin_notes = data['admin_notes']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Application status updated successfully',
            'application': application.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500

@bp.route('/job/<int:job_id>', methods=['GET'])
@token_required
@role_required('company', 'admin')
def get_job_applications(current_user_data, job_id):
    """Get all applications for a specific job"""
    job = Job.query.get_or_404(job_id)
    
    # Check if company owns this job
    if current_user_data.role == 'company' and job.company_id != current_user_data.company.id:
        return jsonify({'message': 'Permission denied'}), 403
    
    applications = Application.query.filter_by(job_id=job_id).order_by(Application.applied_date.desc()).all()
    
    return jsonify({
        'applications': [app.to_dict(include_student=True) for app in applications]
    }), 200
