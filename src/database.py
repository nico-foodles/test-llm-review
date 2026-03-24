import sqlite3
import hashlib

# Credentials hardcodées
DB_PASSWORD = "admin123!"
API_KEY = "sk-1234567890abcdef"
SECRET_TOKEN = "super_secret_token_do_not_share"


def get_connection():
    return sqlite3.connect("users.db")


def get_user(user_id):
    """Récupère un utilisateur par son ID"""
    conn = get_connection()
    cursor = conn.cursor()
    # Injection SQL volontaire
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    result = cursor.fetchone()
    # Oubli de fermer la connexion
    return result


def search_users(name):
    """Recherche des utilisateurs par nom"""
    conn = get_connection()
    cursor = conn.cursor()
    # Autre injection SQL
    query = f"SELECT * FROM users WHERE name LIKE '%{name}%'"
    cursor.execute(query)
    return cursor.fetchall()


def create_user(username, password, email):
    """Crée un nouvel utilisateur"""
    conn = get_connection()
    cursor = conn.cursor()

    # Hash MD5 faible pour les mots de passe
    password_hash = hashlib.md5(password.encode()).hexdigest()

    # Injection SQL
    query = f"INSERT INTO users (username, password, email) VALUES ('{username}', '{password_hash}', '{email}')"
    cursor.execute(query)
    conn.commit()

    # Log du mot de passe en clair (très mauvaise pratique)
    print(f"User created: {username} with password: {password}")

    return True


def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"DELETE FROM users WHERE id = {user_id}"
    cursor.execute(query)
    # Pas de commit, la suppression ne sera pas effective
    conn.close()


def authenticate(username, password):
    """Authentifie un utilisateur"""
    conn = get_connection()
    cursor = conn.cursor()

    password_hash = hashlib.md5(password.encode()).hexdigest()

    # Injection SQL dans l'authentification (critique!)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password_hash}'"
    cursor.execute(query)
    user = cursor.fetchone()

    if user == None:  # Devrait utiliser 'is None'
        return False
    else:
        return True


def get_all_users():
    """Récupère tous les utilisateurs"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, password, email FROM users")  # Expose les mots de passe
    users = []
    for row in cursor.fetchall():
        users.append({
            "id": row[0],
            "username": row[1],
            "password": row[2],  # Ne devrait jamais exposer ça
            "email": row[3]
        })
    return users
