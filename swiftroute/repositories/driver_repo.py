"""
SwiftRoute — Driver repository (SQL only).
"""

from swiftroute.database.connection import db


def get_all_drivers():
    conn = db(); c = conn.cursor()
    c.execute("SELECT Driver_ID, Driver_Name, Phone_Number, License_Number FROM DRIVER")
    rows = c.fetchall(); conn.close(); return rows


def get_driver_by_id(did):
    conn = db(); c = conn.cursor()
    c.execute("SELECT * FROM DRIVER WHERE Driver_ID=?", (did,))
    row = c.fetchone(); conn.close(); return row


def insert_driver(name, phone, license_number):
    conn = db(); c = conn.cursor()
    c.execute("INSERT INTO DRIVER(Driver_Name,Phone_Number,License_Number) VALUES(?,?,?)",
              (name, phone, license_number))
    conn.commit(); conn.close()


def update_driver(did, name, phone, license_number):
    conn = db(); c = conn.cursor()
    c.execute("UPDATE DRIVER SET Driver_Name=?,Phone_Number=?,License_Number=? WHERE Driver_ID=?",
              (name, phone, license_number, did))
    conn.commit(); conn.close()


def delete_driver(did):
    conn = db(); c = conn.cursor()
    c.execute("DELETE FROM DRIVER WHERE Driver_ID=?", (did,))
    conn.commit(); conn.close()


def get_driver_workload():
    conn = db(); c = conn.cursor()
    c.execute("""
        SELECT D.Driver_ID, D.Driver_Name, D.Phone_Number, COUNT(DL.Log_ID) AS cnt
        FROM DRIVER D JOIN DELIVERY_LOG DL ON D.Driver_ID=DL.Driver_ID
        WHERE DL.Status_Update='Out for Delivery'
        GROUP BY D.Driver_ID HAVING cnt > 0 ORDER BY cnt DESC
    """)
    rows = c.fetchall(); conn.close(); return rows
