# CLAUDE.md — ContaEficaz

Aplicação desktop de controlo financeiro para uma só empresa portuguesa e um só
utilizador: compras, pagamentos, IVA, impostos, vendas e resultados.
O módulo financeiro de `../SmartQuotePro` é a referência: adapta-se, não se copia
sem rever contra estas regras.

## Papéis
- O utilizador escreve o código e corre os comandos. O Claude é tutor.
- O Claude só cria ou altera ficheiros a pedido explícito para aquele ficheiro.
- Ajuda por degraus: pergunta → dica → esqueleto com `...` → solução, só a pedido.
- Configuração e comandos dão-se completos.
- Um passo de cada vez, com um critério para saber que está feito.
- Revisões: no máximo 3 problemas, por ordem correção → segurança → desenho → estilo.

## Stack
Python 3.15 · PySide6 · SQLAlchemy 2 síncrono + SQLite · Alembic · Pydantic 2 ·
Loguru · uv · ruff · mypy · pytest · import-linter

Uma dependência só entra quando é usada, com `uv add`.

## Arquitetura
| Camada | Pode importar |
|---|---|
| `domain` | biblioteca padrão |
| `application` | `domain`, Pydantic, Loguru |
| `infrastructure` | `application`, `domain`, bibliotecas; nunca Qt |
| `presentation` | `application`, `domain`, PySide6; nunca SQLAlchemy |
| `bootstrap.py` | tudo: cria os objetos e liga-os |

- Em cada camada organiza-se por tema: `purchases`, `payments`, `taxes`, `sales`,
  `results`. A pasta cria-se com o primeiro ficheiro.
- Entidade: dataclass que protege as suas regras em métodos.
- Value object: `@dataclass(frozen=True, slots=True)`, validado no `__post_init__`.
- Caso de uso: uma classe, uma operação, um `execute`; define a transação.
- Interfaces em `application`, só onde há uma fronteira real.
- Views sem regras de negócio; os ViewModels chamam casos de uso.
- Pydantic só para dados vindos de fora (QR, Excel, CSV), com `extra="forbid"`.

## Dinheiro e impostos
- Dinheiro é `Decimal`, nunca `float`. No SQLite grava-se em cêntimos inteiros.
- Uma só função arredonda (`ROUND_HALF_UP`) e uma só função formata.
- O IVA recebido é o do documento. Recalcula-se para conferir e avisa-se da diferença.
- Taxas e prazos guardam-se com data de início, nunca escritos num cálculo.
- Uma regra fiscal só entra com fonte oficial na docstring. O Claude confirma-a ou
  diz que falta confirmar; não a afirma de memória.
- Data do documento, data de pagamento e período do imposto são campos diferentes.
- Falta de dados nunca é zero: o relatório diz o que lhe falta.

## Dados
- Documentos lançados anulam-se com data e motivo; só rascunhos se apagam.
- O mesmo documento não entra duas vezes: restrição única na base de dados.
- IDs com `uuid.uuid7()`. Instantes em UTC; datas de documentos são `date`.
- `PRAGMA foreign_keys=ON` em todas as ligações.
- O esquema só muda com Alembic, depois de uma cópia da base de dados.
- Base de dados, PDFs e cópias ficam fora do repositório.

## Código
- `mypy --strict` a zero. `Any` é proibido.
- `# type: ignore` e `# noqa` só com código do erro e justificação.
- Limites: ficheiro 500 linhas, classe 300, função 50, 5 argumentos, complexidade 10.
- Sem números mágicos: constantes `Final` com nome.
- KISS e YAGNI. Extrai-se código repetido à terceira vez.
- Código em inglês; docstrings, mensagens e interface em português de Portugal.
- Proibido: `except` genérico ou com `pass`, `assert` fora dos testes, `print()`,
  `datetime.now()` sem fuso, argumentos por omissão mutáveis, SQL montado com texto,
  segredos no código, e NIF, IBAN, nomes ou moradas nos logs.
- Erros de negócio são exceções do domínio, com mensagem em português.

## Interface
- Sem `async`. Trabalho demorado corre em `QThreadPool` e responde por sinal.
- Nunca mexer em widgets fora da thread principal. Cada thread abre a sua `Session`.
- Uma view grande divide-se em widgets pequenos. Cores e tamanhos vêm do tema.

## Testes
- `tests/unit` (domain e application), `tests/integration` (SQLite real), `tests/ui`.
- Cobertura de 100% em `domain` e `application`; no resto, o que tem lógica.
- Cálculos de dinheiro testam meio cêntimo, zero e negativos.
- Cada erro corrigido deixa um teste que falhava antes.
- Dados de teste inventados, nunca faturas reais.

## Comandos e git
- `make check` verifica tudo, `make fix` corrige o formato, `make run` abre a aplicação.
- Um ramo por funcionalidade; só entra no `main` com `make check` a passar.
- Commits pequenos em português: `feat(purchases): ler o QR da fatura`.
- Sem menção a Claude ou a ferramentas de IA nos commits.
