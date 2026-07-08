# Outputs for Hospital Management System AWS deployment

output "vpc_id" {
  description = "VPC ID"
  value       = aws_vpc.hospital_vpc.id
}

output "public_subnet_ids" {
  description = "Public subnet IDs"
  value       = aws_subnet.public_subnets[*].id
}

output "private_subnet_ids" {
  description = "Private subnet IDs"
  value       = aws_subnet.private_subnets[*].id
}

output "alb_dns_name" {
  description = "Application Load Balancer DNS name"
  value       = aws_lb.hospital_alb.dns_name
}

output "alb_zone_id" {
  description = "Application Load Balancer zone ID"
  value       = aws_lb.hospital_alb.zone_id
}

output "rds_cluster_endpoint" {
  description = "RDS instance endpoint"
  value       = aws_db_instance.hospital_db.endpoint
}

output "rds_cluster_reader_endpoint" {
  description = "RDS instance endpoint (same as primary for single instance)"
  value       = aws_db_instance.hospital_db.endpoint
}

output "ecs_cluster_id" {
  description = "ECS cluster ID"
  value       = aws_ecs_cluster.hospital_cluster.id
}

output "ecs_service_name" {
  description = "ECS service name"
  value       = aws_ecs_service.hospital_service.name
}

output "ecr_repository_url" {
  description = "ECR repository URL"
  value       = data.aws_ecr_repository.hospital_ecr.repository_url
}

output "cloudwatch_log_group_name" {
  description = "CloudWatch log group name"
  value       = aws_cloudwatch_log_group.hospital_logs.name
}

output "security_group_web_id" {
  description = "ECS task security group ID"
  value       = aws_security_group.web_sg.id
}

output "security_group_alb_id" {
  description = "Application Load Balancer security group ID"
  value       = aws_security_group.alb_sg.id
}

output "security_group_database_id" {
  description = "Database security group ID"
  value       = aws_security_group.database_sg.id
}

# Commented out - CloudFront resources disabled
# output "cloudfront_distribution_id" {
#   description = "CloudFront distribution ID"
#   value       = aws_cloudfront_distribution.hospital_cdn.id
# }
#
# output "cloudfront_domain_name" {
#   description = "CloudFront distribution domain name"
#   value       = aws_cloudfront_distribution.hospital_cdn.domain_name
# }

output "s3_bucket_name" {
  description = "S3 bucket name for static assets"
  value       = aws_s3_bucket.static_assets.id
}

# Commented out - Route 53 resources disabled
# output "route53_zone_id" {
#   description = "Route 53 hosted zone ID"
#   value       = aws_route53_zone.hospital_zone.id
# }

# Commented out - WAF resources disabled
# output "waf_web_acl_arn" {
#   description = "WAF Web ACL ARN"
#   value       = aws_wafv2_web_acl.hospital_waf.arn
# }

output "jenkins_url" {
  description = "Jenkins URL when the AWS Jenkins server is enabled"
  value       = var.enable_jenkins_server ? "http://${aws_instance.jenkins[0].public_dns}:8080" : null
}

output "jenkins_instance_id" {
  description = "Jenkins EC2 instance ID for AWS Systems Manager access"
  value       = var.enable_jenkins_server ? aws_instance.jenkins[0].id : null
}

output "jenkins_admin_secret_name" {
  description = "AWS Secrets Manager secret containing the Jenkins admin password"
  value       = var.enable_jenkins_server ? aws_secretsmanager_secret.jenkins_admin_password[0].name : null
}

output "kms_key_arn" {
  description = "KMS key ARN used for application encryption"
  value       = aws_kms_key.hospital_key.arn
}

output "cloudtrail_name" {
  description = "CloudTrail trail name"
  value       = aws_cloudtrail.hospital_trail.name
}

output "security_logs_bucket_name" {
  description = "S3 bucket for CloudTrail and AWS Config security logs"
  value       = aws_s3_bucket.security_logs.id
}

# Commented out - GuardDuty resources disabled
# output "guardduty_detector_id" {
#   description = "GuardDuty detector ID"
#   value       = aws_guardduty_detector.hospital_guardduty.id
# }

output "aws_config_recorder_name" {
  description = "AWS Config recorder name"
  value       = aws_config_configuration_recorder.hospital_config.name
}

output "codebuild_project_name" {
  description = "AWS CodeBuild project for Docker builds"
  value       = aws_codebuild_project.docker_build.name
}

output "codepipeline_name" {
  description = "AWS CodePipeline name for the AWS-native CI/CD workflow"
  value       = aws_codepipeline.hospital_pipeline.name
}

output "pipeline_artifacts_bucket_name" {
  description = "S3 bucket for CodePipeline artifacts"
  value       = aws_s3_bucket.pipeline_artifacts.id
}

output "codecommit_clone_url_http" {
  description = "AWS CodeCommit HTTPS clone URL"
  value       = aws_codecommit_repository.hospital_repo.clone_url_http
}

output "codecommit_clone_url_ssh" {
  description = "AWS CodeCommit SSH clone URL"
  value       = aws_codecommit_repository.hospital_repo.clone_url_ssh
}
