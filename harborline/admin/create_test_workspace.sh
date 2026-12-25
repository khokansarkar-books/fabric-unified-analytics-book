#!/usr/bin/env bash
# Create Harborline-Test with the Fabric REST API (Lab 2 step 1).
# Set FABRIC_TOKEN first, and replace <your-capacity-id>.
set -euo pipefail

curl -X POST https://api.fabric.microsoft.com/v1/workspaces \
  -H "Authorization: Bearer $FABRIC_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"displayName": "Harborline-Test", "capacityId": "<your-capacity-id>"}'
