def control_water_pump(soil_moisture):
    """Control the water pump based on soil moisture value."""
    if soil_moisture < 20:
        print("Soil moisture is low. Water pump ON 💧")
        return {"water_pump": "ON"}
    else:
        print("Soil moisture is sufficient. Water pump OFF")
        return {"water_pump": "OFF"}
