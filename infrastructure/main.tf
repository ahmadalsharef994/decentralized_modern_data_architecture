module "vpc" {
  source = "./modules/vpc"

  vpc_name       = "data-extraction-${var.environment}"
  vpc_cidr       = var.vpc_cidr
  az_count       = length(var.availability_zones)
  public_subnets = [for i, az in var.availability_zones : cidrsubnet(var.vpc_cidr, 8, i)]
  private_subnets = [for i, az in var.availability_zones : cidrsubnet(var.vpc_cidr, 8, i + length(var.availability_zones))]
  environment    = var.environment
}

module "ecs" {
  source = "./modules/ecs"

  cluster_name   = "data-extraction-${var.environment}"
  vpc_id         = module.vpc.vpc_id
  instance_type  = var.ecs_instance_type
  subnet_ids     = module.vpc.private_subnet_ids
  environment    = var.environment
}

module "s3" {
  source = "./modules/s3"

  environment = var.environment
}

module "rds" {
  source = "./modules/rds"

  identifier          = "data-extraction-${var.environment}"
  allocated_storage   = var.db_storage
  storage_type        = "gp3"
  engine              = "postgres"
  engine_version      = "15.5"
  instance_class      = var.db_instance_class
  db_name             = "extraction"
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = module.vpc.private_subnet_ids
  environment         = var.environment
}

module "opensearch" {
  source = "./modules/opensearch"

  domain_name         = "data-extraction-${var.environment}"
  instance_type       = var.opensearch_instance_type
  instance_count      = 1
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = [module.vpc.private_subnet_ids[0]]
  environment         = var.environment
}

module "eventbridge" {
  source = "./modules/eventbridge"

  environment = var.environment
}

# Create service modules for each microservice
module "extraction_service" {
  source = "./modules/service"

  service_name        = "extraction"
  cluster_id          = module.ecs.cluster_id
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = module.vpc.private_subnet_ids
  alb_subnet_ids      = module.vpc.public_subnet_ids
  container_port      = var.services["extraction"].container_port
  host_port           = var.services["extraction"].host_port
  cpu                 = var.services["extraction"].cpu
  memory              = var.services["extraction"].memory
  desired_count       = var.services["extraction"].desired_count
  max_count           = var.services["extraction"].max_count
  min_count           = var.services["extraction"].min_count
  auto_scaling        = var.services["extraction"].auto_scaling
  path_patterns       = var.services["extraction"].path_patterns
  health_check_path   = var.services["extraction"].health_check_path
  environment         = var.environment
}

module "transformation_service" {
  source = "./modules/service"

  service_name        = "transformation"
  cluster_id          = module.ecs.cluster_id
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = module.vpc.private_subnet_ids
  alb_subnet_ids      = module.vpc.public_subnet_ids
  container_port      = var.services["transformation"].container_port
  host_port           = var.services["transformation"].host_port
  cpu                 = var.services["transformation"].cpu
  memory              = var.services["transformation"].memory
  desired_count       = var.services["transformation"].desired_count
  max_count           = var.services["transformation"].max_count
  min_count           = var.services["transformation"].min_count
  auto_scaling        = var.services["transformation"].auto_scaling
  path_patterns       = var.services["transformation"].path_patterns
  health_check_path   = var.services["transformation"].health_check_path
  environment         = var.environment
}

module "storage_service" {
  source = "./modules/service"

  service_name        = "storage"
  cluster_id          = module.ecs.cluster_id
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = module.vpc.private_subnet_ids
  alb_subnet_ids      = module.vpc.public_subnet_ids
  container_port      = var.services["storage"].container_port
  host_port           = var.services["storage"].host_port
  cpu                 = var.services["storage"].cpu
  memory              = var.services["storage"].memory
  desired_count       = var.services["storage"].desired_count
  max_count           = var.services["storage"].max_count
  min_count           = var.services["storage"].min_count
  auto_scaling        = var.services["storage"].auto_scaling
  path_patterns       = var.services["storage"].path_patterns
  health_check_path   = var.services["storage"].health_check_path
  environment         = var.environment
}

module "workflow_service" {
  source = "./modules/service"

  service_name        = "workflow"
  cluster_id          = module.ecs.cluster_id
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = module.vpc.private_subnet_ids
  alb_subnet_ids      = module.vpc.public_subnet_ids
  container_port      = var.services["workflow"].container_port
  host_port           = var.services["workflow"].host_port
  cpu                 = var.services["workflow"].cpu
  memory              = var.services["workflow"].memory
  desired_count       = var.services["workflow"].desired_count
  max_count           = var.services["workflow"].max_count
  min_count           = var.services["workflow"].min_count
  auto_scaling        = var.services["workflow"].auto_scaling
  path_patterns       = var.services["workflow"].path_patterns
  health_check_path   = var.services["workflow"].health_check_path
  environment         = var.environment
}

module "configuration_service" {
  source = "./modules/service"

  service_name        = "configuration"
  cluster_id          = module.ecs.cluster_id
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = module.vpc.private_subnet_ids
  alb_subnet_ids      = module.vpc.public_subnet_ids
  container_port      = var.services["configuration"].container_port
  host_port           = var.services["configuration"].host_port
  cpu                 = var.services["configuration"].cpu
  memory              = var.services["configuration"].memory
  desired_count       = var.services["configuration"].desired_count
  max_count           = var.services["configuration"].max_count
  min_count           = var.services["configuration"].min_count
  auto_scaling        = var.services["configuration"].auto_scaling
  path_patterns       = var.services["configuration"].path_patterns
  health_check_path   = var.services["configuration"].health_check_path
  environment         = var.environment
}

module "search_service" {
  source = "./modules/service"

  service_name        = "search"
  cluster_id          = module.ecs.cluster_id
  vpc_id              = module.vpc.vpc_id
  subnet_ids          = module.vpc.private_subnet_ids
  alb_subnet_ids      = module.vpc.public_subnet_ids
  container_port      = var.services["search"].container_port
  host_port           = var.services["search"].host_port
  cpu                 = var.services["search"].cpu
  memory              = var.services["search"].memory
  desired_count       = var.services["search"].desired_count
  max_count           = var.services["search"].max_count
  min_count           = var.services["search"].min_count
  auto_scaling        = var.services["search"].auto_scaling
  path_patterns       = var.services["search"].path_patterns
  health_check_path   = var.services["search"].health_check_path
  environment         = var.environment
}
