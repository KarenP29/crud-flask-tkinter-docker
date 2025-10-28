from flask import Flask, jsonify
import tkinter as tk
from tkinter import messagebox
import sqlite3
import threading


app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (code TEXT PRIMARY KEY, name TEXT)")
    conn.commit()
    conn.close()


def get_all_users():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT code, name FROM users")
    users = cursor.fetchall()
    conn.close()
    return users


def update_user_list():
    for widget in user_list_frame.winfo_children():
        widget.destroy()
    for code, name in get_all_users():
        tk.Label(user_list_frame, text=f"{code}: {name}").pack()


def add_user():
    code = code_entry.get()
    name = name_entry.get()
    if code and name:
        try:
            conn = sqlite3.connect("users.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (code, name) VALUES (?, ?)", (code, name))
            conn.commit()
            conn.close()
            update_user_list()
            messagebox.showinfo("Éxito", f"Usuario {name} agregado correctamente.")
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "El código ya existe.")
    else:
        messagebox.showerror("Error", "Por favor, ingrese código y nombre del usuario.")


def delete_user():
    code = code_entry.get()
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE code = ?", (code,))
    conn.commit()
    conn.close()
    update_user_list()
    messagebox.showinfo("Éxito", f"Usuario con código {code} eliminado.")


root = tk.Tk()
root.title("CRUD de Usuarios con SQLite")

tk.Label(root, text="Código del usuario:").pack()
code_entry = tk.Entry(root)
code_entry.pack()

tk.Label(root, text="Nombre del usuario:").pack()
name_entry = tk.Entry(root)
name_entry.pack()

add_button = tk.Button(root, text="Añadir Usuario", command=add_user)
add_button.pack()

delete_button = tk.Button(root, text="Eliminar Usuario", command=delete_user)
delete_button.pack()

user_list_frame = tk.Frame(root)
user_list_frame.pack()


@app.route('/api/users', methods=['GET'])
def api_get_users():
    users = get_all_users()
    return jsonify({code: name for code, name in users})


def run_flask():
    app.run(debug=True, host="0.0.0.0", port=5000, use_reloader=False)

flask_thread = threading.Thread(target=run_flask)
flask_thread.start()


init_db()
update_user_list()
root.mainloop()

