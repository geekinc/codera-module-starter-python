# Codera Custom Module Starter — Python

A starter template for building custom backend modules on the Codera platform using Python.

## Quick Start

1. Create a new module from this template in the Codera dashboard
2. Clone your new repository
3. Install dependencies: `pip install -r requirements.txt`
4. Push changes to trigger a build on Codera

## Project Structure

```
handlers/
  list_items/handler.py    — GET /items
  create_item/handler.py   — POST /items
  get_item/handler.py      — GET /items/{itemId}
codera-module.yaml         — Module manifest (endpoints, config, resources)
requirements.txt           — Python dependencies
```

## Handler Pattern

Each handler exports a function that receives an API Gateway event and context:

```python
import json

def handler(event, context):
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"message": "Hello"}),
    }
```

## Manifest Reference

The `codera-module.yaml` file defines your module's endpoints, configuration, and resources. See the [Codera documentation](https://docs.codera.io/custom-modules/manifest) for the full specification.

## License

MIT
