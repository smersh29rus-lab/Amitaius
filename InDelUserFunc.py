import sqlite3
from tkinter import messagebox

# Функция доавления нового пользователя
def add_user(username, password, role):
    if not username or not password or not role:
        messagebox.showwarning("Предупреждение", "Заполните все поля")
        return
    conn = sqlite3.connect("Amitaius.db")
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (username, password, role))
        conn.commit()
        messagebox.showinfo("Добавление", "Пользователь добавлен")
    except sqlite3.IntegrityError:
        messagebox.showerror("Ошибка", "Пользователь уже существует")
    finally:
        conn.close()

 # Функция обновления id пользователей и сброса автоинкремента в БД при удалении ЛЮБЫХ пользователей
def reassign_ids_and_reset_autoincrement():
    conn = sqlite3.connect("Amitaius.db")
    cur = conn.cursor()

    try:
        # Временная таблица с порядковыми номерами, упорядоченными по текущему id
        cur.execute("CREATE TEMP TABLE temp_ids AS SELECT ROW_NUMBER() OVER (ORDER BY id) AS new_id, id AS old_id FROM users;")
        
        # Обновление id в таблице users по new_id
        cur.execute("""
            UPDATE users
            SET id = (
                SELECT new_id FROM temp_ids WHERE old_id = users.id
            )
        """)
        conn.commit()

        cur.execute("SELECT MAX(id) FROM users;")   # Максимальный id после обновления
        max_id = cur.fetchone()[0]
        
        if max_id is None:   # если таблица пуста дефолт-присвоение 0
            max_id = 0  

        # Сброс автоинкремента, вывод в консоль для разработчика последующий ID на присвоение
        cur.execute("DELETE FROM sqlite_sequence WHERE name='users';")
        conn.commit()
        print(f"ID переприсвоены, автоинкремент сброшен. Следующий ID будет {max_id + 1}")

    except sqlite3.Error as e:
        print("Ошибка:", e)
    finally:
        conn.close()

# Функция удаления пользователя
def delete_user(username_to_delete):
    if not username_to_delete:
        messagebox.showwarning("Предупреждение", "Введите имя пользователя")
        return
    conn = sqlite3.connect("Amitaius.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE username=?", (username_to_delete,))
    
    if cur.rowcount == 0:
        messagebox.showinfo("Информация", "Пользователь не найден")
    else:
        messagebox.showinfo("Удаление", f"Пользователь '{username_to_delete}' удален")
    
    conn.commit()
    conn.close()
    reassign_ids_and_reset_autoincrement()



