#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/deploy.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../.env.aws"

# Deploy the CloudFormation template
aws cloudformation deploy \
  --region ap-south-1 \
  --stack-name saa-nlb-project2-stack \
  --template-file nlb-project2-eip-tls.yaml \
  --parameter-overrides \
    VpcId=vpc-003b8230d6d493641 \
    Subnet1Id=subnet-xxxx1 \
    Subnet2Id=subnet-xxxx2 \
    Instance1Id=i-0b441a7fd2c55848c \
    Instance2Id=i-0b0431b1c8aa24eb0 \
    AcmCertificateArn="arn:aws:acm:ap-south-1:500544879420:certificate/cf96d373-4651-44a7-9c72-f4de697857a1"