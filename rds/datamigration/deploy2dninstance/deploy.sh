#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/deploy.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../../.env.aws"

# Deploy the CloudFormation template
aws cloudformation deploy \
  --template-file "$SCRIPT_DIR/deploy.yaml" \
  --stack-name newStack \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides AclUsername=sessionuser AclPassword='Str0ngPassw0rd!2026'