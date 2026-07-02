#!/bin/bash

# CloudFront Cache Invalidation Script
# Invalidates CloudFront cache after deployment

set -e

DISTRIBUTION_ID=$1
PATHS=${2:-"/*"}

if [ -z "$DISTRIBUTION_ID" ]; then
    echo "Usage: $0 <distribution-id>"
    echo "Distribution ID can be obtained from Terraform outputs"
    exit 1
fi

echo "Creating CloudFront invalidation for distribution: $DISTRIBUTION_ID"

# Create invalidation for all paths
INVALIDATION_ID=$(aws cloudfront create-invalidation \
    --distribution-id $DISTRIBUTION_ID \
    --paths "$PATHS" \
    --query 'Invalidation.Id' \
    --output text)

echo "Invalidation created: $INVALIDATION_ID"
echo "Invalidation ID: $INVALIDATION_ID"

# Wait for invalidation to complete
echo "Waiting for invalidation to complete..."
aws cloudfront wait invalidation-completed \
    --distribution-id $DISTRIBUTION_ID \
    --id $INVALIDATION_ID

echo "Invalidation completed successfully!"
