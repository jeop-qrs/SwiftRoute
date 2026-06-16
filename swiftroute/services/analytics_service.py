"""
SwiftRoute — Analytics & query reports service.
"""

from swiftroute.repositories import (
    driver_repo,
    shipment_repo,
    vehicle_repo,
    customer_repo,
)


def get_workload_report():
    """Get drivers ranked by active deliveries workload."""
    return driver_repo.get_driver_workload()


def get_delay_report():
    """Get shipments stuck in transit > 48 hours."""
    return shipment_repo.get_transit_delay()


def get_fragile_report():
    """Get vehicles and drivers that have handled fragile packages."""
    return vehicle_repo.get_fragile_vehicles()


def get_customer_summary():
    """Get total, delivered, and pending shipments per customer."""
    return customer_repo.get_customer_summary()
