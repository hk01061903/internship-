import sqlite3


def create_connection(db_path="apexplanet.db"):
    """
    Create and return a SQLite database connection.
    """
    conn = sqlite3.connect(db_path)
    return conn


def close_connection(conn):
    """
    Close the database connection.
    """
    if conn:
        conn.close()