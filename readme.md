# Raspberry Pi 4 – DHT11 Temperature & Humidity Sensor (Python)

This document records how I got a **DHT11** sensor working on a **Raspberry Pi 4**, after many attempts with different libraries, GPIO issues, legacy packages, and version conflicts.

The final working solution uses:

- Adafruit Blinka  
- Adafruit CircuitPython DHT  
- Virtual environment  
- Correct GPIO wiring (GPIO4 = physical pin 7)

---

# 1. Hardware & Environment

- Board: Raspberry Pi 4 Model B  
- OS: Raspberry Pi OS (Debian Trixie–based), 64-bit  
- Python: System Python 3.13  
- Project folder: `~/Desktop/TempSensor/`  
- Sensor: DHT11 (3-pin module)  

## Wiring (final correct wiring)

- VCC → **3.3V** (Physical Pin 1)  
- DATA → **GPIO4 (BCM)** = **Physical Pin 7**  
- GND → **GND** (Physical Pin 6)

⚠ Why GPIO4 is NOT physical pin 4  
Physical pin 4 = 5V power  
GPIO4 = physical pin 7  
Tutorials saying “pin 4” mean **GPIO4**, not physical pin 4.

If your module does not include a resistor:  
Add **4.7kΩ–10kΩ** between **VCC** and **DATA**.

---

# 2. Commands I Ran Before the Final Fix (Full History)

cd /usr/local/lib/python3.7/dist-packages/Adafruit_DHT/
ls
/usr/local/lib/python3.13/dist-packages/Adafruit_DHT-1.4.0-py3.13-linux-aarch64.egg/Adafruit_DHT
cd /usr/local/lib/python3.13/dist-packages/Adafruit_DHT-1.4.0-py3.13-linux-aarch64.egg/Adafruit_DHT
ls
sudo chmod a+w platform_detect.py
cd ~
cd Desktop/TempSensor/
source venv/bin/activate
python3 dht11.py
deactivate
python3 dht11.py
pip uninstall -y Adafruit_DHT
pip install Adafruit-DHT-Fixed
pip uninstall -y Adafruit_DHT
pip install adafruit-blinka adafruit-circuitpython-dht
sudo pip install adafruit-blinka adafruit-circuitpython-dht
pip install adafruit-blinka adafruit-circuitpython-dht --break-system-packages
pip uninstall -y Adafruit_DHT --break-system-packages
sudo pip uninstall -y Adafruit_DHT --break-system-packages
sudo apt install python3-rpi.gpio
ps aux | grep dht
sudo kill <pid>
python3 dht11.py

(End of history)

Summary of failed approaches:

- Old Adafruit_DHT library → “Unknown platform”  
- Patching platform_detect.py changed nothing  
- Conflicts between system Python and venv Python  
- Wrong wiring (GPIO4 vs physical pin 4 confusion)  
- Multiple installs/uninstalls of conflicting libs

---

# 3. Clean, Final Working Setup (REPRODUCIBLE)

## 3.1 Install system packages

sudo apt update
sudo apt install -y python3 python3-venv python3-rpi.gpio gpiod libgpiod3 python3-libgpiod

## 3.2 Create project directory + venv

mkdir -p ~/Desktop/TempSensor
cd ~/Desktop/TempSensor

python3 -m venv venv
source venv/bin/activate

## 3.3 Install FINAL working Python libraries inside venv

pip install --upgrade pip
pip install adafruit-blinka adafruit-circuitpython-dht

(Use --break-system-packages only if the OS complains.)

---

# 4. FINAL Working Python Script (dht11.py)

import time
import board
import adafruit_dht

# DHT11 on GPIO4 (BCM) = Physical Pin 7
dht = adafruit_dht.DHT11(board.D4)

print("Reading DHT11 on GPIO4 (physical pin 7)")

while True:
    try:
        temp = dht.temperature
        hum = dht.humidity

        if temp is not None and hum is not None:
            print(f"Temp: {temp:.1f} °C  Humidity: {hum:.1f} %")
        else:
            print("Got None reading, retrying...")
    except Exception as e:
        print("Read error:", e)

    time.sleep(2)

Run it:

cd ~/Desktop/TempSensor
source venv/bin/activate
python3 dht11.py

---

# 5. Troubleshooting Notes

## 5.1 “DHT sensor not found, check wiring”
Causes:
- DATA wire on wrong pin  
- No pull-up resistor  
- Loose wiring  
- Wrong library loaded

## 5.2 “Unknown platform”
Caused by old Adafruit_DHT library.  
Fix: use adafruit-blinka + adafruit-circuitpython-dht.

## 5.3 Test GPIO4 manually

gpioget gpiochip0 4

Should output 0 or 1.  
If you jumper GPIO4 → 3.3V, the value should flip to 1.

---

# 6. Final Environment Summary

## System packages installed:
- python3-rpi.gpio  
- gpiod  
- libgpiod3  
- python3-libgpiod  

## Python packages installed (in venv):
- adafruit-blinka  
- adafruit-circuitpython-dht  

## Removed / deprecated libraries:
- Adafruit_DHT  
- Adafruit-DHT-Fixed  

---

# 7. Conclusion

After many attempts, the working setup is:

- Correct wiring: **DATA → GPIO4 (physical pin 7)**  
- Modern libraries: **adafruit-blinka** + **adafruit-circuitpython-dht**  
- Clean virtual environment  
- GPIO tested with `gpioget`  

Everything in this README reproduces a clean, working DHT11 solution on Raspberry Pi 4.
