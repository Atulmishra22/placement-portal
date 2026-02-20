from functools import wraps
from flask import request, jsonify
from flask_login import current_user
import jwt
from app import db
from app.models.user import User
from sqlalchemy.orm import joinedload
import os

def token_required(f):
    """Decorator to require JWT token"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Check for token in headers
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(' ')[1]  # Bearer <token>
            except IndexError:
                return jsonify({'message': 'Token format invalid'}), 401
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            # Decode token
            data = jwt.decode(
                token,
                os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key'),
                algorithms=['HS256']
            )
            # Eagerly load student and company relationships
            current_user_data = User.query.options(
                joinedload(User.student),
                joinedload(User.company)
            ).get(data['user_id'])
            if not current_user_data:
                return jsonify({'message': 'User not found'}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Token is invalid'}), 401
        
        return f(current_user_data, *args, **kwargs)
    
    return decorated

def role_required(*roles):
    """Decorator to require specific role(s)"""
    def decorator(f):
        @wraps(f)
        def decorated_function(current_user_data, *args, **kwargs):
            if current_user_data.role not in roles:
                return jsonify({'message': 'Permission denied'}), 403
            return f(current_user_data, *args, **kwargs)
        return decorated_function
    return decorator
