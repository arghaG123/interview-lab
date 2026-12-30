import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.executescript("""
CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT, salary INTEGER);
CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    status TEXT,
    total INTEGER,
    created_at TEXT
);

INSERT INTO employees (name, salary) VALUES
    ('Argha', 2400000), ('Rahul', 1800000), ('Sneha', 1200000), ('Amit', 1500000);

INSERT INTO users (email) VALUES
    ('a@test.com'), ('b@test.com'), ('a@test.com'), ('c@test.com'), ('b@test.com');

INSERT INTO orders (user_id, status, total, created_at) VALUES
    (1, 'paid', 500, '2026-12-01'),
    (1, 'paid', 1200, '2026-12-05'),
    (2, 'pending', 800, '2026-12-02'),
    (2, 'paid', 950, '2026-12-09');
""")

print("---2nd higest salary")
q1 = """select DISTINCT salary
        from employees
        order by id desc
        limit 1 offset 1;
    """
print(cur.execute(q1).fetchall())

print("\n---Duplicate email")
q2 = """ select email , count(*) as total
        from users
        group by email
        having count(*) > 1

    """
print(cur.execute(q2).fetchall())

print("\n ---Print latest order ---")
q3 = """
    with ranked_orders AS (
        select id , user_id,total,created_at,
        ROW_NUMBER() OVER (PARTITION by user_id order by created_at desc ) as rn
        from orders
    )
    select id, user_id,total,created_at
    from ranked_orders
    where rn = 1
  """
print(cur.execute(q3).fetchall())

print("\n--- 4. EXPLAIN QUERY PLAN (Before vs After Composite Index) ---")
print("Before index", cur.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 1 AND status='paid'").fetchall())

cur.execute("CREATE INDEX idx_orders_user_status ON orders(user_id,status)")

print("After index (user_id + status)", cur.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 1 AND status='paid'").fetchall())

print("Witout leading coloumn (Only status)", cur.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE status='paid'").fetchall())

conn.close()