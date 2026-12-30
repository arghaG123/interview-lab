import pytest

def apply_discount(price,percentage):
    if percentage < 0 or percentage >100:
        raise ValueError ("Percentage must be under 0 and 100")
    discounted_price = price * (percentage/100)
    final_price = price - discounted_price
    return round (final_price,2)

@pytest.mark.parametrize("price,percentage,expected",[
    (100,10,90),
    (200,0,200),
    (50,100,0.0),
])

def test_apply_discount(price,percentage,expected):
    result = apply_discount(price,percentage)
    assert result == expected

def test_invalid_discount_raises_error():
    with pytest.raises(ValueError):
        apply_discount(100,150)
        