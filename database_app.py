import psycopg, os
from sshtunnel import SSHTunnelForwarder

DB_NAME = "p32001_02"

def database_loop(cursor):
    print("Welcome!")
    while True:
        command = input()
        match command:
            case "exit":
                print("Exiting...")
                return
            # Add commands below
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