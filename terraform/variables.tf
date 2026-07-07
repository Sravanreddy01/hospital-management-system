# Variables for Hospital Management System AWS deployment

variable "aws_region" {
  description = "AWS region for deployment"
  type        = string
  default     = "ap-south-1"
}

variable "cloudfront_region" {
  description = "AWS region required for CloudFront ACM certificates and WAF"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name used for resource naming"
  type        = string
  default     = "hospital-management-system"
}

variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  default     = "prod"
}

variable "vpc_cidr" {
  description = "CIDR block for VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidrs" {
  description = "CIDR blocks for public subnets"
  type        = list(string)
  default     = ["10.0.1.0/24", "10.0.2.0/24"]
}

variable "private_subnet_cidrs" {
  description = "CIDR blocks for private subnets"
  type        = list(string)
  default     = ["10.0.10.0/24", "10.0.11.0/24"]
}

variable "availability_zones" {
  description = "Availability zones for subnets"
  type        = list(string)
  default     = ["ap-south-1a", "ap-south-1b"]
}

variable "db_username" {
  description = "Database master username"
  type        = string
  sensitive   = true
}

variable "db_password" {
  description = "Database master password"
  type        = string
  sensitive   = true
}

variable "db_instance_count" {
  description = "Number of database instances"
  type        = number
  default     = 2
}

variable "db_instance_class" {
  description = "Database instance class"
  type        = string
  default     = "db.r5.large"
}

variable "ecr_repo_name" {
  description = "ECR repository name"
  type        = string
  default     = "hospital-management-system"
}

variable "task_cpu" {
  description = "CPU units for ECS task"
  type        = number
  default     = 256
}

variable "task_memory" {
  description = "Memory for ECS task (in MB)"
  type        = number
  default     = 512
}

variable "service_desired_count" {
  description = "Desired count for ECS service"
  type        = number
  default     = 2
}

variable "min_capacity" {
  description = "Minimum capacity for auto scaling"
  type        = number
  default     = 1
}

variable "max_capacity" {
  description = "Maximum capacity for auto scaling"
  type        = number
  default     = 10
}

variable "secret_key" {
  description = "Flask secret key"
  type        = string
  sensitive   = true
}

variable "domain_name" {
  description = "Domain name for the application"
  type        = string
  default     = "hospital.example.com"
}

variable "enable_jenkins_server" {
  description = "Create an AWS EC2 Jenkins server for CI/CD demonstrations"
  type        = bool
  default     = true
}

variable "jenkins_instance_type" {
  description = "EC2 instance type for Jenkins"
  type        = string
  default     = "t3.micro"
}

variable "jenkins_admin_cidr" {
  description = "CIDR allowed to access Jenkins UI over port 8080. Set this to your public IP with /32 before applying."
  type        = string
  default     = "203.0.113.10/32"

  validation {
    condition     = can(cidrhost(var.jenkins_admin_cidr, 0)) && var.jenkins_admin_cidr != "0.0.0.0/0"
    error_message = "jenkins_admin_cidr must be a valid restricted CIDR, for example 203.0.113.10/32. Do not use 0.0.0.0/0."
  }
}

variable "jenkins_admin_user" {
  description = "Initial Jenkins administrator username"
  type        = string
  default     = "admin"
}

variable "jenkins_admin_password" {
  description = "Initial Jenkins administrator password stored in AWS Secrets Manager"
  type        = string
  sensitive   = true
}

variable "codecommit_repository_name" {
  description = "AWS CodeCommit repository name for source control"
  type        = string
  default     = "hospital-management-system"
}

variable "codecommit_branch" {
  description = "CodeCommit branch that triggers the AWS-native CI/CD pipeline"
  type        = string
  default     = "master"
}
