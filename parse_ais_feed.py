#!/usr/bin/python3

# Subscribe to AIS MQTT feed, and post stuff of interest to Home Assistant
# Andrew Elwell <Andrew.Elwell@gmail.com>, December 2025

import json
import time
import requests
import paho.mqtt.client as mqtt

mmsi_targets = [503096170, 503113360, 503081551, 503314400]
mqtt_broker = '192.168.1.4'
mqtt_topic_in  = 'ais/data'
mqtt_topic_out  = 'ais/mmsi'

topic_base = 'aisthingy'
lwt_topic = f'{topic_base}/status'

def on_connect(client, userdata, flags, rc, properties):
    if rc.is_failure:
        print(f"Failed to connect: {rc}. loop_forever() will retry connection")
    else:
        print("Connected to broker")
        client.publish(lwt_topic, payload='online', qos=0, retain=True)
        client.subscribe(mqtt_topic_in)

def on_message(client, userdata, msg):
    msg_in = json.loads(msg.payload)
    if msg_in['mmsi'] in mmsi_targets and msg_in['type'] == 1:
        #print(msg_in)
        #print(f"Match: MMSI {msg_in['mmsi']} Lat: {msg_in['lat']} Lon: {msg_in['lon']}, Course: {int(msg_in['course'])}. Speed: {msg_in['speed']}, {msg_in['status_text']}")
        msg_out= {'latitude': msg_in['lat'], 'longitude': msg_in['lon'], 'course': int(msg_in['course']), 'speed': msg_in['speed'], 'status': msg_in['status_text']}
        #print(msg_out)
        #print(json.dumps(msg_out))
        client.publish(f"{mqtt_topic_out}/{str(msg_in['mmsi'])}", payload=json.dumps(msg_out))


mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqttc.on_connect = on_connect
mqttc.on_message = on_message
mqttc.will_set(lwt_topic, payload="offline", qos=0, retain=True)
mqttc.connect(mqtt_broker)
mqttc.loop_forever()

