import time
from sparkplug_b import sparkplug_b_pb2

def create_ndata_payload():
    # Create the Sparkplug B payload object
    payload = sparkplug_b_pb2.Payload()
    
    # Add timestamp
    payload.timestamp = int(time.time() * 1000)
    
    # Add metrics
    metric = payload.metrics.add()
    metric.name = "Temperature"
    metric.type = sparkplug_b_pb2.DataType.Float
    metric.float_value = 24.5
    
    metric = payload.metrics.add()
    metric.name = "Pressure"
    metric.type = sparkplug_b_pb2.DataType.Float
    metric.float_value = 101.3

    # Serialize to binary (Protobuf)
    binary_payload = payload.SerializeToString()
    return binary_payload

if __name__ == "__main__":
    binary_msg = create_ndata_payload()
    print(f"Sparkplug B Binary Data (Hex): {binary_msg.hex()}")
    print(f"Size: {len(binary_msg)} bytes")
    print("\nCompare this to the ~100 bytes of JSON!")
