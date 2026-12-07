terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws"
            version = "3.30.0"
        }
    }
}

resource "aws_s3_bucket" "my_first_bucket" {
  bucket = "my-temp-always" 
}