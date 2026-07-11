# Hospital Management System (HMS)

A production-ready, enterprise-level Hospital Management System built with Flask, SQLAlchemy, and MySQL. Designed for multi-specialty hospitals with comprehensive patient management, doctor scheduling, appointment booking, medical records, billing, and administrative controls.

## 🚀 Live Deployment

The application is deployed on AWS and accessible at (live home page):
**http://hospital-management-system-alb-936222026.ap-south-1.elb.amazonaws.com/home**

## 📸 Screenshots

Live screenshots from the running application (stored in the Images folder):

![Home](Images/Screenshot%202026-07-11%20215153.png)
![Dashboard](Images/Screenshot%202026-07-11%20215236.png)
![Appointments](Images/Screenshot%202026-07-11%20215258.png)
![Patients](Images/Screenshot%202026-07-11%20215437.png)
![Billing](Images/Screenshot%202026-07-11%20215518.png)
![Lab Reports](Images/Screenshot%202026-07-11%20215604.png)

## 🏥 Features

### Patient Module
- Patient registration and authentication
- Dashboard with health overview
- Appointment booking and management
- Medical records and history
- Prescription management
- Lab reports and results
- Billing and payment tracking
- Feedback and support

### Doctor Module
- Doctor authentication and profile
- Today's appointment view
- Patient medical records access
- Prescription management
- Lab test request creation
- Schedule and availability management
- Patient communication

### Admin Module
- Comprehensive dashboard with analytics
- Doctor and patient management
- Staff administration
- Department management
- Appointment oversight
- Billing and revenue tracking
- Laboratory management
- Pharmacy and inventory management
- Room and bed allocation
- System reports and analytics
- Role-based access control
- Activity logging

### Appointment System
- Online appointment booking
- Calendar view
- Doctor availability management
- Appointment status tracking
- Automated reminders
- Cancellation and rescheduling

### Medical Records
- Complete patient medical history
- Diagnosis tracking
- Treatment records
- Allergy management
- Medication history
- Vaccination records
- Lab results integration
- Discharge summaries

### Billing System
- Invoice generation
- Payment processing
- Insurance claim management
- Refund handling
- Revenue reports

### Laboratory Module
- Test requests management
- Sample collection tracking
- Report generation and distribution
- Test status monitoring

### Pharmacy Module
- Medicine inventory management
- Stock level tracking
- Expiry alerts
- Purchase order management
- Medicine distribution

## 🛠️ Technology Stack

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- JavaScript (ES6)
- Chart.js for data visualization
- Font Awesome icons

### Backend
- Python 3.8+
- Flask 3.0.0
- SQLAlchemy 2.0+
- Flask-Migrate for database migrations
- Flask-Login for authentication
- Flask-WTF for forms and CSRF protection

### Database
- MySQL 5.7+
- Relational model with proper normalization

### Security
- Password hashing with bcrypt
- Role-Based Access Control (RBAC)
- CSRF protection
- SQL Injection prevention
- XSS protection
- Secure session management
- Input validation

## 📋 Requirements

- Python 3.8 or higher
- MySQL 5.7 or higher
- pip (Python package manager)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/hospital-management-system.git
cd hospital-management-system
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
cp .env.example .env
# Edit .env with your database credentials
```

### 5. Create Database
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE hospital_db;
exit;
```

### 6. Initialize Database
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 7. Run Application
```bash
python run.py
```

The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
hospital-management-system/
├── app/
│   ├── models/          # Database models
│   ├── routes/          # Route blueprints
│   ├── services/        # Business logic
│   ├── templates/       # HTML templates
│   ├── static/          # CSS, JS, images
│   ├── forms/           # Form validation
│   ├── utils/           # Utility functions
│   ├── __init__.py      # App factory
│   ├── config.py        # Configuration
│   └── extensions.py    # Flask extensions
├── migrations/          # Database migrations
├── tests/               # Test suite
├── logs/                # Application logs
├── .env                 # Environment variables
├── requirements.txt     # Python dependencies
├── run.py              # Application entry point
├── wsgi.py             # WSGI entry point
├── README.md           # This file
└── config.md           # Configuration guide
```

## 🔐 Default User Roles

1. **Patient** - Can book appointments, view medical records, manage prescriptions
2. **Doctor** - Can manage appointments, view patient records, write prescriptions
3. **Admin** - Full system access, user management, analytics
4. **Staff** - Support personnel for administrative tasks

## 📖 Usage

### For Patients
1. Register on the public website
2. Login to patient dashboard
3. Book appointments with available doctors
4. View medical records and prescriptions
5. Track bills and payments
6. Submit feedback

### For Doctors
1. Login to doctor dashboard
2. View today's appointments
3. Access patient records
4. Write prescriptions
5. Request lab tests
6. Manage availability

### For Admins
1. Login to admin panel
2. Manage all users (doctors, patients, staff)
3. View system analytics
4. Manage appointments
5. Track billing and revenue
6. Manage inventory and pharmacy
7. Generate reports

## 🧪 Testing

Run tests using pytest:
```bash
pytest tests/
```

Run tests with coverage:
```bash
pytest --cov=app tests/
```

## 📝 Database Schema

The database includes the following main tables:
- `users` - User accounts (patients, doctors, staff)
- `roles` - User roles and permissions
- `patients` - Patient details
- `doctors` - Doctor information
- `departments` - Hospital departments
- `appointments` - Appointment bookings
- `medical_records` - Patient medical history
- `prescriptions` - Medicine prescriptions
- `medicines` - Medicine inventory
- `lab_tests` - Laboratory tests
- `lab_reports` - Lab test results
- `billing` - Invoices
- `payments` - Payment records
- `rooms` - Hospital rooms
- `beds` - Hospital beds
- `notifications` - System notifications
- `feedback` - Patient feedback
- `activity_logs` - System activity audit trail

See `config.md` for detailed schema.

## 🔒 Security Features

- **Authentication**: Secure login with session management
- **Authorization**: Role-Based Access Control (RBAC)
- **Password Security**: Bcrypt hashing with salt
- **CSRF Protection**: Flask-WTF CSRF tokens
- **Input Validation**: Server-side validation on all forms
- **SQL Injection Prevention**: SQLAlchemy ORM usage
- **XSS Prevention**: Jinja2 template escaping
- **Secure Cookies**: HTTPS-only, HttpOnly flags

## 🌐 Deployment

### Quick Start with Docker
```bash
# Start all services
docker-compose up -d

# Access application
http://localhost:5000
```

### AWS Deployment
The application is designed for production deployment on AWS using:
- **GitHub** for source control
- **GitHub Actions** for CI/CD
- **Jenkins on EC2** for Jenkins-based CI/CD inside AWS
- **ECS** (Elastic Container Service) for container orchestration
- **ECR** (Elastic Container Registry) for Docker images
- **RDS** (Relational Database Service) for MySQL
- **ALB** (Application Load Balancer) for traffic distribution
- **S3**, **CloudFront**, **Route 53**, **ACM**, and **WAF** for static assets, CDN, DNS, SSL, and edge security
- **Secrets Manager**, **KMS**, **GuardDuty**, **Security Hub**, **CloudTrail**, **AWS Config**, and **Systems Manager** for security and audit
- **CloudWatch** for monitoring and logging
- **Terraform** for infrastructure as code

#### Deploy to AWS
```bash
# 1. Configure Terraform
cd terraform
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars with your values

# 2. Deploy infrastructure
terraform init
terraform plan
terraform apply

# 3. Deploy application
cd ..
./deploy.sh  # Linux/Mac
# or
deploy.bat  # Windows
```

For the AWS services map, see [AWS_CLOUD_SERVICES.md](AWS_CLOUD_SERVICES.md).
For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md).

### CI/CD Pipeline
The project uses GitHub Actions as the primary CI/CD workflow:
- Pull requests run linting, tests, Docker build validation, and Terraform validation
- Pushes to `main` or `master` build Docker images, push to ECR, deploy ECS, sync S3 static assets, and run a smoke test
- Jenkins runs on AWS EC2 with an IAM role, so AWS keys do not need to be stored in Jenkins

See `terraform/main.tf`, `Jenkinsfile`, and `.github/workflows/deploy.yml` for configuration.

#### GitHub Actions AWS Credentials
Do not put AWS access keys in any project file. Add them only in GitHub:

```text
GitHub repository -> Settings -> Secrets and variables -> Actions -> New repository secret
```

Create these repository secrets:

```text
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
```

The deployment workflow reads those values from GitHub secrets and deploys to ECS Fargate.

### Monitoring
- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3000 (admin/admin)
- **Health Check**: http://localhost:5000/health

## 📞 Support

For support or questions, please contact:
- Email: support@hospital.com
- Phone: +1-800-HOSPITAL

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please follow the coding standards and submit pull requests.

## 👥 Team

- **Senior Full-Stack Engineer**: Architecture and development
- **UI/UX Designer**: Interface design
- **Database Architect**: Schema design
- **Security Engineer**: Security implementation

---

**Last Updated**: December 2024
**Version**: 1.0.0
