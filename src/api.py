from flask import Flask, request, jsonify
import subprocess
import os
import pickle
import base64

from database import get_user, create_user, authenticate, search_users, API_KEY

app = Flask(__name__)

# Debug mode activé en production
app.debug = True


@app.route("/user/<user_id>")
def user_profile(user_id):
    """Affiche le profil utilisateur"""
    user = get_user(user_id)  # Pas de validation de user_id
    if user:
        # XSS: on renvoie le HTML sans échappement
        return f"<html><body><h1>Bienvenue {user[1]}</h1></body></html>"
    return "User not found", 404


@app.route("/search")
def search():
    """Recherche d'utilisateurs"""
    query = request.args.get("q", "")
    # Pas de validation ni de sanitization
    results = search_users(query)
    return jsonify(results)


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data["username"]  # KeyError potentiel
    password = data["password"]  # KeyError potentiel

    if authenticate(username, password):
        # Token prévisible basé sur le username
        token = base64.b64encode(username.encode()).decode()
        return jsonify({"token": token})

    return jsonify({"error": "Invalid credentials"}), 401


@app.route("/register", methods=["POST"])
def register():
    data = request.json
    # Aucune validation des données
    create_user(data["username"], data["password"], data["email"])
    return jsonify({"status": "ok"})


@app.route("/execute")
def execute_command():
    """Exécute une commande système (pour debug)"""
    cmd = request.args.get("cmd")
    # Command injection critique!
    result = subprocess.check_output(cmd, shell=True)
    return result


@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    # Command injection via ping
    output = os.popen(f"ping -c 1 {host}").read()
    return output


@app.route("/load_config")
def load_config():
    """Charge une configuration sérialisée"""
    config_data = request.args.get("data")
    if config_data:
        # Désérialisation non sécurisée (RCE possible)
        config = pickle.loads(base64.b64decode(config_data))
        return jsonify(config)
    return jsonify({})


@app.route("/file")
def read_file():
    """Lit un fichier de configuration"""
    filename = request.args.get("name")
    # Path traversal vulnerability
    with open(f"./configs/{filename}", "r") as f:
        return f.read()


@app.route("/admin")
def admin_panel():
    """Panel d'administration"""
    # Pas d'authentification requise!
    return """
    <html>
        <body>
            <h1>Admin Panel</h1>
            <a href="/admin/delete_all">Delete all users</a>
        </body>
    </html>
    """


@app.route("/admin/delete_all")
def delete_all_users():
    # Pas de confirmation, pas d'auth
    os.system("rm -rf ./data/*")  # Dangereux!
    return "Done"


# Code mort qui ne sera jamais exécuté
def unused_function():
    print("This is never called")
    secret = "another_hardcoded_secret"
    return secret


# Variable globale non utilisée
DEPRECATED_API_KEY = "old_key_12345"


if __name__ == "__main__":
    # Écoute sur toutes les interfaces (0.0.0.0) avec debug
    app.run(host="0.0.0.0", port=5000, debug=True)
