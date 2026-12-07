
import serial
import time

esp32 = serial.Serial("COM6", 115200, timeout=1)

time.sleep(3)

esp32.write(b"5,7\n")

print("Test data sent to ESP32!")

time.sleep(2)
esp32.close()
