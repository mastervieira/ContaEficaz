"""Taxa de IVA."""

from dataclasses import dataclass
from decimal import Decimal

from contaeficaz.domain.money import round_money


@dataclass(frozen=True, slots=True)
class VatRate:
    """Taxa de IVA em percentagem, como vem nos documentos fiscais."""

    percent: Decimal

    def vat_on(self, base: Decimal) -> Decimal:
        """Calcula o IVA sobre um valor sem IVA, arredondado ao cêntimo."""

        return round_money(base * self.percent / 100)
