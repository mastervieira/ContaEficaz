from decimal import Decimal

import pytest

from contaeficaz.domain.vat_rate import VatRate


@pytest.mark.parametrize(
    ("base", "percent", "expected"),
    [
        ("100", "23", "23"),
        ("1.50", "23", "0.35"),  # faz a conta à mão
        ("-1.50", "23", "-0.35"),  # nota de crédito
        ("80", "0", "0"),  # taxa zero
    ],
)
def test_vat_on(base: str, percent: str, expected: str) -> None:
    rate = VatRate(Decimal(percent))

    assert rate.vat_on(Decimal(base)) == Decimal(expected)
