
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
    --task-token "AQBsAAAAKgAAAAMAAAAAAAAAAV/pfDhDzCB1TgHJeSux+2BUGR74ibrZKmR8ctXwFwIP1619fIe/sVjAd+dO5Evmzz529LMhjBKpgyLH6fME3aE=KQhrPOYARrSTJkM73L1lTXmdrK2Zz2dcZGf2B9IiPmXvYMVN27GOCGQoMaXtum4kROnuKj1tzyzStlfbpdOjxGdwj/pefE/Wui1sDYcM5O4mbfIfS72Dr7p41iNWnlo7j8kW062o/WWtG4zSgh5EBxTRi/i29b9sJXfBRayagK4CU+14LIduOrZqFqHMAIGPdIm5qRUbMcPNRb5qOmuqAdL9GUJWAsfLu4mrXzwG2nTMvI9AayTKosUeax1qgAfWAYAv3dgKWX+h1MLMXkwr3BmSMhEdO7/dCPhRmT8r3RRL1+cxzL5sru2NiNn+cd9c0Z18EpprFS0wFNF5ysEmILI9gOk7onrT0Cyb3NTkd4mPghlDWaEj9dZH9JEk3/2oFtzVoIyyNJxPHgMrAa4iNWxzgFZvqAm77LL92tPMMo+oMNKYX+hARVV/KWLTy2c68l35xvtUPfUXdKNnKl0alQE6nFX19hos8r31ilgh8PmNb5a8ZQvmO/rxM+9pXAIjUJbe+qThFhzdW24HFMuU" \
    --task-output '{"status": "APPROVED", "manager": "Alice"}' \
    --region ap-south-1