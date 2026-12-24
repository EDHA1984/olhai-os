# Guia da documentação

[Estado da fundação](governance/FOUNDATION_STATUS.md) · [Precedência](governance/DOCUMENT_PRECEDENCE.md) · [Decisões](governance/DECISION_LOG.md) · [Inventário](governance/DOCUMENT_REGISTER.md)

Para conferir uma regra, comece pelo requisito e siga seu identificador até o critério de aceite e a evidência. Consulte o estado de cada decisão antes de implementar.

## Produto e operação

| O que você procura? | Onde consultar |
| --- | --- |
| Requisitos funcionais e critérios AC01–AC76 | [Blueprint V2.2](product/specs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md) · [PDF original](product/specs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.pdf) |
| Atualizações de produto e design | [Adendo de 14/12](product/specs/OLHAI_OS_ADENDO_V2_3_KICKOFF.md) |
| Jornada comercial | [Dossiê comercial](product/commercial/Olhai_OS_Dossie_Comercial.pdf) |
| Interface do pipeline | [Protótipo](ux/) · [Tema claro](ux/references/olhai-pipeline-claro.png) · [Tema escuro](ux/references/olhai-pipeline-escuro.png) |
| Responsabilidades e fronteiras | [Guia dos módulos](modules/README.md) |

## Arquitetura

O [Blueprint Master V2.3](architecture/v2.3/OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) reúne a revisão de arquitetura. Seus 15 complementos acompanham o mestre na mesma pasta. O arquivo de arquitetura V1 faz parte dessa edição. O adendo e a especificação funcional V2.2 continuam disponíveis para rastrear requisitos e decisões de produto.

- [Arquitetura de referência](architecture/v2.3/ARCHITECTURE_BLUEPRINT_V1.md) · [Decisões e estados](architecture/v2.3/ARCHITECTURE_DECISION_RECORDS.md) · [Homologação](architecture/v2.3/GATE_ZERO_HOMOLOGATION.md)
- [Modelo de dados](architecture/v2.3/DATA_ARCHITECTURE.md) · [Contratos](architecture/v2.3/INTEGRATION_CONTRACTS.md) · [Segurança](architecture/v2.3/SECURITY_ARCHITECTURE.md)
- [Resiliência](architecture/v2.3/RESILIENCE_AND_SCALABILITY.md) · [Auditoria](architecture/v2.3/ARCHITECTURAL_AUDIT.md) · [Relatório executivo](architecture/v2.3/EXECUTIVE_ARCHITECTURE_REPORT.pdf)

## Engenharia, agentes e qualidade

1. Confira a [prontidão](engineering/ENGINEERING_READINESS.md) e o [pré-voo](engineering/OLHAI_OS_PR01_PRE_VOO.md). PR 01 identifica a etapa de código. O PR #1 do GitHub trata do diagnóstico documental.
2. Consulte o [backlog](engineering/EXECUTION_BACKLOG.md) e o [fluxo de engenharia](engineering/CONTINUOUS_ENGINEERING.md).
3. Para trabalho assistido, leia as [instruções comuns](../AGENTS.md), a [governança de IA](architecture/v2.3/AI_ENGINEERING_GOVERNANCE.md) e as instruções na raiz. O [prompt de início](ai-agents/OPENCLAUDE_BOOTSTRAP_PROMPT.md) depende da autorização da etapa.
4. Valide a [rastreabilidade](architecture/v2.3/REQUIREMENTS_TRACEABILITY_MATRIX.md), os [critérios de qualidade](quality/QUALITY_GATES.md), os [testes de arquitetura](architecture/v2.3/ARCHITECTURE_FITNESS_TESTS.md) e os [cenários de estresse](architecture/v2.3/STRESS_TEST_MATRIX.md).

## Histórico

A [arquitetura inicial](architecture/background/arquitetura-inicial.md) registra o ponto de partida. O [histórico de mudanças](architecture/v2.3/CHANGELOG_V2_2_TO_V2_3.md) explica a evolução. O [índice de recebimento](archive/pr01/OLHAI_OS_INDICE_DOCUMENTAL_PR01.md) conserva os caminhos e ausências daquela data. Use este guia para localizar os arquivos atuais.
