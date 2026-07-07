@echo off
REM Hospital Management System - Deployment Script for Windows
REM This script automates the deployment process to AWS

setlocal enabledelayedexpansion

REM Configuration
set AWS_REGION=ap-south-1
set ECR_REPO_NAME=hospital-management-system
set CLUSTER_NAME=hospital-management-system-cluster
set SERVICE_NAME=hospital-management-system-service
set STATIC_DIR=app\static
set IMAGE_TAG=%1
if "%IMAGE_TAG%"=="" set IMAGE_TAG=latest

echo [INFO] Starting deployment process...

REM Check if AWS CLI is configured
echo [INFO] Checking AWS CLI configuration...
aws sts get-caller-identity >nul 2>&1
if errorlevel 1 (
    echo [ERROR] AWS CLI not configured. Please run 'aws configure' first.
    exit /b 1
)

for /f "tokens=*" %%i in ('aws sts get-caller-identity --query Account --output text') do set AWS_ACCOUNT_ID=%%i
echo [INFO] AWS Account ID: %AWS_ACCOUNT_ID%
echo [INFO] AWS Region: %AWS_REGION%

REM Get ECR repository URL
set ECR_REPO_URL=%AWS_ACCOUNT_ID%.dkr.ecr.%AWS_REGION%.amazonaws.com/%ECR_REPO_NAME%
echo [INFO] ECR Repository: %ECR_REPO_URL%

REM Check if ECR repository exists
echo [INFO] Checking ECR repository...
aws ecr describe-repositories --repository-names %ECR_REPO_NAME% --region %AWS_REGION% >nul 2>&1
if errorlevel 1 (
    echo [WARNING] ECR repository not found. Creating...
    aws ecr create-repository --repository-name %ECR_REPO_NAME% --region %AWS_REGION% --image-scanning-configuration scanOnPush=true
    echo [INFO] ECR repository created successfully.
) else (
    echo [INFO] ECR repository exists.
)

REM Login to ECR
echo [INFO] Logging in to ECR...
aws ecr get-login-password --region %AWS_REGION% | docker login --username AWS --password-stdin %ECR_REPO_URL%

REM Build Docker image
echo [INFO] Building Docker image...
docker build -t %ECR_REPO_NAME%:%IMAGE_TAG% .

REM Tag image for ECR
echo [INFO] Tagging image for ECR...
docker tag %ECR_REPO_NAME%:%IMAGE_TAG% %ECR_REPO_URL%:%IMAGE_TAG%

REM Push image to ECR
echo [INFO] Pushing image to ECR...
docker push %ECR_REPO_URL%:%IMAGE_TAG%

REM Check if ECS cluster exists
echo [INFO] Checking ECS cluster...
aws ecs describe-clusters --clusters %CLUSTER_NAME% --region %AWS_REGION% >nul 2>&1
if errorlevel 1 (
    echo [WARNING] ECS cluster not found. Please run Terraform first to create infrastructure.
    echo [WARNING] Run: cd terraform && terraform apply
    exit /b 1
)

REM Update ECS service
echo [INFO] Updating ECS service...
aws ecs update-service --cluster %CLUSTER_NAME% --service %SERVICE_NAME% --force-new-deployment --region %AWS_REGION%

REM Wait for deployment to complete
echo [INFO] Waiting for deployment to complete...
aws ecs wait services-stable --cluster %CLUSTER_NAME% --services %SERVICE_NAME% --region %AWS_REGION%

REM Sync static assets to S3 if the Terraform bucket exists
set STATIC_BUCKET=%ECR_REPO_NAME%-static-assets-prod-%AWS_ACCOUNT_ID%
aws s3api head-bucket --bucket %STATIC_BUCKET% >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Static assets bucket not found: %STATIC_BUCKET%. Skipping S3 sync.
) else (
    echo [INFO] Syncing static assets to S3 bucket: %STATIC_BUCKET%
    aws s3 sync %STATIC_DIR% s3://%STATIC_BUCKET%/static --delete --cache-control "public,max-age=31536000,immutable" --region %AWS_REGION%
)

REM Get ALB DNS name
for /f "tokens=*" %%i in ('aws elbv2 describe-load-balancers --names hospital-management-system-alb --region %AWS_REGION% --query "LoadBalancers[0].DNSName" --output text 2^>nul') do set ALB_DNS=%%i

REM Get CloudFront distribution ID (if deployed)
for /f "tokens=*" %%i in ('aws cloudfront list-distributions --query "DistributionList.Items[?contains(Comment, '%ECR_REPO_NAME%')].Id | [0]" --output text 2^>nul') do set CLOUDFRONT_ID=%%i

if not "%CLOUDFRONT_ID%"=="" if not "%CLOUDFRONT_ID%"=="None" (
    echo [INFO] Invalidating CloudFront cache for distribution: %CLOUDFRONT_ID%
    call scripts\invalidate-cloudfront.bat %CLOUDFRONT_ID% /*
)

echo ========================================
echo Deployment completed successfully!
echo ========================================
echo Image: %ECR_REPO_URL%:%IMAGE_TAG%
echo Cluster: %CLUSTER_NAME%
echo Service: %SERVICE_NAME%
if not "%ALB_DNS%"=="" (
    echo Application URL: http://%ALB_DNS%
)
if not "%CLOUDFRONT_ID%"=="" if not "%CLOUDFRONT_ID%"=="None" (
    echo CloudFront Distribution ID: %CLOUDFRONT_ID%
    echo To invalidate cache, run: scripts\invalidate-cloudfront.bat %CLOUDFRONT_ID%
)
echo ========================================

endlocal
