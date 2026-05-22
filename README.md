# REKARBON MRV Infrastructure Demo

FastAPI-based environmental sensor ingestion and validation infrastructure inspired by MRV (Measurement, Reporting & Verification) architectures.

## Features

- Sensor ingestion pipeline
- Validation & KILL logic
- Accepted / rejected certification flow
- Anomaly detection
- Audit-style timestamped records
- FastAPI Swagger documentation

## Stack

- Python
- FastAPI
- Uvicorn

## Example Sensor Payload

```json
{
  "site_id": "egypt_cairo_01",
  "sensor_id": "sensor_a7",
  "temperature": 25,
  "co2": 450
}