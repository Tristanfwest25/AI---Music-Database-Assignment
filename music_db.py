"""
Exercise: Build Your Own Database
Module 3 | Lesson 1 | ~30 min

Objective:
  Connect to an in-memory SQLite database, create two related tables,
  insert sample data, and query across them with a JOIN.
"""

import sqlite3

# ── Database setup ────────────────────────────────────────────────────────────
# Using ":memory:" creates a temporary database that lives only for this run.
# No file is written to disk — great for experiments.
conn = sqlite3.connect(":memory:")

# PRAGMA foreign_keys must be ON for FK constraints to be enforced in SQLite.
conn.execute("PRAGMA foreign_keys = ON")
conn.row_factory = sqlite3.Row  # Lets us access columns by name: row["title"]


# ── Your tasks ────────────────────────────────────────────────────────────────

def create_tables(conn: sqlite3.Connection) -> None:
    """
    Creates the 'artists' and 'albums' tables.

    Schema:
      artists: id INTEGER PRIMARY KEY, name TEXT NOT NULL
      albums:  id INTEGER PRIMARY KEY, title TEXT NOT NULL,
               year INTEGER, artist_id INTEGER (FK -> artists.id)
    """
    
    conn.executescript("""
        CREATE TABLE artists (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            UNIQUE(name)
        );
        CREATE TABLE albums (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            year INTEGER,
            artist_id INTEGER,
            FOREIGN KEY (artist_id) REFERENCES artists(id)
        );
    """)


def insert_data(conn: sqlite3.Connection) -> None:
    """
    Inserts at 3 artists and 6 albums into the database.
    Use any real or fictional music you like.
    """
    
    artists = [
        ("Metallica",),
        ("Lamb of God",),
        ("Deftones",)
    ]
    conn.executemany("INSERT INTO artists (name) VALUES (?)", artists)
    conn.commit()
    
    albums = [
        ("Master of Puppets", 1986, 1),
        ("Ride the Lightning", 1984, 1),
        ("Ashes of the Wake", 2004, 2),
        ("Sacrament", 2006, 2),
        ("White Pony", 2000, 3),
        ("Diamond Eyes", 2010, 3)
    ]
    conn.executemany("INSERT INTO albums (title, year, artist_id) VALUES (?,?,?)", albums)
    conn.commit()


def query_albums(conn: sqlite3.Connection) -> list:
    """
    Returns a list of all albums with their artist names.
    Each row includes: album title, year, and artist name.
    Ordered by artist name, then by year.
    """
    
    cursor = conn.execute("""
        SELECT albums.title, albums.year, artists.name
        FROM albums
        JOIN artists ON albums.artist_id = artists.id
        ORDER BY artists.name, albums.year
    """)
    return cursor.fetchall()


# ── Test block ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    create_tables(conn)
    insert_data(conn)

    results = query_albums(conn)
    print("Albums by artist:")
    for row in results:
        print(f"  {row['name']} — {row['title']} ({row['year']})")

    conn.close()

   # OUTPUT:
   # Albums by artist:
   #   Deftones — White Pony (2000)
   #   Deftones — Diamond Eyes (2010)
   #   Lamb of God — Ashes of the Wake (2004)
   #   Lamb of God — Sacrament (2006)
   #   Metallica — Ride the Lightning (1984)
   #   Metallica — Master of Puppets (1986)