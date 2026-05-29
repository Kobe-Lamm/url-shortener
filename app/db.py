import sqlite3

DB_NAME = "urls.db"

def connect_db ():
    conn = sqlite3.connect(DB_NAME)
    return conn

def init_db ():
    conn = connect_db()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            short_code TEXT PRIMARY KEY,
            original_url TEXT NOT NULL,
            clicks INTEGER DEFAULT 0,
            created_at INTEGER,
            expires_in_seconds INTEGER DEFAULT 300
        )
    """)
    
    conn.commit()
    conn.close()