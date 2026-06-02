import json

devices = []

while True:
    hostname = input("Enter hostname: ")
    ip = input("Enter IP address: ")
    vendor = input("Enter vendor: ")

    device = {
        "hostname": hostname,
        "ip": ip,
        "vendor": vendor
    }

    devices.append(device)

    again = input("Add another device? (yes/no): ")

    if again.lower() != "yes":
        break

file = open("device_inventory.json", "w")

json.dump(devices, file, indent=4)

file.close()

print("Inventory saved.")