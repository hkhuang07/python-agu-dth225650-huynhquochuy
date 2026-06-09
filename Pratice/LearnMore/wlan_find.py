import subprocess

data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('utf-8', errors='replace').split('\n')

profiles = [i.split(":")[1][1:-1] for i in data if "All User Profile" in i]

print("\n{:30}| {:<}".format("Wi-Fi Name", "Password"))
print("============================================")

for i in profiles:
    try:
        result = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', i, 'key=clear']).decode('utf-8', errors='replace').split('\n')
        result = [b.split(":")[1][1:-1] for b in result if "Key Content" in b]
        print("{:30}| {:<}".format(i, result[0] if result else "No Password"))
    except Exception as e:
        print("{:30}| {:<}".format(i, "Error retrieving password"))


"""
import subprocess

data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('cp1252').split('\n')

profiles = [i.split(":")[1][1:-1] for i in data if "All User Profile" in i]

print("\n{:30}| {:<}".format("Wi-Fi Name", "Password"))
print("============================================")

for i in profiles:
    try:
        result = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', i, 'key=clear']).decode('cp1252').split('\n')
        result = [b.split(":")[1][1:-1] for b in result if "Key Content" in b]
        print("{:30}| {:<}".format(i, result[0] if result else "No Password"))
    except Exception as e:
        print("{:30}| {:<}".format(i, "Error retrieving password"))"""