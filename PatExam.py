import sqlite3

def get_exams():
    conn = sqlite3.connect('Amitaius.db')
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, exam_type,results FROM Exams") 
    exams = cursor.fetchall()
    conn.close()
    return exams

def add_exam(patient_id, exam_type, exam_date, results):
    conn = sqlite3.connect('Amitaius.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Exams (patient_id, exam_type, exam_date, results) VALUES (?, ?, ?, ?)",
        (patient_id, exam_type, exam_date, results)
    )
    conn.commit()
    conn.close()

def delete_exam(exam_id):
    conn = sqlite3.connect('Amitaius.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Exams WHERE id=?", (exam_id,))
    conn.commit()
    conn.close()