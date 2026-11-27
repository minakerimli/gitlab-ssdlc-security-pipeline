"""Hardened demo app - remediated for SSDLC security gate compliance."""
import os
import re
import sqlite3
import subprocess

import yaml
from flask import Flask, abort, jsonify, request
from werkzeug.security import generate_password_hash

app = Flask(__name__)

# Load credentials from environment variables instead of hardcoding secrets
AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")

HOSTNAME_RE = re.compile(r"^[a-zA-Z0-9.-]{1,253}$")
USERNAME_RE = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")


def hash_password(pw: str) -> str:
    # Strong salted password hashing instead of MD5
    return generate_password_hash(pw)


def fetch_user_by_name(username: str) -> list:
    with sqlite3.connect("users.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE name = ?", (username,))
        return cursor.fetchall()


@app.route("/user")
def get_user():
    raw_name = request.args.get("name", "")
    if not USERNAME_RE.fullmatch(raw_name):
        abort(400, description="Invalid user name parameter")
    rows = fetch_user_by_name(raw_name)
    return jsonify(rows)


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    if not HOSTNAME_RE.match(host) or host.startswith("-"):
        abort(400, description="Invalid host parameter")
    # List arguments without shell=True prevent command injection
    output = subprocess.check_output(["ping", "-c", "1", host], text=True, timeout=5)
    return output


@app.route("/config", methods=["POST"])
def config():
    # safe_load prevents arbitrary code execution via YAML deserialization
    parsed = yaml.safe_load(request.data)
    return jsonify(parsed)


@app.route("/")
def index():
    return "Hello"


if __name__ == "__main__":
    # Debug mode disabled for production safety
    app.run(host="0.0.0.0", debug=False)