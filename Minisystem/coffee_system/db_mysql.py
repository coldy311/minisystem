import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="coffee_db"
    )

# GET MENU
def get_menu():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM menu")
    result = cursor.fetchall()

    conn.close()
    return result

# 🟢 SAVE PER ITEM (transactions)
def save_transaction(item_name, category, price, quantity, total, cash, change):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        sql = """
        INSERT INTO transactions
        (item_name, category, price, quantity, total, cash, change_amount)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (item_name, category, price, quantity, total, cash, change)

        cursor.execute(sql, values)
        conn.commit()

        print("✔ SAVED TO transactions:", item_name)

    except Exception as e:
        print("❌ transactions ERROR:", e)

    finally:
        conn.close()

# =========================
# 🔵 SAVE GROUPED ORDER (transactions1)
# =========================
def save_transaction1(transaction_id, items, total_amount, cash, change):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        sql = """
        INSERT INTO transactions1
        (transaction_id, items, total_amount, cash, change_amount)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (transaction_id, items, total_amount, cash, change)

        cursor.execute(sql, values)
        conn.commit()

        print("✔ SAVED TO transactions1:", transaction_id)

    except Exception as e:
        print("❌ transactions1 ERROR:", e)

    finally:
        conn.close()