from tools.calculator import calculate

def test_basic_calculation():
    assert calculate("(2500 * 0.18) + 2500") == "2950.0"

def test_division_by_zero():
    assert "division by zero" in calculate("5 / 0").lower()

def test_reject_python_code():
    assert calculate("__import__('os').system('echo unsafe')").startswith("Error:")
