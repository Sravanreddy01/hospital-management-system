from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.doctor import bp
from app import db
from app.models import Doctor, Patient, Appointment, Department
from app.doctor.forms import DiagnosisForm, PrescriptionForm
from datetime import datetime, date

@bp.before_request
def restrict_to_doctors():
    """Ensure only doctors can access doctor routes"""
    if not current_user.is_authenticated or current_user.role != 'doctor':
        if current_user.role == 'admin':
            return redirect(url_for('admin.index'))
        elif current_user.role == 'patient':
            return redirect(url_for('patient.index'))
        else:
            return redirect(url_for('main.index'))

@bp.route('/')
@bp.route('/index')
def index():
    """Doctor dashboard route"""
    # Get the doctor profile
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    
    # Get today's appointments
    today = date.today()
    todays_appointments = Appointment.query.filter_by(doctor_id=doctor.id, date=today)\
        .order_by(Appointment.time.asc()).all()
    
    # Get upcoming appointments
    upcoming_appointments = Appointment.query.filter_by(doctor_id=doctor.id)\
        .filter(Appointment.date > today)\
        .order_by(Appointment.date.asc(), Appointment.time.asc())\
        .limit(5).all()
    
    # Get recent appointments
    recent_appointments = Appointment.query.filter_by(doctor_id=doctor.id)\
        .filter(Appointment.date < today)\
        .order_by(Appointment.date.desc())\
        .limit(5).all()
    
    return render_template('doctor/index.html', 
                          title='Doctor Dashboard',
                          doctor=doctor,
                          todays_appointments=todays_appointments,
                          upcoming_appointments=upcoming_appointments,
                          recent_appointments=recent_appointments)

@bp.route('/profile')
def profile():
    """Doctor profile route"""
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    return render_template('doctor/profile.html', title='My Profile', doctor=doctor)

@bp.route('/appointments')
def appointments():
    """View all appointments route"""
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    appointments = Appointment.query.filter_by(doctor_id=doctor.id)\
        .order_by(Appointment.date.desc(), Appointment.time.desc()).all()
    
    return render_template('doctor/appointments.html', title='My Appointments', appointments=appointments)

@bp.route('/appointments/<int:appointment_id>')
def appointment_detail(appointment_id):
    """View appointment detail route"""
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Ensure the doctor owns this appointment
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    if appointment.doctor_id != doctor.id:
        flash('You do not have permission to view this appointment.', 'error')
        return redirect(url_for('doctor.appointments'))
    
    return render_template('doctor/appointment_detail.html', 
                          title='Appointment Details', 
                          appointment=appointment)

@bp.route('/appointments/<int:appointment_id>/diagnosis', methods=['GET', 'POST'])
def add_diagnosis(appointment_id):
    """Add diagnosis to appointment route"""
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Ensure the doctor owns this appointment
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    if appointment.doctor_id != doctor.id:
        flash('You do not have permission to add diagnosis to this appointment.', 'error')
        return redirect(url_for('doctor.appointments'))
    
    form = DiagnosisForm()
    if form.validate_on_submit():
        # In a full implementation, this would save the diagnosis to a diagnosis table
        # For now, we'll just update the appointment with the diagnosis notes
        appointment.diagnosis = form.diagnosis.data
        appointment.treatment = form.treatment.data
        db.session.commit()
        flash('Diagnosis added successfully!', 'success')
        return redirect(url_for('doctor.appointment_detail', appointment_id=appointment.id))
    
    return render_template('doctor/add_diagnosis.html', 
                          title='Add Diagnosis', 
                          form=form, 
                          appointment=appointment)

@bp.route('/appointments/<int:appointment_id>/prescription', methods=['GET', 'POST'])
def add_prescription(appointment_id):
    """Add prescription to appointment route"""
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Ensure the doctor owns this appointment
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    if appointment.doctor_id != doctor.id:
        flash('You do not have permission to add prescription to this appointment.', 'error')
        return redirect(url_for('doctor.appointments'))
    
    form = PrescriptionForm()
    if form.validate_on_submit():
        # In a full implementation, this would save the prescription to a prescription table
        # For now, we'll just update the appointment with the prescription notes
        appointment.prescription = form.medications.data
        db.session.commit()
        flash('Prescription added successfully!', 'success')
        return redirect(url_for('doctor.appointment_detail', appointment_id=appointment.id))
    
    return render_template('doctor/add_prescription.html', 
                          title='Add Prescription', 
                          form=form, 
                          appointment=appointment)

@bp.route('/patients')
def patients():
    """View all patients route"""
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    
    # Get all patients who have appointments with this doctor
    patient_ids = db.session.query(Appointment.patient_id)\
        .filter_by(doctor_id=doctor.id)\
        .distinct()
    
    patients = Patient.query.filter(Patient.id.in_(patient_ids)).all()
    
    return render_template('doctor/patients.html', title='My Patients', patients=patients)

@bp.route('/patients/<int:patient_id>')
def patient_detail(patient_id):
    """View patient detail route"""
    patient = Patient.query.get_or_404(patient_id)
    
    # Ensure this patient has had appointments with the current doctor
    doctor = Doctor.query.filter_by(user_id=current_user.id).first()
    appointment_exists = Appointment.query.filter_by(
        doctor_id=doctor.id, patient_id=patient.id).first()
    
    if not appointment_exists:
        flash('You do not have permission to view this patient.', 'error')
        return redirect(url_for('doctor.patients'))
    
    # Get patient's appointments with this doctor
    appointments = Appointment.query.filter_by(
        doctor_id=doctor.id, patient_id=patient.id)\
        .order_by(Appointment.date.desc()).all()
    
    return render_template('doctor/patient_detail.html', 
                          title=f'Patient: {patient.first_name} {patient.last_name}',
                          patient=patient, 
                          appointments=appointments)

@bp.route('/schedule')
def schedule():
    """View doctor's schedule route"""
    # In a full implementation, this would show the doctor's availability schedule
    # For now, we'll show a placeholder
    return render_template('doctor/schedule.html', title='My Schedule')