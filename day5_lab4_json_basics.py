import json

device = {
    "hostname": "SW1",
    "ip_address": "10.1.1.10",
    "location": "Dallas",
    "status": "UP"
}

json_data = json.dumps(device, indent=4)

print(json_data)