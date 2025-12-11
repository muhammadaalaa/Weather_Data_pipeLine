from API_REQ import data
import psycopg2
# print (mock_featch_Data())



def Connect_To_DB():
    print('connecting to posetgreSQL database... ')
    try:
        Conn = psycopg2.connect(
            host="db",
            port = 5432,
            database="db",
            user="db_user",
            password="db_pass"

        )
        return Conn
    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        return None



def creat_Table(conn):
    print('Creating table in the database if not exist !...')
    try:
        cursor = conn.cursor()
        cursor.execute('''
            create schema if not exists weather_data;
            create table if not exists weather_data.weather_records (
            
                id serial primary key,
                city_name TEXT,
                TEMPERATURE FLOAT,
                WEATHER_DESCRIPTION TEXT,
                WIND_SPEED FLOAT,
                TIME TIMESTAMP,
                INSRTED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UTC_OFFSET TEXT
            );
        ''')
        conn.commit()
        print("Table created successfully !")
    except psycopg2.Error as e:
        print(f"Error creating table: {e}")



def insert_Weather_Record(conn, weather_data):
    print('Inserting weather record into the database...')
    try:
        location = weather_data['location']
        current = weather_data['current']
        cursor = conn.cursor()
        cursor.execute ( '''
            INSERT INTO weather_data.weather_records 
            (city_name, TEMPERATURE, WEATHER_DESCRIPTION, WIND_SPEED, TIME, UTC_OFFSET)
            VALUES (%s, %s, %s, %s, %s, %s);
        ''', (
            location['name'],
            current['temperature'],
            current['weather_descriptions'][0],
            current['wind_speed'],
            location['localtime'],
            location['utc_offset']
        ))
        conn.commit()
        print("Weather record inserted successfully!")
    except psycopg2.Error as e:
        print(f"Error inserting weather record: {e}")

def main():
    try:
        conn = Connect_To_DB()
        creat_Table(conn)
        insert_Weather_Record(conn,data)
    except Exception as e:
        print(f"An error occurred in main: {e}")
    finally:
        if conn:
            conn.close()
            print("Database connection closed.")

