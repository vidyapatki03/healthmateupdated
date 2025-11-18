import bcrypt
from db import get_connection

def _normalize_email(email: str) -> str:
    return email.strip().lower()

def _is_bcrypt_hash(value: str) -> bool:
    if not value or not isinstance(value, str):
        return False
    # bcrypt hashes commonly start with $2a$, $2b$, or $2y$
    return value.startswith("$2a$") or value.startswith("$2b$") or value.startswith("$2y$")

# -------------------- Authenticate user (supports bcrypt and plain text) --------------------
def authenticate_user(email: str, password: str, expected_role: str = None):
    """
    Returns user dict on success or None on failure.
    - Matches email case-insensitively.
    - If stored_password is bcrypt, verifies with bcrypt.
    - If stored_password is plain text (dev/test), compares directly.
    - If expected_role is provided ('doctor' or 'user'), enforces role match.
    """
    email = _normalize_email(email)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT user_id, name, email, password, role
            FROM users
            WHERE LOWER(email) = %s
        """, (email,))
        row = cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

    if not row:
        return None

    stored_password = row.get("password")
    role = row.get("role")

    # Optional role check (doctor/user)
    if expected_role and (role or "").lower() != expected_role.strip().lower():
        return None

    # Password verification
    if _is_bcrypt_hash(stored_password):
        try:
            if bcrypt.checkpw(password.encode("utf-8"), stored_password.encode("utf-8")):
                return {
                    "user_id": row["user_id"],
                    "name": row["name"],
                    "email": row["email"],
                    "role": row["role"]
                }
            return None
        except Exception:
            # If hash is malformed, fail authentication
            return None
    else:
        # Plain text fallback (useful for dev/test data like '12345')
        if stored_password == password:
            return {
                "user_id": row["user_id"],
                "name": row["name"],
                "email": row["email"],
                "role": row["role"]
            }
        return None

# -------------------- Register user (bcrypt) --------------------
def register_user(name: str, email: str, password: str, role: str):
    """
    Registers a new user with a bcrypt-hashed password.
    Returns True on success, False if email already exists.
    """
    email = _normalize_email(email)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT 1 FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            return False

        hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
        cursor.execute("""
            INSERT INTO users (name, email, password, role)
            VALUES (%s, %s, %s, %s)
        """, (name, email, hashed, role))
        conn.commit()
        return True
    finally:
        cursor.close()
        conn.close()

# -------------------- Get user by ID --------------------
def get_user_by_id(user_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT user_id, name, email, role
            FROM users
            WHERE user_id = %s
        """, (user_id,))
        row = cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

    if not row:
        return None

    return {
        "user_id": row["user_id"],
        "name": row["name"],
        "email": row["email"],
        "role": row["role"]
    }

# -------------------- Update user password (bcrypt) --------------------
def update_user_password(user_id: int, new_password: str):
    hashed = bcrypt.hashpw(new_password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE users
            SET password = %s
            WHERE user_id = %s
        """, (hashed, user_id))
        conn.commit()
        return True
    finally:
        cursor.close()
        conn.close()

# -------------------- Get user by email --------------------
def get_user_by_email(email: str):
    email = _normalize_email(email)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT user_id, name, email, password, role
            FROM users
            WHERE LOWER(email) = %s
        """, (email,))
        row = cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

    if not row:
        return None

    return {
        "user_id": row["user_id"],
        "name": row["name"],
        "email": row["email"],
        "password": row["password"],
        "role": row["role"]
    }

# -------------------- Get user lab tests --------------------
def get_user_lab_tests(user_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT test_id, test_name, status, report_email_sent
            FROM lab_tests
            WHERE user_id = %s
            ORDER BY test_id DESC
        """, (user_id,))
        rows = cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

    tests = []
    for row in rows or []:
        tests.append({
            "test_id": row["test_id"],
            "test_name": row["test_name"],
            "status": row["status"],
            "report_email_sent": row["report_email_sent"]
        })
    return tests

# -------------------- Get all doctors --------------------
def get_all_doctors():
    """
    Fetch doctors. Assumes columns specialization, degree, phone_number exist.
    If your schema doesn’t have them, add those columns or adjust the SELECT.
    """
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT user_id, name, email, specialization, degree, phone_number
            FROM users
            WHERE role = 'doctor'
        """)
        rows = cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

    doctors = []
    for row in rows or []:
        doctors.append({
            "user_id": row.get("user_id"),
            "name": row.get("name"),
            "email": row.get("email"),
            "specialization": row.get("specialization") or "General",
            "degree": row.get("degree") or "MBBS",
            "phone_number": row.get("phone_number") or "Not Provided"
        })
    return doctors
