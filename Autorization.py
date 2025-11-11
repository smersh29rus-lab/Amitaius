import sqlite3
from tkinter import messagebox

def check_login(entry_login, entry_password, auth_window, main_app_func):
    username = entry_login.get()
    password = entry_password.get()
    # Подключение к базе данных
    conn = sqlite3.connect("Amitaius.db")
    cursor = conn.cursor()
    cursor.execute("SELECT username, role FROM users WHERE username=? AND password=?", (username, password))
    result = cursor.fetchone()
    conn.close()
     # Проверка результата авторизации
    if result:
        user_role = result[1]
        user_name = result[0]
        auth_window.destroy()
        main_app_func(user_role,user_name)
    else:
        messagebox.showerror("Ошибка", "Неверный логин или пароль")