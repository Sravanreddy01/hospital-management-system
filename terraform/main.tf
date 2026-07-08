# Terraform configuration for Hospital Management System AWS deployment

provider "aws" {
  region = var.aws_region
}

provider "aws" {
  alias  = "us_east_1"
  region = var.cloudfront_region
}

data "aws_caller_identity" "current" {}

terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# VPC
resource "aws_vpc" "hospital_vpc" {
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = true

  tags = {
    Name        = "${var.project_name}-vpc"
    Environment = var.environment
  }
}

# Public Subnets
resource "aws_subnet" "public_subnets" {
  count                   = length(var.public_subnet_cidrs)
  vpc_id                  = aws_vpc.hospital_vpc.id
  cidr_block              = var.public_subnet_cidrs[count.index]
  availability_zone       = var.availability_zones[count.index]
  map_public_ip_on_launch = true

  tags = {
    Name        = "${var.project_name}-public-subnet-${count.index + 1}"
    Environment = var.environment
  }
}

# Private Subnets
resource "aws_subnet" "private_subnets" {
  count             = length(var.private_subnet_cidrs)
  vpc_id            = aws_vpc.hospital_vpc.id
  cidr_block        = var.private_subnet_cidrs[count.index]
  availability_zone = var.availability_zones[count.index]

  tags = {
    Name        = "${var.project_name}-private-subnet-${count.index + 1}"
    Environment = var.environment
  }
}

# Internet Gateway
resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.hospital_vpc.id

  tags = {
    Name        = "${var.project_name}-igw"
    Environment = var.environment
  }
}

# NAT Gateway
resource "aws_eip" "nat_eip" {
  count = length(var.public_subnet_cidrs)
  domain = "vpc"

  tags = {
    Name = "${var.project_name}-nat-eip-${count.index + 1}"
  }

  depends_on = [aws_internet_gateway.igw]
}

resource "aws_nat_gateway" "nat" {
  count         = length(var.public_subnet_cidrs)
  allocation_id = aws_eip.nat_eip[count.index].id
  subnet_id     = aws_subnet.public_subnets[count.index].id

  tags = {
    Name        = "${var.project_name}-nat-${count.index + 1}"
    Environment = var.environment
  }

  depends_on = [aws_internet_gateway.igw]
}

# Public Route Table
resource "aws_route_table" "public_rt" {
  vpc_id = aws_vpc.hospital_vpc.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }

  tags = {
    Name        = "${var.project_name}-public-rt"
    Environment = var.environment
  }
}

resource "aws_route_table_association" "public_rta" {
  count          = length(var.public_subnet_cidrs)
  subnet_id      = aws_subnet.public_subnets[count.index].id
  route_table_id = aws_route_table.public_rt.id
}

# Private Route Tables
resource "aws_route_table" "private_rt" {
  count  = length(var.private_subnet_cidrs)
  vpc_id = aws_vpc.hospital_vpc.id

  route {
    cidr_block     = "0.0.0.0/0"
    nat_gateway_id = aws_nat_gateway.nat[count.index].id
  }

  tags = {
    Name        = "${var.project_name}-private-rt-${count.index + 1}"
    Environment = var.environment
  }
}

resource "aws_route_table_association" "private_rta" {
  count          = length(var.private_subnet_cidrs)
  subnet_id      = aws_subnet.private_subnets[count.index].id
  route_table_id = aws_route_table.private_rt[count.index].id
}

# Security Groups
resource "aws_security_group" "alb_sg" {
  name        = "${var.project_name}-alb-sg"
  description = "Security group for the public application load balancer"
  vpc_id      = aws_vpc.hospital_vpc.id

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name        = "${var.project_name}-alb-sg"
    Environment = var.environment
  }
}

resource "aws_security_group" "web_sg" {
  name        = "${var.project_name}-web-sg"
  description = "Security group for ECS application tasks"
  vpc_id      = aws_vpc.hospital_vpc.id

  ingress {
    from_port       = 5000
    to_port         = 5000
    protocol        = "tcp"
    security_groups = [aws_security_group.alb_sg.id]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name        = "${var.project_name}-ecs-tasks-sg"
    Environment = var.environment
  }
}

resource "aws_security_group" "database_sg" {
  name        = "${var.project_name}-database-sg"
  description = "Security group for database"
  vpc_id      = aws_vpc.hospital_vpc.id

  ingress {
    from_port       = 3306
    to_port         = 3306
    protocol        = "tcp"
    security_groups = [aws_security_group.web_sg.id]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name        = "${var.project_name}-database-sg"
    Environment = var.environment
  }
}

# RDS MySQL Database
resource "aws_db_subnet_group" "database_subnet_group" {
  name       = "${var.project_name}-db-subnet-group"
  subnet_ids = aws_subnet.private_subnets[*].id

  tags = {
    Name        = "${var.project_name}-db-subnet-group"
    Environment = var.environment
  }
}

# RDS MySQL Instance (free tier compatible)
resource "aws_db_instance" "hospital_db" {
  identifier             = "${var.project_name}-db"
  engine                 = "mysql"
  engine_version         = "8.0"
  instance_class         = "db.t3.micro"
  allocated_storage      = 20
  storage_type           = "gp2"
  db_name                = "hospital_db"
  username               = var.db_username
  password               = var.db_password
  db_subnet_group_name   = aws_db_subnet_group.database_subnet_group.name
  vpc_security_group_ids = [aws_security_group.database_sg.id]
  skip_final_snapshot    = true
  backup_retention_period = 1
  multi_az               = false
  publicly_accessible    = false
  storage_encrypted      = false

  tags = {
    Name        = "${var.project_name}-rds-cluster"
    Environment = var.environment
  }
}

# Commented out - using single RDS instance instead of Aurora cluster
# resource "aws_rds_cluster_instance" "hospital_db_instances" {
#   count              = var.db_instance_count
#   identifier         = "${var.project_name}-db-instance-${count.index + 1}"
#   cluster_identifier = aws_rds_cluster.hospital_db.id
#   instance_class     = var.db_instance_class
#   engine             = aws_rds_cluster.hospital_db.engine
#   engine_version     = aws_rds_cluster.hospital_db.engine_version
#   publicly_accessible = false
# }

# ECS Cluster
resource "aws_ecs_cluster" "hospital_cluster" {
  name = "${var.project_name}-cluster"

  setting {
    name  = "containerInsights"
    value = "enabled"
  }
}

# AWS-hosted source repository
resource "aws_codecommit_repository" "hospital_repo" {
  repository_name = var.codecommit_repository_name
  description     = "AWS-hosted source repository for ${var.project_name}"

  tags = {
    Name        = "${var.project_name}-codecommit"
    Environment = var.environment
  }
}

# ECR Repository - Use existing repository
data "aws_ecr_repository" "hospital_ecr" {
  name = var.ecr_repo_name
}

resource "aws_ecr_lifecycle_policy" "hospital_ecr_lifecycle" {
  repository = data.aws_ecr_repository.hospital_ecr.name

  policy = jsonencode({
    rules = [
      {
        rulePriority = 1
        description  = "Keep last 20 Docker images"
        selection = {
          tagStatus   = "any"
          countType   = "imageCountMoreThan"
          countNumber = 20
        }
        action = {
          type = "expire"
        }
      }
    ]
  })
}

# ECS Task Definition
resource "aws_ecs_task_definition" "hospital_task" {
  family                   = "${var.project_name}-task"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = var.task_cpu
  memory                   = var.task_memory
  execution_role_arn       = aws_iam_role.ecs_execution_role.arn
  task_role_arn            = aws_iam_role.ecs_task_role.arn

  container_definitions = jsonencode([
    {
      name      = "hospital-web"
      image     = "${data.aws_ecr_repository.hospital_ecr.repository_url}:latest"
      cpu       = var.task_cpu
      memory    = var.task_memory
      essential = true
      portMappings = [
        {
          containerPort = 5000
          protocol      = "tcp"
        }
      ]
      environment = [
        {
          name  = "FLASK_ENV"
          value = var.environment
        },
        {
          name  = "DATABASE_URL"
          value = aws_db_instance.hospital_db.endpoint
        }
      ]
      secrets = [
        {
          name      = "SECRET_KEY"
          valueFrom = aws_secretsmanager_secret.secret_key.arn
        }
      ]
      logConfiguration = {
        logDriver = "awslogs"
        options = {
          "awslogs-group"         = aws_cloudwatch_log_group.hospital_logs.name
          "awslogs-region"        = var.aws_region
          "awslogs-stream-prefix" = "ecs"
        }
      }
    }
  ])
}

# Application Load Balancer
resource "aws_lb" "hospital_alb" {
  name               = "${var.project_name}-alb"
  internal           = false
  load_balancer_type = "application"
  security_groups    = [aws_security_group.alb_sg.id]
  subnets            = aws_subnet.public_subnets[*].id

  enable_deletion_protection = false

  tags = {
    Name        = "${var.project_name}-alb"
    Environment = var.environment
  }
}

resource "aws_lb_target_group" "hospital_tg" {
  name        = "${var.project_name}-tg"
  port        = 5000
  protocol    = "HTTP"
  vpc_id      = aws_vpc.hospital_vpc.id
  target_type = "ip"

  health_check {
    enabled = true
    path    = "/health"
    matcher = "200"
  }

  tags = {
    Name        = "${var.project_name}-tg"
    Environment = var.environment
  }
}

resource "aws_lb_listener" "http_listener" {
  load_balancer_arn = aws_lb.hospital_alb.arn
  port              = 80
  protocol          = "HTTP"

  default_action {
    type             = "forward"
    target_group_arn = aws_lb_target_group.hospital_tg.arn
  }
}

# ECS Service
resource "aws_ecs_service" "hospital_service" {
  name            = "${var.project_name}-service"
  cluster         = aws_ecs_cluster.hospital_cluster.id
  task_definition = aws_ecs_task_definition.hospital_task.arn
  desired_count   = var.service_desired_count
  launch_type     = "FARGATE"

  network_configuration {
    subnets          = aws_subnet.private_subnets[*].id
    security_groups  = [aws_security_group.web_sg.id]
    assign_public_ip = false
  }

  load_balancer {
    target_group_arn = aws_lb_target_group.hospital_tg.arn
    container_name   = "hospital-web"
    container_port   = 5000
  }

  depends_on = [aws_lb_listener.http_listener]

  tags = {
    Name        = "${var.project_name}-service"
    Environment = var.environment
  }
}

# CloudWatch Logs
resource "aws_cloudwatch_log_group" "hospital_logs" {
  name              = "/ecs/${var.project_name}"
  retention_in_days = 30
  kms_key_id        = aws_kms_key.hospital_key.arn

  tags = {
    Name        = "${var.project_name}-logs"
    Environment = var.environment
  }
}

# IAM Roles
resource "aws_iam_role" "ecs_execution_role" {
  name = "${var.project_name}-ecs-execution-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "ecs-tasks.amazonaws.com"
        }
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "ecs_execution_role_policy" {
  role       = aws_iam_role.ecs_execution_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy"
}

resource "aws_iam_role" "ecs_task_role" {
  name = "${var.project_name}-ecs-task-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "ecs-tasks.amazonaws.com"
        }
      }
    ]
  })
}

# Jenkins on AWS for CI/CD demonstrations
data "aws_ami" "amazon_linux_2023" {
  count       = var.enable_jenkins_server ? 1 : 0
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-*-x86_64"]
  }
}

resource "aws_security_group" "jenkins_sg" {
  count       = var.enable_jenkins_server ? 1 : 0
  name        = "${var.project_name}-jenkins-sg"
  description = "Security group for Jenkins CI server"
  vpc_id      = aws_vpc.hospital_vpc.id

  ingress {
    from_port   = 8080
    to_port     = 8080
    protocol    = "tcp"
    cidr_blocks = [var.jenkins_admin_cidr]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name        = "${var.project_name}-jenkins-sg"
    Environment = var.environment
  }
}

resource "aws_iam_role" "jenkins_role" {
  count = var.enable_jenkins_server ? 1 : 0
  name  = "${var.project_name}-jenkins-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "ec2.amazonaws.com"
      }
    }]
  })
}

resource "aws_secretsmanager_secret" "jenkins_admin_password" {
  count      = var.enable_jenkins_server ? 1 : 0
  name       = "${var.project_name}/jenkins/admin-password"
  kms_key_id = aws_kms_key.hospital_key.arn

  tags = {
    Name        = "${var.project_name}-jenkins-admin-password"
    Environment = var.environment
  }
}

resource "aws_secretsmanager_secret_version" "jenkins_admin_password" {
  count         = var.enable_jenkins_server ? 1 : 0
  secret_id     = aws_secretsmanager_secret.jenkins_admin_password[0].id
  secret_string = var.jenkins_admin_password
}

resource "aws_iam_role_policy" "jenkins_deploy_policy" {
  count = var.enable_jenkins_server ? 1 : 0
  name  = "${var.project_name}-jenkins-deploy-policy"
  role  = aws_iam_role.jenkins_role[0].id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "ecr:*",
          "ecs:Describe*",
          "ecs:List*",
          "ecs:RegisterTaskDefinition",
          "ecs:UpdateService",
          "ecs:RunTask",
          "ecs:TagResource",
          "iam:PassRole",
          "s3:ListBucket",
          "s3:GetObject",
          "s3:PutObject",
          "s3:DeleteObject",
          "cloudfront:CreateInvalidation",
          "cloudfront:GetInvalidation",
          "cloudfront:ListDistributions",
          "codecommit:BatchGetRepositories",
          "codecommit:GitPull",
          "codecommit:GetBranch",
          "codecommit:GetCommit",
          "codecommit:GetRepository",
          "codecommit:ListBranches",
          "sts:GetCallerIdentity"
        ]
        Resource = "*"
      },
      {
        Effect = "Allow"
        Action = [
          "secretsmanager:GetSecretValue"
        ]
        Resource = aws_secretsmanager_secret.jenkins_admin_password[0].arn
      },
      {
        Effect = "Allow"
        Action = [
          "kms:Decrypt"
        ]
        Resource = aws_kms_key.hospital_key.arn
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "jenkins_ssm" {
  count      = var.enable_jenkins_server ? 1 : 0
  role       = aws_iam_role.jenkins_role[0].name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
}

resource "aws_iam_instance_profile" "jenkins_profile" {
  count = var.enable_jenkins_server ? 1 : 0
  name  = "${var.project_name}-jenkins-profile"
  role  = aws_iam_role.jenkins_role[0].name
}

resource "aws_instance" "jenkins" {
  count                       = var.enable_jenkins_server ? 1 : 0
  ami                         = data.aws_ami.amazon_linux_2023[0].id
  instance_type               = var.jenkins_instance_type
  subnet_id                   = aws_subnet.public_subnets[0].id
  vpc_security_group_ids      = [aws_security_group.jenkins_sg[0].id]
  iam_instance_profile        = aws_iam_instance_profile.jenkins_profile[0].name
  associate_public_ip_address = true
  monitoring                  = true

  user_data = <<-EOF
    #!/bin/bash
    dnf update -y
    dnf install -y docker git java-17-amazon-corretto awscli python3 python3-pip unzip dnf-plugins-core
    dnf install -y docker-compose-plugin || true
    systemctl enable --now docker
    usermod -aG docker ec2-user
    dnf config-manager --add-repo https://rpm.releases.hashicorp.com/AmazonLinux/hashicorp.repo
    dnf install -y terraform

    AWS_REGION="${var.aws_region}"
    JENKINS_SECRET_ID="${aws_secretsmanager_secret.jenkins_admin_password[0].name}"
    JENKINS_ADMIN_PASSWORD=$(aws secretsmanager get-secret-value --secret-id "$${JENKINS_SECRET_ID}" --query SecretString --output text --region "$${AWS_REGION}")
    JENKINS_ADMIN_PASSWORD_B64=$(printf '%s' "$${JENKINS_ADMIN_PASSWORD}" | base64 -w0)

    curl -fsSL https://pkg.jenkins.io/redhat-stable/jenkins.io-2023.key -o /tmp/jenkins.key
    rpm --import /tmp/jenkins.key
    curl -fsSL https://pkg.jenkins.io/redhat-stable/jenkins.repo -o /etc/yum.repos.d/jenkins.repo
    dnf install -y jenkins
    usermod -aG docker jenkins
    mkdir -p /var/lib/jenkins/init.groovy.d
    cat > /var/lib/jenkins/init.groovy.d/basic-security.groovy <<GROOVY
    import jenkins.model.*
    import hudson.security.*

    def instance = Jenkins.get()
    def adminUsername = "${var.jenkins_admin_user}"
    def adminPassword = new String("$${JENKINS_ADMIN_PASSWORD_B64}".decodeBase64(), "UTF-8")
    def realm = new HudsonPrivateSecurityRealm(false)

    if (realm.getUser(adminUsername) == null) {
      realm.createAccount(adminUsername, adminPassword)
    }

    instance.setSecurityRealm(realm)
    def strategy = new FullControlOnceLoggedInAuthorizationStrategy()
    strategy.setAllowAnonymousRead(false)
    instance.setAuthorizationStrategy(strategy)
    instance.save()

    new File(Jenkins.get().getRootDir(), 'jenkins.install.UpgradeWizard.state').text = '2.0'
    new File('/var/lib/jenkins/init.groovy.d/basic-security.groovy').delete()
    GROOVY
    chown -R jenkins:jenkins /var/lib/jenkins/init.groovy.d
    mkdir -p /etc/systemd/system/jenkins.service.d
    cat > /etc/systemd/system/jenkins.service.d/override.conf <<SYSTEMD
    [Service]
    Environment="JENKINS_JAVA_OPTIONS=-Djenkins.install.runSetupWizard=false"
    SYSTEMD
    systemctl daemon-reload
    systemctl enable --now jenkins
  EOF

  metadata_options {
    http_endpoint = "enabled"
    http_tokens   = "required"
  }

  root_block_device {
    encrypted = true
  }

  depends_on = [
    aws_iam_role_policy.jenkins_deploy_policy,
    aws_iam_role_policy_attachment.jenkins_ssm,
    aws_secretsmanager_secret_version.jenkins_admin_password
  ]

  tags = {
    Name        = "${var.project_name}-jenkins"
    Environment = var.environment
  }
}

# AWS-managed Docker build service
resource "aws_cloudwatch_log_group" "codebuild_logs" {
  name              = "/aws/codebuild/${var.project_name}"
  retention_in_days = 30
  kms_key_id        = aws_kms_key.hospital_key.arn

  tags = {
    Name        = "${var.project_name}-codebuild-logs"
    Environment = var.environment
  }
}

resource "aws_iam_role" "codebuild_role" {
  name = "${var.project_name}-codebuild-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "codebuild.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy" "codebuild_policy" {
  name = "${var.project_name}-codebuild-policy"
  role = aws_iam_role.codebuild_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "logs:CreateLogStream",
          "logs:PutLogEvents"
        ]
        Resource = "${aws_cloudwatch_log_group.codebuild_logs.arn}:*"
      },
      {
        Effect = "Allow"
        Action = [
          "ecr:GetAuthorizationToken",
          "ecr:BatchCheckLayerAvailability",
          "ecr:BatchGetImage",
          "ecr:CompleteLayerUpload",
          "ecr:DescribeImageScanFindings",
          "ecr:DescribeImages",
          "ecr:DescribeRepositories",
          "ecr:InitiateLayerUpload",
          "ecr:PutImage",
          "ecr:UploadLayerPart"
        ]
        Resource = "*"
      },
      {
        Effect = "Allow"
        Action = [
          "ecs:DescribeServices",
          "ecs:UpdateService",
          "s3:ListBucket",
          "s3:GetObject",
          "s3:PutObject",
          "s3:DeleteObject",
          "cloudfront:CreateInvalidation",
          "cloudfront:GetInvalidation",
          "cloudfront:ListDistributions",
          "codecommit:GitPull",
          "codecommit:GetBranch",
          "codecommit:GetCommit",
          "codecommit:GetRepository",
          "sts:GetCallerIdentity"
        ]
        Resource = "*"
      },
      {
        Effect = "Allow"
        Action = [
          "s3:GetObject",
          "s3:GetObjectVersion",
          "s3:PutObject"
        ]
        Resource = "${aws_s3_bucket.pipeline_artifacts.arn}/*"
      },
      {
        Effect = "Allow"
        Action = [
          "kms:Decrypt",
          "kms:Encrypt",
          "kms:GenerateDataKey",
          "kms:DescribeKey"
        ]
        Resource = aws_kms_key.hospital_key.arn
      }
    ]
  })
}

resource "aws_codebuild_project" "docker_build" {
  name          = "${var.project_name}-docker-build"
  description   = "AWS-managed Docker build and ECS deployment for ${var.project_name}"
  service_role  = aws_iam_role.codebuild_role.arn
  build_timeout = 30

  artifacts {
    type = "CODEPIPELINE"
  }

  cache {
    type = "NO_CACHE"
  }

  environment {
    compute_type                = "BUILD_GENERAL1_SMALL"
    image                       = "aws/codebuild/standard:7.0"
    type                        = "LINUX_CONTAINER"
    privileged_mode             = true
    image_pull_credentials_type = "CODEBUILD"

    environment_variable {
      name  = "AWS_DEFAULT_REGION"
      value = var.aws_region
    }

    environment_variable {
      name  = "ECR_REPOSITORY"
      value = data.aws_ecr_repository.hospital_ecr.name
    }

    environment_variable {
      name  = "ECS_CLUSTER"
      value = aws_ecs_cluster.hospital_cluster.name
    }

    environment_variable {
      name  = "ECS_SERVICE"
      value = aws_ecs_service.hospital_service.name
    }

    environment_variable {
      name  = "STATIC_BUCKET"
      value = aws_s3_bucket.static_assets.id
    }

    environment_variable {
      name  = "CLOUDFRONT_COMMENT"
      value = "${var.project_name} CDN Distribution"
    }
  }

  logs_config {
    cloudwatch_logs {
      group_name = aws_cloudwatch_log_group.codebuild_logs.name
      status     = "ENABLED"
    }
  }

  source {
    type      = "CODEPIPELINE"
    buildspec = file("${path.module}/../buildspec.yml")
  }

  depends_on = [aws_iam_role_policy.codebuild_policy]

  tags = {
    Name        = "${var.project_name}-codebuild"
    Environment = var.environment
  }
}

# AWS-native CI/CD pipeline
resource "aws_s3_bucket" "pipeline_artifacts" {
  bucket = "${var.project_name}-pipeline-artifacts-${var.environment}-${data.aws_caller_identity.current.account_id}"

  tags = {
    Name        = "${var.project_name}-pipeline-artifacts"
    Environment = var.environment
  }
}

resource "aws_s3_bucket_versioning" "pipeline_artifacts_versioning" {
  bucket = aws_s3_bucket.pipeline_artifacts.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "pipeline_artifacts_encryption" {
  bucket = aws_s3_bucket.pipeline_artifacts.id

  rule {
    apply_server_side_encryption_by_default {
      kms_master_key_id = aws_kms_key.hospital_key.arn
      sse_algorithm     = "aws:kms"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "pipeline_artifacts_pab" {
  bucket                  = aws_s3_bucket.pipeline_artifacts.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_iam_role" "codepipeline_role" {
  name = "${var.project_name}-codepipeline-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "codepipeline.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy" "codepipeline_policy" {
  name = "${var.project_name}-codepipeline-policy"
  role = aws_iam_role.codepipeline_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:GetBucketVersioning",
          "s3:GetObject",
          "s3:GetObjectVersion",
          "s3:PutObject"
        ]
        Resource = [
          aws_s3_bucket.pipeline_artifacts.arn,
          "${aws_s3_bucket.pipeline_artifacts.arn}/*"
        ]
      },
      {
        Effect = "Allow"
        Action = [
          "kms:Decrypt",
          "kms:Encrypt",
          "kms:GenerateDataKey",
          "kms:DescribeKey"
        ]
        Resource = aws_kms_key.hospital_key.arn
      },
      {
        Effect = "Allow"
        Action = [
          "codecommit:CancelUploadArchive",
          "codecommit:GetBranch",
          "codecommit:GetCommit",
          "codecommit:GetRepository",
          "codecommit:GetUploadArchiveStatus",
          "codecommit:UploadArchive"
        ]
        Resource = aws_codecommit_repository.hospital_repo.arn
      },
      {
        Effect = "Allow"
        Action = [
          "codebuild:BatchGetBuilds",
          "codebuild:StartBuild"
        ]
        Resource = aws_codebuild_project.docker_build.arn
      }
    ]
  })
}

resource "aws_codepipeline" "hospital_pipeline" {
  name     = "${var.project_name}-pipeline"
  role_arn = aws_iam_role.codepipeline_role.arn

  artifact_store {
    location = aws_s3_bucket.pipeline_artifacts.bucket
    type     = "S3"

    encryption_key {
      id   = aws_kms_key.hospital_key.arn
      type = "KMS"
    }
  }

  stage {
    name = "Source"

    action {
      name             = "CodeCommitSource"
      category         = "Source"
      owner            = "AWS"
      provider         = "CodeCommit"
      version          = "1"
      output_artifacts = ["source_output"]

      configuration = {
        RepositoryName       = aws_codecommit_repository.hospital_repo.repository_name
        BranchName           = var.codecommit_branch
        PollForSourceChanges = "false"
      }
    }
  }

  stage {
    name = "BuildAndDeploy"

    action {
      name             = "DockerBuildEcsDeploy"
      category         = "Build"
      owner            = "AWS"
      provider         = "CodeBuild"
      version          = "1"
      input_artifacts  = ["source_output"]

      configuration = {
        ProjectName = aws_codebuild_project.docker_build.name
      }
    }
  }

  depends_on = [aws_iam_role_policy.codepipeline_policy]

  tags = {
    Name        = "${var.project_name}-pipeline"
    Environment = var.environment
  }
}

resource "aws_iam_role" "codepipeline_events_role" {
  name = "${var.project_name}-codepipeline-events-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "events.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy" "codepipeline_events_policy" {
  name = "${var.project_name}-codepipeline-events-policy"
  role = aws_iam_role.codepipeline_events_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "codepipeline:StartPipelineExecution"
        ]
        Resource = aws_codepipeline.hospital_pipeline.arn
      }
    ]
  })
}

resource "aws_cloudwatch_event_rule" "codecommit_change" {
  name        = "${var.project_name}-codecommit-change"
  description = "Start the AWS-native pipeline when the CodeCommit branch changes"

  event_pattern = jsonencode({
    source        = ["aws.codecommit"]
    "detail-type" = ["CodeCommit Repository State Change"]
    resources     = [aws_codecommit_repository.hospital_repo.arn]
    detail = {
      event         = ["referenceCreated", "referenceUpdated"]
      referenceType = ["branch"]
      referenceName = [var.codecommit_branch]
    }
  })
}

resource "aws_cloudwatch_event_target" "codepipeline" {
  rule      = aws_cloudwatch_event_rule.codecommit_change.name
  target_id = "${var.project_name}-pipeline"
  arn       = aws_codepipeline.hospital_pipeline.arn
  role_arn  = aws_iam_role.codepipeline_events_role.arn

  depends_on = [aws_iam_role_policy.codepipeline_events_policy]
}

# Secrets Manager
resource "aws_secretsmanager_secret" "secret_key" {
  name       = "${var.project_name}/secret-key"
  kms_key_id = aws_kms_key.hospital_key.arn
}

resource "aws_secretsmanager_secret_version" "secret_key" {
  secret_id     = aws_secretsmanager_secret.secret_key.id
  secret_string = var.secret_key
}

resource "aws_iam_role_policy" "ecs_execution_secrets_policy" {
  name = "${var.project_name}-ecs-execution-secrets-policy"
  role = aws_iam_role.ecs_execution_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "secretsmanager:GetSecretValue"
        ]
        Resource = aws_secretsmanager_secret.secret_key.arn
      },
      {
        Effect = "Allow"
        Action = [
          "kms:Decrypt"
        ]
        Resource = aws_kms_key.hospital_key.arn
      }
    ]
  })
}

# Auto Scaling
resource "aws_appautoscaling_target" "hospital_scaling_target" {
  max_capacity       = var.max_capacity
  min_capacity       = var.min_capacity
  resource_id        = "service/${aws_ecs_cluster.hospital_cluster.name}/${aws_ecs_service.hospital_service.name}"
  scalable_dimension = "ecs:service:DesiredCount"
  service_namespace  = "ecs"
}

resource "aws_appautoscaling_policy" "cpu_scaling_policy" {
  name               = "${var.project_name}-cpu-scaling"
  policy_type        = "TargetTrackingScaling"
  resource_id        = aws_appautoscaling_target.hospital_scaling_target.resource_id
  scalable_dimension = aws_appautoscaling_target.hospital_scaling_target.scalable_dimension
  service_namespace  = aws_appautoscaling_target.hospital_scaling_target.service_namespace

  target_tracking_scaling_policy_configuration {
    predefined_metric_specification {
      predefined_metric_type = "ECSServiceAverageCPUUtilization"
    }
    target_value       = 70.0
    scale_in_cooldown  = 300
    scale_out_cooldown = 300
  }
}

# S3 Bucket for Static Assets
resource "aws_s3_bucket" "static_assets" {
  bucket = "${var.project_name}-static-assets-${var.environment}-${data.aws_caller_identity.current.account_id}"
  
  tags = {
    Name        = "${var.project_name}-static-assets"
    Environment = var.environment
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "static_assets_encryption" {
  bucket = aws_s3_bucket.static_assets.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_versioning" "static_assets_versioning" {
  bucket = aws_s3_bucket.static_assets.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_public_access_block" "static_assets_block" {
  bucket = aws_s3_bucket.static_assets.id
  
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# Central KMS key for application data encryption
resource "aws_kms_key" "hospital_key" {
  description             = "KMS key for ${var.project_name} application data"
  deletion_window_in_days = 7
  enable_key_rotation     = true
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid    = "EnableAccountAdministration"
        Effect = "Allow"
        Principal = {
          AWS = "arn:aws:iam::${data.aws_caller_identity.current.account_id}:root"
        }
        Action   = "kms:*"
        Resource = "*"
      },
      {
        Sid    = "AllowAwsServiceEncryption"
        Effect = "Allow"
        Principal = {
          Service = [
            "cloudtrail.amazonaws.com",
            "config.amazonaws.com",
            "logs.${var.aws_region}.amazonaws.com",
            "s3.amazonaws.com",
            "secretsmanager.amazonaws.com",
            "rds.amazonaws.com"
          ]
        }
        Action = [
          "kms:Decrypt",
          "kms:DescribeKey",
          "kms:Encrypt",
          "kms:GenerateDataKey",
          "kms:GenerateDataKey*",
          "kms:ReEncrypt*"
        ]
        Resource = "*"
      }
    ]
  })

  tags = {
    Name        = "${var.project_name}-kms"
    Environment = var.environment
  }
}

resource "aws_kms_alias" "hospital_key_alias" {
  name          = "alias/${var.project_name}-${var.environment}"
  target_key_id = aws_kms_key.hospital_key.key_id
}

# Security audit bucket for CloudTrail and AWS Config
resource "aws_s3_bucket" "security_logs" {
  bucket        = "${var.project_name}-security-logs-${var.environment}-${data.aws_caller_identity.current.account_id}"
  force_destroy = false

  tags = {
    Name        = "${var.project_name}-security-logs"
    Environment = var.environment
  }
}

resource "aws_s3_bucket_versioning" "security_logs_versioning" {
  bucket = aws_s3_bucket.security_logs.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_public_access_block" "security_logs_block" {
  bucket = aws_s3_bucket.security_logs.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "security_logs_encryption" {
  bucket = aws_s3_bucket.security_logs.id

  rule {
    apply_server_side_encryption_by_default {
      kms_master_key_id = aws_kms_key.hospital_key.arn
      sse_algorithm     = "aws:kms"
    }
  }
}

resource "aws_s3_bucket_policy" "security_logs_policy" {
  bucket = aws_s3_bucket.security_logs.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid    = "AWSCloudTrailAclCheck"
        Effect = "Allow"
        Principal = {
          Service = "cloudtrail.amazonaws.com"
        }
        Action   = "s3:GetBucketAcl"
        Resource = aws_s3_bucket.security_logs.arn
      },
      {
        Sid    = "AWSCloudTrailWrite"
        Effect = "Allow"
        Principal = {
          Service = "cloudtrail.amazonaws.com"
        }
        Action   = "s3:PutObject"
        Resource = "${aws_s3_bucket.security_logs.arn}/cloudtrail/AWSLogs/*"
        Condition = {
          StringEquals = {
            "s3:x-amz-acl" = "bucket-owner-full-control"
          }
        }
      },
      {
        Sid    = "AWSConfigAclCheck"
        Effect = "Allow"
        Principal = {
          Service = "config.amazonaws.com"
        }
        Action   = "s3:GetBucketAcl"
        Resource = aws_s3_bucket.security_logs.arn
      },
      {
        Sid    = "AWSConfigWrite"
        Effect = "Allow"
        Principal = {
          Service = "config.amazonaws.com"
        }
        Action   = "s3:PutObject"
        Resource = "${aws_s3_bucket.security_logs.arn}/config/AWSLogs/*"
        Condition = {
          StringEquals = {
            "s3:x-amz-acl" = "bucket-owner-full-control"
          }
        }
      }
    ]
  })
}

# AWS security and audit services
resource "aws_cloudtrail" "hospital_trail" {
  name                          = "${var.project_name}-trail"
  s3_bucket_name                = aws_s3_bucket.security_logs.id
  s3_key_prefix                 = "cloudtrail"
  include_global_service_events = true
  is_multi_region_trail         = true
  enable_log_file_validation    = true
  kms_key_id                    = aws_kms_key.hospital_key.arn

  event_selector {
    read_write_type           = "All"
    include_management_events = true
  }

  depends_on = [aws_s3_bucket_policy.security_logs_policy]

  tags = {
    Name        = "${var.project_name}-cloudtrail"
    Environment = var.environment
  }
}

# Commented out due to free tier subscription requirement
# resource "aws_guardduty_detector" "hospital_guardduty" {
#   enable = true
#
#   tags = {
#     Name        = "${var.project_name}-guardduty"
#     Environment = var.environment
#   }
# }

# Commented out due to free tier subscription requirement
# resource "aws_securityhub_account" "hospital_securityhub" {}

resource "aws_iam_role" "config_role" {
  name = "${var.project_name}-config-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "config.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy_attachment" "config_role_policy" {
  role       = aws_iam_role.config_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWS_ConfigRole"
}

resource "aws_config_configuration_recorder" "hospital_config" {
  name     = "${var.project_name}-config"
  role_arn = aws_iam_role.config_role.arn

  recording_group {
    all_supported                 = true
    include_global_resource_types = true
  }
}

resource "aws_config_delivery_channel" "hospital_config" {
  name           = "${var.project_name}-config-channel"
  s3_bucket_name = aws_s3_bucket.security_logs.id
  s3_key_prefix  = "config"

  depends_on = [aws_s3_bucket_policy.security_logs_policy]
}

resource "aws_config_configuration_recorder_status" "hospital_config" {
  name       = aws_config_configuration_recorder.hospital_config.name
  is_enabled = true
  depends_on = [aws_config_delivery_channel.hospital_config]
}

# CloudFront Origin Access Control - Commented out, requires CloudFront
# resource "aws_cloudfront_origin_access_control" "static_assets_oac" {
#   name                              = "${var.project_name}-static-assets-oac"
#   description                       = "CloudFront access control for ${var.project_name} static assets"
#   origin_access_control_origin_type = "s3"
#   signing_behavior                  = "always"
#   signing_protocol                  = "sigv4"
# }

# S3 Bucket Policy - Commented out CloudFront-specific policy, using public read for now
# resource "aws_s3_bucket_policy" "static_assets_policy" {
#   bucket = aws_s3_bucket.static_assets.id
#   policy = jsonencode({
#     Version = "2012-10-17"
#     Statement = [
#       {
#         Sid       = "AllowCloudFrontAccess"
#         Effect    = "Allow"
#         Principal = {
#           Service = "cloudfront.amazonaws.com"
#         }
#         Action    = "s3:GetObject"
#         Resource  = "${aws_s3_bucket.static_assets.arn}/*"
#         Condition = {
#           StringEquals = {
#             "AWS:SourceArn" = aws_cloudfront_distribution.hospital_cdn.arn
#           }
#         }
#       }
#     ]
#   })
# }

# ACM Certificate - Commented out, requires real domain for DNS validation
# resource "aws_acm_certificate" "hospital_cert" {
#   provider          = aws.us_east_1
#   domain_name       = var.domain_name
#   validation_method = "DNS"
#
#   subject_alternative_names = [
#     "*.${var.domain_name}"
#   ]
#
#   tags = {
#     Name        = "${var.project_name}-certificate"
#     Environment = var.environment
#   }
#
#   lifecycle {
#     create_before_destroy = true
#   }
# }
#
# resource "aws_acm_certificate_validation" "hospital_cert_validation" {
#   provider                = aws.us_east_1
#   certificate_arn         = aws_acm_certificate.hospital_cert.arn
#   validation_record_fqdns = [for record in aws_route53_record.cert_validation : record.fqdn]
# }

# Route 53 Hosted Zone - Commented out, requires real domain name
# resource "aws_route53_zone" "hospital_zone" {
#   name = var.domain_name
#
#   tags = {
#     Name        = "${var.project_name}-hosted-zone"
#     Environment = var.environment
#   }
# }
#
# resource "aws_route53_record" "cert_validation" {
#   for_each = {
#     for dvo in aws_acm_certificate.hospital_cert.domain_validation_options : dvo.domain_name => {
#       name   = dvo.resource_record_name
#       record = dvo.resource_record_value
#       type   = dvo.resource_record_type
#     }
#   }
#
#   allow_overwrite = true
#   name            = each.value.name
#   records         = [each.value.record]
#   ttl             = 60
#   type            = each.value.type
#   zone_id         = aws_route53_zone.hospital_zone.id
# }
#
# resource "aws_route53_record" "hospital_a_record" {
#   zone_id = aws_route53_zone.hospital_zone.id
#   name    = var.domain_name
#   type    = "A"
#
#   alias {
#     name                   = aws_cloudfront_distribution.hospital_cdn.domain_name
#     zone_id                = aws_cloudfront_distribution.hospital_cdn.hosted_zone_id
#     evaluate_target_health = true
#   }
# }

# CloudFront Distribution - Commented out, requires ACM certificate
# resource "aws_cloudfront_distribution" "hospital_cdn" {
#   enabled             = true
#   is_ipv6_enabled     = true
#   comment             = "${var.project_name} CDN Distribution"
#   default_root_object = "index.html"
#   web_acl_id          = aws_wafv2_web_acl.hospital_waf.arn
#
#   origin {
#     domain_name = aws_lb.hospital_alb.dns_name
#     origin_id   = "alb-origin"
#
#     custom_origin_config {
#       http_port              = 80
#       https_port             = 443
#       origin_protocol_policy = "http-only"
#       origin_ssl_protocols   = ["TLSv1.2"]
#     }
#   }
#
#   origin {
#     domain_name = aws_s3_bucket.static_assets.bucket_regional_domain_name
#     origin_id   = "s3-origin"
#     origin_access_control_id = aws_cloudfront_origin_access_control.static_assets_oac.id
#   }
#
#   default_cache_behavior {
#     allowed_methods  = ["GET", "HEAD", "OPTIONS", "PUT", "POST", "PATCH", "DELETE"]
#     cached_methods  = ["GET", "HEAD"]
#     target_origin_id = "alb-origin"
#
#     forwarded_values {
#       query_string = true
#       headers      = ["Host", "Origin", "Referer", "User-Agent", "CloudFront-Forwarded-Proto"]
#       cookies {
#         forward = "all"
#       }
#     }
#
#     viewer_protocol_policy = "redirect-to-https"
#     min_ttl                = 0
#     default_ttl            = 0
#     max_ttl                = 0
#     compress               = true
#   }
#
#   ordered_cache_behavior {
#     path_pattern     = "/static/*"
#     allowed_methods  = ["GET", "HEAD"]
#     cached_methods  = ["GET", "HEAD"]
#     target_origin_id = "s3-origin"
#
#     forwarded_values {
#       query_string = false
#       cookies {
#         forward = "none"
#       }
#     }
#
#     viewer_protocol_policy = "redirect-to-https"
#     min_ttl                = 0
#     default_ttl            = 86400
#     max_ttl                = 31536000
#     compress               = true
#   }
#
#   viewer_certificate {
#     acm_certificate_arn      = aws_acm_certificate.hospital_cert.arn
#     ssl_support_method      = "sni-only"
#     minimum_protocol_version = "TLSv1.2_2021"
#   }
#
#   restrictions {
#     geo_restriction {
#       restriction_type = "none"
#     }
#   }
#
#   custom_error_response {
#     error_code         = 404
#     response_code      = 200
#     response_page_path = "/index.html"
#   }
#
#   custom_error_response {
#     error_code         = 403
#     response_code      = 200
#     response_page_path = "/index.html"
#   }
#
#   tags = {
#     Name        = "${var.project_name}-cdn"
#     Environment = var.environment
#   }
# }

# WAF Web ACL - Commented out, requires CloudFront
# resource "aws_wafv2_web_acl" "hospital_waf" {
#   provider    = aws.us_east_1
#   name        = "${var.project_name}-waf"
#   description = "WAF for Hospital Management System"
#   scope       = "CLOUDFRONT"
#
#   default_action {
#     allow {}
#   }
#
#   rule {
#     name     = "AWSManagedRulesCommonRuleSet"
#     priority = 1
#
#     override_action {
#       none {}
#     }
#
#     statement {
#       managed_rule_group_statement {
#         name        = "AWSManagedRulesCommonRuleSet"
#         vendor_name = "AWS"
#       }
#     }
#
#     visibility_config {
#       cloudwatch_metrics_enabled = true
#       metric_name               = "CommonRuleSet"
#       sampled_requests_enabled   = true
#     }
#   }
#
#   rule {
#     name     = "AWSManagedRulesKnownBadInputsRuleSet"
#     priority = 2
#
#     override_action {
#       none {}
#     }
#
#     statement {
#       managed_rule_group_statement {
#         name        = "AWSManagedRulesKnownBadInputsRuleSet"
#         vendor_name = "AWS"
#       }
#     }
#
#     visibility_config {
#       cloudwatch_metrics_enabled = true
#       metric_name               = "KnownBadInputsRuleSet"
#       sampled_requests_enabled   = true
#     }
#   }
#
#   rule {
#     name     = "RateLimitRule"
#     priority = 3
#
#     action {
#       block {}
#     }
#
#     statement {
#       rate_based_statement {
#         limit              = 2000
#         aggregate_key_type = "IP"
#       }
#     }
#
#     visibility_config {
#       cloudwatch_metrics_enabled = true
#       metric_name               = "RateLimitRule"
#       sampled_requests_enabled   = true
#     }
#   }
#
#   visibility_config {
#     cloudwatch_metrics_enabled = true
#     metric_name               = "${var.project_name}-waf"
#     sampled_requests_enabled   = true
#   }
#
#   tags = {
#     Name        = "${var.project_name}-waf"
#     Environment = var.environment
#   }
# }
