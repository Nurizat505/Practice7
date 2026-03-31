from connect import connect
import csv

def create_table():
    conn = connect()
    if conn is None:
        return
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS phonebook (
            id SERIAL PRIMARY KEY,
            username VARCHAR(100),
            phone VARCHAR(20)
        )
    """)
    conn.commit()
    conn.close()

def insert_console():
    conn = connect()
    if conn is None:
        return
    cur = conn.cursor()
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    cur.execute("INSERT INTO phonebook (username, phone) VALUES (%s, %s)", (name, phone))
    conn.commit()
    conn.close()

def insert_csv():
    conn = connect()
    if conn is None:
        return
    cur = conn.cursor()
    try:
        with open("contacts.csv", "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 2:
                    cur.execute("INSERT INTO phonebook (username, phone) VALUES (%s, %s)", (row[0], row[1]))
        conn.commit()
    except FileNotFoundError:
        print("contacts.csv не найден")
    conn.close()

def show_contacts():
    conn = connect()
    if conn is None:
        return
    cur = conn.cursor()
    cur.execute("SELECT * FROM phonebook")
    rows = cur.fetchall()
    for row in rows:
        print(row)
    conn.close()

def update_contact():
    conn = connect()
    if conn is None:
        return
    cur = conn.cursor()
    name = input("Enter name to update: ")
    new_phone = input("Enter new phone: ")
    cur.execute("UPDATE phonebook SET phone=%s WHERE username=%s", (new_phone, name))
    conn.commit()
    conn.close()

def delete_contact():
    conn = connect()
    if conn is None:
        return
    cur = conn.cursor()
    name = input("Enter name to delete: ")
    cur.execute("DELETE FROM phonebook WHERE username=%s", (name,))
    conn.commit()
    conn.close()

create_table()

while True:
    print("\n1 - Insert from console")
    print("2 - Insert from CSV")
    print("3 - Show contacts")
    print("4 - Update contact")
    print("5 - Delete contact")
    print("0 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        insert_console()
    elif choice == "2":
        insert_csv()
    elif choice == "3":
        show_contacts()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "0":
        break
