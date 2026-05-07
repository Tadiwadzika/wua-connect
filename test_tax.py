import pytest
from tax import calculate_tax

def test_normal_amount():
    assert calculate_tax(100) == 15.0

def test_zero_amount():
    assert calculate_tax(0) == 0.0

def test_negative_raises_error():
    with pytest.raises(ValueError):
        calculate_tax(-50)

def test_string_raises_error():
    with pytest.raises(TypeError):
        calculate_tax("hundred")