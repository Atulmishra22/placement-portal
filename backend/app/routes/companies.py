from flask import Blueprint, request, jsonify
from app import db
from app.models.company import Company
from app.utils.auth import token_required, role_required

bp = Blueprint('companies', __name__, url_prefix='/api/companies')

@bp.route('', methods=['GET'])
def get_companies():
    """Get all verified companies (public)"""
    companies = Company.query.filter_by(is_verified=True).all()
    return jsonify({
        'companies': [company.to_dict() for company in companies]
    }), 200

@bp.route('/<int:company_id>', methods=['GET'])
def get_company(company_id):
    """Get company by ID"""
    company = Company.query.get_or_404(company_id)
    return jsonify(company.to_dict()), 200

@bp.route('/profile', methods=['GET'])
@token_required
@role_required('company')
def get_my_profile(current_user_data):
    """Get current company's profile"""
    company = current_user_data.company
    if not company:
        return jsonify({'message': 'Company profile not found'}), 404
    
    return jsonify(company.to_dict()), 200

@bp.route('/profile', methods=['PUT'])
@token_required
@role_required('company')
def update_profile(current_user_data):
    """Update current company's profile"""
    company = current_user_data.company
    if not company:
        return jsonify({'message': 'Company profile not found'}), 404
    
    data = request.get_json()
    
    # Update fields
    if 'name' in data:
        company.name = data['name']
    if 'description' in data:
        company.description = data['description']
    if 'industry' in data:
        company.industry = data['industry']
    if 'website' in data:
        company.website = data['website']
    if 'logo_url' in data:
        company.logo_url = data['logo_url']
    if 'contact_person' in data:
        company.contact_person = data['contact_person']
    if 'contact_email' in data:
        company.contact_email = data['contact_email']
    if 'contact_phone' in data:
        company.contact_phone = data['contact_phone']
    if 'address' in data:
        company.address = data['address']
    if 'city' in data:
        company.city = data['city']
    if 'state' in data:
        company.state = data['state']
    if 'country' in data:
        company.country = data['country']
    
    try:
        db.session.commit()
        return jsonify({
            'message': 'Profile updated successfully',
            'company': company.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500
