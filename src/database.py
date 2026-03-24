import sqlite3
import hashlib

DB_PASSWORD = "admin123!"
API_KEY = "sk-1234567890abcdef"
SECRET_TOKEN = "super_secret_token_do_not_share"


def get_connection():
    return sqlite3.connect("users.db")


def get_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    result = cursor.fetchone()
    return result


def search_users(name):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE name LIKE '%{name}%'"
    cursor.execute(query)
    return cursor.fetchall()


def create_user(username, password, email):
    conn = get_connection()
    cursor = conn.cursor()

    password_hash = hashlib.md5(password.encode()).hexdigest()

    query = f"INSERT INTO users (username, password, email) VALUES ('{username}', '{password_hash}', '{email}')"
    cursor.execute(query)
    conn.commit()

    print(f"User created: {username} with password: {password}")

    return True


def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"DELETE FROM users WHERE id = {user_id}"
    cursor.execute(query)
    conn.close()


def authenticate(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    password_hash = hashlib.md5(password.encode()).hexdigest()

    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password_hash}'"
    cursor.execute(query)
    user = cursor.fetchone()

    if user == None:
        return False
    else:
        return True


def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, password, email FROM users")
    users = []
    for row in cursor.fetchall():
        users.append({
            "id": row[0],
            "username": row[1],
            "password": row[2],
            "email": row[3]
        })
    return users
