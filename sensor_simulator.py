"""Simulate three Rideau Canal sensors; no real safety measurements."""
import json
import os
import random
import time
from datetime import datetime, timezone
from dotenv import load_dotenv
from azure.iot.device import IoTHubDeviceClient, Message

load_dotenv()
LOCATIONS = {
    "Dow's Lake": ("DOWS_LAKE_CONNECTION_STRING", 34, -5),
    "Fifth Avenue": ("FIFTH_AVENUE_CONNECTION_STRING", 27, -1),
    "NAC": ("NAC_CONNECTION_STRING", 22, 1),
}

def reading(location, ice, surface):
    return {
        "location": location,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThickness": round(ice + random.uniform(-1, 1), 2),
        "surfaceTemperature": round(surface + random.uniform(-0.5, 0.5), 2),
        "snowAccumulation": round(random.uniform(0, 5), 2),
        "externalTemperature": round(surface - 3 + random.uniform(-1, 1), 2),
    }

def main():
    clients = {}
    try:
        for location, (key, _, _) in LOCATIONS.items():
            connection = os.environ.get(key)
            if not connection:
                raise RuntimeError(f"Missing environment variable: {key}")
            clients[location] = IoTHubDeviceClient.create_from_connection_string(connection)
            clients[location].connect()
        while True:
            started = time.monotonic()
            for location, (_, ice, surface) in LOCATIONS.items():
                data = reading(location, ice, surface)
                payload = Message(json.dumps(data))
                payload.content_type = "application/json"
                payload.content_encoding = "utf-8"
                clients[location].send_message(payload)
                print(json.dumps(data), flush=True)
            time.sleep(max(0, 10 - (time.monotonic() - started)))
    except KeyboardInterrupt:
        print("Simulation stopped.")
    finally:
        for client in clients.values():
            client.shutdown()

if __name__ == "__main__":
    main()
