variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Deployment environment name"
  type        = string
  default     = "dev"
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "availability_zones" {
  description = "List of availability zones to use"
  type        = list(string)
  default     = ["us-east-1a", "us-east-1b"]
}

variable "ecs_instance_type" {
  description = "EC2 instance type for ECS"
  type        = string
  default     = "t3.medium"
}

variable "db_instance_class" {
  description = "RDS instance class"
  type        = string
  default     = "db.t3.medium"
}

variable "db_storage" {
  description = "RDS allocated storage in GB"
  type        = number
  default     = 20
}

variable "opensearch_instance_type" {
  description = "OpenSearch instance type"
  type        = string
  default     = "t3.small.search"
}

variable "services" {
  description = "Service configuration"
  type = map(object({
    container_port  = number
    host_port       = number
    cpu             = number
    memory          = number
    desired_count   = number
    max_count       = number
    min_count       = number
    auto_scaling    = bool
    path_patterns   = list(string)
    health_check_path = string
  }))
  default = {
    "extraction" = {
      container_port   = 8000
      host_port        = 8000
      cpu              = 256
      memory           = 512
      desired_count    = 2
      max_count        = 4
      min_count        = 1
      auto_scaling     = true
      path_patterns    = ["/api/v1/extractions*", "/health"]
      health_check_path = "/health"
    },
    "transformation" = {
      container_port   = 8001
      host_port        = 8001
      cpu              = 1024
      memory           = 2048
      desired_count    = 2
      max_count        = 6
      min_count        = 1
      auto_scaling     = true
      path_patterns    = ["/api/v1/transformations*", "/health"]
      health_check_path = "/health"
    },
    "storage" = {
      container_port   = 8002
      host_port        = 8002
      cpu              = 512
      memory           = 1024
      desired_count    = 2
      max_count        = 4
      min_count        = 1
      auto_scaling     = true
      path_patterns    = ["/api/v1/data*", "/health"]
      health_check_path = "/health"
    },
    "workflow" = {
      container_port   = 8003
      host_port        = 8003
      cpu              = 512
      memory           = 1024
      desired_count    = 1
      max_count        = 2
      min_count        = 1
      auto_scaling     = false
      path_patterns    = ["/api/v1/workflows*", "/api/v1/jobs*", "/health"]
      health_check_path = "/health"
    },
    "configuration" = {
      container_port   = 8004
      host_port        = 8004
      cpu              = 256
      memory           = 512
      desired_count    = 1
      max_count        = 2
      min_count        = 1
      auto_scaling     = false
      path_patterns    = ["/api/v1/configs*", "/health"]
      health_check_path = "/health"
    },
    "search" = {
      container_port   = 8005
      host_port        = 8005
      cpu              = 512
      memory           = 1024
      desired_count    = 2
      max_count        = 4
      min_count        = 1
      auto_scaling     = true
      path_patterns    = ["/api/v1/search*", "/health"]
      health_check_path = "/health"
    }
  }
}
