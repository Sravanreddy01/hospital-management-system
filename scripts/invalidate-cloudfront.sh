#!/bin/bash

# CloudFront Cache Invalidation Script
# Invalidates CloudFront cache after deployment

set -e

AWS_REGION="ap-south-1"
DISTRIBUTION_ID=$1

if [ -z "$DISTRIBUTION_ID" ]; then
    echo "Usage: $0 <distribution-id>"
    echo "Distribution ID can be obtained from Terraform outputs"
    exit 1
fi

echo "Creating CloudFront invalidation for distribution: $DISTRIBUTION_ID"

# Create invalidation for all paths
INVALIDATION_ID=$(aws cloudfront create-invalidation \
    --distribution-id $DISTRIBUTION_ID \
    --paths "/*" \
    --region $AWS_REGION \
    --query 'Invalidation.Id' \
    --output text)

echo "Invalidation created: $INVALIDATION_ID"
echo "Invalidation ID: $INVALIDATION_ID"

# Wait for invalidation to complete
echo "Waiting for invalidation to complete..."
aws cloudfront wait invalidation-completed \
    --distribution-id $DISTRIBUTION_ID \
    --id $INVALIDATION_ID \
    --region $AWS_REGION

echo "Invalidation completed successfully!"
