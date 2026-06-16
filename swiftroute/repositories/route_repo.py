"""
SwiftRoute — Route repository (SQL only).
"""

from swiftroute.database.connection import db


def get_all_routes():
    conn = db(); c = conn.cursor()
    c.execute("SELECT Route_ID, Assigned_Date, Region_Area FROM ROUTE")
    rows = c.fetchall(); conn.close(); return rows


def get_route_by_id(rid):
    conn = db(); c = conn.cursor()
    c.execute("SELECT * FROM ROUTE WHERE Route_ID=?", (rid,))
    row = c.fetchone(); conn.close(); return row


def insert_route(assigned_date, region_area):
    conn = db(); c = conn.cursor()
    c.execute("INSERT INTO ROUTE(Assigned_Date,Region_Area) VALUES(?,?)",
              (assigned_date, region_area))
    conn.commit(); conn.close()


def update_route(rid, assigned_date, region_area):
    conn = db(); c = conn.cursor()
    c.execute("UPDATE ROUTE SET Assigned_Date=?,Region_Area=? WHERE Route_ID=?",
              (assigned_date, region_area, rid))
    conn.commit(); conn.close()


def delete_route(rid):
    conn = db(); c = conn.cursor()
    c.execute("DELETE FROM ROUTE WHERE Route_ID=?", (rid,))
    conn.commit(); conn.close()
