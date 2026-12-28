provider "aws" {
  region = var.aws_region
  default_tags {
    tags = {
        Project  = var.project_name
        ManageBy = "Terraform"
    }
  }
}

# 가용 가능한 모든 가용영역 조회
data "aws_availability_zones" "available" {
  state = "available"
}