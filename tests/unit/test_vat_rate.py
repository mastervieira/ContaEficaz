from decimal import Decimal

import pytest

from contaeficaz.domain.errors import DomainError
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


@pytest.mark.parametrize("percent", ["-23", "100.01", "101"])
def test_rejects_invalid_rate(percent: str) -> None:
    with pytest.raises(DomainError):
        VatRate(Decimal(percent))


@pytest.mark.parametrize("percent", ["0", "100"])
def test_accepts_limits(percent: str) -> None:
    assert VatRate(Decimal(percent)).percent == Decimal(percent)
