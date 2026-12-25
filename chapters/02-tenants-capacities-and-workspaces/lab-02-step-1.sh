curl -X POST https://api.fabric.microsoft.com/v1/workspaces \
  -H "Authorization: Bearer $FABRIC_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"displayName": "Harborline-Test", "capacityId": "<your-capacity-id>"}'
