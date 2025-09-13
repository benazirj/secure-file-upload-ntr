import mysql.connector

try:
    # Establish connection
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234ab",
        database="wow"
    )
    
    # Check if connection is successful
    if mydb.is_connected():
        print("Connected to MySQL database")
    else:
        print("Failed to connect to MySQL database")

    # Close the connection
    mydb.close()
    print("Connection closed")

except mysql.connector.Error as e:
    print("Error connecting to MySQL database:", e)
