import sqlite3
from tkinter import messagebox

conn = sqlite3.connect('Amitaius.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                gender TEXT,
                diagnosis TEXT)''')
conn.commit()

def get_patients():
    cursor.execute("SELECT * FROM patients")
    return cursor.fetchall()

def add_patient(name, age, gender, diagnosis, refresh_callback=None):
    try:
        cursor.execute("INSERT INTO patients (name, age, gender, diagnosis) VALUES (?, ?, ?, ?)",
                       (name, age, gender, diagnosis))
        conn.commit()
        if refresh_callback:
            refresh_callback()
    except Exception as e:
        messagebox.showerror("Ошибка при добавлении", str(e))

def delete_patient(patient_id, refresh_callback=None):
    try:
        cursor.execute("DELETE FROM patients WHERE id=?", (patient_id,))
        conn.commit()
        if refresh_callback:
            refresh_callback()
    except Exception as e:
        messagebox.showerror("Ошибка при удалении", str(e))