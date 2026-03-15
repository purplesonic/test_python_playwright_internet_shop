from dotenv import load_dotenv
import os
import uuid
import random
import string

def short_email_pattern(domain="list.ru"):
    letters = string.ascii_lowercase
    digit = str(random.randint(0, 9))
    username = random.choice(letters) + digit + random.choice(letters)
    return f"{username}@{domain}"

def generate_uuid_login(prefix: str = "usr"):
    unique_id = str(uuid.uuid4()).replace("-", "")[:8]
    return f"{prefix}{unique_id}"


RANDOM_LOGIN = generate_uuid_login()
RANDOM_EMAIL = short_email_pattern()

load_dotenv()
NAME = os.getenv("NAME")
PASSWORD = os.getenv("PASSWORD")
REG_PASSWORD = os.getenv("REG_PASSWORD")
EMAIL = os.getenv("EMAIL")
WRONG_NAME = os.getenv("WRONG_NAME")