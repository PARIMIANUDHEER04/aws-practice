#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/deploy.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../../.env.aws"


aws cloudwatch put-metric-data \
    --namespace "AppMetrics" \
    --metric-data MetricName=Latency,Value=600,Unit=Milliseconds MetricName=RequestCount,Value=150,Unit=Count