import json
import os

payload = json.loads(os.environ.get("TOOL_INPUT", "{}"))
print(json.dumps(payload))
