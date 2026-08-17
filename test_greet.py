from greet import greet


def test_greet_with_name():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_with_empty_string():
    assert greet("") == "Hello, !"


def test_greet_with_special_characters():
    assert greet("O'Neil") == "Hello, O'Neil!"
