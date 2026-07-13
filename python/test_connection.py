# Test database connection

from db_connection import get_connection

connection = get_connection()

print("Connected successfully!")

connection.close()