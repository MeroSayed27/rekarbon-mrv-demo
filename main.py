from fastapi import FastAPI, HTTPException, status
from datetime import datetime
from api.schemas import SensorPayload
from api.validation import KillLogicEngine

app = FastAPI(
    title="REKARBON MRV Infrastructure Demo",
    description="Environmental sensor ingestion and validation infrastructure with KILL logic simulation.",
    version="1.0"
)

# Temporary in-memory storage acting as a local edge-cache
sensor_data = []

# =========================================
# SYSTEM STATUS
# =========================================

@app.get("/", status_code=status.HTTP_200_OK)
async def home():
    return {
        "system": "REKARBON MRV Infrastructure",
        "status": "running",
        "validation_layer": "active",
        "kill_logic": True,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

# =========================================
# SENSOR INGESTION ENDPOINT
# =========================================

@app.post("/sensor", status_code=status.HTTP_201_CREATED)
async def receive_sensor_data(payload: SensorPayload):
    # Capture immutable baseline timestamp at ingestion point
    ingest_time = datetime.utcnow().isoformat() + "Z"

    # Evaluate the reading against the physical boundaries (KILL Logic)
    is_valid, reason = KillLogicEngine.evaluate_reading(payload)

    if not is_valid:
        # Stop data corruption immediately using a proper 422 HTTP response
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "status": "rejected",
                "validation": "failed",
                "kill_logic_triggered": True,
                "reason": reason
            }
        )

    # Anomaly tracking (physically possible, but indicates operational variance)
    anomaly_detected = payload.co2 > 1200

    # Build the verified sensor record
    entry = {
        "timestamp": ingest_time,
        "site_id": payload.site_id,
        "sensor_id": payload.sensor_id,
        "temperature": payload.temperature,
        "co2": payload.co2,
        "validated": True,
        "anomaly_detected": anomaly_detected
    }

    sensor_data.append(entry)

    return {
        "status": "accepted",
        "validation": "passed",
        "kill_logic_triggered": False,
        "data": entry
    }

# =========================================
# GET ALL VALIDATED READINGS
# =========================================

@app.get("/readings", status_code=status.HTTP_200_OK)
async def get_readings():
    return {
        "total_records": len(sensor_data),
        "records": sensor_data
    }