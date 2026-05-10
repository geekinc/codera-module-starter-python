import json
import os
import time
from datetime import datetime, timezone

TABLE_NAME = os.environ.get("ITEMS_TABLE_NAME", "items")

CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,Authorization",
    "Content-Type": "application/json",
}


def handler(event, context):
    try:
        body = json.loads(event.get("body", "{}")) if event.get("body") else {}

        # TODO: Replace with actual DynamoDB put
        item = {
            "id": hex(int(time.time()))[2:],
            **body,
            "createdAt": datetime.now(timezone.utc).isoformat(),
        }

        return {
            "statusCode": 201,
            "headers": CORS_HEADERS,
            "body": json.dumps({"item": item, "table": TABLE_NAME}),
        }
    except Exception:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": "Internal server error"}),
        }
