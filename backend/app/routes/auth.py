from flask import Blueprint, request, jsonify
from app import db
from app.models.user import User
from app.models.student import Student
from app.models.company import Company
import jwt
import os
from datetime import datetime, timedelta, timezone

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    data = request.get_json()
    
    # Validate required fields
    if not data or not data.get('email') or not data.get('password') or not data.get('role'):
        return jsonify({'message': 'Missing required fields'}), 400
    
    # Check if user already exists
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already registered'}), 400
    
    # Validate role
    if data['role'] not in ['student', 'company', 'admin']:
        return jsonify({'message': 'Invalid role'}), 400
    
    try:
        # Create user
        user = User(
            email=data['email'],
            role=data['role']
        )
        user.set_password(data['password'])
        db.session.add(user)
        db.session.flush()  # Get user ID
        
        # Create profile based on role
        if data['role'] == 'student':
            student = Student(
                user_id=user.id,
                first_name=data.get('first_name'),
                last_name=data.get('last_name'),
                enrollment_number=data.get('enrollment_number'),
                department=data.get('department'),
                course=data.get('course'),
                batch_year=data.get('batch_year')
            )
            db.session.add(student)
        elif data['role'] == 'company':
            company = Company(
                user_id=user.id,
                name=data.get('company_name'),
                contact_person=data.get('contact_person'),
                contact_email=data.get('email'),
                website=data.get('website'),
                industry=data.get('industry'),
                description=data.get('description')
            )
            db.session.add(company)
        
        db.session.commit()
        
        # Generate JWT token for auto-login
        token = jwt.encode({
            'user_id': user.id,
            'role': user.role,
            'exp': datetime.now(timezone.utc) + timedelta(hours=24)
        }, os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key'), algorithm='HS256')
        
        # Build user dict with name
        user_dict = user.to_dict()
        if user.role == 'student':
            name = f"{data.get('first_name', '')} {data.get('last_name', '')}".strip()
            user_dict['name'] = name if name else user.email.split('@')[0]
        elif user.role == 'company':
            user_dict['name'] = data.get('company_name', '') or user.email.split('@')[0]
        else:
            user_dict['name'] = user.email.split('@')[0]
        
        return jsonify({
            'message': 'User registered successfully',
            'token': token,
            'user': user_dict
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Registration failed: {str(e)}'}), 500

@bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Missing email or password'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'message': 'Invalid credentials'}), 401
    
    if not user.is_active:
        return jsonify({'message': 'Account is inactive'}), 401
    
    # Generate JWT token
    token = jwt.encode({
        'user_id': user.id,
        'role': user.role,
        'exp': datetime.now(timezone.utc) + timedelta(hours=24)
    }, os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key'), algorithm='HS256')
    
    # Build user dict with name
    user_dict = user.to_dict()
    
    # Add name field based on role
    if user.role == 'student' and user.student:
        name = f"{user.student.first_name} {user.student.last_name}".strip()
        user_dict['name'] = name if name else user.email.split('@')[0]
        profile = user.student.to_dict()
    elif user.role == 'company' and user.company:
        user_dict['name'] = user.company.name or user.email.split('@')[0]
        profile = user.company.to_dict()
    else:
        user_dict['name'] = user.email.split('@')[0]
        profile = None
    
    return jsonify({
        'message': 'Login successful',
        'token': token,
        'user': user_dict,
        'profile': profile
    }), 200

@bp.route('/me', methods=['GET'])
def get_current_user():
    """Get current user info"""
    from app.utils.auth import token_required
    
    @token_required
    def _get_current_user(current_user_data):
        user_dict = current_user_data.to_dict()
        
        # Add name field based on role
        if current_user_data.role == 'student' and current_user_data.student:
            name = f"{current_user_data.student.first_name} {current_user_data.student.last_name}".strip()
            user_dict['name'] = name if name else current_user_data.email.split('@')[0]
            user_dict['profile'] = current_user_data.student.to_dict()
        elif current_user_data.role == 'company' and current_user_data.company:
            user_dict['name'] = current_user_data.company.name or current_user_data.email.split('@')[0]
            user_dict['profile'] = current_user_data.company.to_dict()
        else:
            # Admin or user without profile
            user_dict['name'] = current_user_data.email.split('@')[0]
            user_dict['profile'] = None
        
        return jsonify({
            'user': user_dict
        }), 200
    
    return _get_current_user()
