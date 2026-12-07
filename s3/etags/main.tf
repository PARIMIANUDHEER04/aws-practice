terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws"
            version = "5.0"
        }
    }
}

resource "aws_s3_bucket" "my_first_bucket" {
  bucket = "my-temp-always" 
}

resource "aws_s3_object" "object" {
  bucket = aws_s3_bucket.my_first_bucket.id
  key    = "myfile.txt"
  source = "newfile.txt"
  etag   = filemd5("newfile.txt")
}