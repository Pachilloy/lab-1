import math


def calculate_azimuth(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate azimuth from point A to point B in degrees [0, 360).

    Args:
        lat1: Latitude of start point in degrees.
        lon1: Longitude of start point in degrees.
        lat2: Latitude of end point in degrees.
        lon2: Longitude of end point in degrees.

    Returns:
        Bearing in degrees from north clockwise.
    """
    if lat1 == lat2 and lon1 == lon2:
        return 0.0

    rad_lat1 = math.radians(lat1)
    rad_lat2 = math.radians(lat2)
    d_lon = math.radians(lon2 - lon1)

    y = math.sin(d_lon) * math.cos(rad_lat2)
    x = math.cos(rad_lat1) * math.sin(rad_lat2) - (
        math.sin(rad_lat1) * math.cos(rad_lat2) * math.cos(d_lon)
    )

    azimuth_rad = math.atan2(y, x)
    azimuth_deg = (math.degrees(azimuth_rad) + 360.0) % 360.0
    return azimuth_deg
