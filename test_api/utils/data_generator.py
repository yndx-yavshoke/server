import uuid
import random
import string

def generate_unique_email(prefix="user", domain="example.com"):

    random_part = uuid.uuid4().hex[:8]  
    return f"{prefix}_{random_part}@{domain}"

def generate_random_string(length=10):
    
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))
