import psycopg, os
from sshtunnel import SSHTunnelForwarder
from modify_collection import *

DB_NAME = "p32001_02"
current_user = None

def database_loop(cursor):
    global current_user
    print("Welcome!")
    while True:
        command = input("> ").strip().lower()

        if command not in {"exit", "login", "signup"} and not current_user:
            print("Please log in first.")
            continue

        match command:
            case "exit":
                print("Exiting...")
                return

            case "add_song":
                collection_id = input("Enter collection ID: ")
                song_id = input("Enter song ID: ")
                add_song_to_collection(cursor, collection_id, song_id)

            case "add_album":
                collection_id = input("Enter collection ID: ")
                album_id = input("Enter album ID: ")
                add_album_to_collection(cursor, collection_id, album_id)

            case "remove_song":
                collection_id = input("Enter collection ID: ")
                song_id = input("Enter song ID: ")
                remove_song_from_collection(cursor, collection_id, song_id)

            case "remove_album":
                collection_id = input("Enter collection ID: ")
                album_id = input("Enter album ID: ")
                remove_album_from_collection(cursor, collection_id, album_id)

            case "rename_collection":
                collection_id = input("Enter collection ID: ")
                new_name = input("Enter new collection name: ")
                rename_collection(cursor, collection_id, new_name)

            case "delete_collection":
                collection_id = input("Enter collection ID: ")
                delete_collection(cursor, collection_id)

            case "listen_song":
                song_id = input("Enter song ID: ")
                listen_to_song(cursor, current_user, song_id)

            case "listen_collection":
                collection_id = input("Enter collection ID: ")
                listen_to_collection(cursor, current_user, collection_id)

            case _:
                print("Unrecognized command.")

def main():
    try:
        print("Connecting to database...")
        db_username = input("Username: ")
        db_password = input("Password: ")
        os.system("cls||clear") # clear the screen to hide password


        with SSHTunnelForwarder(("starbug.cs.rit.edu", 22),
                                ssh_username=db_username,
                                ssh_password=db_password,
                                remote_bind_address=("127.0.0.1", 5432)) as server:
            print("SSH tunnel established.")

            params = {
                "dbname": DB_NAME,
                "user": db_username,
                "password": db_password,
                "host": "localhost",
                "port": server.local_bind_port
            }
            with psycopg.connect(**params) as conn:
                with conn.cursor() as cursor:
                    print("Database connection established.")
                    conn.set_autocommit(True)
                    database_loop(cursor)
        
        print("Database connection closed.")

    except Exception as e:
        print("An error occurred.")
        print("Error:", e)
        return

if __name__ == "__main__":
    main()