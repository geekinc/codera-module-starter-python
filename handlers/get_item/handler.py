import json
import os
from datetime import datetime, timezone

TABLE_NAME = os.environ.get("ITEMS_TABLE_NAME", "items")

CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,Authorization",
    "Content-Type": "application/json",
}


def handler(event, context):
    try:
        path_params = event.get("pathParameters") or {}
        item_id = path_params.get("itemId")

        if not item_id:
            return {
                "statusCode": 400,
                "headers": CORS_HEADERS,
                "body": json.dumps({"error": "Missing itemId parameter"}),
            }

        # TODO: Replace with actual DynamoDB get
        item = {
            "id": item_id,
            "name": "Sample Item",
            "createdAt": datetime.now(timezone.utc).isoformat(),
        }

        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": json.dumps({"item": item, "table": TABLE_NAME}),
        }
    except Exception:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": "Internal server error"}),
        }
