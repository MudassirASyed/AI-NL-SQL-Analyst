import sqlite3
import random
from datetime import datetime, timedelta

def create_database():

    conn = sqlite3.connect("data/sales.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY,
        name TEXT,
        city TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS order_items (
        id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER
    )
    """)

    conn.commit()
    conn.close()

def populate_database():

    conn = sqlite3.connect("data/sales.db")
    cursor = conn.cursor()

    customers = [
        ("Alice", "New York"),
        ("Bob", "Chicago"),
        ("Charlie", "Los Angeles"),
        ("David", "Houston"),
        ("Emma", "Boston")
    ]

    cursor.executemany(
        "INSERT INTO customers (name, city) VALUES (?, ?)",
        customers
    )

    products = [
        ("Laptop", 1200),
        ("Phone", 800),
        ("Headphones", 150),
        ("Keyboard", 100),
        ("Mouse", 50)
    ]

    cursor.executemany(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        products
    )

    for i in range(20):

        customer_id = random.randint(1, 5)

        date = datetime.now() - timedelta(days=random.randint(1, 60))

        cursor.execute(
            "INSERT INTO orders (customer_id, order_date) VALUES (?, ?)",
            (customer_id, date.strftime("%Y-%m-%d"))
        )

        order_id = cursor.lastrowid

        product_id = random.randint(1, 5)

        quantity = random.randint(1, 3)

        cursor.execute(
            "INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)",
            (order_id, product_id, quantity)
        )

    conn.commit()
    conn.close()

def insert_customer(name, city):

    conn = sqlite3.connect("data/sales.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO customers (name, city) VALUES (?, ?)",
        (name, city)
    )

    conn.commit()
    conn.close()


def insert_product(name, price):

    conn = sqlite3.connect("data/sales.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        (name, price)
    )

    conn.commit()
    conn.close()


def insert_order(customer_id, product_id, quantity):

    conn = sqlite3.connect("data/sales.db")
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute(
        "INSERT INTO orders (customer_id, order_date) VALUES (?, ?)",
        (customer_id, today)
    )

    order_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)",
        (order_id, product_id, quantity)
    )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_database()
    populate_database()