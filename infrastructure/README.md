# AWS Infrastructure

This directory contains Terraform configurations for deploying the system's infrastructure on AWS.

## System Architecture

Our decentralized data extraction system consists of six microservices:

### Stateless Services
1. **Configuration Service** - Manages extraction configurations and settings
2. **Transformation Service** - Handles data normalization and enrichment using Apache Spark

### Stateful Services
3. **Extraction Service** - Responsible for data collection from various sources
4. **Storage Service** - Manages persistence across data warehouse and data lake patterns
5. **Workflow Service** - Coordinates job scheduling and process flows using Apache Airflow
6. **Search Service** - Provides semantic search capabilities across extracted data

## Infrastructure Components

- **VPC and Networking**
  - Multi-AZ design with public and private subnets
  - NAT gateways for outbound connectivity
  - Security groups for network access control

- **Compute (ECS on EC2)**
  - ECS clusters for container orchestration
  - Auto-scaling groups for demand management
  - Service-specific task definitions and configurations

- **Storage**
  - S3 buckets for data lake storage and configuration files
  - RDS PostgreSQL for relational data needs
  - OpenSearch for full-text and vector search

- **Integration**
  - EventBridge for service communication
  - Lambda functions for event processing
  - IAM roles and policies for secure access

## Directory Structure

- `modules/` - Reusable Terraform modules
  - `vpc/` - VPC configuration
  - `ecs/` - ECS cluster and capacity providers
  - `service/` - Microservice deployment configuration
  - `rds/` - Database configuration
  - `s3/` - S3 bucket configuration
  - `opensearch/` - OpenSearch domain configuration
  - `eventbridge/` - Event rules and targets

- `environments/` - Environment-specific configurations
  - `dev/` - Development environment
  - `staging/` - Staging environment (optional)
  - `production/` - Production environment

- `variables.tf` - Variable definitions
- `outputs.tf` - Output definitions
- `main.tf` - Main Terraform configuration
- `providers.tf` - Provider configurations

## Prerequisites

- Terraform 1.7.0+
- AWS CLI configured with appropriate credentials
- S3 bucket for Terraform state (can be created manually or via `bootstrap.sh`)

## Service Resource Allocations

| Service         | CPU   | Memory | Container Port | Auto-scaling |
|-----------------|-------|--------|---------------|-------------|
| Extraction      | 256   | 512    | 8000          | Yes         |
| Transformation  | 1024  | 2048   | 8001          | Yes         |
| Storage         | 512   | 1024   | 8002          | Yes         |
| Workflow        | 512   | 1024   | 8003          | No          |
| Configuration   | 256   | 512    | 8004          | No          |
| Search          | 512   | 1024   | 8005          | Yes         |

## Getting Started

1. Initialize Terraform:
   ```bash
   terraform init
   ```

2. Plan deployment:
   ```bash
   terraform plan -var-file=environments/dev/terraform.tfvars
   ```

3. Apply changes:
   ```bash
   terraform apply -var-file=environments/dev/terraform.tfvars
   ```

## Environments

### Development

Lower-cost configuration for development and testing:
- Smaller instance types (t3.small, t3.medium)
- Minimal autoscaling
- Shared resources where possible

### Staging

Mirrors production but at a smaller scale:
- Similar to production configuration
- Reduced capacity
- Full data isolation

### Production

Full-scale deployment:
- Redundant resources across availability zones
- Autoscaling for all services
- Enhanced security configuration
- Database backups and failover

## Adding New Services

To add a new service to the infrastructure:
1. Add service configuration to the `services` variable in `variables.tf`
2. Create a new service module in `main.tf`
3. Update networking and security group rules as needed

## Monitoring and Logging

- CloudWatch for metrics and logs
- CloudTrail for API auditing
- X-Ray for distributed tracing (optional)

## Security Considerations

- All services run in private subnets
- Public-facing services are accessed via load balancers
- IAM roles follow principle of least privilege
- Security groups restrict traffic to necessary ports only
