from bookstore import calculate_discount

def test_below_slab():
    assert calculate_discount(5, 100) == (500, 0, 500)

def test_middle_slab():
    assert calculate_discount(10, 100) == (1000, 50, 950)

def test_above_slab():
    assert calculate_discount(20, 100) == (2000, 200, 1800)