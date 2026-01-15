# MQTT Payload Toolkit 📦

Standardizing IIoT communication with JSON and Sparkplug B.

## What is this?
This toolkit provides examples of how to structure MQTT messages for industrial environments. We compare two main approaches:
1.  **JSON**: Human-readable, flexible, but verbose.
2.  **Sparkplug B (Protobuf)**: Binary-efficient, state-aware, and standardized by the Eclipse Foundation.

## Installation
```bash
pip install eclipse-tahu paho-mqtt jsonschema
```

## Running Examples
- **JSON demo**: `python scripts/json_payload_demo.py`
- **Sparkplug B demo**: `python scripts/sparkplug_b_demo.py`
