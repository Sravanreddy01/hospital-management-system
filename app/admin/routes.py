from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.admin import bp
from app import db
from app.models import User, Patient, Doctor, Appointment, Department
from app.admin.forms import DepartmentForm, DoctorForm, PatientForm
from datetime import datetime

@bp.before_request
def restrict_to_admins():
    """Ensure only admins can access admin routes"""
    if not current_user.is_authenticated or current_user.role != 'admin':
        return redirect(url_for('main.index'))

@bp.route('/')
@bp.route('/index')
def index():
    """Admin dashboard route"""
    # Get statistics for the dashboard
    total_patients = Patient.query.count()
    total_doctors = Doctor.query.count()
    total_appointments = Appointment.query.count()
    total_departments = Department.query.count()
    
    # Get recent appointments
    recent_appointments = Appointment.query.order_by(Appointment.date.desc()).limit(5).all()
    
    return render_template('admin/index.html', 
                          title='Admin Dashboard',
                          total_patients=total_patients,
                          total_doctors=total_doctors,
                          total_appointments=total_appointments,
                          total_departments=total_departments,
                          recent_appointments=recent_appointments)

@bp.route('/departments')
def departments():
    """Manage departments route"""
    departments = Department.query.all()
    return render_template('admin/departments.html', title='Manage Departments', departments=departments)

@bp.route('/departments/add', methods=['GET', 'POST'])
def add_department():
    """Add department route"""
    form = DepartmentForm()
    if form.validate_on_submit():
        department = Department(
            name=form.name.data,
            description=form.description.data
        )
        db.session.add(department)
        db.session.commit()
        flash('Department added successfully!', 'success')
        return redirect(url_for('admin.departments'))
    
    return render_template('admin/add_department.html', title='Add Department', form=form)

@bp.route('/doctors')
def doctors():
    """Manage doctors route"""
    doctors = Doctor.query.all()
    return render_template('admin/doctors.html', title='Manage Doctors', doctors=doctors)

@bp.route('/doctors/add', methods=['GET', 'POST'])
def add_doctor():
    """Add doctor route"""
    form = DoctorForm()
    if form.validate_on_submit():
        # Create user account for doctor
        from flask_bcrypt import Bcrypt
        bcrypt = Bcrypt()
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        
        user = User(
            username=form.username.data,
            email=form.email.data,
            password_hash=hashed_password,
            role='doctor'
        )
        db.session.add(user)
        db.session.flush()  # Get the user ID without committing
        
        # Create doctor profile
        doctor = Doctor(
            user_id=user.id,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            specialization=form.specialization.data,
            phone=form.phone.data,
            department_id=form.department_id.data
        )
        db.session.add(doctor)
        db.session.commit()
        
        flash('Doctor added successfully!', 'success')
        return redirect(url_for('admin.doctors'))
    
    return render_template('admin/add_doctor.html', title='Add Doctor', form=form)

@bp.route('/patients')
def patients():
    """Manage patients route"""
    patients = Patient.query.all()
    return render_template('admin/patients.html', title='Manage Patients', patients=patients)

@bp.route('/patients/add', methods=['GET', 'POST'])
def add_patient():
    """Add patient route"""
    form = PatientForm()
    if form.validate_on_submit():
        # Create user account for patient
        from flask_bcrypt import Bcrypt
        bcrypt = Bcrypt()
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        
        user = User(
            username=form.username.data,
            email=form.email.data,
            password_hash=hashed_password,
            role='patient'
        )
        db.session.add(user)
        db.session.flush()  # Get the user ID without committing
        
        # Create patient profile
        patient = Patient(
            user_id=user.id,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            date_of_birth=form.date_of_birth.data,
            gender=form.gender.data,
            phone=form.phone.data,
            address=form.address.data
        )
        db.session.add(patient)
        db.session.commit()
        
        flash('Patient added successfully!', 'success')
        return redirect(url_for('admin.patients'))
    
    return render_template('admin/add_patient.html', title='Add Patient', form=form)

@bp.route('/appointments')
def appointments():
    """Manage appointments route"""
    appointments = Appointment.query.all()
    return render_template('admin/appointments.html', title='Manage Appointments', appointments=appointments)