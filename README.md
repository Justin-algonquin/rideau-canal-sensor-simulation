# Rideau Canal sensor simulator

Three Python clients send simulated measurements for Dow's Lake, Fifth Avenue and NAC to Azure IoT Hub. Each station sends one JSON message approximately every ten seconds.

## Setup and usage

1. Install Python 3 and register three IoT Hub devices, one for each station.
2. From this repository, create a virtual environment with `python -m venv .venv`, activate it and run `python -m pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`. Set `DOWS_LAKE_CONNECTION_STRING`, `FIFTH_AVENUE_CONNECTION_STRING` and `NAC_CONNECTION_STRING` locally using the corresponding devices' credentials. Keep the file private.
4. Run `python sensor_simulator.py`. The terminal prints each message after sending it. Press Ctrl+C to disconnect.

## Message format

Example generated from the field definitions (illustrative values):

```json
{"location":"Fifth Avenue","timestamp":"2026-12-12T15:00:00+00:00","iceThickness":27.1,"surfaceTemperature":-1.2,"snowAccumulation":2.4,"externalTemperature":-4.3}
```

The location and UTC timestamp are strings. Ice thickness and snow accumulation are numeric centimetres. Both temperatures are numeric degrees Celsius. In `sensor_simulator.py`, `LOCATIONS` defines the device variable and baseline conditions per site, `reading()` generates the payload, and `main()` connects the clients, sends messages and closes connections on exit.

## Troubleshooting

For a missing environment variable, check its exact name and restart the process after editing the local environment. If connection fails, confirm the matching device is enabled and its credential is current. If the dashboard is empty, check IoT Hub telemetry first, then allow a full five-minute aggregation window to close.

ChatGPT drafted this guide from the simulator source.
