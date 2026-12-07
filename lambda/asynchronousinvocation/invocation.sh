#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/deploy.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../.env.aws"


aws lambda invoke \
  --function-name dva-async-worker \
  --invocation-type Event \
  --cli-binary-format raw-in-base64-out \
  --payload '{"fail": true}' \
  response.json