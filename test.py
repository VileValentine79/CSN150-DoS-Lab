
import urllib.request
import urllib.error
import serial
import time

url = "http://127.0.0.1:8080"

accepted = 0
blocked = 0

for i in range(12):i did 
    try:
        with urllib.request.urlopen(url, timeout=2) as response:
            accepted += 1
            print(f"Request {i+1}: Accepted")

    except urllib.error.HTTPError as error:
        if error.code == 429:
            blocked += 1
            print(f"Request {i+1}: Blocked")
        else:
            raise

    time.sleep(0.2)

print(f"Accepted: {accepted}")
print(f"Blocked: {blocked}")

with serial.Serial("COM6", 115200, timeout=1) as esp32:
    time.sleep(3)
    esp32.write(f"{accepted},{blocked}\n".encode())
    esp32.flush()
    time.sleep(2)

print("Results sent to ESP32!")

