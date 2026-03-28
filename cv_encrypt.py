#!/usr/bin/env python3
import hashlib
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import base64
from dotenv import load_dotenv

# loading .env and getting PSK
load_dotenv()
psk = os.getenv("ENCRYPTION_PSK")

if not psk:
    raise ValueError("Error: ENCRYPTION_PSK not found in .env file.")

def pbkdf2_kdf(password, salt):
    password_bytes = password.encode('UTF-8')
    # Deriving 48 bytes from the PSK and salt, for the AES-key (32 bytes) and initialization vector (16 bytes). 
    derived = hashlib.pbkdf2_hmac('sha256', password_bytes, salt, 100000, dklen=48)
    # Retrurning AES-key and initialization vector
    return derived[:32], derived[32:48]

def encrypt_html(raw_html, password):
    salt = os.urandom(16)
    key, iv = pbkdf2_kdf(password, salt)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded_data = pad(raw_html.encode('UTF-8'), AES.block_size)
    encrypted_bytes = cipher.encrypt(padded_data)

    final_blob = b'Salted__' + salt + encrypted_bytes
    return base64.b64encode(final_blob).decode('UTF-8')

# Reading my_cv html and saving it to raw.html for encryption.
with open("my_cv.html", "r", encoding='UTF-8') as f:
    raw_html = f.read()
#Output

blob = encrypt_html(raw_html, psk)
print(blob)

