import mariadb
import sys
from tabulate import tabulate
import time
from datetime import datetime

#functie om een geldige datum/tijd in te voeren
def get_valid_datetime():
    while True:
        user_input = input("Voer een datum en tijd in (YYYY-MM-DD HH:MM:SS): ")
        try:
            datetime_obj = datetime.strptime(user_input, "%Y-%m-%d %H:%M:%S")
            return datetime_obj
        except ValueError:
            print("🤔Ongeldige datum/tijd. Probeer het opnieuw.")

# Database verbinding instellen
try:
    conn = mariadb.connect(
        user = "frank027",
        password = "Ihve1108&",
        host = "192.168.0.35",
        port = 3306,
        database = "dht11_data"
        
    )
    cursor = conn.cursor()
except mariadb.Error as e:
    print(f"🤔Error connecting to MariaDB Platform: {e}")
    sys.exit(1) 

# Gebruiker invoer voor datum/tijd
print("Voer de periode in waarvoor je de DHT11 gegevens wilt opvragen.")
start_datetime = get_valid_datetime()
end_datetime = get_valid_datetime()   

# SQL query om gegevens op te halen binnen de opgegeven periode
try:
    cursor.execute("SELECT timestamp, temperature, humidity FROM sensor_readings WHERE timestamp BETWEEN ? AND ?", (start_datetime, end_datetime))
    results = cursor.fetchall()
    if results:
        print(tabulate(results, headers=["Timestamp", "Temperature (°C)", "Humidity (%)"], tablefmt="grid"))

        # Statistieken ophalen
        cursor.execute("SELECT AVG(temperature), AVG(humidity) FROM sensor_readings WHERE timestamp BETWEEN ? AND ?", (start_datetime, end_datetime))
        stats = cursor.fetchone()
        print("\n✅Statistieken:")
        print(f"Gemiddelde Temperatuur: {stats[0]:.1f} °C")
        print(f"Gemiddelde Vochtigheid: {stats[1]:.1f} %")
    else:
        print("❌Geen gegevens gevonden voor de opgegeven periode.")
except mariadb.Error as e:
    print(f"🤔Error querying data from MariaDB Platform: {e}")

# sluit databse verbinding
cursor.close()
conn.close()   