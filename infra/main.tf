module "backend" {
  source       = "./modules/backend"
  cors_origins = ["https://${var.domain_name}"]
}

module "frontend" {
  source      = "./modules/frontend"
  domain_name = var.domain_name
}
