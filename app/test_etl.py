from etl import transform


def test_transform_removes_nulls():
    data = {"hourly": {"time": ["a", "b"], "temperature_2m": [20.5, None]}}
    assert transform(data) == [("a", 20.5)]


def test_transform_keeps_all_valid_rows():
    data = {"hourly": {"time": ["a", "b"], "temperature_2m": [20.5, 21.0]}}
    assert transform(data) == [("a", 20.5), ("b", 21.0)]


def test_transform_empty():
    data = {"hourly": {"time": [], "temperature_2m": []}}
    assert transform(data) == []