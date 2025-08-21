import csv
import sqlite3
import os


def ingest_csv_data(dbname:str):
    with open("raw_data/menu_hours.csv", "r") as file:
        reader = csv.reader(file)
        headers = next(reader)

        conn = sqlite3.connect(dbname)
        cursor = conn.cursor()

        cursor.execute("DROP TABLE IF EXISTS menu_hours")
        cursor.execute("CREATE TABLE menu_hours (store_id VARCHAR(64), dayOfWeek INT NOT NULL, start_time_local TIME, end_time_local TIME)")

        for row in reader:
            cursor.execute("""
                INSERT INTO menu_hours (store_id, dayOfWeek, start_time_local, end_time_local)
                VALUES (?, ?, ?, ?)
            """, (row[0], int(row[1]), row[2], row[3]))

        conn.commit()
        conn.close()
    
    with open("raw_data/timezones.csv", "r") as file:
        reader = csv.reader(file)
        headers = next(reader)

        conn = sqlite3.connect(dbname)
        cursor = conn.cursor()

        cursor.execute("DROP TABLE IF EXISTS timezones")
        cursor.execute("CREATE TABLE timezones (store_id VARCHAR(64) UNIQUE, timezone varchar(64))")

        for row in reader:
            cursor.execute("""
                INSERT INTO timezones (store_id, timezone)
                VALUES (?, ?)
            """, (row[0], row[1]))

        conn.commit()
        conn.close()
    
    with open("raw_data/store_status.csv", "r") as file:
        reader = csv.reader(file)
        headers = next(reader)

        conn = sqlite3.connect(dbname)
        cursor = conn.cursor()

        cursor.execute("DROP TABLE IF EXISTS store_status")
        cursor.execute("CREATE TABLE store_status (store_id VARCHAR(64), status varchar(64), timestamp_utc TIMESTAMP)")

        for row in reader:
            cursor.execute("""
                INSERT INTO store_status (store_id, status, timestamp_utc)
                VALUES (?, ?, ?)
            """, (row[0], row[1], row[2]))
        
        conn.commit()
        conn.close()


if __name__ == '__main__':
    ingest_csv_data("store.db")