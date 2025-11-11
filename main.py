import tkinter as tk
from tkinter import ttk, messagebox

import sqlite3

from InDelUserFunc import add_user, delete_user   # Функция добавления и удаления пользователей 
from Autorization import check_login   # Функция авторизации и проверки пользователя 
from InDelPatientFunc import get_patients, add_patient, delete_patient  # Функции действий с пациентами
from PatExam import get_exams, add_exam, delete_exam # Функции действий с обследованиями
from Drugs import get_drugs # Функции действий с Аптекой
from PatTests import get_tests # Функции действий с Анализами

user_role = None # Задаем глобальные переменные тк функционал и вид зависит от юзера/админа
user_name = None

def refresh_patients_table():
    for row in patients_tree.get_children():
        patients_tree.delete(row)
    for patient in get_patients():
        patients_tree.insert('', 'end', iid=patient[0], values=patient)

# Основное окно приложения 
def main_app(role, username):
    app = tk.Tk()
    app.title(f"МИС АМИТАЙЮС:       Пользователь:  {username}")
    app.geometry("1200x600+100+100")
    app.update_idletasks()

    notebook = ttk.Notebook()
    notebook.pack(expand=True, fill=tk.BOTH)

    # Создание вкладок основного окна по словарю
    tabs = {
        "Пациенты": ttk.Frame(notebook),
        "Обследования": ttk.Frame(notebook),
        "Анализы": ttk.Frame(notebook),
        "Аптека": ttk.Frame(notebook),
        "Информация": ttk.Frame(notebook)
    }
    for name, frame in tabs.items():
        notebook.add(frame, text=name)

    # Таблица для отображения пациентов
    patients_frame = tabs["Пациенты"]
    columns = ('Номер ', 'ИМЯ', 'Возраст', 'Пол', 'Диагноз')
    global patients_tree
    patients_tree = ttk.Treeview(patients_frame, columns=columns, show='headings')
    for col in columns:
        patients_tree.heading(col, text=col.capitalize())
        patients_tree.column(col, anchor='center')
    patients_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # Обновляем таблицу при запуске
    refresh_patients_table()

    # Правый фрейм для форм и кнопок
    control_frame = tk.Frame(patients_frame)
    control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

    # Поля для добавления пациента
    tk.Label(control_frame, text="Имя:").pack()
    name_entry = tk.Entry(control_frame)
    name_entry.pack()

    tk.Label(control_frame, text="Возраст:").pack()
    age_entry = tk.Entry(control_frame)
    age_entry.pack()

    tk.Label(control_frame, text="Пол:").pack()
    gender_entry = tk.Entry(control_frame)
    gender_entry.pack()

    tk.Label(control_frame, text="Диагноз:").pack()
    diagnosis_entry = tk.Entry(control_frame)
    diagnosis_entry.pack()

    # Кнопка добавить
    def add_patient_cmd():
        name = name_entry.get()
        age = age_entry.get()
        gender = gender_entry.get()
        diagnosis = diagnosis_entry.get()

        if not name or not age:
            messagebox.showwarning("Внимание", "Введите имя и возраст")
            return

        try:
            age_int = int(age)
        except ValueError:
            messagebox.showwarning("Внимание", "Возраст должен быть числом")
            return

        add_patient(name, age_int, gender, diagnosis, refresh_callback=refresh_patients_table)

        # Очистка полей
        name_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        gender_entry.delete(0, tk.END)
        diagnosis_entry.delete(0, tk.END)

    ttk.Button(control_frame, text="Добавить пациента", command=add_patient_cmd).pack(pady=5)

    # Кнопка удалить выбраного
    def delete_selected_patient():
        selected_item = patients_tree.selection()
        if selected_item:
            patient_id = selected_item[0]
            delete_patient(patient_id, refresh_callback=refresh_patients_table)
        else:
            messagebox.showwarning("Внимание", "Выберите пациента для удаления")

    ttk.Button(control_frame, text="Удалить выбранного", command=delete_selected_patient).pack(pady=5)

    # Таблица для отображения обследований
    exams_frame = tabs["Обследования"]
    columns_exams = ('Номер', 'ИМЯ', 'Обследование', 'Результат')
    global exams_tree
    exams_tree = ttk.Treeview(exams_frame, columns=columns_exams, show='headings')
    for col in columns_exams:
        exams_tree.heading(col, text=col.capitalize())
    exams_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    controle_exams_frame = tk.Frame(exams_frame)
    controle_exams_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

    # Поля для добавления Обследования
    tk.Label(controle_exams_frame, text="Имя:").pack()
    exams_name_entry = tk.Entry(controle_exams_frame)
    exams_name_entry.pack()

    tk.Label(controle_exams_frame, text="Номер Пациента").pack()
    exams_number_entry = tk.Entry(controle_exams_frame)
    exams_number_entry.pack()

    tk.Label(controle_exams_frame, text="Обследование").pack()
    exams_exams_entry = tk.Entry(controle_exams_frame)
    exams_exams_entry.pack()

    tk.Label(controle_exams_frame, text="Результат").pack()
    exams_result_entry = tk.Entry(controle_exams_frame)
    exams_result_entry.pack()
    exams_data = get_exams()
    for exam in exams_data:
        exams_tree.insert('', 'end', values=exam)

    # Таблица для отображения анализов
    tests_frame = tabs["Анализы"]
    columns_tests = ('Номер', 'ИМЯ', 'Анализы')

    global tests_tree
    tests_tree = ttk.Treeview(tests_frame, columns=columns_tests, show='headings')
    for col in columns_tests:
        tests_tree.heading(col, text=col.capitalize())
    tests_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    controle_tests_frame = tk.Frame(tests_frame)
    controle_tests_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)
    tests_data = get_tests()
    for test in tests_data:
        tests_tree.insert('', 'end', values=test)

    # Поля для добавления анализы
    tk.Label(controle_tests_frame, text="Номер:").pack()
    tests_number_entry = tk.Entry(controle_tests_frame)
    tests_number_entry.pack()

    tk.Label(controle_tests_frame, text="Имя").pack()
    tests_name_entry = tk.Entry(controle_tests_frame)
    tests_name_entry.pack()

    tk.Label(controle_tests_frame, text="Лекарства").pack()
    tests_exams_entry = tk.Entry(controle_tests_frame)
    tests_exams_entry.pack()

    # Таблица для отображения Аптеки
    drugs_frame = tabs["Аптека"]
    columns_drugs = ('Номер', 'ИМЯ', 'Лекарство')

    global drugs_tree
    drugs_tree = ttk.Treeview(drugs_frame, columns=columns_drugs, show='headings')
    for col in columns_drugs:
        drugs_tree.heading(col, text=col.capitalize())
    drugs_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    controle_drugs_frame = tk.Frame(drugs_frame)
    controle_drugs_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)
    drugs_data = get_drugs()
    for drug in drugs_data:
        drugs_tree.insert('', 'end', values=drug)


    # Поля для добавления Аптека
    tk.Label(controle_drugs_frame, text="Номер:").pack()
    drugs_number_entry = tk.Entry(controle_drugs_frame)
    drugs_number_entry.pack()

    tk.Label(controle_drugs_frame, text="Имя").pack()
    drugs_name_entry = tk.Entry(controle_drugs_frame)
    drugs_name_entry.pack()

    tk.Label(controle_drugs_frame, text="Лекарства").pack()
    drugs_exams_entry = tk.Entry(controle_drugs_frame)
    drugs_exams_entry.pack()

    notes_frame = tabs["Информация"]
    controle_notes_frame = tk.Frame(notes_frame)
    controle_notes_frame.pack(side=tk.LEFT, fill=tk.Y, padx=20, pady=20)
    message = ("Студент ИС-11 (184418),\n"
               "Беляев Игорь Дмитриевич,\n"
               "Nickname: @Balbesov-Peresdachin")
    tk.Button(controle_notes_frame, text="Информация о разработчике", 
              command=lambda: messagebox.showinfo("Информация о разработчике", message)).pack()

    # Добавление вкладок основного окна для администратора
    if role == "admin":
         # Вкладки для добавления и удаления пользователей 
        add_user_frame = tk.Frame(notebook)
        delete_user_frame = tk.Frame(notebook)
        notebook.add(add_user_frame, text="Добавить пользователя")
        notebook.add(delete_user_frame, text="Удалить пользователя")
        
        # Поля вкладки "Добавить пользователя" 
        tk.Label(add_user_frame, text="Имя пользователя:").pack() 
        username_entry = tk.Entry(add_user_frame)
        username_entry.pack()
        tk.Label(add_user_frame, text="Пароль:").pack()
        password_entry = tk.Entry(add_user_frame)
        password_entry.pack()
        tk.Label(add_user_frame, text="Роль (admin/user):").pack()
        role_entry = tk.Entry(add_user_frame)
        role_entry.pack()   

        # Поля вкладки "Удалить пользователя"
        tk.Label(delete_user_frame, text="Введите имя пользователя для удаления:").pack()
        del_username_entry = tk.Entry(delete_user_frame)
        del_username_entry.pack()

        # Функци для вкладки "Добавить пользователя" 
        tk.Button(add_user_frame, text="Добавить", command=lambda: add_user(
                    username_entry.get(),
                    password_entry.get(),
                    role_entry.get()
                )).pack()

        tk.Button(delete_user_frame, text="Удалить пользователя", command=lambda: delete_user(
                    del_username_entry.get()
                )).pack()

        app.mainloop()

# Обработчик нажатий клавиш
def on_key_press(event):
    if event.keysym == 'Escape':
        auth_window.destroy()
    elif event.keysym in ('Return', 'KP_Enter'):
        check_login()

# Окно авторизации
auth_window = tk.Tk()
auth_window.title("Авторизация")
auth_window.geometry("400x200+500+300")
auth_window.bind("<Key>", on_key_press)

# Поля ввода окна авторизации
tk.Label(auth_window, text="Логин:").pack(pady=5)
entry_login = tk.Entry(auth_window)
entry_login.pack(pady=5)
tk.Label(auth_window, text="Пароль:").pack(pady=5)
entry_password = tk.Entry(auth_window, show="*")
entry_password.pack(pady=5)
tk.Button(auth_window, text="Войти", command=lambda: check_login(entry_login, entry_password, auth_window, main_app)).pack(pady=15)

auth_window.mainloop()