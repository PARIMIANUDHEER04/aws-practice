#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/cft_withdlq.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../.env.aws"



aws cloudformation delete-stack --stack-name newStack

