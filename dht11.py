import time
import board
import adafruit_dht

dht = adafruit_dht.DHT11(board.D4, use_pulseio=False)  # GPIO4

while True:
    try:
        temp = dht.temperature
        hum = dht.humidity
        print("Temp:", temp, "°C  Humidity:", hum, "%")
        
        if float(temp) >= 25:
            print("Temperature exceeds threshold of 25'c, notifying nurses")
    except Exception as e:
        pass
        # print("Read error:", e)
    time.sleep(2)
