terraform {
  backend "s3" {
    bucket         = "cloud-resume-tf-state-movbey"
    key            = "cloud-resume/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-state-locks"
    encrypt        = true
  }
}
