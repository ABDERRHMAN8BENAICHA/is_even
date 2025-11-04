from src.is_even import is_even


def test_is_even():
    is_even(0)

def test_is_even_0_return_Even():
    assert is_even(0) == "Even"

def test_is_even_1_return_Odd():
    assert is_even(1) == "Odd"

def test_is_even_2_return_Even():
    assert is_even(2) == "Even"

def test_is_even_3_return_Odd():
    assert is_even(3) == "Odd"

def test_is_even_4_return_Even():
    assert is_even(4) == "Even"