"""
app/routes/reports.py - Reports and Analytics Route Blueprint

Handles all reporting and analytics endpoints for generating
various reports across the hospital management system.
"""

from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required, current_user
from app.middlewares.auth_middleware import require_admin
from app import db
from app.models import (
    Appointment, Bill, Payment, Patient, Doctor,
    Department, MedicalRecord, Prescription, LabTest,
    LabReport, Admission, ActivityLog
)
from sqlalchemy import func, and_, or_
from datetime import datetime, timedelta
import calendar

reports_bp = Blueprint('reports', __name__)


@reports_bp.route('/dashboard')
@login_required
@require_admin
def dashboard():
    """Main analytics dashboard."""
    return render_template('reports/dashboard.html', title='Analytics Dashboard')


@reports_bp.route('/api/overview-stats')
@login_required
@require_admin
def overview_stats():
    """Get overview statistics for dashboard."""
    
    # Get date range
    period = request.args.get('period', 'month')
    if period == 'week':
        start_date = datetime.now() - timedelta(days=7)
    elif period == 'month':
        start_date = datetime.now() - timedelta(days=30)
    elif period == 'year':
        start_date = datetime.now() - timedelta(days=365)
    else:
        start_date = datetime.now() - timedelta(days=30)
    
    # Calculate statistics
    total_patients = Patient.query.count()
    total_doctors = Doctor.query.count()
    total_departments = Department.query.count()
    
    new_patients = Patient.query.filter(Patient.created_at >= start_date).count()
    total_appointments = Appointment.query.filter(Appointment.created_at >= start_date).count()
    completed_appointments = Appointment.query.filter(
        and_(Appointment.created_at >= start_date, Appointment.status == 'Completed')
    ).count()
    
    total_revenue = db.session.query(func.sum(Bill.total_amount)).filter(
        Bill.created_at >= start_date
    ).scalar() or 0
    
    total_payments = db.session.query(func.sum(Payment.amount)).filter(
        Payment.created_at >= start_date
    ).scalar() or 0
    
    active_admissions = Admission.query.filter_by(status='Admitted').count()
    pending_lab_reports = LabReport.query.filter_by(status='Pending').count()
    
    return jsonify({
        'status': 'success',
        'data': {
            'total_patients': total_patients,
            'total_doctors': total_doctors,
            'total_departments': total_departments,
            'new_patients': new_patients,
            'total_appointments': total_appointments,
            'completed_appointments': completed_appointments,
            'total_revenue': float(total_revenue),
            'total_payments': float(total_payments),
            'active_admissions': active_admissions,
            'pending_lab_reports': pending_lab_reports,
            'period': period
        }
    })


@reports_bp.route('/api/revenue-report')
@login_required
@require_admin
def revenue_report():
    """Generate revenue report."""
    
    period = request.args.get('period', 'month')
    department_id = request.args.get('department_id', type=int)
    
    # Determine date range
    if period == 'week':
        start_date = datetime.now() - timedelta(days=7)
    elif period == 'month':
        start_date = datetime.now() - timedelta(days=30)
    elif period == 'year':
        start_date = datetime.now() - timedelta(days=365)
    else:
        start_date = datetime.now() - timedelta(days=30)
    
    # Query revenue data
    query = db.session.query(
        func.date(Bill.created_at).label('date'),
        func.sum(Bill.total_amount).label('revenue'),
        func.count(Bill.id).label('bills')
    ).filter(Bill.created_at >= start_date)
    
    if department_id:
        query = query.join(Appointment).filter(Appointment.department_id == department_id)
    
    query = query.group_by(func.date(Bill.created_at)).order_by(func.date(Bill.created_at))
    
    revenue_data = query.all()
    
    # Format data for chart
    dates = [str(row.date) for row in revenue_data]
    revenues = [float(row.revenue) for row in revenue_data]
    bills = [row.bills for row in revenue_data]
    
    return jsonify({
        'status': 'success',
        'data': {
            'dates': dates,
            'revenues': revenues,
            'bills': bills,
            'total_revenue': sum(revenues),
            'total_bills': sum(bills),
            'period': period
        }
    })


@reports_bp.route('/api/patient-report')
@login_required
@require_admin
def patient_report():
    """Generate patient analytics report."""
    
    period = request.args.get('period', 'month')
    
    if period == 'week':
        start_date = datetime.now() - timedelta(days=7)
    elif period == 'month':
        start_date = datetime.now() - timedelta(days=30)
    elif period == 'year':
        start_date = datetime.now() - timedelta(days=365)
    else:
        start_date = datetime.now() - timedelta(days=30)
    
    # Patient registration trends
    registration_data = db.session.query(
        func.date(Patient.created_at).label('date'),
        func.count(Patient.id).label('count')
    ).filter(Patient.created_at >= start_date).group_by(
        func.date(Patient.created_at)
    ).order_by(func.date(Patient.created_at)).all()
    
    # Patient demographics
    gender_distribution = db.session.query(
        Patient.gender,
        func.count(Patient.id).label('count')
    ).group_by(Patient.gender).all()
    
    blood_group_distribution = db.session.query(
        Patient.blood_group,
        func.count(Patient.id).label('count')
    ).group_by(Patient.blood_group).all()
    
    # Age groups
    from sqlalchemy import extract
    age_groups = db.session.query(
        func.floor((func.extract('year', func.now()) - func.extract('year', Patient.date_of_birth)) / 10) * 10,
        func.count(Patient.id).label('count')
    ).group_by(func.floor((func.extract('year', func.now()) - func.extract('year', Patient.date_of_birth)) / 10) * 10).all()
    
    return jsonify({
        'status': 'success',
        'data': {
            'registration_trends': {
                'dates': [str(row.date) for row in registration_data],
                'counts': [row.count for row in registration_data]
            },
            'gender_distribution': {
                'labels': [row.gender for row in gender_distribution],
                'values': [row.count for row in gender_distribution]
            },
            'blood_group_distribution': {
                'labels': [row.blood_group for row in blood_group_distribution],
                'values': [row.count for row in blood_group_distribution]
            },
            'age_groups': {
                'labels': [f"{int(row[0])}-{int(row[0])+9}" for row in age_groups],
                'values': [row.count for row in age_groups]
            }
        }
    })


@reports_bp.route('/api/doctor-report')
@login_required
@require_admin
def doctor_report():
    """Generate doctor performance report."""
    
    period = request.args.get('period', 'month')
    
    if period == 'week':
        start_date = datetime.now() - timedelta(days=7)
    elif period == 'month':
        start_date = datetime.now() - timedelta(days=30)
    elif period == 'year':
        start_date = datetime.now() - timedelta(days=365)
    else:
        start_date = datetime.now() - timedelta(days=30)
    
    # Doctor performance data
    doctor_stats = db.session.query(
        Doctor.id,
        Doctor.first_name,
        Doctor.last_name,
        Doctor.specialization,
        func.count(Appointment.id).label('appointments'),
        func.sum(Bill.total_amount).label('revenue')
    ).outerjoin(Appointment).outerjoin(Bill).filter(
        Appointment.created_at >= start_date
    ).group_by(Doctor.id).all()
    
    # Department-wise distribution
    department_stats = db.session.query(
        Department.name,
        func.count(Doctor.id).label('doctors'),
        func.count(Appointment.id).label('appointments')
    ).outerjoin(Doctor).outerjoin(Appointment).group_by(Department.id).all()
    
    return jsonify({
        'status': 'success',
        'data': {
            'doctor_performance': [
                {
                    'id': row.id,
                    'name': f"Dr. {row.first_name} {row.last_name}",
                    'specialization': row.specialization,
                    'appointments': row.appointments or 0,
                    'revenue': float(row.revenue) if row.revenue else 0
                }
                for row in doctor_stats
            ],
            'department_distribution': [
                {
                    'department': row.name,
                    'doctors': row.doctors or 0,
                    'appointments': row.appointments or 0
                }
                for row in department_stats
            ]
        }
    })


@reports_bp.route('/api/appointment-report')
@login_required
@require_admin
def appointment_report():
    """Generate appointment analytics report."""
    
    period = request.args.get('period', 'month')
    
    if period == 'week':
        start_date = datetime.now() - timedelta(days=7)
    elif period == 'month':
        start_date = datetime.now() - timedelta(days=30)
    elif period == 'year':
        start_date = datetime.now() - timedelta(days=365)
    else:
        start_date = datetime.now() - timedelta(days=30)
    
    # Appointment trends
    appointment_trends = db.session.query(
        func.date(Appointment.date).label('date'),
        func.count(Appointment.id).label('count')
    ).filter(Appointment.created_at >= start_date).group_by(
        func.date(Appointment.date)
    ).order_by(func.date(Appointment.date)).all()
    
    # Status distribution
    status_distribution = db.session.query(
        Appointment.status,
        func.count(Appointment.id).label('count')
    ).filter(Appointment.created_at >= start_date).group_by(Appointment.status).all()
    
    # Peak hours
    peak_hours = db.session.query(
        func.extract('hour', Appointment.time).label('hour'),
        func.count(Appointment.id).label('count')
    ).filter(Appointment.created_at >= start_date).group_by(
        func.extract('hour', Appointment.time)
    ).order_by(func.count(Appointment.id).desc()).limit(10).all()
    
    return jsonify({
        'status': 'success',
        'data': {
            'appointment_trends': {
                'dates': [str(row.date) for row in appointment_trends],
                'counts': [row.count for row in appointment_trends]
            },
            'status_distribution': {
                'labels': [row.status for row in status_distribution],
                'values': [row.count for row in status_distribution]
            },
            'peak_hours': [
                {'hour': int(row.hour), 'count': row.count}
                for row in peak_hours
            ]
        }
    })


@reports_bp.route('/api/department-report')
@login_required
@require_admin
def department_report():
    """Generate department analytics report."""
    
    # Department statistics
    department_stats = db.session.query(
        Department.id,
        Department.name,
        func.count(Doctor.id).label('doctors'),
        func.count(Appointment.id).label('appointments'),
        func.sum(Bill.total_amount).label('revenue')
    ).outerjoin(Doctor).outerjoin(Appointment).outerjoin(Bill).group_by(
        Department.id
    ).all()
    
    return jsonify({
        'status': 'success',
        'data': [
            {
                'id': row.id,
                'name': row.name,
                'doctors': row.doctors or 0,
                'appointments': row.appointments or 0,
                'revenue': float(row.revenue) if row.revenue else 0
            }
            for row in department_stats
        ]
    })


@reports_bp.route('/api/laboratory-report')
@login_required
@require_admin
def laboratory_report():
    """Generate laboratory analytics report."""
    
    period = request.args.get('period', 'month')
    
    if period == 'week':
        start_date = datetime.now() - timedelta(days=7)
    elif period == 'month':
        start_date = datetime.now() - timedelta(days=30)
    elif period == 'year':
        start_date = datetime.now() - timedelta(days=365)
    else:
        start_date = datetime.now() - timedelta(days=30)
    
    # Lab test trends
    lab_trends = db.session.query(
        func.date(LabReport.created_at).label('date'),
        func.count(LabReport.id).label('count')
    ).filter(LabReport.created_at >= start_date).group_by(
        func.date(LabReport.created_at)
    ).order_by(func.date(LabReport.created_at)).all()
    
    # Test category distribution
    category_distribution = db.session.query(
        LabTest.category,
        func.count(LabReport.id).label('count')
    ).join(LabReport).filter(LabReport.created_at >= start_date).group_by(
        LabTest.category
    ).all()
    
    # Status distribution
    status_distribution = db.session.query(
        LabReport.status,
        func.count(LabReport.id).label('count')
    ).filter(LabReport.created_at >= start_date).group_by(LabReport.status).all()
    
    return jsonify({
        'status': 'success',
        'data': {
            'lab_trends': {
                'dates': [str(row.date) for row in lab_trends],
                'counts': [row.count for row in lab_trends]
            },
            'category_distribution': {
                'labels': [row.category for row in category_distribution],
                'values': [row.count for row in category_distribution]
            },
            'status_distribution': {
                'labels': [row.status for row in status_distribution],
                'values': [row.count for row in status_distribution]
            }
        }
    })


@reports_bp.route('/api/activity-report')
@login_required
@require_admin
def activity_report():
    """Generate system activity report."""
    
    period = request.args.get('period', 'week')
    
    if period == 'week':
        start_date = datetime.now() - timedelta(days=7)
    elif period == 'month':
        start_date = datetime.now() - timedelta(days=30)
    else:
        start_date = datetime.now() - timedelta(days=7)
    
    # Activity by action type
    action_distribution = db.session.query(
        ActivityLog.action,
        func.count(ActivityLog.id).label('count')
    ).filter(ActivityLog.timestamp >= start_date).group_by(ActivityLog.action).all()
    
    # Activity by entity type
    entity_distribution = db.session.query(
        ActivityLog.entity_type,
        func.count(ActivityLog.id).label('count')
    ).filter(ActivityLog.timestamp >= start_date).group_by(ActivityLog.entity_type).all()
    
    # Recent activities
    recent_activities = ActivityLog.query.filter(
        ActivityLog.timestamp >= start_date
    ).order_by(ActivityLog.timestamp.desc()).limit(50).all()
    
    return jsonify({
        'status': 'success',
        'data': {
            'action_distribution': {
                'labels': [row.action for row in action_distribution],
                'values': [row.count for row in action_distribution]
            },
            'entity_distribution': {
                'labels': [row.entity_type for row in entity_distribution],
                'values': [row.count for row in entity_distribution]
            },
            'recent_activities': [
                {
                    'action': log.action,
                    'entity_type': log.entity_type,
                    'description': log.description,
                    'timestamp': str(log.timestamp),
                    'user_id': log.user_id
                }
                for log in recent_activities
            ]
        }
    })


@reports_bp.route('/export/<report_type>')
@login_required
@require_admin
def export_report(report_type):
    """Export report in various formats."""
    
    format_type = request.args.get('format', 'csv')
    
    # This would generate and return the report in the specified format
    # For now, return a placeholder response
    
    return jsonify({
        'status': 'success',
        'message': f'Report {report_type} exported as {format_type}',
        'data': {
            'report_type': report_type,
            'format': format_type,
            'download_url': f'/downloads/{report_type}_{datetime.now().strftime("%Y%m%d")}.{format_type}'
        }
    })
