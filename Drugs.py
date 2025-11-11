import sqlite3

def get_drugs():
    conn = sqlite3.connect('Amitaius.db')
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, name,drug FROM Drugs") 
    drugs = cursor.fetchall()
    conn.close()
    return drugs