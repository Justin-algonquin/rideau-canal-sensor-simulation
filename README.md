# Rideau Canal Sensor Simulation
Python simulator for CST8916. It sends synthetic telemetry for Dow's Lake, Fifth Avenue and NAC to Azure IoT Hub every ten seconds. The project uses Python, azure-iot-device and python-dotenv.

## Prerequisites and installation
Python 3, pip, virtual environment support, Azure CLI with IoT extension, a provisioned IoT Hub and three enabled device identities (`dows-lake`, `fifth-avenue`, `nac`).

```bash
git clone https://github.com/Justin-algonquin/rideau-canal-sensor-simulation.git
cd rideau-canal-sensor-simulation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
chmod 600 .env
```

## Configuration
Populate `.env` with the individual device connection strings from IoT Hub. Keep these private. The variables are `DOWS_LAKE_CONNECTION_STRING`, `FIFTH_AVENUE_CONNECTION_STRING`, `NAC_CONNECTION_STRING`. Never commit `.env`. To retrieve values, use the Azure portal device page or the Azure CLI `az iot hub device-identity connection-string show` with appropriate authorization. This implementation requires IoT Hub local authentication for the SAS-based connections.

## Usage
```bash
source .venv/bin/activate
python -u sensor_simulator.py
```
Run at least 30 minutes for testing; Ctrl+C stops the program. Expect one JSON message per location per cycle. Check IoT Hub metrics for incoming messages.

## Code structure
- `LOCATIONS`: maps each location to its environment variable and baseline ice/surface temperature.
- `reading(location, ice, surface)`: creates randomized readings with UTC timestamp and rounded values.
- `main()`: loads device connection strings, opens clients, sends JSON messages, waits for the remainder of each ten-second cycle and shuts clients down on exit.
- `requirements.txt`: Azure IoT SDK and dotenv dependencies.

## Sensor data format
| Field | JSON type | Meaning |
|---|---|---|
| location | string | Dow's Lake, Fifth Avenue or NAC |
| timestamp | string | ISO 8601 UTC event time |
| iceThickness | number | cm |
| surfaceTemperature | number | °C |
| snowAccumulation | number | cm |
| externalTemperature | number | °C |

Illustrative message (not a captured record):
```json
{"location":"Dow's Lake","timestamp":"2026-12-12T18:29:50+00:00","iceThickness":34.1,"surfaceTemperature":-5.0,"snowAccumulation":2.3,"externalTemperature":-8.1}
```

## Troubleshooting
Missing variable: check `.env` names without printing secrets. Authentication failure: verify device enabled, correct connection string and local authentication settings. Package failure: install Python venv/pip and activate the environment. No data: verify simulator output, network, IoT Hub metrics and Stream Analytics input. After a VM restart, reactivate the environment and restart the simulator.

## AI disclosure
ChatGPT drafted the simulator and documentation and provided troubleshooting guidance. Justin configured IoT Hub, device identities, environment and execution, and verified incoming data. Review and understand the code before submission.
