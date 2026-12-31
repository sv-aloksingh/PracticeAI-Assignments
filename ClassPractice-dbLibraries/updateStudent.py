import sqlite3

conn = sqlite3.connect('students.db')

try:
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE students
        SET is_active = ?
        WHERE id = ?)
        ''', (0, 1))
    conn.commit()
    print("Student updated successfully.")
except sqlite3.Error as e:
    print(f"An error occurred: {e}")
    conn.rollback()
finally:
    conn.close()