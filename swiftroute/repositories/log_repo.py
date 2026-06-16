"""
SwiftRoute — Delivery log repository (SQL only).
"""

from swiftroute.database.connection import db


def get_recent_logs(limit=8):
    conn = db(); c = conn.cursor()
    c.execute("""
        SELECT DL.Timestamp, DL.Status_Update, S.Tracking_Number,
               D.Driver_Name, DL.Location, S.Fragile_Flag
        FROM DELIVERY_LOG DL
        LEFT JOIN SHIPMENT S ON DL.Shipment_ID=S.Shipment_ID
        LEFT JOIN DRIVER D   ON DL.Driver_ID=D.Driver_ID
        ORDER BY DL.Timestamp DESC LIMIT ?
    """, (limit,))
    rows = c.fetchall(); conn.close()
    return rows


def get_all_logs(search_ship_id=None):
    conn = db(); c = conn.cursor()
    base = """
        SELECT DL.Log_ID, DL.Timestamp, DL.Status_Update,
               S.Tracking_Number, S.Fragile_Flag, S.Weight,
               D.Driver_Name, DL.Location, C.Customer_Name
        FROM DELIVERY_LOG DL
        LEFT JOIN SHIPMENT S ON DL.Shipment_ID=S.Shipment_ID
        LEFT JOIN DRIVER D   ON DL.Driver_ID=D.Driver_ID
        LEFT JOIN CUSTOMER C ON S.Customer_ID=C.Customer_ID
    """
    if search_ship_id:
        c.execute(base + "WHERE DL.Shipment_ID=? ORDER BY DL.Timestamp DESC", (search_ship_id,))
    else:
        c.execute(base + "ORDER BY DL.Timestamp DESC")
    rows = c.fetchall(); conn.close(); return rows


def insert_log(shipment_id, driver_id, vehicle_id, status_update, timestamp, location):
    conn = db(); c = conn.cursor()
    c.execute("""INSERT INTO DELIVERY_LOG
        (Shipment_ID,Driver_ID,Vehicle_ID,Status_Update,Timestamp,Location)
        VALUES(?,?,?,?,?,?)""",
              (shipment_id, driver_id, vehicle_id, status_update, timestamp, location))
    conn.commit(); conn.close()


def get_lookup_data():
    """Return (shipments, drivers, vehicles) tuples for form dropdowns."""
    conn = db(); c = conn.cursor()
    c.execute("SELECT Shipment_ID, Tracking_Number FROM SHIPMENT ORDER BY Shipment_ID DESC")
    ships = c.fetchall()
    c.execute("SELECT Driver_ID, Driver_Name FROM DRIVER")
    drivers = c.fetchall()
    c.execute("SELECT Vehicle_ID, Plate_Number FROM VEHICLE")
    vehicles = c.fetchall()
    conn.close()
    return ships, drivers, vehicles
