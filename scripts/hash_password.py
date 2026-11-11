"""Genera el hash bcrypt de una contraseña para añadir un usuario a secrets.toml."""
import sys
import bcrypt

password = sys.argv[1] if len(sys.argv) > 1 else input("Contraseña: ")
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
print(hashed)
