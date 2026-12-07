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
  --template-file deploy.yaml \
  --stack-name newStack \
  --parameter-overrides NotificationEmail="anudheerparimi@gmail.com" \
  --capabilities CAPABILITY_NAMED_IAM \
  --region ap-south-1