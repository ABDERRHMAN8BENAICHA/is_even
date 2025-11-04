from src.is_even import is_even
import pytest


@pytest.mark.parametrize(
    "number, expected_result",
    [
        (0, "Even"),
        (1, "Odd"),
        (2, "Even"),
        (3, "Odd"),
        (10, "Even"),
        (-2, "Even"),
        (-3, "Odd"),
    ]
)
def test_is_even_number_return_expected_result(number, expected_result):
    assert is_even(number) == expected_result