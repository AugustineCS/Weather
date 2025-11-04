import requests
import psycopg2
import time
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
CITIES = [
    "New Delhi, India", "Washington, USA", "London, UK", "Paris, France",
    "Berlin, Germany",
    "Tokyo, Japan", "Beijing, China", "Ottawa, Canada", "Canberra, Australia",
    "Moscow, Russia",
    "Rome, Italy", "Madrid, Spain", "Seoul, South Korea", "Bangkok, Thailand",
    "Jakarta, Indonesia",
    "Brasília, Brazil", "Buenos Aires, Argentina", "Mexico City, Mexico",
    "Ankara, Turkey", "Cairo, Egypt",
    "Riyadh, Saudi Arabia", "Abu Dhabi, UAE", "Tehran, Iran", "Baghdad, Iraq",
    "Kabul, Afghanistan",
    "Islamabad, Pakistan", "Dhaka, Bangladesh", "Kathmandu, Nepal",
    "Colombo, Sri Lanka", "Hanoi, Vietnam",
    "Kuala Lumpur, Malaysia", "Singapore", "Wellington, New Zealand",
    "Pretoria, South Africa", "Nairobi, Kenya",
    "Addis Ababa, Ethiopia", "Accra, Ghana", "Lagos, Nigeria",
    "Algiers, Algeria", "Casablanca, Morocco",
    "Khartoum, Sudan", "Tunis, Tunisia", "Tripoli, Libya", "Doha, Qatar",
    "Kuwait City, Kuwait",
    "Manama, Bahrain", "Muscat, Oman", "Amman, Jordan", "Beirut, Lebanon",
    "Jerusalem, Israel",
    "Oslo, Norway", "Stockholm, Sweden", "Helsinki, Finland",
    "Copenhagen, Denmark", "Dublin, Ireland",
    "Reykjavik, Iceland", "Warsaw, Poland", "Prague, Czech Republic",
    "Vienna, Austria", "Budapest, Hungary",
    "Brussels, Belgium", "Amsterdam, Netherlands", "Lisbon, Portugal",
    "Bern, Switzerland", "Luxembourg City, Luxembourg",
    "Athens, Greece", "Bucharest, Romania", "Sofia, Bulgaria",
    "Belgrade, Serbia", "Zagreb, Croatia",
    "Sarajevo, Bosnia and Herzegovina", "Skopje, North Macedonia",
    "Podgorica, Montenegro", "Tirana, Albania", "Ljubljana, Slovenia",
    "Warsaw, Poland", "Tallinn, Estonia", "Riga, Latvia",
    "Vilnius, Lithuania", "Minsk, Belarus",
    "Kyiv, Ukraine", "Chisinau, Moldova", "Tbilisi, Georgia",
    "Yerevan, Armenia", "Baku, Azerbaijan",
    "Nur-Sultan, Kazakhstan", "Tashkent, Uzbekistan", "Bishkek, Kyrgyzstan",
    "Dushanbe, Tajikistan", "Ashgabat, Turkmenistan",
    "Havana, Cuba", "Santo Domingo, Dominican Republic",
    "San Juan, Puerto Rico", "Caracas, Venezuela", "Lima, Peru",
    "Quito, Ecuador", "La Paz, Bolivia", "Santiago, Chile",
    "Montevideo, Uruguay", "Asunción, Paraguay"
]


API_KEY = "1bb3a8585b6041fe89d100520252310"

# PostgreSQL Connecting
conn = psycopg2.connect(
    host="127.0.0.1",
    database="postgres",
    user="postgres",
    password="cs",
    port=5432
)
cursor = conn.cursor()

cursor.execute("TRUNCATE TABLE weather_data RESTART IDENTITY;")
conn.commit()
print("Cleared old data from weather_data table")


def download_and_store(city):
    try:
        URL = (
            f"https://api.weatherapi.com/v1/current.json?"
            f"key={API_KEY}&q={city}&aqi=yes"
        )

        response = requests.get(URL, verify=False)
        data = response.json()

        location = data["location"]
        current = data["current"]
        air_quality = current["air_quality"]

        # Extracting data.
        values = (
            location["name"],
            location["region"],
            location["country"],
            current["temp_c"],
            current["condition"]["text"],
            current["wind_kph"],
            current["pressure_mb"],
            current["precip_mm"],
            current["humidity"],
            current["cloud"],
            current["uv"],
            air_quality["co"],
            air_quality["no2"],
            air_quality["pm2_5"],
            air_quality["us-epa-index"]
        )

        cursor.execute("""
            INSERT INTO weather_data (
                city, region, country, temperature_c, condition, wind_kph,
                pressure_mb, precipitation_mm, humidity, cloud, uv,
                co, no2, pm25, us_epa_index
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, values)

        conn.commit()
        print(f" Stored data for {city}")
        time.sleep(1)

    except Exception as e:
        print(f" Error for {city}: {e}")


for city in CITIES:
    download_and_store(city)

cursor.close()
conn.close()
print(" All data stored successfully!")
