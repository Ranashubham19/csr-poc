import sqlite3

def get_user(user_id):
    conn = sqlite3.connect('app.db')
    return conn.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchone()
