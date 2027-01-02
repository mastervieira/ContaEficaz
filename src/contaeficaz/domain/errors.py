"""Erros de negócio da aplicação."""


class DomainError(Exception):
    """Uma regra de negócio foi violada; a mensagem é para o utilizador."""
