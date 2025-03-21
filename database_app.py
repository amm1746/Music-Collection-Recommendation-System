import psycopg, os
from sshtunnel import SSHTunnelForwarder
from modify_collection import *
from user_management import *
from modify_following import *
from search_songs import *
from misc import *

DB_NAME = "p32001_02"

def database_loop(cursor):
    current_user = None
    print("Welcome!")
    while True:
        try :
            command = input("> ").strip().lower()

            if command not in {"exit", "login", "signup"} and not current_user:
                print("Please log in first.")
                continue

            match command:
                case "exit":
                    print("Exiting...")
                    return
                
                case "logout":
                    current_user = None
                    print("You are now logged out.")
                
                case "login":
                    if current_user:
                        print(f"You are already logged in as {current_user}.")
                        continue
                    username = input("Username: ")
                    password = input("Password: ")
                    current_user = log_in_user(cursor, username, password)

                case "signup":
                    if current_user:
                        print(f"You are already logged in as {current_user}.")
                        continue
                    username = input("Username: ")
                    if not username_available(cursor, username):
                        continue
                    email = input("Email: ")
                    if not email_available(cursor, email):
                        continue
                    sign_up_user(cursor, username, email)

                case "add_song":
                    collection_id = input("Enter collection ID: ")
                    song_id = input("Enter song ID: ")
                    add_song_to_collection(cursor, current_user, collection_id, song_id)

                case "add_album":
                    collection_id = input("Enter collection ID: ")
                    album_id = input("Enter album ID: ")
                    add_album_to_collection(cursor, current_user, collection_id, album_id)

                case "remove_song":
                    collection_id = input("Enter collection ID: ")
                    song_id = input("Enter song ID: ")
                    remove_song_from_collection(cursor, current_user, collection_id, song_id)

                case "remove_album":
                    collection_id = input("Enter collection ID: ")
                    album_id = input("Enter album ID: ")
                    remove_album_from_collection(cursor, current_user, collection_id, album_id)

                case "rename_collection":
                    collection_id = input("Enter collection ID: ")
                    new_name = input("Enter new collection name: ")
                    rename_collection(cursor, current_user, collection_id, new_name)

                case "delete_collection":
                    collection_id = input("Enter collection ID: ")
                    delete_collection(cursor, current_user, collection_id)

                case "listen_song":
                    song_id = input("Enter song ID: ")
                    listen_to_song(cursor, current_user, song_id)

                case "listen_collection":
                    collection_id = input("Enter collection ID: ")
                    listen_to_collection(cursor, current_user, collection_id)

                case "follow_user":
                    username2 = input("Enter username you want to follow: ")
                    follow_user(cursor, current_user, username2)

                case "unfollow_user":
                    username2 = input("Enter username you want to unfollow: ")
                    unfollow_user(cursor, current_user, username2)

                case "search_user_by_email":
                    user2_email = input("Enter email you want to search for: ")
                    search_user_by_email(cursor, user2_email)

                case "search_by_song":
                    title = input("Enter song name you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_song(cursor, title, sort_type)
                    
                case "search_by_artist":
                    artist = input("Enter artist you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_artist(cursor, artist, sort_type)

                case "search_by_album":
                    album = input("Enter album name you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_album(cursor, album, sort_type)

                case "search_by_genre":
                    genre = input("Enter genre you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_genre(cursor, genre, sort_type)

                case "create_collection":
                    collection_name = input("Enter collection name: ")
                    song_ids_string = input("Enter song IDS (separated by commas): ")
                    song_ids = [int(song_id.strip()) for song_id in song_ids_string.split(",")]
                    create_collection(cursor, current_user, collection_name, song_ids)

                case "list_collections":
                    list_collections(cursor, current_user)
                    
                case "rate":
                    song_id = input("Enter song ID: ")
                    rating = input("Enter rating (1-5): ")
                    rate_song(cursor, current_user, song_id, rating);

                case _:
                    print("Unrecognized command.")
        except psycopg.errors.NumericValueOutOfRange:
            print("Invalid number entered.")
        except Exception as e:
            print("An unexpected error occurred: "+repr(e))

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
        print("Error:", repr(e))
        return

if __name__ == "__main__":
    main()