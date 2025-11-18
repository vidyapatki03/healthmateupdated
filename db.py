import pymysql

DB_CONFIG = {
    "host": "localhost",
    "user": "root",  
    "password": "root",  
    "database": "healthmate_vidya",  # ✅ Use underscore instead of hyphen for MySQL compatibility
    "cursorclass": pymysql.cursors.DictCursor
}

def get_connection():
    return pymysql.connect(**DB_CONFIG)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # -------------------- USERS --------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        role VARCHAR(20) NOT NULL,
        reset_token VARCHAR(100)
    )
    """)

    # -------------------- DOCTORS --------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doctors (
        doctor_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        specialization VARCHAR(100),
        degree VARCHAR(100),
        experience INT,
        city VARCHAR(100),
        email VARCHAR(100) UNIQUE,
        password VARCHAR(255)
    )
    """)

    # -------------------- APPOINTMENTS --------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        appointment_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        doctor_id INT NOT NULL,
        date DATE NOT NULL,
        time TIME NOT NULL,
        status VARCHAR(20) DEFAULT 'pending',
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
        FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id) ON DELETE CASCADE
    )
    """)

    # -------------------- LAB TESTS --------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS lab_tests (
        test_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        test_name VARCHAR(100) NOT NULL,
        status VARCHAR(50) DEFAULT 'pending',
        report_email_sent BOOLEAN DEFAULT FALSE,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )
    """)

    # -------------------- MEDICINE ORDERS --------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medicine_orders (
        order_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        medicine_name VARCHAR(100) NOT NULL,
        quantity INT NOT NULL,
        address TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )
    """)

    # -------------------- CHAT HISTORY --------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_history (
        chat_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        message TEXT NOT NULL,
        response TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()
