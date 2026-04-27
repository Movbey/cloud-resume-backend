variable "aws_region" {
  default = "us-east-1"
}

variable "state_bucket_name" {
  default = "cloud-resume-tf-state-movbey"
}

variable "lock_table_name" {
  default = "terraform-state-locks"
}

variable "github_username" {
  default = "Movbey"
}
