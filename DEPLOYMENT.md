# Hospital Management System - Complete Deployment Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Local Development Setup](#local-development-setup)
3. [AWS Infrastructure Setup](#aws-infrastructure-setup)
4. [Docker Deployment](#docker-deployment)
5. [CI/CD Pipeline](#cicd-pipeline)
6. [Monitoring & Logging](#monitoring--logging)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### Required Software
- **Python**: 3.9+
- **Docker**: 20.10+
- **Docker Compose**: 2.0+
- **AWS CLI**: 2.0+
- **Terraform**: 1.0+
- **Git**: 2.0+
- **Node.js**: 16+ (for frontend if needed)

### AWS Services Required
- AWS Account with appropriate permissions
- ECR (Elastic Container Registry)
- ECS (Elastic Container Service)
- RDS (Relational Database Service)
- ALB (Application Load Balancer)
- EC2 (Jenkins server in AWS)
- Systems Manager (secure Jenkins instance access)
- CloudFront (CDN)
- S3 (Static Assets Storage)
- Route 53 (DNS Management)
- ACM (SSL/TLS Certificates)
- WAF (Web Application Firewall)
- CloudWatch (Monitoring & Logging)
- Secrets Manager and KMS
- CloudTrail, GuardDuty, Security Hub, and AWS Config

### Required AWS IAM Permissions
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ecr:*",
        "ecs:*",
        "rds:*",
        "elasticloadbalancing:*",
        "cloudwatch:*",
        "logs:*",
        "iam:*",
        "vpc:*",
        "subnet:*",
        "security-group:*",
        "s3:*",
        "cloudfront:*",
        "route53:*",
        "acm:*",
        "wafv2:*",
        "events:*",
        "secretsmanager:*",
        "kms:*",
        "cloudtrail:*",
        "guardduty:*",
        "securityhub:*",
        "config:*",
        "ssm:*",
        "ec2:*"
      ],
      "Resource": "*"
    }
  ]
}
```

---

## Local Development Setup

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd hospital-management-system
```

### 2. Set Up Python Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your configuration
# Set database credentials, email settings, etc.
```

### 4. Initialize Database
```bash
# Create database tables
python run.py

# Or use Flask CLI
flask db upgrade
```

### 5. Run the Application
```bash
# Development mode
python run.py

# Or using Flask
flask run --host=0.0.0.0 --port=5000
```

### 6. Access the Application
- **URL**: http://localhost:5000
- **Health Check**: http://localhost:5000/health
- **Default Admin**: Create first user via registration

---

## AWS Infrastructure Setup

### 1. Configure AWS CLI
```bash
# Verify AWS CLI is configured
aws configure list

# Should show:
# access_key: ****************
# secret_key: ****************
# region: ap-south-1
```

### 2. Set Up Terraform
```bash
# Navigate to terraform directory
cd terraform

# Copy example variables
cp terraform.tfvars.example terraform.tfvars

# Edit terraform.tfvars with your values
# Important: update domain_name, db_password, secret_key,
# jenkins_admin_cidr, and jenkins_admin_password
```

### 3. Initialize Terraform
```bash
terraform init
```

### 4. Plan Infrastructure
```bash
terraform plan -out=tfplan
```

### 5. Deploy Infrastructure
```bash
terraform apply tfplan
```

### 6. Get Outputs
```bash
terraform output
```

Save the outputs for later use:
- `alb_dns_name`: Load balancer URL
- `ecr_repository_url`: Docker registry URL
- `rds_cluster_endpoint`: Database endpoint
- `cloudfront_domain_name`: CDN URL
- `jenkins_url`: Jenkins URL on AWS EC2
- `jenkins_admin_secret_name`: Jenkins admin password secret in AWS Secrets Manager

---

## Docker Deployment

### 1. Build Docker Image
```bash
# Build image locally
docker build -t hospital-management-system .

# Tag for ECR
docker tag hospital-management-system:latest <ecr-repo-url>:latest
```

### 2. Push to ECR
```bash
# Login to ECR
aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin <ecr-repo-url>

# Push image
docker push <ecr-repo-url>:latest
```

### 3. Deploy with Docker Compose
```bash
# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### 4. Docker Compose Services
- **web**: Flask application
- **mysql**: MySQL database
- **redis**: Redis cache
- **nginx**: Reverse proxy
- **prometheus**: Monitoring
- **grafana**: Visualization

---

## CI/CD Pipeline

CI/CD is handled by **GitHub Actions** (primary) and **Jenkins on EC2** (optional). AWS CodeCommit, CodeBuild, and CodePipeline are not used in this project.

### GitHub Actions Pipeline

GitHub Actions is the primary CI/CD workflow:

1. GitHub stores the repository.
2. Pull requests run linting, unit tests, Docker build validation, and Terraform validation.
3. Pushes to `main` or `master` build and push the Docker image to ECR.
4. ECS Fargate pulls the new `latest` image after a forced service deployment.
5. S3 receives static assets.
6. The workflow runs an ALB health-check smoke test.

After `terraform apply`, add `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` as GitHub repository secrets, then push to `main` or `master`.

### Jenkins On AWS

Terraform also creates a Jenkins server on EC2:

- Jenkins uses the EC2 IAM role for AWS access.
- Jenkins does not need stored AWS access keys.
- Jenkins admin password is stored in AWS Secrets Manager.
- Jenkins UI is restricted to `jenkins_admin_cidr`.
- SSH is not opened; use AWS Systems Manager Session Manager for instance access.

### GitHub Actions Configuration

The deployment workflow is defined in `.github/workflows/deploy.yml`.

AWS credentials must be entered in GitHub repository secrets, not in this repository:

```text
GitHub repository -> Settings -> Secrets and variables -> Actions -> New repository secret
```

Required secrets:

```text
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
```

The workflow uses these secrets to authenticate to AWS, push Docker images to ECR, and deploy the ECS Fargate service.

---

## Monitoring & Logging

### 1. Prometheus Monitoring
Access Prometheus at: http://localhost:9090

**Key Metrics**:
- Request rate
- Response time
- Error rate
- Database connections
- Memory usage

### 2. Grafana Dashboard
Access Grafana at: http://localhost:3000

**Default Credentials**:
- Username: `admin`
- Password: `admin` (change on first login)

### 3. CloudWatch Logs
```bash
# View logs
aws logs tail /ecs/hospital-management-system --follow

# Filter logs
aws logs filter-log-events --log-group-name /ecs/hospital-management-system --filter-pattern "ERROR"
```

### 4. Application Logs
Logs are stored in `logs/` directory:
- `app.log`: Application logs
- `error.log`: Error logs
- `access.log`: Access logs

---

## Production Deployment

### 1. Security Checklist
- [ ] Change all default passwords
- [ ] Enable SSL/TLS certificates
- [ ] Configure firewall rules
- [ ] Set up encryption at rest
- [ ] Enable audit logging
- [ ] Configure backup strategy

### 2. Performance Optimization
- [ ] Enable database connection pooling
- [ ] Configure Redis caching
- [ ] Enable CDN for static assets
- [ ] Set up auto-scaling
- [ ] Configure load balancing

### 3. Backup Strategy
```bash
# Database backup
aws rds create-db-snapshot --db-instance-identifier hospital-db --db-snapshot-identifier hospital-backup-$(date +%Y%m%d)

# ECR backup (images are automatically backed up)
# Application backup (code is in Git)
```

### 4. Disaster Recovery
- Multi-AZ deployment
- Automated backups
- Failover procedures
- Recovery time objective (RTO): 1 hour
- Recovery point objective (RPO): 15 minutes

---

## Troubleshooting

### Common Issues

#### 1. Database Connection Failed
```bash
# Check database status
aws rds describe-db-clusters --db-cluster-identifier hospital-management-system-cluster

# Check security groups
aws ec2 describe-security-groups --group-ids <security-group-id>
```

#### 2. Docker Container Not Starting
```bash
# Check container logs
docker-compose logs web

# Check container status
docker-compose ps

# Restart container
docker-compose restart web
```

#### 3. Terraform State Issues
```bash
# Refresh state
terraform refresh

# Fix state drift
terraform plan -refresh-only

# Rebuild infrastructure
terraform destroy
terraform apply
```

#### 4. ECS Deployment Failed
```bash
# Check service status
aws ecs describe-services --cluster hospital-management-system-cluster --services hospital-management-system-service

# Check task definition
aws ecs describe-task-definition --task-definition hospital-management-system-task

# Check events
aws ecs describe-services --cluster hospital-management-system-cluster --services hospital-management-system-service --query 'services[0].events'
```

### Health Check Commands
```bash
# Application health
curl http://localhost:5000/health

# Database health
aws rds describe-db-clusters --db-cluster-identifier hospital-management-system-cluster

# ECS health
aws ecs describe-services --cluster hospital-management-system-cluster --services hospital-management-system-service
```

---

## Maintenance

### Regular Tasks
- **Daily**: Monitor CloudWatch alerts
- **Weekly**: Review logs and metrics
- **Monthly**: Update dependencies
- **Quarterly**: Security audit
- **Annually**: Disaster recovery drill

### Update Procedure
```bash
# 1. Pull latest code
git pull origin main

# 2. Update dependencies
pip install -r requirements.txt --upgrade

# 3. Run migrations
flask db upgrade

# 4. Rebuild and deploy
docker-compose build
docker-compose up -d

# 5. Verify deployment
curl http://localhost:5000/health
```

---

## Support & Documentation

### Documentation Links
- [API Documentation](docs/api_documentation.md)
- [Database Schema](database_schema.md)
- [Configuration Guide](config.md)
- [README](README.md)

### Support Channels
- Email: support@hospital.com
- Slack: #hospital-support
- Issues: GitHub Issues

---

## Cost Optimization

### AWS Cost Saving Tips
1. Use Reserved Instances for long-running workloads
2. Enable auto-scaling to scale down during low traffic
3. Use S3 for static assets instead of EBS
4. Enable CloudWatch Logs retention policies
5. Use Cost Explorer to monitor spending

### Estimated Monthly Costs
- ECS (Fargate): $50-100
- RDS (Aurora): $100-200
- ALB: $20-30
- CloudWatch: $10-20
- ECR: $5-10
- **Total**: ~$200-400/month

---

## Security Best Practices

### Application Security
- Use HTTPS only
- Implement rate limiting
- Validate all inputs
- Use parameterized queries
- Enable CSRF protection
- Implement RBAC
- Regular security updates

### Infrastructure Security
- Use VPC with private subnets
- Security groups with least privilege
- Enable encryption at rest
- Use IAM roles instead of access keys
- Enable CloudTrail for audit logging
- Regular security audits

---

## Appendix

### Useful Commands
```bash
# Check AWS region
aws configure get region

# List all ECS clusters
aws ecs list-clusters

# List all ECR repositories
aws ecr describe-repositories

# View CloudWatch metrics
aws cloudwatch list-metrics --namespace HospitalManagement

# Terraform destroy
terraform destroy
```

### Contact Information
- **DevOps Team**: devops@hospital.com
- **Development Team**: dev@hospital.com
- **Infrastructure Team**: infra@hospital.com

---

**Last Updated**: July 2026
**Version**: 1.0.0
