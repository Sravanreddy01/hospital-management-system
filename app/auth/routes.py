from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from app import db, bcrypt
from app.auth import bp
from app.auth.forms import LoginForm, RegistrationForm, ResetPasswordRequestForm, ResetPasswordForm
from app.models import User
from app.email import send_password_reset_email

@bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login route"""
    if current_user.is_authenticated:
        # Redirect to appropriate dashboard based on user role
        if current_user.role == 'admin':
            return redirect(url_for('admin.index'))
        elif current_user.role == 'doctor':
            return redirect(url_for('doctor.index'))
        else:
            return redirect(url_for('patient.index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password_hash, form.password.data):
            login_user(user, remember=form.remember_me.data)
            next_page = request.args.get('next')
            
            # Redirect to appropriate dashboard based on user role
            if current_user.role == 'admin':
                return redirect(next_page) if next_page else redirect(url_for('admin.index'))
            elif current_user.role == 'doctor':
                return redirect(next_page) if next_page else redirect(url_for('doctor.index'))
            else:
                return redirect(next_page) if next_page else redirect(url_for('patient.index'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('auth/login.html', title='Sign In', form=form)

@bp.route('/logout')
def logout():
    """User logout route"""
    logout_user()
    return redirect(url_for('main.index'))

@bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration route"""
    if current_user.is_authenticated:
        # Redirect to appropriate dashboard based on user role
        if current_user.role == 'admin':
            return redirect(url_for('admin.index'))
        elif current_user.role == 'doctor':
            return redirect(url_for('doctor.index'))
        else:
            return redirect(url_for('patient.index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        # Hash the password
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        
        # Create new user
        user = User(
            username=form.username.data,
            email=form.email.data,
            password_hash=hashed_password,
            role='patient'  # Default role for new registrations
        )
        
        # Add user to database
        db.session.add(user)
        db.session.commit()
        
        flash('Congratulations, you are now a registered user!', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html', title='Register', form=form)

@bp.route('/reset_password_request', methods=['GET', 'POST'])
def reset_password_request():
    """Password reset request route"""
    if current_user.is_authenticated:
        # Redirect to appropriate dashboard based on user role
        if current_user.role == 'admin':
            return redirect(url_for('admin.index'))
        elif current_user.role == 'doctor':
            return redirect(url_for('doctor.index'))
        else:
            return redirect(url_for('patient.index'))
    
    form = ResetPasswordRequestForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user:
            send_password_reset_email(user)
        flash('Check your email for the instructions to reset your password', 'info')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/reset_password_request.html', title='Reset Password', form=form)

@bp.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    """Password reset route"""
    if current_user.is_authenticated:
        # Redirect to appropriate dashboard based on user role
        if current_user.role == 'admin':
            return redirect(url_for('admin.index'))
        elif current_user.role == 'doctor':
            return redirect(url_for('doctor.index'))
        else:
            return redirect(url_for('patient.index'))
    
    user = User.verify_reset_password_token(token)
    if not user:
        return redirect(url_for('main.index'))
    
    form = ResetPasswordForm()
    if form.validate_on_submit():
        user.set_password(form.password.data)
        db.session.commit()
        flash('Your password has been reset.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/reset_password.html', form=form)