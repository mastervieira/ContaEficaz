"""Regras de dinheiro da aplicação."""

from decimal import ROUND_HALF_UP, Decimal
from typing import Final

CENT: Final[Decimal] = Decimal("0.01")


def round_money(value: Decimal) -> Decimal:
    """Arredonda um valor monetário para o cêntimo mais próximo.

    Args:
        value (Decimal): O valor monetário a ser arredondado.

    Returns:
        Decimal: O valor arredondado para o cêntimo mais próximo.
    """
    return value.quantize(CENT, rounding=ROUND_HALF_UP)
