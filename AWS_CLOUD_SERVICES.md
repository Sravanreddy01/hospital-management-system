# AWS Cloud Services Setup

Region: `ap-south-1`

This project is configured to use AWS services for the production DevOps workflow.

## What Runs On AWS

- Source control: GitHub
- CI/CD orchestration: GitHub Actions
- Docker build: GitHub-hosted Actions runner
- Docker registry: Amazon ECR with scan-on-push
- Docker runtime: Amazon ECS Fargate
- Jenkins: Jenkins installed on an Amazon EC2 instance with an IAM instance profile
- Database: Amazon RDS MySQL
- Static assets: Amazon S3
- CDN: CloudFront (optional; currently disabled in Terraform)
- DNS: Route 53 (optional; currently disabled in Terraform)
- SSL: ACM (optional; currently disabled in Terraform)
- Edge protection: WAF (optional; currently disabled in Terraform)
- Secrets: AWS Secrets Manager with AWS KMS encryption
- Security and audit: CloudTrail, AWS Config, Systems Manager (GuardDuty/Security Hub optional)
- Logs and metrics: Amazon CloudWatch

AWS does not provide a native managed Jenkins service. In this project, Jenkins runs on AWS EC2, uses AWS IAM role credentials, and deploys to AWS without storing AWS access keys inside Jenkins.

## CI/CD Flow

This project uses **GitHub Actions** and **Jenkins on EC2** for CI/CD. It does **not** use AWS CodeCommit, CodeBuild, or CodePipeline.

```mermaid
flowchart LR
    A["Developer commit"] --> B["GitHub repository"]
    B --> C["GitHub Actions"]
    C --> E["Docker build"]
    E --> F["Amazon ECR"]
    C --> G["Amazon S3 static assets"]
    F --> H["Amazon ECS Fargate"]
    H --> J["Application Load Balancer"]
```

Jenkins on EC2 is also available as a second CI/CD path for the DevOps project. It builds Docker images, scans them, pushes to ECR, deploys ECS, syncs static assets to S3, and invalidates CloudFront.

## Before Applying Terraform

Set these values in your local `terraform/terraform.tfvars` file:

```hcl
aws_region = "ap-south-1"
domain_name = "your-domain.com"
jenkins_admin_cidr = "203.0.113.10/32" # Replace with your public IP, for example 49.36.10.20/32
jenkins_admin_password = "use-a-strong-password"
secret_key = "use-a-strong-flask-secret"
db_username = "hospital_admin"
db_password = "use-a-strong-database-password"
```

Do not commit `terraform.tfvars`. The repository now ignores it because it contains real secrets.

## Deploy Order

1. Install Terraform locally.
2. Run `terraform init`, `terraform plan`, and `terraform apply` from the `terraform` folder.
3. Push this repository to GitHub.
4. Add `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` as GitHub repository secrets.
5. Push to `main` or `master`, or run `.github/workflows/deploy.yml` manually, to deploy through GitHub Actions.
6. Open the `jenkins_url` Terraform output if you want to use the Jenkins workflow.
7. Read the Jenkins password from the `jenkins_admin_secret_name` output in AWS Secrets Manager.

AWS access keys belong only in GitHub repository secrets:

```text
GitHub repository -> Settings -> Secrets and variables -> Actions -> New repository secret
```

Do not write access keys to Terraform files, workflow YAML, `.env` files, or documentation.

## Security Notes

- Jenkins port `8080` is restricted by `jenkins_admin_cidr`.
- SSH is not opened for Jenkins; use AWS Systems Manager Session Manager for instance access.
- CloudFront does not cache dynamic Flask pages and forwards cookies, so login/session flows can work through the CDN.
- `/static/*` is cached aggressively through S3 and CloudFront.
- CloudTrail, AWS Config, KMS, and Secrets Manager are enabled in Terraform.
- GuardDuty, Security Hub, CloudFront, Route 53, ACM, and WAF are scaffolded as optional resources and commented out by default.
