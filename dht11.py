import time
import adafruit_dht
import board

dht_device = adafruit_dht.DHT11(board.D17)

while True:
    try:
        temp = dht_device.temperature
        humid = dht_device.humidity
        print(f"Temperatuur: {temp:.1f} C     Vochtigheid: {humid} %")
    except RuntimeError as error:
        print( error )

    time.sleep( 2.0 )    
