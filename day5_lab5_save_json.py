import json

devices = [
    {
        "hostname": "SW1",
        "ip": "10.1.1.1"
    },
    {
        "hostname": "R1",
        "ip": "10.1.1.254"
    }
]

file = open("devices.json", "w")

json.dump(devices, file, indent=4)

file.close()

print("JSON file created.")