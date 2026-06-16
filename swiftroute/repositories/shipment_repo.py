"""
SwiftRoute — Shipment repository (SQL only).
"""

from datetime import datetime, timedelta
from swiftroute.database.connection import db


def get_all_shipments(search="", status_filter=""):
    conn = db(); c = conn.cursor()
    sql = """
        SELECT S.Shipment_ID, S.Tracking_Number, S.Weight, S.Fragile_Flag,
               S.Sender_Address, S.Receiver_Zip, S.Current_Status, S.Created_Date,
               C.Customer_Name, R.Region_Area
        FROM SHIPMENT S
        LEFT JOIN CUSTOMER C ON S.Customer_ID=C.Customer_ID
        LEFT JOIN ROUTE R    ON S.Route_ID=R.Route_ID
    """
    params = []; where = []
    if search:
        where.append("(S.Tracking_Number LIKE ? OR S.Sender_Address LIKE ? OR C.Customer_Name LIKE ?)")
        params += [f"%{search}%", f"%{search}%", f"%{search}%"]
    if status_filter and status_filter != "All Statuses":
        where.append("S.Current_Status=?"); params.append(status_filter)
    if where:
        sql += " WHERE " + " AND ".join(where)
    sql += " ORDER BY S.Shipment_ID DESC"
    c.execute(sql, params); rows = c.fetchall(); conn.close(); return rows


def get_shipment_by_id(sid):
    conn = db(); c = conn.cursor()
    c.execute("SELECT * FROM SHIPMENT WHERE Shipment_ID=?", (sid,))
    row = c.fetchone(); conn.close(); return row


def insert_shipment(tracking, weight, fragile, sender, zip_, status, created_date, cid, rid):
    conn = db()
    try:
        c = conn.cursor()
        c.execute("""INSERT INTO SHIPMENT
            (Tracking_Number,Weight,Fragile_Flag,Sender_Address,Receiver_Zip,
             Current_Status,Created_Date,Customer_ID,Route_ID)
            VALUES(?,?,?,?,?,?,?,?,?)""",
                  (tracking, weight, fragile, sender, zip_, status, created_date, cid, rid))
        conn.commit()
    finally:
        conn.close()


def update_shipment(sid, tracking, weight, fragile, sender, zip_, status, cid, rid):
    conn = db()
    try:
        c = conn.cursor()
        c.execute("""UPDATE SHIPMENT SET Tracking_Number=?,Weight=?,Fragile_Flag=?,
                      Sender_Address=?,Receiver_Zip=?,Current_Status=?,
                      Customer_ID=?,Route_ID=? WHERE Shipment_ID=?""",
                  (tracking, weight, fragile, sender, zip_, status, cid, rid, sid))
        conn.commit()
    finally:
        conn.close()


def delete_shipment(sid):
    conn = db()
    try:
        c = conn.cursor()
        c.execute("DELETE FROM SHIPMENT WHERE Shipment_ID=?", (sid,))
        conn.commit()
    finally:
        conn.close()


def get_stats():
    conn = db(); c = conn.cursor()
    s = {}
    for key, sql in [
        ("customers",  "SELECT COUNT(*) FROM CUSTOMER"),
        ("shipments",  "SELECT COUNT(*) FROM SHIPMENT"),
        ("drivers",    "SELECT COUNT(*) FROM DRIVER"),
        ("vehicles",   "SELECT COUNT(*) FROM VEHICLE"),
        ("pending",    "SELECT COUNT(*) FROM SHIPMENT WHERE Current_Status='Pending'"),
        ("delivered",  "SELECT COUNT(*) FROM SHIPMENT WHERE Current_Status='Delivered'"),
        ("transit",    "SELECT COUNT(*) FROM SHIPMENT WHERE Current_Status='In Transit'"),
        ("ofd",        "SELECT COUNT(*) FROM SHIPMENT WHERE Current_Status='Out for Delivery'"),
    ]:
        c.execute(sql); s[key] = c.fetchone()[0]
    conn.close()
    return s


def get_status_dist():
    conn = db(); c = conn.cursor()
    c.execute("SELECT Current_Status, COUNT(*) FROM SHIPMENT GROUP BY Current_Status")
    rows = c.fetchall(); conn.close()
    return rows


def get_transit_delay():
    cutoff = (datetime.now() - timedelta(hours=48)).strftime("%Y-%m-%d %H:%M:%S")
    conn = db(); c = conn.cursor()
    c.execute("""
        SELECT Shipment_ID, Tracking_Number, Current_Status, Created_Date,
               Sender_Address, Receiver_Zip
        FROM SHIPMENT WHERE Current_Status!='Delivered' AND Created_Date<=?
        ORDER BY Created_Date ASC
    """, (cutoff,))
    rows = c.fetchall(); conn.close(); return rows
