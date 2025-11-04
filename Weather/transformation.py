import pandas as pd
import psycopg2

try:
    # Connect to Postgres
    conn = psycopg2.connect(
        host="127.0.0.1",
        port=5432,
        user="postgres",
        password="cs",
        database="postgres"
    )

    # Fetch data
    df = pd.read_sql("SELECT * FROM weather_data;", conn)  # type: ignore
    if df.empty:
        print(" No data found in weather_data table.")
        conn.close()
        exit()

    print(f" Loaded {len(df)} rows from weather_data")

    # Fill empty space with 0
    df.fillna({
        'humidity': 0,
        'wind_kph': 0,
        'pressure_mb': 0,
        'precipitation_mm': 0,
        'cloud': 0,
        'uv': 0,
        'co': 0,
        'no2': 0,
        'pm25': 0,
    }, inplace=True)

    # Transformations in data
    df['region'] = df['region'].fillna(df['city'])
    df['wind_pressure_ratio'] = (
        df['wind_kph'] / (df['pressure_mb'] + 1)).round(5)

    df['PollutionIndex'] = (
        (0.5 * df['pm25'] + 0.3 * df['no2'] + 0.2 * df['co'])).round(2)

    df['Is_Cloud'] = df['cloud'].apply(lambda x: 1 if x > 50 else 0)

    cols = [
        'humidity', 'wind_kph', 'pressure_mb', 'precipitation_mm',
        'cloud', 'uv', 'co', 'no2', 'pm25'
    ]

    df['country_avg'] = (
        df.groupby('country')[cols]
        .transform('mean')
        .mean(axis=1)
        .round(2)
    )

    #  Create new table with all columns
    with conn.cursor() as cur:
        cur.execute("DROP TABLE IF EXISTS final_res;")
        cur.execute("""
            CREATE TABLE final_res (
                id SERIAL PRIMARY KEY,
                city TEXT,
                region TEXT,
                country TEXT,
                humidity FLOAT,
                wind_kph FLOAT,
                pressure_mb FLOAT,
                precipitation_mm FLOAT,
                cloud FLOAT,
                uv FLOAT,
                co FLOAT,
                no2 FLOAT,
                pm25 FLOAT,
                temperature_c FLOAT,
                condition TEXT,
                us_epa_index FLOAT,
                wind_pressure_ratio FLOAT,
                PollutionIndex FLOAT,
                Is_Cloud INT,
                country_avg FLOAT
            );
        """)
        conn.commit()

    #  Insert data to 2nd table
    df_columns = list(df.columns)
    columns = ",".join(df_columns)
    values = ",".join(["%s" for col in df_columns])
    insert_stmt = f"INSERT INTO final_res ({columns}) VALUES ({values})"

    with conn.cursor() as cur:
        for _, row in df.iterrows():
            cur.execute(insert_stmt, tuple(row))
        conn.commit()

    print(f"Successfully saved {len(df)} rows to final_res!")

except Exception as e:
    print(f" Unexpected error: {e}")
finally:
    if conn:
        conn.close()
        print(" Connection closed.")
