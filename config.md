# Hospital Management System - Configuration Guide

## Environment Variables

### Flask Configuration
- `FLASK_APP`: Entry point (default: run.py)
- `FLASK_ENV`: Environment (development/testing/production)
- `FLASK_DEBUG`: Debug mode (True/False)
- `FLASK_PORT`: Server port (default: 5000)
- `SECRET_KEY`: Session encryption key (must be unique and strong)

### Database Configuration
- `DATABASE_URL`: Full database connection string
- `DB_HOST`: Database host
- `DB_PORT`: Database port
- `DB_USER`: Database username
- `DB_PASSWORD`: Database password
- `DB_NAME`: Database name

### Email Configuration
- `MAIL_SERVER`: SMTP server address
- `MAIL_PORT`: SMTP port
- `MAIL_USE_TLS`: Use TLS encryption
- `MAIL_USERNAME`: SMTP username
- `MAIL_PASSWORD`: SMTP password
- `MAIL_DEFAULT_SENDER`: Default sender email

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role_id INT NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    phone VARCHAR(20),
    profile_picture VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id)
);
```

## File Upload Configuration

- `MAX_CONTENT_LENGTH`: 16MB
- `UPLOAD_FOLDER`: uploads/
- Allowed extensions: pdf, txt, jpg, jpeg, png, gif, doc, docx

## Development vs Production

### Development
- DEBUG: True
- SQLALCHEMY_ECHO: True
- SESSION_COOKIE_SECURE: False
- DATABASE: Local MySQL

### Production
- DEBUG: False
- SQLALCHEMY_ECHO: False
- SESSION_COOKIE_SECURE: True
- DATABASE: Remote MySQL with SSL

## Security Configuration

### Password Policy
- Minimum 8 characters
- Must contain uppercase and lowercase
- Must contain numbers
- Must contain special characters

### Session Configuration
- Lifetime: 7 days
- Secure cookies
- HttpOnly flag enabled
- SameSite: Lax

## Backup & Maintenance

### Database Backups
- Daily automated backups
- 30-day retention period
- Stored in secure cloud storage

### Log Rotation
- Maximum file size: 10MB
- Backup count: 10 files
- Log level: INFO in production

## Monitoring & Alerts

Configure monitoring for:
- Database connection failures
- Application errors
- Performance degradation
- Security incidents