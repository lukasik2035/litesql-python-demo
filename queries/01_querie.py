import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

with open("queries/01_select.sql", "r") as f:
    sql = f.read()

cur.executescript(sql)

# executescript doesn't return rows directly,
# so you must run SELECT separately if needed

cur.execute("""
SELECT c.customer_id,
    c.first_name,
    COUNT(o.order_id) AS orders_count
FROM customers c JOIN orders o ON c.customer_id=o.customer_id
GROUP BY c.customer_id, c.first_name
HAVING COUNT(o.order_id) > 2;
""")
rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()