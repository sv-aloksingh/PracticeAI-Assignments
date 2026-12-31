import pyodbc

conn = pyodbc.connect('DRIVER={SQL Server};SERVER=your_server_name;DATABASE=your_database_name;UID=your_username;PWD=your_password')

try:
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INT PRIMARY KEY,
        name VARCHAR(100),
        age INT,
        course VARCHAR(100),
        is_inactive BOOLEAN
    )
    ''')
    conn.commit()
    print("Table created successfully.")
except pyodbc.Error as e:
    print(f"An error occurred: {e}")
    conn.rollback()
finally:
    conn.close()
