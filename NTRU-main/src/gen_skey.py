import mysql.connector
from mysql.connector import Error
from ntru import NTRU, Keys
from defaults import *

def connect_to_mysql():
    """
    Connect to MySQL database
    """
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='wow',
            user='root',
            password='1234ab'
        )
        if connection.is_connected():
            print('Connected to MySQL database')
            return connection
    except Error as e:
        print(f"Error connecting to MySQL database: {e}")
        return None

def save_keys_to_mysql(private_key, public_key, connection):
    """
    Save keys to MySQL database
    """
    try:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO `keys` (private_key, public_key) VALUES (%s, %s)", (private_key, public_key))
        connection.commit()
        print("Keys saved to MySQL database")
    except Error as e:
        print(f"Error saving keys to MySQL database: {e}")

def main():
    """
    Driver Code
    """
    connection = connect_to_mysql()
    if connection:
        key = Keys(ntru)

        private_key_str = " ".join([str(i) for i in key.f]) + "\n" + " ".join([str(i) for i in key.g])
        public_key_str = " ".join([str(i) for i in key.h])

        # Save keys to MySQL database
        save_keys_to_mysql(private_key_str, public_key_str, connection)



        connection.close() # Close MySQL connection

if __name__ == "__main__":
    main()
