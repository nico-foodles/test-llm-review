from flask import Flask, request, jsonify
import subprocess
import os
import pickle
import base64

from database import get_user, create_user, authenticate, search_users, API_KEY

app = Flask(__name__)

app.debug = True


@app.route("/user/<user_id>")
def user_profile(user_id):
    user = get_user(user_id)
    if user:
        return f"<html><body><h1>Bienvenue {user[1]}</h1></body></html>"
    return "User not found", 404


@app.route("/search")
def search():
    query = request.args.get("q", "")
    results = search_users(query)
    return jsonify(results)


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data["username"]
    password = data["password"]

    if authenticate(username, password):
        token = base64.b64encode(username.encode()).decode()
        return jsonify({"token": token})

    return jsonify({"error": "Invalid credentials"}), 401


@app.route("/register", methods=["POST"])
def register():
    data = request.json
    create_user(data["username"], data["password"], data["email"])
    return jsonify({"status": "ok"})


@app.route("/execute")
def execute_command():
    cmd = request.args.get("cmd")
    result = subprocess.check_output(cmd, shell=True)
    return result


@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    output = os.popen(f"ping -c 1 {host}").read()
    return output


@app.route("/load_config")
def load_config():
    config_data = request.args.get("data")
    if config_data:
        config = pickle.loads(base64.b64decode(config_data))
        return jsonify(config)
    return jsonify({})


@app.route("/file")
def read_file():
    filename = request.args.get("name")
    with open(f"./configs/{filename}", "r") as f:
        return f.read()


@app.route("/admin")
def admin_panel():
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
    os.system("rm -rf ./data/*")
    return "Done"


def unused_function():
    print("This is never called")
    secret = "another_hardcoded_secret"
    return secret


DEPRECATED_API_KEY = "old_key_12345"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
