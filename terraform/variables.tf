variable "aws_region" {
  description = "AWS region for the container registry."
  type        = string
  default     = "us-east-1"
}

variable "ecr_repository_name" {
  description = "Name of the ECR repository."
  type        = string
  default     = "semiconductor-devsecops"
}

variable "environment" {
  description = "Environment tag applied to provisioned resources."
  type        = string
  default     = "dev"
}
