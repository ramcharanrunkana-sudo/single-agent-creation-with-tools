"""Timezone-aware date and time helper."""
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from config import settings

def get_current_datetime(timezone: str = "") -> str:
    """Get the current date and time; timezone must be an IANA name, e.g. Asia/Kolkata."""
    zone_name = timezone.strip() or settings.default_timezone
    try:
        now = datetime.now(ZoneInfo(zone_name))
        return now.strftime("%A, %d %B %Y, %I:%M:%S %p (%Z)")
    except (ZoneInfoNotFoundError, ValueError):
        return f"Error: '{zone_name}' is not a valid IANA timezone."
