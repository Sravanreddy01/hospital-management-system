#!/bin/bash

# CloudWatch Monitoring Setup Script
# Creates CloudWatch alarms and dashboards for the Hospital Management System

set -e

AWS_REGION="ap-south-1"
CLUSTER_NAME="hospital-management-system-cluster"
SERVICE_NAME="hospital-management-system-service"

echo "Setting up CloudWatch monitoring..."

# Create CloudWatch Log Group
echo "Creating CloudWatch log group..."
aws logs create-log-group \
    --log-group-name /ecs/hospital-management-system \
    --region $AWS_REGION 2>/dev/null || echo "Log group already exists"

# Create retention policy
aws logs put-retention-policy \
    --log-group-name /ecs/hospital-management-system \
    --retention-in-days 30 \
    --region $AWS_REGION

# Create alarm for high CPU usage
echo "Creating CPU utilization alarm..."
aws cloudwatch put-metric-alarm \
    --alarm-name hospital-high-cpu \
    --alarm-description "Alert when CPU utilization exceeds 80%" \
    --namespace AWS/ECS \
    --metric-name CPUUtilization \
    --dimensions Name=ServiceName,Value=$SERVICE_NAME \
    --statistic Average \
    --period 300 \
    --evaluation-periods 2 \
    --threshold 80 \
    --comparison-operator GreaterThanThreshold \
    --region $AWS_REGION

# Create alarm for high memory usage
echo "Creating memory utilization alarm..."
aws cloudwatch put-metric-alarm \
    --alarm-name hospital-high-memory \
    --alarm-description "Alert when memory utilization exceeds 80%" \
    --namespace AWS/ECS \
    --metric-name MemoryUtilization \
    --dimensions Name=ServiceName,Value=$SERVICE_NAME \
    --statistic Average \
    --period 300 \
    --evaluation-periods 2 \
    --threshold 80 \
    --comparison-operator GreaterThanThreshold \
    --region $AWS_REGION

# Create alarm for application errors
echo "Creating application error alarm..."
aws cloudwatch put-metric-alarm \
    --alarm-name hospital-application-errors \
    --alarm-description "Alert when application error rate exceeds 5%" \
    --namespace HospitalManagement \
    --metric-name ErrorRate \
    --statistic Average \
    --period 300 \
    --evaluation-periods 2 \
    --threshold 5 \
    --comparison-operator GreaterThanThreshold \
    --region $AWS_REGION

# Create alarm for response time
echo "Creating response time alarm..."
aws cloudwatch put-metric-alarm \
    --alarm-name hospital-high-response-time \
    --alarm-description "Alert when response time exceeds 2 seconds" \
    --namespace HospitalManagement \
    --metric-name ResponseTime \
    --statistic Average \
    --period 300 \
    --evaluation-periods 2 \
    --threshold 2 \
    --comparison-operator GreaterThanThreshold \
    --region $AWS_REGION

# Create alarm for database connections
echo "Creating database connection alarm..."
aws cloudwatch put-metric-alarm \
    --alarm-name hospital-db-connections \
    --alarm-description "Alert when database connections exceed 80% of max" \
    --namespace AWS/RDS \
    --metric-name DatabaseConnections \
    --dimensions Name=DBInstanceIdentifier,Value=hospital-db \
    --statistic Average \
    --period 300 \
    --evaluation-periods 2 \
    --threshold 80 \
    --comparison-operator GreaterThanThreshold \
    --region $AWS_REGION

echo "CloudWatch monitoring setup completed!"
echo "Alarms created:"
echo "  - hospital-high-cpu"
echo "  - hospital-high-memory"
echo "  - hospital-application-errors"
echo "  - hospital-high-response-time"
echo "  - hospital-db-connections"
