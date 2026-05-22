from pydantic import BaseModel, Field

class SensorPayload(BaseModel):
    """
    A simple data blueprint. It makes sure the incoming data 
    has a site, a sensor ID, temperature, and CO2.
    """
    site_id: str = Field(..., example="MADAGASCAR-SITE-A")
    sensor_id: str = Field(..., example="NODE-RPI5-042")
    temperature: float = Field(..., example=24.5)
    co2: float = Field(..., example=415.0)