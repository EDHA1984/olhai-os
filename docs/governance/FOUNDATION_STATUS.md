# Estado da fundação · 23/12/2026

**Escopo desta revisão** — documentação e validação documental. O primeiro PR de código do ERP continua condicionado às evidências de B01–B04 e a integração a B05. A aprovação desta revisão documental não concede essas autorizações.

## Evidência observada

Base [31cbb4f2dd35476e526b3045c031fd0b069ee5e0](https://github.com/EDHA1984/olhai-os/commit/31cbb4f2dd35476e526b3045c031fd0b069ee5e0), árvore Git `3a1039b2f060521f8417955faa906eb2417ed173`. O PR #4 entrou na main. A base tinha 35 arquivos, sem aplicação executável, migrations ou workflows. O repositório estava público e o conector conseguiu ler arquivos e criar uma branch. Isso não comprova autenticação no Mac, proteção de branch ou acesso após mudança de visibilidade.

| Frente | Evidência disponível | Falta demonstrar |
| --- | --- | --- |
| Arquitetura | 16 documentos V2.3 e especificação V2.2 preservada | Decisões aceitas com revisão e dono. Os 18 ADRs da edição são propostas |
| Engenharia | Pré-voo, backlog e critérios disponíveis | B01 autorização, B02 checkout e instruções, B03 A1/A7 e papéis, B04 ambiente e isolamento, B05 controle da integração |
| Agentes | Fonte comum e importação configuradas nesta proposta | Sessões novas de OpenCode, Codex e Claude Code devem identificar a mesma fase e limites |
| Qualidade | [Verificador documental](../../tests/docs/check_docs.py) | Provas funcionais, integração, carga e segurança no código futuro |

## Reconciliação de branches

- [PR #1](https://github.com/EDHA1984/olhai-os/pull/1) · `a48f9e9`. Diagnóstico histórico de Fase 0. O acesso e a ausência das imagens do pipeline devem ser reavaliados com a nova base. As duas imagens do pipeline não comprovam a presença de todas as telas do dashboard.
- [PR #3](https://github.com/EDHA1984/olhai-os/pull/3) · `46f08e7`. A proposta atual incorpora as instruções comuns, preserva as 18 seções e substitui nove caminhos obsoletos. Após a integração e verificação da nova governança, encerrar a proposta antiga como substituída para evitar sobrescrever a raiz.
- [Missão 00-A](https://github.com/EDHA1984/olhai-os/blob/a1a643d1f8162a9cec6e713f731b9fdefc20c4ea/docs/handoffs/MISSAO_00A_RESOLUCAO_ARQUITETURAL.md) e [auditoria independente](https://github.com/EDHA1984/olhai-os/blob/a1a643d1f8162a9cec6e713f731b9fdefc20c4ea/docs/audits/OLHAI_OS_AUDITORIA_INDEPENDENTE_2026-12-14.md). Preservar a fonte datada. A resolução tem status proposto. Comparar ADRs pelo tema e pela revisão antes de incorporar uma decisão. Por exemplo, a continuidade offline aparece como ADR-0009 na proposta antiga e ADR-07 na matriz V2.3.

## Como retomar

1. Conferir o SHA real, o [inventário](DOCUMENT_REGISTER.md) e as [pendências](DECISION_LOG.md). Se a base mudou, revisar o diff.
2. Executar o verificador. Registrar resultados, revisor e SHA no PR. Separar erros mecânicos de escolhas do produto.
3. Para iniciar código, preencher a autorização no [registro de prontidão](../engineering/ENGINEERING_READINESS.md) com evidência nova. O histórico do PR #4 não serve como aprovação do bootstrap.
