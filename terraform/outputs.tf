output "ecr_repository_url" {
  description = "Push and pull images using this ECR repository URL."
  value       = aws_ecr_repository.platform.repository_url
}

output "aws_region" {
  description = "AWS region containing the ECR repository."
  value       = var.aws_region
}
