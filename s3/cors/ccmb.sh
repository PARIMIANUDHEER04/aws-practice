#!/usr/bin/env bash


SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

source "$SCRIPT_DIR/../../.env.aws"


#aws s3 mb s3://new-bucket-12312321

aws s3api put-public-access-block \
    --bucket new-bucket-12312321 \
    --public-access-block-configuration "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=false,RestrictPublicBuckets=false"

aws s3api put-bucket-policy --bucket new-bucket-12312321 --policy file://policy.json

aws s3api put-bucket-website \
    --bucket new-bucket-12312321 \
    --website-configuration '{"IndexDocument": {"Suffix": "index.html"}, "ErrorDocument": {"Key": "error.html"}}'

aws s3 cp index.html s3://new-bucket-12312321/

#http://new-bucket-12312321.s3-website.ap-south-1.amazonaws.com


#create new bucket

#aws s3 mb s3://cors-bucket-12312321

aws s3api put-public-access-block \
    --bucket cors-bucket-12312321 \
    --public-access-block-configuration "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=false,RestrictPublicBuckets=false"

aws s3api put-bucket-policy --bucket cors-bucket-12312321 --policy file://policy2.json

aws s3api put-bucket-website \
    --bucket cors-bucket-12312321 \
    --website-configuration '{"IndexDocument": {"Suffix": "index.html"}, "ErrorDocument": {"Key": "error.html"}}'

aws s3 cp hello.js s3://cors-bucket-12312321/

#% curl -X POST https://z2if6azi4g.execute-api.ap-south-1.amazonaws.com/prod/hello \-H "Content-Type: application/json"  