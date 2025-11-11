import sqlite3

def get_tests():
    conn = sqlite3.connect('Amitaius.db')
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, name , tests FROM Tests") 
    exams = cursor.fetchall()
    conn.close()
    return exams