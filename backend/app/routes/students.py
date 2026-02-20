from flask import Blueprint, request, jsonify
from app import db
from app.models.student import Student
from app.utils.auth import token_required, role_required

bp = Blueprint('students', __name__, url_prefix='/api/students')

@bp.route('', methods=['GET'])
@token_required
@role_required('admin', 'company')
def get_students(current_user_data):
    """Get all students (admin/company only)"""
    students = Student.query.all()
    return jsonify({
        'students': [student.to_dict() for student in students]
    }), 200

@bp.route('/<int:student_id>', methods=['GET'])
@token_required
def get_student(current_user_data, student_id):
    """Get student by ID"""
    student = Student.query.get_or_404(student_id)
    
    # Students can only view their own profile unless admin/company
    if current_user_data.role == 'student' and current_user_data.student.id != student_id:
        return jsonify({'message': 'Permission denied'}), 403
    
    return jsonify(student.to_dict()), 200

@bp.route('/profile', methods=['GET'])
@token_required
@role_required('student')
def get_my_profile(current_user_data):
    """Get current student's profile"""
    student = current_user_data.student
    if not student:
        return jsonify({'message': 'Student profile not found'}), 404
    
    return jsonify(student.to_dict()), 200

@bp.route('/profile', methods=['PUT'])
@token_required
@role_required('student')
def update_profile(current_user_data):
    """Update current student's profile"""
    student = current_user_data.student
    if not student:
        return jsonify({'message': 'Student profile not found'}), 404
    
    data = request.get_json()
    
    # Update fields
    if 'first_name' in data:
        student.first_name = data['first_name']
    if 'last_name' in data:
        student.last_name = data['last_name']
    if 'phone' in data:
        student.phone = data['phone']
    if 'date_of_birth' in data:
        from datetime import datetime
        student.date_of_birth = datetime.fromisoformat(data['date_of_birth'])
    if 'gender' in data:
        student.gender = data['gender']
    if 'department' in data:
        student.department = data['department']
    if 'course' in data:
        student.course = data['course']
    if 'batch_year' in data:
        student.batch_year = data['batch_year']
    if 'cgpa' in data:
        student.cgpa = data['cgpa']
    if 'resume_url' in data:
        student.resume_url = data['resume_url']
    if 'skills' in data:
        student.skills = data['skills']
    if 'linkedin_url' in data:
        student.linkedin_url = data['linkedin_url']
    if 'github_url' in data:
        student.github_url = data['github_url']
    
    try:
        db.session.commit()
        return jsonify({
            'message': 'Profile updated successfully',
            'student': student.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500
