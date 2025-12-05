import psycopg2
import time
time.sleep(5)

try:
    conn = psycopg2.connect(
        host="my-postgres",
        database="mydb",
        user="user",
        password="pass"
    )
    print("Postgres is ready.")

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id SERIAL PRIMARY KEY,
            message TEXT
        );
    """)

    while True:
        msg = input("Enter a message (or type 'exit' to stop): ")

        if msg.lower() == "exit":
            break

        cur.execute("INSERT INTO items (message) VALUES (%s) RETURNING id;", (msg,))
        row_id = cur.fetchone()[0]
        conn.commit()
        print(f"Inserted row id: {row_id}")

    cur.execute("SELECT * FROM items;")
    rows = cur.fetchall()

    print("\nAll stored data:")
    print(f"{'ID':<5} | Message")
    print("-" * 50)

    for row in rows:
        print(f"{row[0]:<5} | {row[1]}")

    cur.close()
    conn.close()

except Exception as e:
    print("Database error:", e)