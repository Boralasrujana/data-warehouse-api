import psycopg2
from datetime import datetime

try:
   
    conn = psycopg2.connect(
        host="localhost",
        database="data_warehousing",
        user="postgres",
        password="180903"
    )
    cursor = conn.cursor()
    print("Connected")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Customer_Dim (
        customer_id SERIAL PRIMARY KEY,
        customer_name VARCHAR(100),
        city VARCHAR(50),
        gender VARCHAR(10)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Product_Dim (
        product_id SERIAL PRIMARY KEY,
        product_name VARCHAR(100)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Date_Dim (
        date_id SERIAL PRIMARY KEY,
        full_date DATE,
        day INT,
        month INT,
        year INT
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Fact_Sales (
        sales_id SERIAL PRIMARY KEY,
        customer_id INT,
        product_id INT,
        date_id INT,
        quantity INT,
        total_amount NUMERIC,
        FOREIGN KEY (customer_id) REFERENCES Customer_Dim(customer_id),
        FOREIGN KEY (product_id) REFERENCES Product_Dim(product_id),
        FOREIGN KEY (date_id) REFERENCES Date_Dim(date_id)
    );
    """)

    conn.commit()
    print(" Tables created")

    cursor.execute("""
    INSERT INTO Customer_Dim (customer_name, city, gender) VALUES
    ('Alice', 'Delhi', 'F'),
    ('Bob', 'Mumbai', 'M');
    """)

    cursor.execute("""
    INSERT INTO Product_Dim (product_name) VALUES
    ('Laptop'),
    ('Phone');
    """)

    d1 = datetime(2025, 1, 1)
    d2 = datetime(2025, 1, 2)

    cursor.execute("""
    INSERT INTO Date_Dim (full_date, day, month, year)
    VALUES (%s, %s, %s, %s)
    """, (d1.date(), d1.day, d1.month, d1.year))

    cursor.execute("""
    INSERT INTO Date_Dim (full_date, day, month, year)
    VALUES (%s, %s, %s, %s)
    """, (d2.date(), d2.day, d2.month, d2.year))

    conn.commit()
    print(" Data inserted")


    cursor.execute("""
    INSERT INTO Fact_Sales (customer_id, product_id, date_id, quantity, total_amount)
    VALUES
    (1, 1, 1, 1, 50000),
    (2, 2, 2, 2, 40000);
    """)

    conn.commit()
    print("Sales data inserted")


    cursor.execute("""
    SELECT c.customer_name, p.product_name, f.total_amount
    FROM Fact_Sales f
    JOIN Customer_Dim c ON f.customer_id = c.customer_id
    JOIN Product_Dim p ON f.product_id = p.product_id;
    """)

    rows = cursor.fetchall()

    print("\n Result:")
    for r in rows:
        print(r)

except Exception as e:
    print(" Error:", e)

finally:
    cursor.close()
    conn.close()
    print(" Connection closed")




