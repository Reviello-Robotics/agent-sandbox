import pytest

from sandbox.duration import DurationError, parse_duration


@pytest.mark.parametrize(
    "text,expected",
    [("1h30m", 5400), ("45s", 45), ("2h5s", 7205), ("1h1m1s", 3661), ("0s", 0), ("90m", 5400)],
)
def test_valid(text, expected):
    assert parse_duration(text) == expected


@pytest.mark.parametrize("text", ["", "h", "1x", "30m1h", "1h1h", "1 h", "-1s", "1.5h", "1h\n"])
def test_invalid(text):
    with pytest.raises(DurationError):
        parse_duration(text)
