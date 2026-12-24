# Olhaí OS

Plataforma interna de gestão das Óticas Olhaí. Este repositório reúne as especificações de produto, as decisões de arquitetura e os critérios para iniciar o desenvolvimento.

- [Estado da fundação](docs/governance/FOUNDATION_STATUS.md) · [Decisões e pendências](docs/governance/DECISION_LOG.md)
- [Regras para agentes](AGENTS.md) · [Precedência](docs/governance/DOCUMENT_PRECEDENCE.md)
- [Inventário](docs/governance/DOCUMENT_REGISTER.md) · [Histórico de revisões](CHANGELOG.md)
- [Blueprint V2.2](docs/product/specs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md) · [Adendo V2.3](docs/product/specs/OLHAI_OS_ADENDO_V2_3_KICKOFF.md)
- [Guia da documentação](docs/README.md)
- [Mapa de domínios](docs/architecture/v2.3/DOMAIN_MAP.md)
- [Prontidão da engenharia](docs/engineering/ENGINEERING_READINESS.md)
- [Critérios de qualidade](docs/quality/QUALITY_GATES.md)
- [Instruções para o Claude](CLAUDE.md)

## Conferência documental

Na raiz, com Python 3.9+ e Git, execute `python3 tests/docs/check_docs.py`. O teste usa o índice do Git para listar arquivos e lê a cópia de trabalho. Inclua os novos arquivos no índice antes de validar. O resultado cobre estrutura e rastreabilidade. Consulte as pendências de negócio separadamente.

Use dados fictícios em exemplos e testes. Mantenha credenciais e dados pessoais fora do Git.
