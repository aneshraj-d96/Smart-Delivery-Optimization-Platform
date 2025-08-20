import pandas as pd
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root_",
    database="projects"
)

cursor = conn.cursor()

# Load CSV
df = pd.read_csv("delivery_data.csv")

# Convert start_time and end_time to datetime
df['start_time'] = pd.to_datetime(df['start_time'], errors='coerce')
df['end_time'] = pd.to_datetime(df['end_time'], errors='coerce')

# Create table if not exists
cursor.execute("""
    CREATE TABLE IF NOT EXISTS delivery_data (
        delivery_id VARCHAR(50),
        customer_id VARCHAR(50),
        region VARCHAR(100),
        delivery_mode VARCHAR(50),
        distance_km FLOAT,
        estimated_time_min INT,
        actual_time_min INT,
        status VARCHAR(50),
        weather VARCHAR(50),
        start_time DATETIME,
        end_time DATETIME
    )
""")

# Insert data row by row
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO delivery_data (
            delivery_id, customer_id, region, delivery_mode, distance_km,
            estimated_time_min, actual_time_min, status, weather,
            start_time, end_time
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        row['delivery_id'],
        row['customer_id'],
        row['region'],
        row['delivery_mode'],
        float(row['distance_km']),
        int(row['estimated_time_min']),
        int(row['actual_time_min']),
        row['status'],
        row['weather'],
        row['start_time'].to_pydatetime() if pd.notnull(row['start_time']) else None,
        row['end_time'].to_pydatetime() if pd.notnull(row['end_time']) else None
    ))

conn.commit()
print("Delivery data imported successfully!")
