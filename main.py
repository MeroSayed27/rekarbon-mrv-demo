from fastapi import FastAPI
from datetime import datetime

# =========================================
# REKARBON MRV Infrastructure Demo
# =========================================

app = FastAPI(
    title="REKARBON MRV Infrastructure Demo",
    description="Environmental sensor ingestion and validation infrastructure with KILL logic simulation.",
    version="1.0"
)

# Temporary in-memory storage
sensor_data = []

# =========================================
# SYSTEM STATUS
# =========================================

@app.get("/")
async def home():
    return {
        "system": "REKARBON MRV Infrastructure",
        "status": "running",
        "validation_layer": "active",
        "kill_logic": True,
        "timestamp": str(datetime.now())
    }

# =========================================
# SENSOR INGESTION ENDPOINT
# =========================================

@app.post("/sensor")
async def receive_sensor_data(data: dict):

    # Extract values
    site_id = data.get("site_id")
    sensor_id = data.get("sensor_id")
    temperature = data.get("temperature")
    co2 = data.get("co2")

    # =====================================
    # MISSING DATA VALIDATION
    # =====================================

    if temperature is None or co2 is None:
        return {
            "status": "rejected",
            "validation": "failed",
            "kill_logic": True,
            "reason": "missing environmental reading"
        }

    # =====================================
    # CO2 VALIDATION
    # =====================================

    if co2 < 0 or co2 > 5000:
        return {
            "status": "rejected",
            "validation": "failed",
            "kill_logic": True,
            "reason": "invalid CO2 reading"
        }

    # =====================================
    # TEMPERATURE VALIDATION
    # =====================================

    if temperature < -20 or temperature > 80:
        return {
            "status": "rejected",
            "validation": "failed",
            "kill_logic": True,
            "reason": "invalid temperature reading"
        }

    # =====================================
    # ANOMALY DETECTION
    # =====================================

    anomaly_detected = False

    if co2 > 1200:
        anomaly_detected = True

    # =====================================
    # ACCEPTED SENSOR RECORD
    # =====================================

    entry = {
        "timestamp": str(datetime.now()),
        "site_id": site_id,
        "sensor_id": sensor_id,
        "temperature": temperature,
        "co2": co2,
        "validated": True,
        "anomaly_detected": anomaly_detected
    }

    sensor_data.append(entry)

    # =====================================
    # SUCCESS RESPONSE
    # =====================================

    return {
        "status": "accepted",
        "validation": "passed",
        "kill_logic": False,
        "data": entry
    }

# =========================================
# GET ALL VALIDATED READINGS
# =========================================

@app.get("/readings")
async def get_readings():
    return {
        "total_records": len(sensor_data),
        "records": sensor_data
    }