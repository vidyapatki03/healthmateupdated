"""
Medicine model: handles storing medicine orders.
"""

from db import get_connection

def order_medicine(user_id, medicine_name, quantity, address):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO medicine_orders (user_id, medicine_name, quantity, address)
        VALUES (%s, %s, %s, %s)
    """, (user_id, medicine_name, quantity, address))
    conn.commit()
    conn.close()

def get_user_medicine_orders(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM medicine_orders
        WHERE user_id = %s
        ORDER BY order_id DESC
    """, (user_id,))
    orders = cursor.fetchall()
    conn.close()
    return orders

