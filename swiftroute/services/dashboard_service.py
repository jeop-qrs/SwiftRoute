"""
SwiftRoute — Dashboard data service.
"""

from swiftroute.repositories import shipment_repo, log_repo


def get_dashboard_data():
    """Aggregate statistics, status distribution, and recent logs for the dashboard."""
    stats = shipment_repo.get_stats()
    dist = shipment_repo.get_status_dist()
    recent_logs = log_repo.get_recent_logs(6)
    return {
        "stats": stats,
        "dist": dist,
        "recent_logs": recent_logs,
    }
