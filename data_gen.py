"""
Generates new data.
"""
import os
import random
import datetime

import psycopg
import sshtunnel

def import_users(cursor):
    sql = """SELECT username 
             FROM users"""
    cursor.execute(sql)
    return [x[0] for x in cursor.fetchall()]

def import_song_ids(cursor):
    sql = """SELECT songid
             FROM song"""
    cursor.execute(sql)
    return [x[0] for x in cursor.fetchall()]

def random_datetimes():
    year = random.randint(2020, 2024)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    hour = random.randint(0, 23)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    microsecond = random.randint(0, 999999)
    t1 = datetime.datetime(year, month, day, hour, minute, second, microsecond)

    td = datetime.timedelta(seconds = random.randint(5, 90), microseconds = random.randint(0, 999999))
    t2 = t1 + td
    return t1, t2

def generate_data(cursor, rows):
    usernames = import_users(cursor)
    song_ids = import_song_ids(cursor)
    sql = """INSERT INTO listens (username, songid, starttime, endtime)
             VALUES (%s, %s, %s, %s)"""
    for _ in range(rows):
        user = random.choice(usernames)
        song_id = random.choice(song_ids)
        t1, t2 = random_datetimes()
        cursor.execute(sql, (user, song_id, t1, t2))
        # print("User "+str(user)+" listened to "+str(song_id)+" at "+str(t1))

def main():
    try:
        print("Connecting to database...")
        db_username = input("Username: ")
        db_password = input("Password: ")
        os.system("cls||clear")  # clear the screen to hide password

        with sshtunnel.SSHTunnelForwarder(("starbug.cs.rit.edu", 22),
                                          ssh_username=db_username,
                                          ssh_password=db_password,
                                          remote_bind_address=("127.0.0.1", 5432)) as server:
            print("SSH tunnel established.")

            params = {
                "dbname": "p32001_02",
                "user": db_username,
                "password": db_password,
                "host": "localhost",
                "port": server.local_bind_port
            }
            with psycopg.connect(**params) as conn:
                with conn.cursor() as cursor:
                    print("Database connection established.")
                    conn.set_autocommit(True)
                    generate_data(cursor, 90000)

        print("Database connection closed.")

    except Exception as e:
        print("An error occurred.")
        print("Error:", repr(e))
        return

if __name__ == "__main__":
    main()