terraform {
  required_version = ">= 1.7.0"
  
  backend "s3" {
    # These values would be defined in the backend configuration
    # bucket         = "terraform-state-bucket"
    # key            = "dev/terraform.tfstate"
    # region         = "us-east-1"
    # dynamodb_table = "terraform-locks"
  }
  
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.25"
    }
  }
}

provider "aws" {
  region = var.aws_region
  
  default_tags {
    tags = {
      Environment = var.environment
      Project     = "data-extraction"
      ManagedBy   = "terraform"
    }
  }
}
