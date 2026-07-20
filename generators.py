import random
import string

def generate_unique_email():
    first_name = ''.join(random.choices(string.ascii_letters, k=6)).lower()
    last_name = ''.join(random.choices(string.ascii_letters, k=8)).lower()
    cohort = "1999"
    digits = ''.join(random.choices(string.digits, k=3))
    return f"{first_name}_{last_name}_{cohort}_{digits}@yandex.ru"

def generate_password():
    letters = random.choices(string.ascii_letters, k=4)
    digits = random.choices(string.digits, k=2)
    pwd_chars = letters + digits
    random.shuffle(pwd_chars)
    return ''.join(pwd_chars)
