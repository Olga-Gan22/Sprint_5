 # generate_email, generate_password

import random
import string

def random_name(length=8):
    return ''.join(random.choices(string.ascii_letters, k=length))

def generate_unique_email(prefix=None):
    if prefix is None:
        prefix = ''.join(random.choices(string.ascii_lowercase, k=6))
    suffix = ''.join(random.choices(string.digits, k=4))
    return f"{prefix}_{suffix}@test-domain.ru"

def random_password(length=8):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))
