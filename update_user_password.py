import bcrypt
from db import get_connection

def update_user_password(user_id, new_password):
    hashed = bcrypt.hashpw(new_password.encode(), bcrypt.gensalt())
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE users
        SET password = %s
        WHERE user_id = %s
    """, (hashed, user_id))
    conn.commit()
    conn.close()
    return True
