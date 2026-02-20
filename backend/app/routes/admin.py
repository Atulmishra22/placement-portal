from flask import Blueprint, request, jsonify
from app import db
from app.models.user import User
from app.models.student import Student
from app.models.company import Company
from app.models.job import Job
from app.models.application import Application
from app.utils.auth import token_required, role_required

bp = Blueprint('admin', __name__, url_prefix='/api/admin')

@bp.route('/stats', methods=['GET'])
@token_required
@role_required('admin')
def get_stats(current_user_data):
    """Get dashboard statistics"""
    total_students = Student.query.count()
    total_companies = Company.query.count()
    verified_companies = Company.query.filter_by(is_verified=True).count()
    pending_verification = Company.query.filter_by(is_verified=False).count()
    total_jobs = Job.query.count()
    active_jobs = Job.query.filter_by(is_active=True).count()
    total_applications = Application.query.count()
    pending_applications = Application.query.filter_by(status='pending').count()
    
    return jsonify({
        'total_students': total_students,
        'total_companies': total_companies,
        'verified_companies': verified_companies,
        'pending_verification': pending_verification,
        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'total_applications': total_applications,
        'pending_applications': pending_applications
    }), 200

@bp.route('/users', methods=['GET'])
@token_required
@role_required('admin')
def get_all_users(current_user_data):
    """Get all users"""
    users = User.query.all()
    return jsonify({
        'users': [user.to_dict() for user in users]
    }), 200

@bp.route('/users/<int:user_id>', methods=['GET'])
@token_required
@role_required('admin')
def get_user_detail(current_user_data, user_id):
    """Get detailed user information"""
    user = User.query.get_or_404(user_id)
    user_dict = user.to_dict()
    
    # Add profile information
    if user.role == 'student' and user.student:
        user_dict['profile'] = user.student.to_dict()
    elif user.role == 'company' and user.company:
        user_dict['profile'] = user.company.to_dict()
    
    return jsonify(user_dict), 200

@bp.route('/companies', methods=['GET'])
@token_required
@role_required('admin')
def get_all_companies(current_user_data):
    """Get all companies"""
    companies = Company.query.order_by(Company.created_at.desc()).all()
    return jsonify({
        'companies': [company.to_dict() for company in companies]
    }), 200

@bp.route('/users/<int:user_id>/toggle-active', methods=['PUT'])
@token_required
@role_required('admin')
def toggle_user_active(current_user_data, user_id):
    """Toggle user active status"""
    user = User.query.get_or_404(user_id)
    
    user.is_active = not user.is_active
    
    try:
        db.session.commit()
        return jsonify({
            'message': f'User {"activated" if user.is_active else "deactivated"} successfully',
            'user': user.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500

@bp.route('/companies/<int:company_id>/verify', methods=['PUT'])
@token_required
@role_required('admin')
def verify_company(current_user_data, company_id):
    """Verify a company"""
    company = Company.query.get_or_404(company_id)
    
    data = request.get_json()
    company.is_verified = data.get('is_verified', True)
    
    try:
        db.session.commit()
        return jsonify({
            'message': f'Company {"verified" if company.is_verified else "unverified"} successfully',
            'company': company.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500

@bp.route('/applications', methods=['GET'])
@token_required
@role_required('admin')
def get_all_applications(current_user_data):
    """Get all applications"""
    applications = Application.query.order_by(Application.applied_date.desc()).all()
    return jsonify({
        'applications': [app.to_dict(include_student=True, include_job=True) for app in applications]
    }), 200

@bp.route('/jobs', methods=['GET'])
@token_required
@role_required('admin')
def get_all_jobs(current_user_data):
    """Get all jobs (including inactive)"""
    jobs = Job.query.order_by(Job.posted_date.desc()).all()
    return jsonify({
        'jobs': [job.to_dict(include_company=True) for job in jobs]
    }), 200

@bp.route('/applications/<int:application_id>/notes', methods=['PUT'])
@token_required
@role_required('admin')
def update_admin_notes(current_user_data, application_id):
    """Update admin notes for an application"""
    application = Application.query.get_or_404(application_id)
    
    data = request.get_json()
    application.admin_notes = data.get('admin_notes', '')
    
    try:
        db.session.commit()
        return jsonify({
            'message': 'Admin notes updated successfully',
            'application': application.to_dict(include_student=True, include_job=True)
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500

@bp.route('/users/<int:user_id>', methods=['DELETE'])
@token_required
@role_required('admin')
def delete_user(current_user_data, user_id):
    """Delete a user and their associated profile"""
    user = User.query.get_or_404(user_id)
    
    # Prevent deleting own account
    if user.id == current_user_data.id:
        return jsonify({'message': 'Cannot delete your own account'}), 400
    
    try:
        # Delete user - cascade will handle student/company profiles and related data
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'User deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Delete failed: {str(e)}'}), 500

@bp.route('/companies/<int:company_id>', methods=['DELETE'])
@token_required
@role_required('admin')
def delete_company(current_user_data, company_id):
    """Delete a company and their associated user account"""
    company = Company.query.get_or_404(company_id)
    
    try:
        # Delete the user account - cascade will handle company profile deletion
        user = company.user
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'Company deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Delete failed: {str(e)}'}), 500
