import json
import time
from Sensor_Simulator import simulate_sensor_data
from mqtt_client import MQTTClient
from actuator_Control import control_water_pump

# Step 1: Set ThingsBoard details
THINGSBOARD_HOST = 'demo.thingsboard.io' 
ACCESS_TOKEN = 's91dk6lahoh1bupltqxm'  

# Step 2: Create an MQTT client instance
mqtt_client = MQTTClient(THINGSBOARD_HOST, ACCESS_TOKEN)

# Step 3: Connect to ThingsBoard
mqtt_client.connect()

try:
    while True:
        # Step 4: Simulate sensor data
        sensor_data = simulate_sensor_data()
        print(f"Sensor Data: {sensor_data}")
        
        # Step 5: Publish sensor data to ThingsBoard
        mqtt_client.publish_telemetry(json.dumps(sensor_data))
        
        # Step 6: Control the water pump based on soil moisture level
        actuator_state = control_water_pump(sensor_data['soil_moisture'])
        
        # Step 7: Publish actuator state to ThingsBoard
        mqtt_client.publish_attributes(json.dumps(actuator_state))
        
        # Wait for 5 seconds before sending the next batch of data
        time.sleep(5)
except KeyboardInterrupt:
    print("Stopped by user")
    mqtt_client.disconnect()
