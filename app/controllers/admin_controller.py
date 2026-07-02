"""
app/controllers/admin_controller.py - Admin Controller

Handles business logic for admin-related operations,
acting as a bridge between routes and services.
"""

from flask import request, jsonify
from flask_login import current_user
from app.middlewares.auth_middleware import require_auth, require_admin
from app.middlewares.error_middleware import ValidationError, NotFoundError


class AdminController:
    """Controller for admin operations."""
    
    def __init__(self):
        # Import services here to avoid circular imports
        from app.services.patient_service import PatientService
        from app.services.doctor_service import DoctorService
        from app.services.billing_service import BillingService
        
        self.patient_service = PatientService()
        self.doctor_service = DoctorService()
        self.billing_service = BillingService()
    
    @require_auth
    @require_admin
    def get_dashboard_stats(self):
        """
        Get dashboard statistics.
        
        Returns:
            JSON response with dashboard statistics
        """
        try:
            stats = {
                'total_patients': self.patient_service.get_total_patients(),
                'total_doctors': self.doctor_service.get_total_doctors(),
                'total_appointments': self._get_total_appointments(),
                'total_revenue': self.billing_service.get_total_revenue(),
                'active_admissions': self._get_active_admissions(),
                'pending_lab_requests': self._get_pending_lab_requests()
            }
            
            return jsonify({
                'status': 'success',
                'data': stats
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def get_patients(self):
        """
        Get all patients with pagination and filtering.
        
        Returns:
            JSON response with patients list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            search = request.args.get('search')
            
            patients = self.patient_service.get_all_patients(page, per_page, search)
            
            return jsonify({
                'status': 'success',
                'data': patients
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def get_doctors(self):
        """
        Get all doctors with pagination and filtering.
        
        Returns:
            JSON response with doctors list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            department = request.args.get('department')
            
            doctors = self.doctor_service.get_all_doctors(page, per_page, department)
            
            return jsonify({
                'status': 'success',
                'data': doctors
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def create_doctor(self):
        """
        Create a new doctor.
        
        Returns:
            JSON response with created doctor
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            doctor = self.doctor_service.create_doctor(data)
            
            return jsonify({
                'status': 'success',
                'message': 'Doctor created successfully',
                'data': doctor.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def update_doctor(self, doctor_id):
        """
        Update a doctor.
        
        Args:
            doctor_id: ID of the doctor to update
            
        Returns:
            JSON response with updated doctor
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            doctor = self.doctor_service.update_doctor(doctor_id, data)
            
            return jsonify({
                'status': 'success',
                'message': 'Doctor updated successfully',
                'data': doctor.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def delete_doctor(self, doctor_id):
        """
        Delete a doctor.
        
        Args:
            doctor_id: ID of the doctor to delete
            
        Returns:
            JSON response with deletion confirmation
        """
        try:
            self.doctor_service.delete_doctor(doctor_id)
            
            return jsonify({
                'status': 'success',
                'message': 'Doctor deleted successfully'
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def get_departments(self):
        """
        Get all departments.
        
        Returns:
            JSON response with departments list
        """
        try:
            from app.models import Department
            
            departments = Department.query.all()
            
            return jsonify({
                'status': 'success',
                'data': [dept.to_dict() for dept in departments]
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def create_department(self):
        """
        Create a new department.
        
        Returns:
            JSON response with created department
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            from app.models import Department
            
            department = Department(
                name=data.get('name'),
                description=data.get('description')
            )
            
            from app import db
            db.session.add(department)
            db.session.commit()
            
            return jsonify({
                'status': 'success',
                'message': 'Department created successfully',
                'data': department.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def get_appointments(self):
        """
        Get all appointments with filtering.
        
        Returns:
            JSON response with appointments list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            date_from = request.args.get('date_from')
            date_to = request.args.get('date_to')
            
            # This would be implemented in a dedicated appointment service
            appointments = self._get_all_appointments(page, per_page, status, date_from, date_to)
            
            return jsonify({
                'status': 'success',
                'data': appointments
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def get_activity_logs(self):
        """
        Get activity logs with filtering.
        
        Returns:
            JSON response with activity logs
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 50, type=int)
            user_id = request.args.get('user_id')
            action = request.args.get('action')
            entity_type = request.args.get('entity_type')
            
            from app.models import ActivityLog
            
            query = ActivityLog.query
            
            if user_id:
                query = query.filter(ActivityLog.user_id == user_id)
            if action:
                query = query.filter(ActivityLog.action == action)
            if entity_type:
                query = query.filter(ActivityLog.entity_type == entity_type)
            
            query = query.order_by(ActivityLog.timestamp.desc())
            pagination = query.paginate(page=page, per_page=per_page)
            
            return jsonify({
                'status': 'success',
                'data': {
                    'logs': [log.to_dict() for log in pagination.items],
                    'total': pagination.total,
                    'pages': pagination.pages,
                    'current_page': page
                }
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def get_feedback(self):
        """
        Get all feedback with filtering.
        
        Returns:
            JSON response with feedback list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            
            from app.models import Feedback
            
            query = Feedback.query
            
            if status:
                query = query.filter(Feedback.status == status)
            
            query = query.order_by(Feedback.submitted_at.desc())
            pagination = query.paginate(page=page, per_page=per_page)
            
            return jsonify({
                'status': 'success',
                'data': {
                    'feedback': [fb.to_dict() for fb in pagination.items],
                    'total': pagination.total,
                    'pages': pagination.pages,
                    'current_page': page
                }
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_admin
    def resolve_feedback(self, feedback_id):
        """
        Mark feedback as resolved.
        
        Args:
            feedback_id: ID of the feedback to resolve
            
        Returns:
            JSON response with confirmation
        """
        try:
            from app.models import Feedback
            from app import db
            from datetime import datetime
            
            feedback = Feedback.query.get(feedback_id)
            
            if not feedback:
                raise NotFoundError('Feedback not found')
            
            feedback.status = 'Resolved'
            feedback.resolved_at = datetime.utcnow()
            db.session.commit()
            
            return jsonify({
                'status': 'success',
                'message': 'Feedback marked as resolved'
            }), 200
            
        except Exception as e:
            raise
    
    # Helper methods
    def _get_total_appointments(self):
        """Get total appointments count."""
        from app.models import Appointment
        return Appointment.query.count()
    
    def _get_active_admissions(self):
        """Get active admissions count."""
        from app.models import Admission
        return Admission.query.filter_by(status='Admitted').count()
    
    def _get_pending_lab_requests(self):
        """Get pending lab requests count."""
        from app.models import LabRequest
        return LabRequest.query.filter_by(status='Pending').count()
    
    def _get_all_appointments(self, page, per_page, status, date_from, date_to):
        """Get all appointments with filters."""
        from app.models import Appointment
        from sqlalchemy import and_
        
        query = Appointment.query
        
        if status:
            query = query.filter(Appointment.status == status)
        if date_from and date_to:
            query = query.filter(and_(
                Appointment.date >= date_from,
                Appointment.date <= date_to
            ))
        
        query = query.order_by(Appointment.date.desc(), Appointment.time.desc())
        pagination = query.paginate(page=page, per_page=per_page)
        
        return {
            'appointments': [apt.to_dict() for apt in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }


# Create controller instance
admin_controller = AdminController()
