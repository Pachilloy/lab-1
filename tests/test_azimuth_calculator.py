import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from azimuth_calculator import calculate_azimuth

DELTA = 0.1


def test_calculate_azimuth_same_point_returns_zero():
    result = calculate_azimuth(55.7558, 37.6173, 55.7558, 37.6173)
    assert math.isclose(result, 0.0, abs_tol=DELTA)


def test_calculate_azimuth_normalization_returns_angle_in_zero_to_360_range():
    result = calculate_azimuth(45, 30, 46, 31)
    assert 0 <= result < 360


def test_calculate_azimuth_south_hemisphere_works_correctly():
    result = calculate_azimuth(-30, 150, -31, 150)
    assert math.isclose(result, 180.0, abs_tol=DELTA)


import pytest


@pytest.mark.parametrize(
    "lat1, lon1, lat2, lon2, expected",
    [
        (0, 0, 0, 90, 90),
        (0, 0, 0, -90, 270),
        (45, 30, 46, 30, 0),
        (46, 30, 45, 30, 180),
        (-45, 30, -46, 30, 180),
        (-46, 30, -45, 30, 0),
    ],
    ids=["east", "west", "north", "south", "south_southern_hemisphere", "north_southern_hemisphere"],
)
def test_calculate_azimuth_data_driven_tests_returns_expected_results(
    lat1, lon1, lat2, lon2, expected
):
    result = calculate_azimuth(lat1, lon1, lat2, lon2)
    assert math.isclose(result, expected, abs_tol=DELTA)
