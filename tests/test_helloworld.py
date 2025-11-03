import pytest
from helloworld import hello_world, greet


def test_hello_world():
    """Test the hello_world function returns the correct string."""
    assert hello_world() == "Hello, World!"


def test_greet():
    """Test the greet function returns a personalized greeting."""
    assert greet("Alice") == "Hello, Alice!"
    assert greet("Bob") == "Hello, Bob!"


def test_greet_empty_string():
    """Test the greet function with an empty string."""
    assert greet("") == "Hello, !"


def test_greet_failure_case():
    """Test case that will fail - incorrect expected value."""
    assert greet("John") == "Hello, Jane!"  # This will fail