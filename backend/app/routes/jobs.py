from flask import Blueprint, request, jsonify
from app import db
from app.models.job import Job
from app.utils.auth import token_required, role_required
from datetime import datetime

bp = Blueprint('jobs', __name__, url_prefix='/api/jobs')

@bp.route('', methods=['GET'])
def get_jobs():
    """Get all active jobs (public)"""
    jobs = Job.query.filter_by(is_active=True).order_by(Job.posted_date.desc()).all()
    return jsonify({
        'jobs': [job.to_dict(include_company=True) for job in jobs]
    }), 200

@bp.route('/<int:job_id>', methods=['GET'])
def get_job(job_id):
    """Get job by ID"""
    job = Job.query.get_or_404(job_id)
    return jsonify(job.to_dict(include_company=True)), 200

@bp.route('', methods=['POST'])
@token_required
@role_required('company')
def create_job(current_user_data):
    """Create a new job posting"""
    company = current_user_data.company
    if not company:
        return jsonify({'message': 'Company profile not found'}), 404
    
    if not company.is_verified:
        return jsonify({'message': 'Company must be verified to post jobs'}), 403
    
    data = request.get_json()
    
    # Validate required fields
    if not data.get('title') or not data.get('description'):
        return jsonify({'message': 'Title and description are required'}), 400
    
    try:
        job = Job(
            company_id=company.id,
            title=data['title'],
            description=data['description'],
            requirements=data.get('requirements'),
            responsibilities=data.get('responsibilities'),
            job_type=data.get('job_type'),
            location=data.get('location'),
            work_mode=data.get('work_mode'),
            salary_min=data.get('salary_min'),
            salary_max=data.get('salary_max'),
            currency=data.get('currency', 'INR'),
            min_cgpa=data.get('min_cgpa'),
            eligible_courses=data.get('eligible_courses'),
            eligible_departments=data.get('eligible_departments'),
            eligible_batch_years=data.get('eligible_batch_years'),
            total_positions=data.get('total_positions')
        )
        
        if data.get('application_deadline'):
            job.application_deadline = datetime.fromisoformat(data['application_deadline'])
        
        db.session.add(job)
        db.session.commit()
        
        return jsonify({
            'message': 'Job created successfully',
            'job': job.to_dict(include_company=True)
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Job creation failed: {str(e)}'}), 500

@bp.route('/<int:job_id>', methods=['PUT'])
@token_required
@role_required('company')
def update_job(current_user_data, job_id):
    """Update a job posting"""
    job = Job.query.get_or_404(job_id)
    
    # Check if company owns this job
    if job.company_id != current_user_data.company.id:
        return jsonify({'message': 'Permission denied'}), 403
    
    data = request.get_json()
    
    # Update fields
    if 'title' in data:
        job.title = data['title']
    if 'description' in data:
        job.description = data['description']
    if 'requirements' in data:
        job.requirements = data['requirements']
    if 'responsibilities' in data:
        job.responsibilities = data['responsibilities']
    if 'job_type' in data:
        job.job_type = data['job_type']
    if 'location' in data:
        job.location = data['location']
    if 'work_mode' in data:
        job.work_mode = data['work_mode']
    if 'salary_min' in data:
        job.salary_min = data['salary_min']
    if 'salary_max' in data:
        job.salary_max = data['salary_max']
    if 'min_cgpa' in data:
        job.min_cgpa = data['min_cgpa']
    if 'eligible_courses' in data:
        job.eligible_courses = data['eligible_courses']
    if 'eligible_departments' in data:
        job.eligible_departments = data['eligible_departments']
    if 'eligible_batch_years' in data:
        job.eligible_batch_years = data['eligible_batch_years']
    if 'is_active' in data:
        job.is_active = data['is_active']
    if 'total_positions' in data:
        job.total_positions = data['total_positions']
    if 'application_deadline' in data:
        job.application_deadline = datetime.fromisoformat(data['application_deadline'])
    
    try:
        db.session.commit()
        return jsonify({
            'message': 'Job updated successfully',
            'job': job.to_dict(include_company=True)
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500

@bp.route('/<int:job_id>', methods=['DELETE'])
@token_required
@role_required('company', 'admin')
def delete_job(current_user_data, job_id):
    """Delete a job posting"""
    job = Job.query.get_or_404(job_id)
    
    # Check permissions
    if current_user_data.role == 'company' and job.company_id != current_user_data.company.id:
        return jsonify({'message': 'Permission denied'}), 403
    
    try:
        db.session.delete(job)
        db.session.commit()
        return jsonify({'message': 'Job deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Deletion failed: {str(e)}'}), 500

@bp.route('/company', methods=['GET'])
@token_required
@role_required('company')
def get_my_company_jobs(current_user_data):
    """Get all jobs posted by the current company"""
    company = current_user_data.company
    if not company:
        return jsonify({'message': 'Company profile not found'}), 404
    
    jobs = Job.query.filter_by(company_id=company.id).order_by(Job.posted_date.desc()).all()
    return jsonify([job.to_dict() for job in jobs]), 200

@bp.route('/company/<int:company_id>', methods=['GET'])
def get_company_jobs(company_id):
    """Get all jobs for a specific company"""
    jobs = Job.query.filter_by(company_id=company_id, is_active=True).order_by(Job.posted_date.desc()).all()
    return jsonify({
        'jobs': [job.to_dict() for job in jobs]
    }), 200
