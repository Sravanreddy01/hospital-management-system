#!/bin/bash

# Hospital Management System - Deployment Script
# This script automates the deployment process to AWS

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Configuration
AWS_REGION="ap-south-1"
ECR_REPO_NAME="hospital-management-system"
CLUSTER_NAME="hospital-management-system-cluster"
SERVICE_NAME="hospital-management-system-service"
IMAGE_TAG=${1:-latest}
STATIC_DIR="app/static"

echo -e "${GREEN}Starting deployment process...${NC}"

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Check if AWS CLI is configured
print_status "Checking AWS CLI configuration..."
if ! aws sts get-caller-identity > /dev/null 2>&1; then
    print_error "AWS CLI not configured. Please run 'aws configure' first."
    exit 1
fi

AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
print_status "AWS Account ID: $AWS_ACCOUNT_ID"
print_status "AWS Region: $AWS_REGION"

# Get ECR repository URL
ECR_REPO_URL="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/${ECR_REPO_NAME}"
print_status "ECR Repository: $ECR_REPO_URL"

# Check if ECR repository exists, create if not
print_status "Checking ECR repository..."
if ! aws ecr describe-repositories --repository-names $ECR_REPO_NAME --region $AWS_REGION > /dev/null 2>&1; then
    print_warning "ECR repository not found. Creating..."
    aws ecr create-repository \
        --repository-name $ECR_REPO_NAME \
        --region $AWS_REGION \
        --image-scanning-configuration scanOnPush=true
    print_status "ECR repository created successfully."
else
    print_status "ECR repository exists."
fi

# Login to ECR
print_status "Logging in to ECR..."
aws ecr get-login-password --region $AWS_REGION | docker login --username AWS --password-stdin $ECR_REPO_URL

# Build Docker image
print_status "Building Docker image..."
docker build -t $ECR_REPO_NAME:$IMAGE_TAG .

# Tag image for ECR
print_status "Tagging image for ECR..."
docker tag $ECR_REPO_NAME:$IMAGE_TAG $ECR_REPO_URL:$IMAGE_TAG

# Push image to ECR
print_status "Pushing image to ECR..."
docker push $ECR_REPO_URL:$IMAGE_TAG

# Check if ECS cluster exists
print_status "Checking ECS cluster..."
if ! aws ecs describe-clusters --clusters $CLUSTER_NAME --region $AWS_REGION > /dev/null 2>&1; then
    print_warning "ECS cluster not found. Please run Terraform first to create infrastructure."
    print_warning "Run: cd terraform && terraform apply"
    exit 1
fi

# Update ECS service
print_status "Updating ECS service..."
aws ecs update-service \
    --cluster $CLUSTER_NAME \
    --service $SERVICE_NAME \
    --force-new-deployment \
    --region $AWS_REGION

# Wait for deployment to complete
print_status "Waiting for deployment to complete..."
aws ecs wait services-stable \
    --cluster $CLUSTER_NAME \
    --services $SERVICE_NAME \
    --region $AWS_REGION

# Sync static assets to S3 if the Terraform bucket exists
STATIC_BUCKET="${ECR_REPO_NAME}-static-assets-prod-${AWS_ACCOUNT_ID}"
if aws s3api head-bucket --bucket "$STATIC_BUCKET" >/dev/null 2>&1; then
    print_status "Syncing static assets to S3 bucket: $STATIC_BUCKET"
    aws s3 sync "$STATIC_DIR" "s3://$STATIC_BUCKET/static" \
        --delete \
        --cache-control "public,max-age=31536000,immutable" \
        --region $AWS_REGION
else
    print_warning "Static assets bucket not found: $STATIC_BUCKET. Skipping S3 sync."
fi

# Get ALB DNS name
ALB_DNS=$(aws elbv2 describe-load-balancers --names hospital-management-system-alb --region $AWS_REGION --query 'LoadBalancers[0].DNSName' --output text 2>/dev/null || echo "N/A")

# Get CloudFront distribution ID (if deployed)
CLOUDFRONT_ID=$(aws cloudfront list-distributions --query "DistributionList.Items[?contains(Comment, '${ECR_REPO_NAME}')].Id | [0]" --output text 2>/dev/null || echo "N/A")

if [ "$CLOUDFRONT_ID" != "N/A" ] && [ "$CLOUDFRONT_ID" != "None" ] && [ -n "$CLOUDFRONT_ID" ]; then
    print_status "Invalidating CloudFront cache for distribution: $CLOUDFRONT_ID"
    ./scripts/invalidate-cloudfront.sh "$CLOUDFRONT_ID" "/*"
fi

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Deployment completed successfully!${NC}"
echo -e "${GREEN}========================================${NC}"
echo -e "Image: $ECR_REPO_URL:$IMAGE_TAG"
echo -e "Cluster: $CLUSTER_NAME"
echo -e "Service: $SERVICE_NAME"
if [ "$ALB_DNS" != "N/A" ]; then
    echo -e "Application URL: http://$ALB_DNS"
fi
if [ "$CLOUDFRONT_ID" != "N/A" ] && [ "$CLOUDFRONT_ID" != "None" ] && [ -n "$CLOUDFRONT_ID" ]; then
    echo -e "CloudFront Distribution ID: $CLOUDFRONT_ID"
    echo -e "To invalidate cache, run: ./scripts/invalidate-cloudfront.sh $CLOUDFRONT_ID"
fi
echo -e "${GREEN}========================================${NC}"
