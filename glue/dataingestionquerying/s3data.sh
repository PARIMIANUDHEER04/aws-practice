#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/deploy.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../.env.aws"

BUCKET_NAME="my-glue-datalake-demo-$(date +%s)"
REGION="us-east-1"
FILE_URL="https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
FILE_NAME="titanic.csv"
FOLDER_NAME="raw-customers" # You can keep this or change it to raw-data

echo "=========================================="
echo "Step 1: Downloading large sample dataset"
echo "=========================================="
curl -L "$FILE_URL" -o "$FILE_NAME"
echo "Downloaded $FILE_NAME successfully ($(wc -l < $FILE_NAME) lines)."

echo ""
echo "=========================================="
echo "Step 2: Creating S3 Bucket ($BUCKET_NAME)"
echo "=========================================="
if [ "$REGION" = "us-east-1" ]; then
    aws s3api create-bucket --bucket "$BUCKET_NAME" --region "$REGION"
else
    aws s3api create-bucket --bucket "$BUCKET_NAME" --region "$REGION" --create-bucket-configuration LocationConstraint="$REGION"
fi
echo "S3 bucket created successfully."

echo ""
echo "=========================================="
echo "Step 3: Uploading dataset to S3"
echo "=========================================="
aws s3 cp "$FILE_NAME" "s3://$BUCKET_NAME/$FOLDER_NAME/"
echo "File uploaded to: s3://$BUCKET_NAME/$FOLDER_NAME/$FILE_NAME"

echo ""
echo "=========================================="
echo "🎉 Setup Complete!"
echo "=========================================="
echo "Copy this S3 path for your Glue Crawler in Step 3:"
echo "👉 s3://$BUCKET_NAME/$FOLDER_NAME/"