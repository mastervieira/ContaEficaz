"""Taxa de IVA."""

from dataclasses import dataclass
from decimal import Decimal
from typing import Final

from contaeficaz.domain.errors import DomainError
from contaeficaz.domain.money import round_money

MAX_PERCENT: Final = 100


@dataclass(frozen=True, slots=True)
class VatRate:
    """Taxa de IVA em percentagem, como vem nos documentos fiscais."""

    percent: Decimal

    def vat_on(self, base: Decimal) -> Decimal:
        """Calcula o IVA sobre um valor sem IVA, arredondado ao cêntimo."""

        return round_money(base * self.percent / 100)

    def __post_init__(self) -> None:
        if not 0 <= self.percent <= MAX_PERCENT:
            raise DomainError("A taxa de IVA tem de estar entre 0 e 100%.")
