import mariadb
import sys
import time
import adafruit_dht
import board

# SENOR instellingen
dht_device = adafruit_dht.DHT11(board.D17)

# Database verbinding instellen
try:
    conn = mariadb.connect(
        user = "frank027",
        password = "*******",
        host = "192.168.0.35",
        port = 3306,
        database = "dht11_data"
    )
    cursor = conn.cursor()
except mariadb.Error as e:
    print(f"Error connecting to MariaDB Platform: {e}")
    sys.exit(1) 

while True:
    temp = dht_device.temperature
    humid = dht_device.humidity
    if temp is not None and humid is not None:
        try:
            cursor.execute("INSERT INTO sensor_readings (temperature, humidity) VALUES (?, ?)", (temp, humid))
            conn.commit()
            print(f"Gegevens opgeslagenTemp={temp:.1f}°C,Vochtigheid={humid} %")
        except mariadb.Error as e:
            print(f"Error inserting data into MariaDB Platform: {e}")
    else:
        print("Fout bij het lezen van de sensor gegevens.")

    time.sleep( 10 )

# sluit databse verbinding
cursor.close()
conn.close()        