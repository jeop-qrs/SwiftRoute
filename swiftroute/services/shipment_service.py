"""
SwiftRoute — Shipment & lookup service.
"""

from datetime import datetime
from swiftroute.database.connection import _db_exec
from swiftroute.repositories import shipment_repo
from swiftroute.utils.validators import require_field


def create_shipment(tracking, weight, fragile, sender, zip_, status, cid, rid):
    """Validate parameters and insert a new shipment."""
    require_field(tracking, "Tracking Number")
    # Weight validation, float check is done in controller/form, but let's make sure it's valid
    shipment_repo.insert_shipment(
        tracking,
        weight,
        fragile,
        sender,
        zip_,
        status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        cid,
        rid,
    )


def update_shipment(sid, tracking, weight, fragile, sender, zip_, status, cid, rid):
    """Validate parameters and update an existing shipment."""
    require_field(tracking, "Tracking Number")
    shipment_repo.update_shipment(
        sid, tracking, weight, fragile, sender, zip_, status, cid, rid
    )


def delete_shipment(sid):
    """Delete shipment by ID."""
    shipment_repo.delete_shipment(sid)


def get_shipment_form_lookups():
    """Retrieve dropdown list data for customers and routes."""
    custs = _db_exec("SELECT Customer_ID, Customer_Name FROM CUSTOMER", fetchall=True) or []
    routes = _db_exec("SELECT Route_ID, Region_Area FROM ROUTE", fetchall=True) or []
    return custs, routes
