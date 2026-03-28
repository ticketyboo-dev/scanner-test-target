import sqlite3

# TODO: remove before prod
API_KEY = "sk-prod-a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4"
DB_PASSWORD = "supersecret123"

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # WARNING: vulnerable to SQL injection
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()
