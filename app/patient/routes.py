from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.patient import bp
from app import db
from app.models import Patient, Appointment, Doctor, Department
from app.patient.forms import AppointmentForm, ProfileForm
from datetime import datetime

@bp.before_request
def restrict_to_patients():
    """Ensure only patients can access patient routes"""
    if not current_user.is_authenticated or current_user.role != 'patient':
        if current_user.role == 'admin':
            return redirect(url_for('admin.index'))
        elif current_user.role == 'doctor':
            return redirect(url_for('doctor.index'))
        else:
            return redirect(url_for('main.index'))

@bp.route('/')
@bp.route('/index')
def index():
    """Patient dashboard route"""
    # Get the patient profile
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    
    # Get upcoming appointments
    upcoming_appointments = Appointment.query.filter_by(patient_id=patient.id)\
        .filter(Appointment.date >= datetime.now().date())\
        .order_by(Appointment.date.asc())\
        .limit(5).all()
    
    # Get recent appointments
    recent_appointments = Appointment.query.filter_by(patient_id=patient.id)\
        .order_by(Appointment.date.desc())\
        .limit(5).all()
    
    return render_template('patient/index.html', 
                          title='Patient Dashboard',
                          patient=patient,
                          upcoming_appointments=upcoming_appointments,
                          recent_appointments=recent_appointments)

@bp.route('/profile')
def profile():
    """Patient profile route"""
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    return render_template('patient/profile.html', title='My Profile', patient=patient)

@bp.route('/profile/edit', methods=['GET', 'POST'])
def edit_profile():
    """Edit patient profile route"""
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    form = ProfileForm(obj=patient)
    
    if form.validate_on_submit():
        # Update patient information
        patient.first_name = form.first_name.data
        patient.last_name = form.last_name.data
        patient.date_of_birth = form.date_of_birth.data
        patient.gender = form.gender.data
        patient.phone = form.phone.data
        patient.address = form.address.data
        
        db.session.commit()
        flash('Your profile has been updated.', 'success')
        return redirect(url_for('patient.profile'))
    
    return render_template('patient/edit_profile.html', title='Edit Profile', form=form, patient=patient)

@bp.route('/appointments')
def appointments():
    """View appointments route"""
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    appointments = Appointment.query.filter_by(patient_id=patient.id)\
        .order_by(Appointment.date.desc()).all()
    
    return render_template('patient/appointments.html', title='My Appointments', appointments=appointments)

@bp.route('/appointments/book', methods=['GET', 'POST'])
def book_appointment():
    """Book appointment route"""
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    form = AppointmentForm()
    
    # Populate doctor choices
    form.doctor_id.choices = [(d.id, f"Dr. {d.first_name} {d.last_name} - {d.specialization}") 
                              for d in Doctor.query.all()]
    
    # Populate department choices
    form.department_id.choices = [(d.id, d.name) for d in Department.query.all()]
    
    if form.validate_on_submit():
        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=form.doctor_id.data,
            department_id=form.department_id.data,
            date=form.date.data,
            time=form.time.data,
            reason=form.reason.data,
            status='Scheduled'
        )
        db.session.add(appointment)
        db.session.commit()
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('patient.appointments'))
    
    return render_template('patient/book_appointment.html', title='Book Appointment', form=form)

@bp.route('/medical_history')
def medical_history():
    """View medical history route"""
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    # For now, we'll just show appointments as medical history
    # In a full implementation, this would include diagnoses, prescriptions, etc.
    appointments = Appointment.query.filter_by(patient_id=patient.id)\
        .order_by(Appointment.date.desc()).all()
    
    return render_template('patient/medical_history.html', title='Medical History', 
                          patient=patient, appointments=appointments)

@bp.route('/prescriptions')
def prescriptions():
    """View prescriptions route"""
    # In a full implementation, this would show actual prescriptions
    # For now, we'll show a placeholder
    return render_template('patient/prescriptions.html', title='My Prescriptions')

@bp.route('/reports')
def reports():
    """View reports route"""
    # In a full implementation, this would show medical reports
    # For now, we'll show a placeholder
    return render_template('patient/reports.html', title='My Reports')