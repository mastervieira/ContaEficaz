from decimal import Decimal

import pytest

from contaeficaz.domain.money import round_money


@pytest.mark.parametrize(
    ("value, expected"),
    [
        ("0.125", "0.13"),
        ("0.125", "0.13"),  # meio cêntimo exato
        ("0.1249", "0.12"),  # logo abaixo do meio cêntimo
        ("0", "0"),  # zero
        ("-0.125", "-0.13"),  # negativo a meio cêntimo
        ("19.99", "19.99"),  # já tem duas casas
    ],
)
def test_round_money(value: str, expected: str) -> None:
    assert round_money(Decimal(value)) == Decimal(expected)
