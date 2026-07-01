import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("PRAGMA foreign_keys = ON")

# -----------------------
# Drop old tables
# -----------------------

tables = [
    "reviews",
    "order_items",
    "orders",
    "products",
    "customers",
    "categories",
    "suppliers",
]

for table in tables:
    cur.execute(f"DROP TABLE IF EXISTS {table}")

# -----------------------
# Create tables
# -----------------------

cur.execute("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    city TEXT,
    country TEXT,
    signup_date DATE
)
""")

cur.execute("""
CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY,
    name TEXT
)
""")

cur.execute("""
CREATE TABLE suppliers (
    supplier_id INTEGER PRIMARY KEY,
    company_name TEXT,
    country TEXT
)
""")

cur.execute("""
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category_id INTEGER,
    supplier_id INTEGER,
    price REAL,
    stock INTEGER,
    FOREIGN KEY(category_id) REFERENCES categories(category_id),
    FOREIGN KEY(supplier_id) REFERENCES suppliers(supplier_id)
)
""")

cur.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    status TEXT,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
)
""")

cur.execute("""
CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price REAL,
    FOREIGN KEY(order_id) REFERENCES orders(order_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
)
""")

cur.execute("""
CREATE TABLE reviews (
    review_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    rating INTEGER,
    comment TEXT,
    review_date DATE,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
)
""")

# -----------------------
# Seed data
# -----------------------

categories = [
    "Electronics",
    "Books",
    "Home",
    "Sports",
    "Food",
    "Clothing"
]

for c in categories:
    cur.execute(
        "INSERT INTO categories(name) VALUES (?)",
        (c,)
    )

supplier_names = [
    "TechWorld",
    "GlobalBooks",
    "HomeStore",
    "SportMax",
    "FreshFoods",
    "FashionHub"
]

for s in supplier_names:
    cur.execute(
        "INSERT INTO suppliers(company_name,country) VALUES (?,?)",
        (
            s,
            random.choice(["USA", "Germany", "France", "Japan", "Poland"])
        )
    )

first_names = [
    "John","Anna","Tom","Kate","Mike","Julia",
    "David","Sarah","Robert","Emma"
]

last_names = [
    "Smith","Brown","Johnson","Miller","Wilson",
    "Taylor","Anderson","White"
]

cities = [
    "Warsaw","Berlin","Paris","Tokyo","Prague",
    "Madrid","Rome","London"
]

for i in range(50):

    signup = datetime(2022,1,1) + timedelta(days=random.randint(0,1000))

    cur.execute("""
    INSERT INTO customers(
        first_name,
        last_name,
        city,
        country,
        signup_date
    )
    VALUES (?,?,?,?,?)
    """,
    (
        random.choice(first_names),
        random.choice(last_names),
        random.choice(cities),
        random.choice(["Poland","Germany","France","UK"]),
        signup.date()
    ))

products = [
    "Laptop","Keyboard","Mouse","Monitor",
    "Novel","Cookbook","Chair","Desk",
    "Football","Protein Bar","Jacket","Sneakers",
    "Coffee","Tea","Camera","Phone","Tablet",
    "Headphones","Lamp","Backpack"
]

for p in products:

    category = random.randint(1,6)
    supplier = random.randint(1,6)

    price = round(random.uniform(5,1500),2)

    stock = random.randint(0,300)

    cur.execute("""
    INSERT INTO products(
        name,
        category_id,
        supplier_id,
        price,
        stock
    )
    VALUES (?,?,?,?,?)
    """,
    (
        p,
        category,
        supplier,
        price,
        stock
    ))

statuses = [
    "NEW",
    "PAID",
    "SHIPPED",
    "DELIVERED",
    "CANCELLED"
]

order_id = 1

for _ in range(120):

    customer = random.randint(1,50)

    order_date = datetime(2023,1,1) + timedelta(days=random.randint(0,700))

    cur.execute("""
    INSERT INTO orders(
        order_id,
        customer_id,
        order_date,
        status
    )
    VALUES (?,?,?,?)
    """,
    (
        order_id,
        customer,
        order_date.date(),
        random.choice(statuses)
    ))

    for _ in range(random.randint(1,5)):

        product = random.randint(1,20)

        cur.execute(
            "SELECT price FROM products WHERE product_id=?",
            (product,)
        )

        price = cur.fetchone()[0]

        cur.execute("""
        INSERT INTO order_items(
            order_id,
            product_id,
            quantity,
            unit_price
        )
        VALUES (?,?,?,?)
        """,
        (
            order_id,
            product,
            random.randint(1,4),
            price
        ))

    order_id += 1

comments = [
    "Excellent",
    "Very good",
    "Average",
    "Poor",
    "Fantastic",
    "Would buy again"
]

for _ in range(200):

    cur.execute("""
    INSERT INTO reviews(
        customer_id,
        product_id,
        rating,
        comment,
        review_date
    )
    VALUES (?,?,?,?,?)
    """,
    (
        random.randint(1,50),
        random.randint(1,20),
        random.randint(1,5),
        random.choice(comments),
        (
            datetime(2023,1,1)
            + timedelta(days=random.randint(0,700))
        ).date()
    ))

conn.commit()
conn.close()

print("shop.db created successfully!")