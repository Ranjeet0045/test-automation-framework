import paho.mqtt.client as mqtt

class MQTTClient:
    def __init__(self, host, access_token):
        self.host = host
        self.access_token = access_token
        self.client = mqtt.Client()
        self.client.username_pw_set(self.access_token)  

    def connect(self):
        """Connect to the ThingsBoard broker."""
        self.client.connect(self.host, 1883, 60)  
        print(f"Connected to ThingsBoard at {self.host}")

    def publish_telemetry(self, data):
        """Publish sensor data to the ThingsBoard telemetry topic."""
        self.client.publish('v1/devices/me/telemetry', data, qos=1)

    def publish_attributes(self, attributes):
        """Publish actuator state to the ThingsBoard attributes topic."""
        self.client.publish('v1/devices/me/attributes', attributes, qos=1)

    def disconnect(self):
        """Disconnect the MQTT client."""
        self.client.disconnect()
        print("Disconnected from ThingsBoard")
