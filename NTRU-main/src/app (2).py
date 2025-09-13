from flask import Flask, render_template, request, jsonify
import mysql.connector
from mysql.connector import Error
from ntru import NTRU, Keys
from defaults import *

app = Flask(__name__)

# Connect to MySQL database
def connect_to_mysql():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='wow',
            user='root',
            password='1234ab'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        return None

# Save keys to MySQL database
def save_keys_to_mysql(private_key, public_key, connection):
    try:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO `keys` (private_key, public_key) VALUES (%s, %s)", (private_key, public_key))
        connection.commit()
        return True
    except Error as e:
        return False

# Generate keys
def generate_keys():
    key = Keys(ntru)
    private_key_str = " ".join([str(i) for i in key.f]) + "\n" + " ".join([str(i) for i in key.g])
    public_key_str = " ".join([str(i) for i in key.h])
    return private_key_str, public_key_str

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-keys', methods=['POST'])
def generate_keys_route():
    connection = connect_to_mysql()
    if connection:
        private_key, public_key = generate_keys()
        success = save_keys_to_mysql(private_key, public_key, connection)
        connection.close()
        if success:
            return jsonify({"private_key": private_key, "public_key": public_key}), 200
        else:
            return jsonify({"error": "Failed to save keys to database"}), 500
    else:
        return jsonify({"error": "Failed to connect to database"}), 500

if __name__ == "__main__":
    app.run(debug=True)
