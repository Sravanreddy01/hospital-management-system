aws_region = "ap-south-1"
cloudfront_region = "us-east-1"
project_name = "hospital-management-system"
environment = "prod"

vpc_cidr = "10.0.0.0/16"
public_subnet_cidrs = ["10.0.1.0/24", "10.0.2.0/24"]
private_subnet_cidrs = ["10.0.10.0/24", "10.0.11.0/24"]
availability_zones = ["ap-south-1a", "ap-south-1b"]

db_username = "hospital_admin"
db_password = "Hospital@Secure2026"

db_instance_count = 2
db_instance_class = "db.t3.medium"

ecr_repo_name = "hospital-management-system"

task_cpu = 512
task_memory = 1024
service_desired_count = 2
min_capacity = 1
max_capacity = 5

secret_key = "HospitalProductionSecretKey2026"
domain_name = "hospital.example.com"
