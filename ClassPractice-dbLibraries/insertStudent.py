import sqlite3

conn = sqlite3.connect('students.db')

try:
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO students (name, age, course, is_active)
        VALUES (?, ?, ?, ?)
    ''', ('John Doe', 20, 'Computer Science', 1))
    conn.commit()
    print("Student inserted successfully.")
except sqlite3.Error as e:
    print(f"An error occurred: {e}")
    conn.rollback()
finally:
    conn.close()