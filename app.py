from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

# DB connection
def get_conn():
    return psycopg2.connect(
        host="localhost",
        database="data_warehousing",
        user="postgres",
        password="180903"
    )

@app.route('/customers', methods=['GET'])
def customers():
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Customer_Dim")
    rows = cursor.fetchall()

    data = []
    for r in rows:
        data.append({
            "id": r[0],
            "name": r[1],
            "city": r[2],
            "gender": r[3]
        })

    cursor.close()
    conn.close()
    return jsonify(data)

# --------------------------
# 2. Products API
# --------------------------
@app.route('/products', methods=['GET'])
def products():
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Product_Dim")
    rows = cursor.fetchall()

    data = [{"id": r[0], "name": r[1]} for r in rows]

    cursor.close()
    conn.close()
    return jsonify(data)

# --------------------------
# 3. Sales API (JOIN)
# --------------------------
@app.route('/sales', methods=['GET'])
def sales():
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT c.customer_name, p.product_name, f.total_amount
    FROM Fact_Sales f
    JOIN Customer_Dim c ON f.customer_id = c.customer_id
    JOIN Product_Dim p ON f.product_id = p.product_id;
    """)

    rows = cursor.fetchall()

    data = []
    for r in rows:
        data.append({
            "customer": r[0],
            "product": r[1],
            "amount": float(r[2])
        })

    cursor.close()
    conn.close()

    return jsonify(data)

# --------------------------
# Run app
# --------------------------
if __name__ == '__main__':
    app.run(debug=True)