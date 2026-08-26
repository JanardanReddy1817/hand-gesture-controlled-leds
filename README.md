# Real-Time Hand Gesture Controlled LEDs with Wokwi

This project uses your laptop webcam + Python hand tracking to control five LEDs in an ESP32 Wokwi simulation.

## Gesture mapping

- 0 fingers / fist / no hand -> all LEDs OFF
- 1 finger -> LED 1 ON
- 2 fingers -> LEDs 1-2 ON
- 3 fingers -> LEDs 1-3 ON
- 4 fingers -> LEDs 1-4 ON
- 5 fingers / open palm -> all LEDs ON

## Project structure

- `src/main.cpp` - ESP32 firmware
- `diagram.json` - Wokwi circuit
- `wokwi.toml` - Wokwi configuration + RFC2217 serial server
- `platformio.ini` - PlatformIO build settings
- `hand_gesture.py` - webcam + MediaPipe + serial control
- `requirements.txt` - Python dependencies

## 1. Open the folder in VS Code

Make sure the Wokwi extension and PlatformIO extension are installed.

## 2. Build the ESP32 firmware

Use PlatformIO -> Build.

This creates:
`.pio/build/esp32dev/firmware.bin`
and
`.pio/build/esp32dev/firmware.elf`

## 3. Start Wokwi

Start the Wokwi simulator from VS Code.

Keep the Wokwi simulator tab visible while the Python program is running.

The project uses RFC2217 port 4000.

## 4. Install Python dependencies

Open a VS Code terminal:

```powershell
python -m pip install -r requirements.txt
```

Use a Python installation supported by the current MediaPipe release.

## 5. Start the hand detector

In another VS Code terminal:

```powershell
python hand_gesture.py
```

A webcam window will appear.

Press `q` to stop.

## 6. Test

Show one hand to the camera:

- fist -> OFF
- 1 finger -> LED1
- 2 fingers -> LED1+LED2
- 3 fingers -> LED1+LED2+LED3
- 4 fingers -> LED1..LED4
- open palm -> all five LEDs

## Troubleshooting

### "Could not open Wokwi serial port"

Start the Wokwi simulation first. The simulator must be running so the RFC2217 server is available.

### Camera does not open

Try changing:

```python
cv2.VideoCapture(0)
```

to:

```python
cv2.VideoCapture(1)
```

### LEDs do not respond

Check that PlatformIO has built the firmware and that the Wokwi simulator is running. The Python program expects:

`rfc2217://localhost:4000`

### Important

This version performs the computer-vision processing on your laptop. Wokwi only simulates the ESP32 + LEDs.
