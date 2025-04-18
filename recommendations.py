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

def recommend_songs_artist(cursor, username):
    sql = """SELECT artistname, listen_count FROM (
                SELECT DISTINCT ON (Artist.artistid) Artist.artistname, COUNT(Listens.songID) AS listen_count
                FROM Artist
                INNER JOIN Artist_creates_song ON Artist.artistid = Artist_creates_song.artistid
                INNER JOIN Song ON Artist_creates_song.songid = Song.songid
                INNER JOIN Listens ON %s = Listens.username AND Song.songid = Listens.songid
                GROUP BY Artist.artistname, Artist.artistid) AS T
            ORDER BY listen_count DESC
            LIMIT 5
            """
    cursor.execute(sql, (username,))
    rows = cursor.fetchall()
    if not rows:
        print("\n No artists listened to")
        return
    i = 1
    for row in rows:
        artistname, listen_count = row
        print(f"#{i} Top Artist: {artistname} with {listen_count} listens.")
        sql = """SELECT title, listen_count FROM (
                    SELECT DISTINCT ON (Song.songID) Song.title, COUNT(Listens.songID) AS listen_count
                    FROM Song
                    INNER JOIN Listens ON Song.songid = Listens.songid
                    INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                    INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                    WHERE %s = Artist.artistname
                    GROUP BY Song.title, Song.songID) AS T
                 ORDER BY listen_count DESC
                 LIMIT 5
                 """
        cursor.execute(sql, (artistname,))
        songs = cursor.fetchall()
        if not songs:
            print("\n No songs by this artist")
        print(f"Top 5 songs by artist {artistname}:")
        print(f"{'Song Name': <50} {'Listen Count':<10}")
        for song in songs:
            title, listen_count = song
            print(f"{title:<50} {listen_count}")
        i+=1

def recommend_songs_genre(cursor, username):
    sql = """SELECT genrename, listen_count FROM (
                SELECT DISTINCT ON (Genre.genreid) Genre.genrename, COUNT(Listens.songID) AS listen_count
                FROM Genre
                INNER JOIN Song_genre ON Genre.genreid = Song_genre.genreid
                INNER JOIN Song ON Song_genre.songid = Song.songid
                INNER JOIN Listens ON %s = Listens.username AND Song.songid = Listens.songid
                GROUP BY Genre.genrename, Genre.genreid) AS T
            ORDER BY listen_count DESC
            LIMIT 5
            """
    cursor.execute(sql, (username,))
    rows = cursor.fetchall()
    if not rows:
        print("\n No genres listened to")
        return
    i = 1
    for row in rows:
        genrename, listen_count = row
        print(f"#{i} Top Genre: {genrename} with {listen_count} listens.")
        sql = """SELECT title, artistname, listen_count FROM (
                    SELECT DISTINCT ON (Song.songID) Song.title, Artist.artistname, COUNT(Listens.songID) AS listen_count
                    FROM Song
                    INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                    INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                    INNER JOIN Listens ON Song.songid = Listens.songid
                    INNER JOIN Song_genre ON Song.songid = Song_genre.songid
                    INNER JOIN Genre ON Song_genre.genreid = Genre.genreid
                    WHERE %s = Genre.genrename
                    GROUP BY Song.title, Artist.artistname, Song.songID) AS T
                 ORDER BY listen_count DESC
                 LIMIT 5
            """
        cursor.execute(sql, (genrename,))
        songs = cursor.fetchall()
        if not songs:
            print("\n No songs with this genre")
        print(f"Top 5 songs in genre {genrename}:")
        print(f"{'Song Name': <50} {'Artist': <50} {'Listen Count':<10}")
        for song in songs:
            title, artistname, listen_count = song
            print(f"{title:<50} {artistname:<50} {listen_count}")
        i+=1

def recommend_songs_users(cursor, username):
    """
    """