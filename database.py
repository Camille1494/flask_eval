import mysql.connector

class Database:
    def __init__(self):
        self.db = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='flask_eval'
        )
        self.cursor = self.db.cursor()

    def __del__(self):
        self.db.close()

    def get_user(self, email, password):
        self.cursor.execute('SELECT * FROM users WHERE email = %s AND password = %s', (email, password))
        return self.cursor.fetchone()

    def email_exists(self, email):
        self.cursor.execute('SELECT * FROM users WHERE email = %s', (email,))
        return self.cursor.fetchone()

    def create_user(self, email, password):
        self.cursor.execute('INSERT INTO users (email, password) VALUES (%s, %s)', (email, password))
        self.db.commit()