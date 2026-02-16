from mysql.connector.pooling import MySQLConnectionPool
import re
import json
import html
from config import DB_USER, DB_HOST, DB_PASS

pool = MySQLConnectionPool(pool_name="grandestourbot", 
                            pool_size=10,
                           user=DB_USER, 
                           password=DB_PASS, 
                           host=DB_HOST, 
                           database=DB_USER)


def save_message(chat_id, user_name, role, content):
    conn = pool.get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO messages (chat_id, user_name, role, content) VALUES (%s, %s, %s, %s)",
                (chat_id, user_name, role, content),
            )
            conn.commit()
    finally:
        conn.close()

def load_user_history(chat_id, max_turns=20):
    limit = int(max_turns) * 2  # user+assistant per turn
    conn = pool.get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT role, content FROM messages "
                "WHERE chat_id = %s and role in ('user', 'assistant')"
                "ORDER BY created_at DESC "
                "LIMIT %s",
                (chat_id, limit),
            )
            rows = cur.fetchall()  # list of tuples (role, content)
    finally:
        conn.close()
    # most-recent-first -> reverse to oldest-first
    return list(reversed([{"role": r, "content": c} for (r, c) in rows]))



def store_in_buffer(chat_id, text, message_id):
    conn = pool.get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            INSERT INTO conversation_buffer (chat_id, buffer_text, buffer_updated_at, message_id)
            VALUES (%s, %s, NOW(), %s)
            ON DUPLICATE KEY UPDATE
                buffer_text = CONCAT(buffer_text, '\n', VALUES(buffer_text)),
                buffer_updated_at = NOW(),
                message_id = VALUES(message_id);
        """, (chat_id, text, message_id))
        conn.commit()
    conn.close()

def load_buffer(chat_id):
    conn = pool.get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT buffer_text, message_id FROM conversation_buffer WHERE chat_id=%s", (chat_id,))
        row = cur.fetchone()
    conn.close()
    if row and row[0]:
        return row[0].split("\n"), row[1]
    return []

def clear_buffer(chat_id):
    conn = pool.get_connection()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM conversation_buffer WHERE chat_id=%s", (chat_id,))
        conn.commit()
    conn.close()
