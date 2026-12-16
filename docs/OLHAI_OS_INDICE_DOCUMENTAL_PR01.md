# OLHAÍ! OS — índice de documentação para PR 01

16/12/2026 · Proposta de organização documental · Não constitui autorização para editar código.

## Instruções de integração

- Este pacote contém 10 arquivos originais recuperados, sem modificação de bytes, e este índice novo.
- Compare os arquivos com o checkout autenticado. Preserve caminhos existentes quando já estabelecidos; os caminhos do ZIP são uma sugestão, não uma ordem de reorganização. Não sobrescreva versões remotas mais recentes sem revisar o diff.
- Mantenha o Blueprint e os demais arquivos arquiteturais V2.3 no mesmo diretório, para preservar seus links relativos.
- Não publique o repositório nem inclua segredos, dados de clientes ou credenciais. Não copie o ZIP para dentro do repositório: extraia e selecione os arquivos.
- Não substitua os arquivos de governança vigentes na raiz (`CLAUDE.md`, `AGENTS.md` quando existente, `README.md`). O índice não altera suas regras.

## Autoridade e escopo

O Blueprint Master V2.3 e as decisões homologadas, em conjunto com os documentos de prontidão, qualidade e governança vigentes, definem o recorte da fundação. Os dossiês funcionais são insumos de produto; propostas ainda não homologadas não substituem ADRs nem autorizam código. HTMLs são referências de interface, não código de produção. Divergências devem ser explicitadas e submetidas ao responsável; não expandir o PR 01.

## Originais incluídos

| Caminho sugerido | Papel |
|---|---|
| `docs/CONTINUOUS_ENGINEERING.md` | Referência técnica/prontidão |
| `docs/ENGINEERING_READINESS.md` | Referência técnica/prontidão |
| `docs/EXECUTION_BACKLOG.md` | Referência técnica/prontidão |
| `docs/OLHAI_OS_BLUEPRINT_MASTER_V2_3.md` | Referência técnica/prontidão |
| `docs/OLHAI_OS_PR01_PRE_VOO.md` | Referência técnica/prontidão |
| `docs/OPENCLAUDE_BOOTSTRAP_PROMPT.md` | Referência técnica/prontidão |
| `docs/QUALITY_GATES.md` | Referência técnica/prontidão |
| `docs/product/Olhai_OS_Dossie_Comercial.pdf` | Dossiê funcional; não implementável no PR 01 |
| `docs/ux/Olhai_OS_Dashboard_Interativo.html` | Protótipo visual; não produção |
| `docs/ux/Olhai_OS_Previa_Claro_Escuro.html` | Protótipo visual; não produção |

## Conferir no repositório antes de autorizar edição

O mestre enumera estes 15 complementos. Eles não foram recuperados como arquivos originais nesta sessão. Verifique se já estão no GitHub, no mesmo diretório do mestre; caso falte algum, use o pacote V2.3 original, sem recriá-lo por suposição.

- `ARCHITECTURAL_AUDIT.md`
- `ARCHITECTURE_BLUEPRINT_V1.md`
- `DOMAIN_MAP.md`
- `DATA_ARCHITECTURE.md`
- `INTEGRATION_CONTRACTS.md`
- `SECURITY_ARCHITECTURE.md`
- `RESILIENCE_AND_SCALABILITY.md`
- `ARCHITECTURE_FITNESS_TESTS.md`
- `STRESS_TEST_MATRIX.md`
- `AI_ENGINEERING_GOVERNANCE.md`
- `ARCHITECTURE_DECISION_RECORDS.md`
- `REQUIREMENTS_TRACEABILITY_MATRIX.md`
- `CHANGELOG_V2_2_TO_V2_3.md`
- `GATE_ZERO_HOMOLOGATION.md`
- `EXECUTIVE_ARCHITECTURE_REPORT.pdf`

Além disso, foi localizado no histórico `OLHAI_OS_COMMERCIAL_ENGINE.pdf`, identificado como consolidação funcional para homologação, mas seus bytes originais não ficaram disponíveis. O ZIP anterior `OLHAI_OS_V2_3_10_DOCUMENTOS_PENDENTES.zip` e o protótipo CRM Pipedrive + ClickUp também não puderam ser exportados. Preserve os originais já existentes. A ausência de um protótipo ou de um dossiê funcional não bloqueia a fundação; a falta de referência arquitetural necessária deve ser avaliada no pré-voo.

## Critérios de liberação

- Pré-voo: leitura do checkout autenticado, sem editar arquivos, instalar dependências, criar branches ou realizar push.
- Primeira edição: B01–B04 registrados, A1/A7 no recorte, revisão humana independente do recorte e autorização expressa com SHA, ambiente, limites, caminhos e atos autorizados.
- Merge: B05, candidato exato, checks, revisão independente e aprovação humana separada. Nunca automático.
- PR 02: B06, aceitação da base e autorização própria.
- Codex revisa o candidato pelo SHA completo e logs reais; nova revisão quando mudar o candidato. A integração automática de auditoria não está comprovada.

## Integridade dos arquivos recuperados

SHA-256 dos bytes incluídos (não atesta identidade com o HEAD remoto):

- `9269ac58c3eecc0f6bacd7efb68960a36d539b4cd11e0f7b23c478ea3453cd5f`  `docs/CONTINUOUS_ENGINEERING.md`
- `e34718f74cb6a62568b01f7e04c2c58c60053d1772ce9ef6493a4b72f61a1f13`  `docs/ENGINEERING_READINESS.md`
- `58568615cfe3fc2068c44fcb768e89a14d01a3acdafaf6e24198eddf9a8d775a`  `docs/EXECUTION_BACKLOG.md`
- `c7c1bb473875f83583250d5ff2248783ba21eb12ac31585ae12323ab5531639f`  `docs/OLHAI_OS_BLUEPRINT_MASTER_V2_3.md`
- `20298d1a90c5c6943d29655aaba2ad8564808219e0020b399934a483fa63856a`  `docs/OLHAI_OS_PR01_PRE_VOO.md`
- `c0b72bd2fee1574a91126d12a73437a6eb12e4d302681baf1a85ada4644f38c6`  `docs/OPENCLAUDE_BOOTSTRAP_PROMPT.md`
- `ef43b331980e302ea6198cf57474ebb6c6472c64924ff9172d113f51b9666277`  `docs/QUALITY_GATES.md`
- `a171c5c1f2c76d751a431716052b7df363b6b2cd1da817ad1d5e8c04e4af382d`  `docs/product/Olhai_OS_Dossie_Comercial.pdf`
- `93f9b9eee3d682f92758580a5a137a1fe59299bbce7982d40df41ecb71bf4069`  `docs/ux/Olhai_OS_Dashboard_Interativo.html`
- `34907fefa8d039f94cd15d8ae2d4233cb4871ae8a8eb8b9f6d6cd76754f03d30`  `docs/ux/Olhai_OS_Previa_Claro_Escuro.html`
