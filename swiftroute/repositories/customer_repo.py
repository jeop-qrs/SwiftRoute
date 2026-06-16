"""
SwiftRoute — Customer repository (SQL only).
"""

from swiftroute.database.connection import db, _db_exec


def get_all_customers():
    conn = db() 
    c = conn.cursor()
    c.execute("SELECT Customer_ID, Customer_Name, Email, Phone_No, Address FROM CUSTOMER")
    rows = c.fetchall()
    conn.close()
    return rows


def get_customer_by_id(cid):
    return _db_exec("SELECT * FROM CUSTOMER WHERE Customer_ID=?", (cid,), fetchone=True)


def insert_customer(name, email, phone, address):
    conn = db()
    try:
        c = conn.cursor()
        c.execute("INSERT INTO CUSTOMER(Customer_Name,Email,Phone_No,Address) VALUES(?,?,?,?)",
                  (name, email, phone, address))
        conn.commit()
    finally:
        conn.close()


def update_customer(cid, name, email, phone, address):
    conn = db()
    try:
        c = conn.cursor()
        c.execute("UPDATE CUSTOMER SET Customer_Name=?,Email=?,Phone_No=?,Address=? WHERE Customer_ID=?",
                  (name, email, phone, address, cid))
        conn.commit()
    finally:
        conn.close()


def delete_customer(cid):
    conn = db()
    try:
        c = conn.cursor()
        c.execute("DELETE FROM CUSTOMER WHERE Customer_ID=?", (cid,))
        conn.commit()
    finally:
        conn.close()


def get_customer_summary():
    conn = db(); c = conn.cursor()
    c.execute("""
        SELECT C.Customer_ID, C.Customer_Name, C.Email, C.Phone_No,
               COUNT(S.Shipment_ID) AS total_shipments,
               SUM(CASE WHEN S.Current_Status='Delivered' THEN 1 ELSE 0 END) AS delivered,
               SUM(CASE WHEN S.Current_Status='Pending'   THEN 1 ELSE 0 END) AS pending
        FROM CUSTOMER C
        LEFT JOIN SHIPMENT S ON C.Customer_ID=S.Customer_ID
        GROUP BY C.Customer_ID
        ORDER BY total_shipments DESC
    """)
    rows = c.fetchall(); conn.close(); return rows
