import psycopg, os
from sshtunnel import SSHTunnelForwarder
from modify_collection import *
from user_management import *
from modify_following import *
from search_songs import *
from misc import *
from recommendations import *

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

                case "add song":
                    collection_id = input("Enter collection ID: ")
                    song_id = input("Enter song ID: ")
                    add_song_to_collection(cursor, current_user, collection_id, song_id)

                case "add album":
                    collection_id = input("Enter collection ID: ")
                    album_id = input("Enter album ID: ")
                    add_album_to_collection(cursor, current_user, collection_id, album_id)

                case "remove song":
                    collection_id = input("Enter collection ID: ")
                    song_id = input("Enter song ID: ")
                    remove_song_from_collection(cursor, current_user, collection_id, song_id)

                case "remove album":
                    collection_id = input("Enter collection ID: ")
                    album_id = input("Enter album ID: ")
                    remove_album_from_collection(cursor, current_user, collection_id, album_id)

                case "rename collection":
                    collection_id = input("Enter collection ID: ")
                    new_name = input("Enter new collection name: ")
                    rename_collection(cursor, current_user, collection_id, new_name)

                case "delete collection":
                    collection_id = input("Enter collection ID: ")
                    delete_collection(cursor, current_user, collection_id)

                case "listen song":
                    song_id = input("Enter song ID: ")
                    listen_to_song(cursor, current_user, song_id)

                case "listen collection":
                    collection_id = input("Enter collection ID: ")
                    listen_to_collection(cursor, current_user, collection_id)

                case "follow":
                    username2 = input("Enter username you want to follow: ")
                    follow_user(cursor, current_user, username2)

                case "unfollow":
                    username2 = input("Enter username you want to unfollow: ")
                    unfollow_user(cursor, current_user, username2)

                case "search user":
                    user2_email = input("Enter email you want to search for: ")
                    search_user_by_email(cursor, user2_email)

                case "search title":
                    title = input("Enter song name you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_song(cursor, title, sort_type)
                    
                case "search artist":
                    artist = input("Enter artist you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_artist(cursor, artist, sort_type)

                case "search album":
                    album = input("Enter album name you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_album(cursor, album, sort_type)

                case "search genre":
                    genre = input("Enter genre you want to search for: ")
                    sort_type = input("How do you want to sort? (Enter song name, artist name, genre, year ascending, or year descending) Hit enter to skip: ")
                    search_by_genre(cursor, genre, sort_type)

                case "create collection":
                    collection_name = input("Enter collection name: ")
                    song_ids_string = input("Enter song IDS (separated by commas): ")
                    song_ids = [int(song_id.strip()) for song_id in song_ids_string.split(",")]
                    create_collection(cursor, current_user, collection_name, song_ids)

                case "list collections":
                    list_collections(cursor, current_user)
                    
                case "rate":
                    song_id = input("Enter song ID: ")
                    rating = input("Enter rating (1-5): ")
                    rate_song(cursor, current_user, song_id, rating)

                case "view profile":
                    view_profile(cursor, current_user)

                case "top songs":
                    list_type = input("Enter '1' if you want to view 50 most popular songs in the last 30 days or '2' if you want to view 50 most popular songs among your followers: ")
                    if (list_type == '1'):
                        top_songs_thirty_days(cursor)
                    elif (list_type == '2'):
                        top_songs_by_followers(cursor, current_user)
                    else:
                        print(f"Please enter either '1' or '2'. Exiting process.")
                
                case "top genres":
                    top_genres(cursor)

                case "for you":
                    list_type = input("Enter 'artist' if you want to view songs by your top artists, 'genre' if you want to see songs with your top genres, or 'similar users' if you want songs that users like you listen to: ")
                    if (list_type.lower() == 'artist'):
                        recommend_songs_artist(cursor, current_user)
                    elif (list_type.lower() == 'genre'):
                        recommend_songs_genre(cursor, current_user)
                    elif (list_type.lower() == 'similar users'):
                        recommend_songs_users(cursor, current_user)
                    else:
                        print("Unrecognized command.")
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