from rps import greet

def test_greet():
    assert greet("Akhil") == "Hello, Akhil!"

def test_greet_another_name():
    assert greet("Neelesh") == "Hello, Neelesh!"