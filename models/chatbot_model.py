"""
Chat model: stores user-chatbot interactions.
"""

from db import get_connection

def save_chat(user_id, message, response):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO chat_history (user_id, message, response)
        VALUES (%s, %s, %s)
    """, (user_id, message, response))
    conn.commit()
    conn.close()

def get_chat_history(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM chat_history
        WHERE user_id = %s
        ORDER BY chat_id DESC
    """, (user_id,))
    history = cursor.fetchall()
    conn.close()
    return history
