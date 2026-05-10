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
        # TODO: Replace with actual DynamoDB query
        items = [
            {"id": "1", "name": "Sample Item", "createdAt": datetime.now(timezone.utc).isoformat()},
            {"id": "2", "name": "Another Item", "createdAt": datetime.now(timezone.utc).isoformat()},
        ]

        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": json.dumps({"items": items, "table": TABLE_NAME}),
        }
    except Exception:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": "Internal server error"}),
        }
