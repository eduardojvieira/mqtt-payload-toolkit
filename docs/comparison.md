# JSON vs Sparkplug B: Which to pick?

| Feature | JSON | Sparkplug B |
| :--- | :--- | :--- |
| **Readability** | High (Human) | Low (Binary) |
| **Efficiency** | Low (Verbose) | High (Protobuf) |
| **State Management** | None (Manual) | Native (Death/Birth) |
| **Standardization** | Ad-hoc | Industrial Standard |
| **Interoperability** | Universal | SCADA Focused (Ignition, etc) |

## The "Death" Problem
In standard MQTT, if a device disconnects, the broker knows but the SCADA might not know *what* data points are now stale. Sparkplug B solves this with mandatory **NBIRTH** (New Birth) and **NDEATH** (Last Will) messages that synchronize the entire tag list of the device.
