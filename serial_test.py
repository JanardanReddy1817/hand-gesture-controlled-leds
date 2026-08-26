import time
import serial

ser = serial.serial_for_url(
    "rfc2217://localhost:4000",
    baudrate=115200,
    timeout=0.5
)

time.sleep(2)

print("Sending A")

ser.write(b"A")
ser.flush()

time.sleep(1)

while ser.in_waiting:
    data = ser.readline()
    print("ESP32:", data.decode(errors="ignore").strip())

ser.close()