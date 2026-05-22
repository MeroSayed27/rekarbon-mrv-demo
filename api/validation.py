from api.schemas import SensorPayload

class KillLogicEngine:
    """
    Checks the physical boundaries of the sensor data.
    If a reading is impossible, it flags a KILL logic trigger.
    """
    @staticmethod
    def evaluate_reading(payload: SensorPayload) -> tuple[bool, str]:
        # CO2 Boundary Check (0 to 5000 PPM)
        if payload.co2 < 0 or payload.co2 > 5000:
            return False, "invalid CO2 reading: value out of physical boundary"
            
        # Temperature Boundary Check (-20C to 80C)
        if payload.temperature < -20 or payload.temperature > 80:
            return False, "invalid temperature reading: value out of thermal boundary"
            
        return True, "passed"