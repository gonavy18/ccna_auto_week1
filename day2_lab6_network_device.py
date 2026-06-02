# Device inventory script

hostname = input("Enter hostname: ")
ip = input("Enter IP address: ")
vlan = int(input("Enter VLAN: "))

print("----- DEVICE INFO -----")

print("Hostname: " + hostname)
print("IP Address: " + ip)

print("VLAN:")
print(vlan)

if vlan > 100:
    print("High VLAN range detected")

else:
    print("Normal VLAN range")