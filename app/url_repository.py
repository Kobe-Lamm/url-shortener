import time
import sqlite3
from db import connect_db

def get_url( short_code ):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT original_url, created_at, expires_in_seconds, clicks FROM urls WHERE short_code = ?", (short_code,))
    result = cursor.fetchone()
    conn.close()
    if not result:
        return None
    return {
        "original_url": result[0],
        "created_at": result[1],
        "expires_in_seconds": result[2],
        "clicks": result[3]
    }

def update_click( short_code ): 
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT clicks FROM urls WHERE short_code = ?",
        ( short_code,)
    )
    result = cursor.fetchone()
    current_clicks = result[0] if result and result[0] else 0
    new_click = current_clicks + 1
    cursor.execute(
        "UPDATE urls SET clicks = ? WHERE short_code = ?", 
        ( new_click, short_code )
    )
    conn.commit()
    conn.close()

def save_url( short_code: str, original_url: str ):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO urls (short_code, original_url, created_at) VALUES (?,?,?)",
        ( short_code, original_url, int(time.time()) )
    )
    conn.commit()
    conn.close()
    return short_code
    