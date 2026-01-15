import json
import time
from jsonschema import validate

# Define a strict schema for industrial data
SCHEMA = {
    "type": "object",
    "properties": {
        "timestamp": {"type": "integer"},
        "device_id": {"type": "string"},
        "metrics": {
            "type": "object",
            "properties": {
                "temperature": {"type": "number"},
                "pressure": {"type": "number"}
            }
        }
    },
    "required": ["timestamp", "device_id", "metrics"]
}

def create_payload(device_id, temp, press):
    payload = {
        "timestamp": int(time.time() * 1000),
        "device_id": device_id,
        "metrics": {
            "temperature": temp,
            "pressure": press
        }
    }
    # Validate against schema
    validate(instance=payload, schema=SCHEMA)
    return json.dumps(payload)

if __name__ == "__main__":
    msg = create_payload("CNC_01", 24.5, 101.3)
    print(f"JSON Payload: {msg}")
    print(f"Size: {len(msg)} bytes")
