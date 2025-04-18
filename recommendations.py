def top_songs_thirty_days(cursor):
    """
    Lists the top 50 most streamed songs in the last 30 days.
    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
    Returns:
        None
    """
    
    sql = """SELECT title, artistname, listen_count FROM (
                SELECT DISTINCT ON (Song.songID) Song.title, Artist.artistname, COUNT(Listens.songID) AS listen_count
                FROM Song
                INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                INNER JOIN Listens ON Song.songid = Listens.songid
                WHERE Listens.starttime >= CURRENT_DATE-30
                GROUP BY Song.title, Artist.artistname, Song.songID) AS T
             ORDER BY listen_count DESC
             LIMIT 50"""
    cursor.execute(sql)
    rows = cursor.fetchall()
    if not rows:
        print("\n No songs listened to in last 30 days")
        return
        
    print(f"{'Song Name': <50} {'Artist': <50} {'Listen Count':<10}")
    print("-" * 193)

    for row in rows:
        title, artistname, listen_count = row
        print(f"{title:<50} {artistname:<50} {listen_count}")

def top_songs_by_followers(cursor, username):
    """
    Lists the top 50 most streamed songs by a users followers.
    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (text): the current user
    Returns:
        None
    """
    sql = """SELECT title, artistname, listen_count FROM (
                SELECT DISTINCT ON (Song.songID) Song.title, Artist.artistname, COUNT(Listens.songID) AS listen_count
                FROM Song
                INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                INNER JOIN Following ON %s = Following.username1
                INNER JOIN Listens ON Following.username2 = Listens.username AND Song.songid = Listens.songid
                GROUP BY Song.title, Artist.artistname, Song.songID) AS T
             ORDER BY listen_count DESC
             LIMIT 50
             """
    cursor.execute(sql, (username,))
    rows = cursor.fetchall()
    if not rows:
        print("\n No top songs by followers")
        return
        
    print(f"{'Song Name': <50} {'Artist': <50} {'Listen Count':<10}")
    print("-" * 193)

    for row in rows:
        title, artistname, listen_count = row
        print(f"{title:<50} {artistname:<50} {listen_count}")
    
def top_genres(cursor):
    sql = """SELECT genrename, listen_count FROM (
                SELECT DISTINCT ON (Genre.genreid) Genre.genrename, COUNT(Listens.songID) AS listen_count
                FROM Genre
                INNER JOIN Song_genre ON Genre.genreid = Song_genre.genreid
                INNER JOIN Song ON Song_genre.songid = Song.songid
                INNER JOIN Listens ON Song.songid = Listens.songid
                WHERE Listens.starttime >= CURRENT_DATE-30
                GROUP BY Genre.genrename, Genre.genreid) AS T
            ORDER BY listen_count DESC
            LIMIT 5
            """
    cursor.execute(sql)
    rows = cursor.fetchall()
    if not rows:
        print("\n No genres listened to")
        return
        
    print(f"{'Genre Name': <50} {'Listen Count':<10}")
    print("-" * 193)

    for row in rows:
        genrename, listen_count = row
        print(f"{genrename:<50} {listen_count}")

