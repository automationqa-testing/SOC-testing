from app.hello import greet


def test_greet() -> None:
    assert greet("SOC") == "Hello, SOC!"
