import random

def simulate_sensor_data():
    """Simulate temperature, humidity, and soil moisture sensor readings."""
    temperature = round(random.uniform(20, 40), 2)  # 20°C to 40°C
    humidity = round(random.uniform(30, 80), 2)     # 30% to 80% humidity
    soil_moisture = round(random.uniform(10, 50), 2)  # 10% to 50% soil moisture
    return {"temperature": temperature, "humidity": humidity, "soil_moisture": soil_moisture}

if __name__ == "__main__":
    print("Sample sensor data:", simulate_sensor_data())
