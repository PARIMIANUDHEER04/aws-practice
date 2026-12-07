
#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/deploy.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../.env.aws"

echo "📥 2. Polling SQS for the Task Token..."
MESSAGE=$(aws sqs receive-message \
    --queue-url "$QUEUE_URL" \
    --max-number-of-messages 1 \
    --wait-time-seconds 5 \
    --region "$REGION")

# Extract the task token safely using jq
TASK_TOKEN=$(echo "$MESSAGE" | jq -r '.Messages[0].Body | fromjson | .TaskToken // empty')

if [ -z "$TASK_TOKEN" ] || [ "$TASK_TOKEN" == "null" ]; then
    echo "❌ Error: Could not retrieve Task Token from SQS."
    exit 1
fi