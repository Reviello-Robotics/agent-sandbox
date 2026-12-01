import pytest

from sandbox.duration import DurationError, parse_duration
from sandbox.formatting import format_duration


@pytest.mark.parametrize(
    "seconds,expected",
    [(5400, "1h30m"), (45, "45s"), (7205, "2h5s"), (3661, "1h1m1s"), (0, "0s"), (3600, "1h"), (60, "1m")],
)
def test_valid(seconds, expected):
    assert format_duration(seconds) == expected


@pytest.mark.parametrize("seconds", [-1, 1.5, "60", True, None])
def test_invalid(seconds):
    with pytest.raises(DurationError):
        format_duration(seconds)


@pytest.mark.parametrize("seconds", [0, 1, 59, 60, 61, 3599, 3600, 3601, 86399, 90061])
def test_round_trip(seconds):
    assert parse_duration(format_duration(seconds)) == seconds