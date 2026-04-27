import random
import string

def generate_random_string(length=10):
    """Генерация случайной строки"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

def generate_email():
    """Генерация случайного email"""
    login = ''.join(random.choice(string.ascii_lowercase) for _ in range(6))
    domain = random.choice(['mail.ru', 'gmail.ru', 'rambler.ru', 'titan.com'])
    return f"{login}@{domain}"

def generate_password(length=12):
    """Генерация случайного пароля"""
    characters = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(characters) for _ in range(length))