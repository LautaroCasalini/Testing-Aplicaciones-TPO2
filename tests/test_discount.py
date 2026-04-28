import pytest
from app.discount import apply_discount

def test_apply_discount_success():
    """Caso exitoso: Aplicar un código válido del 10%"""
    result = apply_discount(100.0, "PROMO10")
    assert result == 90.0

def test_apply_discount_invalid_amount():
    """Caso de error: Monto negativo"""
    with pytest.raises(ValueError, match="Amount cannot be negative"):
        apply_discount(-50.0, "PROMO10")

def test_apply_discount_edge_case_free():
    """Caso borde: Descuento del 100% (TOTAL100)"""
    result = apply_discount(50.0, "TOTAL100")
    assert result == 0.0

def test_apply_discount_invalid_code():
    """Caso de error: Código inválido"""
    with pytest.raises(ValueError, match="Invalid discount code"):
        apply_discount(100.0, "INVALID_CODE")

def test_apply_discount_zero_amount():
    """Caso borde: Monto de cero"""
    result = apply_discount(0.0, "PROMO20")
    assert result == 0.0
