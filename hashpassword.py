# hash_password.py
import bcrypt
hashed = bcrypt.hashpw(b'doctor123', bcrypt.gensalt())
print(hashed.decode())

