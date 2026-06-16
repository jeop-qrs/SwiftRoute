"""
SwiftRoute — Vehicle repository (SQL only).
"""

from swiftroute.database.connection import db


def get_all_vehicles():
    conn = db(); c = conn.cursor()
    c.execute("SELECT Vehicle_ID, Plate_Number, Model, Capacity FROM VEHICLE")
    rows = c.fetchall(); conn.close(); return rows


def get_vehicle_by_id(vid):
    conn = db(); c = conn.cursor()
    c.execute("SELECT * FROM VEHICLE WHERE Vehicle_ID=?", (vid,))
    row = c.fetchone(); conn.close(); return row


def insert_vehicle(plate, model, capacity):
    conn = db(); c = conn.cursor()
    c.execute("INSERT INTO VEHICLE(Plate_Number,Model,Capacity) VALUES(?,?,?)",
              (plate, model, capacity))
    conn.commit(); conn.close()


def update_vehicle(vid, plate, model, capacity):
    conn = db(); c = conn.cursor()
    c.execute("UPDATE VEHICLE SET Plate_Number=?,Model=?,Capacity=? WHERE Vehicle_ID=?",
              (plate, model, capacity, vid))
    conn.commit(); conn.close()


def delete_vehicle(vid):
    conn = db(); c = conn.cursor()
    c.execute("DELETE FROM VEHICLE WHERE Vehicle_ID=?", (vid,))
    conn.commit(); conn.close()


def get_fragile_vehicles():
    conn = db(); c = conn.cursor()
    c.execute("""
        SELECT DISTINCT V.Plate_Number, V.Model, D.Driver_Name, D.Phone_Number,
               COUNT(S.Shipment_ID) AS cnt
        FROM VEHICLE V
        JOIN DELIVERY_LOG DL ON V.Vehicle_ID=DL.Vehicle_ID
        JOIN SHIPMENT S      ON DL.Shipment_ID=S.Shipment_ID
        JOIN DRIVER D        ON DL.Driver_ID=D.Driver_ID
        WHERE S.Fragile_Flag='Yes'
        GROUP BY V.Vehicle_ID ORDER BY cnt DESC
    """)
    rows = c.fetchall(); conn.close(); return rows
