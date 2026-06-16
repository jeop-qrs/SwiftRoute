"""
SwiftRoute — Database schema creation, validation and migration helpers.
"""

import os
from datetime import datetime

from swiftroute.config.theme import DB_NAME
from swiftroute.database.connection import db


# ═══════════════════════════════════════════════════════════
#  EXPECTED SCHEMA
# ═══════════════════════════════════════════════════════════

EXPECTED_SCHEMA = {
    "LOGIN":        {"ID", "USERNAME", "PASSWORD"},
    "CUSTOMER":     {"Customer_ID", "Customer_Name", "Email", "Phone_No", "Address"},
    "DRIVER":       {"Driver_ID", "Driver_Name", "Phone_Number", "License_Number"},
    "VEHICLE":      {"Vehicle_ID", "Plate_Number", "Model", "Capacity"},
    "ROUTE":        {"Route_ID", "Assigned_Date", "Region_Area"},
    "SHIPMENT":     {"Shipment_ID", "Tracking_Number", "Weight", "Fragile_Flag",
                      "Sender_Address", "Receiver_Zip", "Current_Status",
                      "Created_Date", "Customer_ID", "Route_ID"},
    "DELIVERY_LOG": {"Log_ID", "Shipment_ID", "Driver_ID", "Vehicle_ID",
                      "Status_Update", "Timestamp", "Location"},
}


def _schema_is_compatible():
    """Return False if any existing table is missing columns the app needs
    (e.g. left over from an older/incompatible version of the database)."""
    conn = db()
    try:
        c = conn.cursor()
        for table, needed_cols in EXPECTED_SCHEMA.items():
            c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table,))
            if not c.fetchone():
                continue  # table not created yet — fine, will be created below
            c.execute(f"PRAGMA table_info({table})")
            actual_cols = {row[1] for row in c.fetchall()}
            if not needed_cols.issubset(actual_cols):
                return False
        return True
    except Exception:
        return False
    finally:
        conn.close()


def _archive_incompatible_db():
    """Move an old/incompatible database file out of the way so a fresh,
    clean database can be created in its place."""
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    for ext in ("", "-wal", "-shm"):
        src = DB_NAME + ext
        if os.path.exists(src):
            os.rename(src, f"swiftroute_old_{stamp}.db{ext}")


def create_tables():
    """Create all application tables (idempotent) and seed the default admin
    user if the LOGIN table is empty."""
    # If a database file already exists but doesn't match the schema this
    # app expects (e.g. from an older version of the project), archive it
    # so we start from a clean, working database instead of crashing on
    # mismatched columns.
    if os.path.exists(DB_NAME) and not _schema_is_compatible():
        _archive_incompatible_db()

    conn = db()
    c = conn.cursor()
    c.executescript("""
        CREATE TABLE IF NOT EXISTS LOGIN (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            USERNAME TEXT NOT NULL UNIQUE,
            PASSWORD TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS CUSTOMER (
            Customer_ID   INTEGER PRIMARY KEY AUTOINCREMENT,
            Customer_Name TEXT NOT NULL,
            Email         TEXT,
            Phone_No      TEXT,
            Address       TEXT
        );
        CREATE TABLE IF NOT EXISTS DRIVER (
            Driver_ID      INTEGER PRIMARY KEY AUTOINCREMENT,
            Driver_Name    TEXT NOT NULL,
            Phone_Number   TEXT,
            License_Number TEXT
        );
        CREATE TABLE IF NOT EXISTS VEHICLE (
            Vehicle_ID   INTEGER PRIMARY KEY AUTOINCREMENT,
            Plate_Number TEXT NOT NULL,
            Model        TEXT,
            Capacity     TEXT
        );
        CREATE TABLE IF NOT EXISTS ROUTE (
            Route_ID      INTEGER PRIMARY KEY AUTOINCREMENT,
            Assigned_Date TEXT,
            Region_Area   TEXT
        );
        CREATE TABLE IF NOT EXISTS SHIPMENT (
            Shipment_ID      INTEGER PRIMARY KEY AUTOINCREMENT,
            Tracking_Number  TEXT NOT NULL UNIQUE,
            Weight           REAL,
            Fragile_Flag     TEXT DEFAULT 'No',
            Sender_Address   TEXT,
            Receiver_Zip     TEXT,
            Current_Status   TEXT DEFAULT 'Pending',
            Created_Date     TEXT,
            Customer_ID      INTEGER,
            Route_ID         INTEGER,
            FOREIGN KEY (Customer_ID) REFERENCES CUSTOMER(Customer_ID),
            FOREIGN KEY (Route_ID)    REFERENCES ROUTE(Route_ID)
        );
        CREATE TABLE IF NOT EXISTS DELIVERY_LOG (
            Log_ID        INTEGER PRIMARY KEY AUTOINCREMENT,
            Shipment_ID   INTEGER,
            Driver_ID     INTEGER,
            Vehicle_ID    INTEGER,
            Status_Update TEXT,
            Timestamp     TEXT,
            Location      TEXT,
            FOREIGN KEY (Shipment_ID) REFERENCES SHIPMENT(Shipment_ID),
            FOREIGN KEY (Driver_ID)   REFERENCES DRIVER(Driver_ID),
            FOREIGN KEY (Vehicle_ID)  REFERENCES VEHICLE(Vehicle_ID)
        );
    """)
    c.execute("SELECT COUNT(*) FROM LOGIN")
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO LOGIN(USERNAME,PASSWORD) VALUES(?,?)", ("admin", "admin123"))
    conn.commit()
    conn.close()
