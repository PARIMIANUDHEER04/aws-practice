
#!/usr/bin/env bash
echo "Deploy via CFN"

# Get the directory of the current script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Print the paths
echo "Script directory: $SCRIPT_DIR"
echo "Template path:    $SCRIPT_DIR/deploy.yaml"

# Load AWS environment variables
source "$SCRIPT_DIR/../../.env.aws"


aws stepfunctions send-task-success \
    --task-token "AQCAAAAAKgAAAAMAAAAAAAAAARvSJ0eMqC7EJAxscVWJOhwlSOgV2a/aBeMdYeCj+qNk+tC8OxsLEDUy6DRp91qLj+qE10WXD3Qs5cP++JbvbTjyrrU1XB18oBdN/X2UP4U=tHqCxpDv6hs/sZatWrSDv7LvJqdsZZR6O8ggL2SibXCLQA2kIYcu0JdCAEykcnRSWtUmlF6/PtMSnQPYBmjrOe6nkijSVSSMU5UiOusYaoNLUIOM7QtwQYN+eDjWyIgd37tZOoF+yMEamd0MoNvorVydld2Y7n4fDuUvTkOPFM/XGpwT/XE+JTX6pjTlyJfo7RTZmCFEojYi+65OORYXq0WcZZydk2VnE0K/z1857a+5HJoeIyZ9LndwOUlNz410uXVELgv0NeaP857YjbDYVpxqCf+QKLLP0I9Zm5mcAiDfrQuQtUHtGl7qVlSHxykzvTtrU5AbIKp2MoMEGZhNEk0EydutiS3ea9nhsRb4Dj/ewfJENmI24DutRzV9DNonzthaq2mOgK5/PZWNtOvFCkxIOLvy4DCV+G5e2JN3zyTr5HfOf6G95dJPwUIPrPgScGj2qRr2dPnUBBDRS7bzur8EMU/sTY5dEMFF+MqR4GhjM2hec0vh0B7OAHM43mW4vJc43/vuszDkbnbDsNiB" \
    --task-output '{"status": "APPROVED", "manager": "Alice"}' \
    --region ap-south-1