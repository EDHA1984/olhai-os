# OLHAÍ! OS — Missão 00-A | Resolução Arquitetural e Governança de Engenharia

**Documento:** `docs/handoffs/MISSAO_00A_RESOLUCAO_ARQUITETURAL.md`
**Versão:** 0.1.0
**Data:** 15/12/2026
**Autor:** Claude Code (Engenharia e Implementação)
**Classificação:** Confidencial — Propriedade intelectual Olhaí!
**Status:** PROPOSTO — aguardando homologação do Product Owner

> **O que este documento é:** a resposta de engenharia aos achados AUD-01 a AUD-17 da Auditoria Técnica Independente de 14/12/2026. Ele os transforma em decisões propostas, entregáveis, dependências e critérios de encerramento verificáveis.
>
> **O que ele não é:** não é uma nova auditoria, não reescreve o Blueprint e não repete o diagnóstico da Fase 00. Esses documentos são citados por seção.
>
> **Escopo desta entrega:** exclusivamente documental. Nenhum código foi escrito. Não houve instalação de dependências, migrations nem acionamento de integrações. Não foram alterados a `main`, o Blueprint, o Adendo, a `arquitetura-inicial.md` nem o `CLAUDE.md`. **Nada aqui está homologado só por constar no documento.**

### Legenda

| Marca | Significado |
|---|---|
| **[OBS]** | Fato observado no repositório, com comando no Anexo C |
| **[DOC]** | Consta em documento oficial (fonte citada) |
| **[AUD]** | Consta na auditoria independente (seção citada) |
| **[INF]** | Inferência da engenharia, que precisa de confirmação |
| **[PROP]** | Proposta, que depende de homologação |

---

## Sumário

0. Sumário executivo e insumos
1. Conflitos documentais e resolução proposta
2. Matriz de tratamento dos achados AUD-01 a AUD-17
3. ADRs prioritários
4. ERD conceitual revisado
5. Invariantes do núcleo comercial, financeiro e operacional
6. Sequência transacional da primeira venda
7. Deduplicação de efeitos econômicos entre canais
8. Plano de contratos OpenAPI da Fatia 01
9. Matriz mínima candidata de permissões
10. Plano executável das fases 00-A, 00-B, 00-C, 01-A e 01-B
11. Questões que dependem do Product Owner
12. Atividades independentes liberáveis em paralelo
13. Parecer de liberação por frente
- Anexo A: texto proposto do `AGENTS.md`
- Anexo B: revisão proposta do `CLAUDE.md` (v1.1.0)
- Anexo C: evidências reproduzíveis

---

## 0. Sumário executivo e insumos

### 0.1 Fontes

| Código | Fonte | Localização | Força |
|---|---|---|---|
| B | Blueprint Master V2.2 | `docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md` (+ PDF) | Especificação funcional vigente (corpo, caps. 01–34) |
| K | Adendo V2.3 Kickoff | `docs/OLHAI_OS_ADENDO_V2_3_KICKOFF.md` | Complementa B; prevalece no visual aprovado em 14/12 |
| A | Arquitetura inicial | `docs/arquitetura-inicial.md` | Índice de governança |
| C | `CLAUDE.md` v1.0.0 | raiz | Governança vigente do Claude Code |
| F | Diagnóstico da Fase 00 | `origin/docs/fase-00-diagnostico` @ `a48f9e9` | Proposta (não homologada) |
| AUD | Auditoria Técnica Independente (14/12/2026) | `docs/audits/OLHAI_OS_AUDITORIA_INDEPENDENTE_2026-12-14.md` (preservada sem alteração nesta branch) | Parecer técnico independente (não homologado) |

### 0.2 Decisões centrais propostas

1. **Venda → item comercial → par físico → OS.** O par físico (`optical_pair`) é uma entidade explícita. A OS nasce do par, nunca da linha comercial (AUD-02).
2. **Financeiro com conceitos separados:** confirmação operacional, pagamento, alocação, liquidação, repasse, conciliação, estorno e chargeback, sobre um **livro de partidas dobradas operacional**. O saldo do cliente considera ajustes e reversões (AUD-01).
3. **Um pagamento canônico, várias observações.** Lançamento manual, sincronização offline, webhook e extrato são observações do mesmo fato econômico. Chaves HTTP não bastam para deduplicar (AUD-03).
4. **Identidade externa qualificada** por (provedor, ambiente, conta comercial, identificador externo).
5. **Isolamento em duas camadas:** a fronteira dura é a entidade jurídica, com FKs compostas. Dentro dela, um **grafo tipado de escopos** liga equipes itinerantes, cidades, eventos, pontos, representantes e laboratórios, sem hierarquia rígida (AUD-04).
6. **Autorização por classe de risco, sem janela universal de revogação.** Operações sensíveis revalidam a autorização vigente no momento da execução, inclusive em replay, jobs e sincronização (AUD-05).
7. **RLS corrigido:** papel de aplicação sem `BYPASSRLS` e que não é dono das tabelas, papel de migrations separado, `service_role` fora do caminho de requisição e contexto por `SET LOCAL` testado com pool (AUD-05).
8. **Recuperação de banco e arquivos privados como uma unidade**, com restauração isolada, workers e envios externos suspensos, e reconciliação antes de reativar (AUD-06).
9. **Governança multiagente:**
   - `AGENTS.md` compartilhado, importado pelo `CLAUDE.md` (AUD-08);
   - Eduardo é PO, Buddy cuida de produto e arquitetura, Claude Code implementa e Codex faz a revisão independente;
   - proteção da `main` tratada como **NÃO VERIFICADA** (AUD-14).
10. **Fases conciliadas com o Adendo V2.3:**
    - UX, Design System e prototipação seguem em paralelo, sem esperar a stack;
    - a Fatia 01 só é aceita integralmente depois de 01-A + 01-B;
    - a investigação do CRM, do WhatsApp Business e do ElevenLabs foi antecipada para a 00-A, sem ativar nada (AUD-11/12).

### 0.3 Precedência aplicada

Segue a hierarquia proposta em [AUD §5.3], com as ressalvas abaixo.

1. Decisão humana explícita e **registrada no repositório**. Uma decisão de conversa só vale depois de registrada (C §03).
2. Decisões homologadas e versionadas (DECISIONS, ADRs aceitas).
3. Adendos aprovados (K).
4. Corpo vigente do Blueprint (B, caps. 01–34).
5. Documentação técnica derivada (ERD, OpenAPI, matrizes).
6. Propostas, diagnósticos, auditorias e handoffs (F, AUD e este documento).
7. Anexos históricos (B, Anexos A–D).

**Ressalva obrigatória:** os anexos não são descartados. AC01–AC18 [B l. 397] e a lista de entidades do Anexo A §5 [B l. 324] foram **reincorporados expressamente** pelo corpo vigente e têm força de requisito. Isso corrige F (INC-09), que tratava os anexos apenas como contexto.

### 0.4 Preservação

- Os **115 requisitos**, os **76 critérios de aceite (AC01–AC76)** e as decisões **H01–H24** são apenas referenciados. Nenhum tem o significado ou a prioridade alterados.
- Onde este documento propõe **fase de entrega**, trata-se de atributo de planejamento, não de reprioridade (ver AUD-09).

---

## 1. Conflitos documentais e resolução proposta

| ID | Assunto | Fontes em conflito | Resolução proposta | Decide |
|---|---|---|---|---|
| CF-01 | Tokens de cor | B cap. 32 × K §1 / C §07 | Prevalecem os tokens de 14/12. Formalizar a substituição do tema claro do cap. 32 (DEC-05) e criar um token de texto secundário acessível (AUD-16) | PO |
| CF-02 | Navegação | B cap. 02 (12 clusters, menu de 6 grupos [P]) × Anexos (15 módulos) × dashboard de 14/12 | Separar **rotas canônicas e permissões** (12 clusters) da **organização visual** (grupos), que é configurável [AUD §6]. A sidebar final continua PENDENTE (K §1) | PO + Buddy |
| CF-03 | Papel dos agentes | B cap. 24 l. 455 e cap. 34 l. 754 (“entregáveis do Codex”) × K §2 / A §03 / C §02 (Claude Code implementa) | Os “entregáveis do Codex” do Blueprint passam a ser lidos como **entregáveis da engenharia**. Papéis formalizados no Anexo A [AUD §5.2, §5.4] | PO |
| CF-04 | Prompt histórico executivo | B Anexo B (l. 1302–1329), que autoriza a implementação automática × C §17 / K §3 | O Anexo B é **material documental sem autorização executiva** e fica rotulado assim no `AGENTS.md` [AUD §6.1] | PO |
| CF-05 | Ordem venda × pagamento × reserva | Figura do cap. 07 (pagamento antes da reserva) × cap. 24 / K §5 (reserva antes do pagamento sandbox) | Separar três atos: **condição acordada** (na transação de fechamento), **intenção de pagamento** (registrada na transação) e **processamento externo** (após o commit) [AUD §10.1]. Ver seção 6 | Engenharia (ADR) |
| CF-06 | Offline | B cap. 20 “Fase inicial manual” [D] × TEC-03 [P0] (fila e sincronização) | Três etapas com critérios distintos: M0 manual (AC43), M1 online com reenvio seguro, M2 rascunho e fila (AC09/AC29). O TEC-03 continua P0 para o **gate do piloto** (ADR-0009) | PO (recorte) |
| CF-07 | IA | IA-02 [P0] × IA ampla P1 e Fase 04 | A arquitetura do IA-01 [P0] entra na fundação. A capacidade mínima do IA-02 no piloto (só rascunho com revisão) **precisa ser delimitada antes do piloto**. Não bloqueia a 01-A | PO |
| CF-08 | WhatsApp e voz | B cap. 01 / COM-04 (desde o 1º evento) × B cap. 24 (Fase 3) | Investigação técnica na **00-A** e implementação antes do **primeiro evento real**. A ativação real só ocorre após homologação [AUD §16.2] | PO |
| CF-09 | Identificação física | Anexo A §4.2 (etiqueta) × Ajuste 01 (QR digital sem papel) × cap. 07 [P] (embalagem numerada) | `physical_tag` independente da OS, com qualquer suporte físico. Vínculo ativo único (H07) | Operação (H07) |
| CF-10 | Comissão | RH-04 (percentuais ilustrativos) | Exemplos **não viram configuração**. Regra versionada só após homologação [AUD §11.6] | PO / RH |
| CF-11 | Fiscal | Anexos (emissão automática) × FIN-06 / FIS-02 / AC74 | Emissão só após validação do contador e de fornecedor homologado. Nunca simular emissão | Contador (H10) |
| CF-12 | CRM existente | TEC-01 (inspecionar antes da stack) × F DEC-10 (adiar) | **Mantém-se o TEC-01.** A inspeção foi antecipada para a 00-A e a DEC-10 de F não é aprovada na redação atual [AUD §22.4] | PO |
| CF-13 | Nomenclatura venda | B cap. 07 (“venda”) × cap. 19 (“pedido”) × Anexo A §5 (`sales_order`) | Entidade canônica `sale` (UI “Venda”; “pedido” é sinônimo documental) | Buddy |
| CF-14 | Granularidade da OS | VND-02 (“uma OS por óculos físico”) × Anexo A §5 (“por item/unidade”) × F ERD (`SALE_ITEM ||--o| SERVICE_ORDER`) | **OS por par físico** (`optical_pair`) [AUD §9.2]. ADR-0015 | PO homologa |
| CF-15 | Nome da OS | F (`service_order`) × K §5 (`/work-orders`) | Entidade `work_order` e rota `/work-orders`, alinhadas a K, que tem precedência sobre F | Buddy |
| CF-16 | Confirmação de pagamento | Cap. 08 [D] (cartão confirmado com comprovante) × PGT-03 (captura de Pix não confirma) | Não há contradição: a **política de confirmação é por meio de pagamento** (seção 3, ADR-0019) | PO (Q2) |
| CF-17 | Escopo da Fatia 01 | Cap. 24 / K §5 (sandbox, offline e reenvio testados) × F 01-A/01-B | 01-A é marco interno. **O aceite integral da Fatia 01 exige 01-A + 01-B** [AUD §22.3] | PO |
| CF-18 | Nomes das fases | F (F0-01..06) × AUD §25 (00-A/B/C) × K §3–§4 (Fase 0 + trabalho paralelo de design) | Mapeamento na seção 10.1 | PO |
| CF-19 | Fechamento manual × permissões | Cap. 04 / Ajuste 13 [D] (balanço ao pós-venda) × cap. 18 / AC44 (pós-venda sem faturamento) | Conflito real entre duas direções [D]. Opções na Q3 (AUD-07) | **PO** |

---

## 2. Matriz de tratamento dos achados AUD-01 a AUD-17

### 2.1 Achados, severidade e dependências (severidade e momento conforme a auditoria original)

| AUD | Achado (original) | Severidade | Momento de resolução | Evidência na auditoria | Dependências |
|---|---|---|---|---|---|
| AUD-01 | Modelo financeiro insuficiente para conciliação complexa | Crítica | Antes do modelo físico financeiro | §11, §20.1 | H04, H05, H10, Q2, Q8 |
| AUD-02 | Ambiguidade entre venda, item, par e OS | Crítica | Antes das migrations comerciais | §9.2, §9.3 | H09, Q7 |
| AUD-03 | Duplicidade entre operação manual, offline e webhook | Crítica | Antes da primeira fatia | §12, §18.1 | AUD-01, AUD-10 |
| AUD-04 | Isolamento e permissões sem matriz homologada | Crítica | Antes dos dados operacionais | §9.4, §9.5, §17.2 | H17, Q5, Q9 |
| AUD-05 | Configuração proposta de RLS exige correções | Crítica | Antes da adoção do Supabase | §17.1, §17.3 | DEC-02 |
| AUD-06 | Recuperação incompleta de banco e arquivos | Crítica | Antes de produção | §13.2, §13.3 | DEC-02, H12, AUD-15 |
| AUD-07 | Envio de balanços pelo WhatsApp pode contrariar permissões | Alta | Antes do piloto real | §17.4 | Q3, H17 |
| AUD-08 | Ausência de governança compartilhada entre agentes | Alta | Antes da programação paralela | §5.1–§5.8 | Q1 |
| AUD-09 | P0 excessivamente amplo e com prioridades sobrepostas | Alta | Antes do planejamento de execução | §2.2 | — |
| AUD-10 | Estratégia offline sem política de conflitos completa | Alta | Antes da homologação da venda móvel | §18 | Q4, AUD-03 |
| AUD-11 | Integrações do primeiro evento sem plano compatibilizado | Alta | Durante a fundação | §16.1, §16.2 | Q10, H11 |
| AUD-12 | Inspeção do CRM existente pendente | Alta | Antes da escolha definitiva da stack | §6, §7.3, §22.4 | Q10, TEC-01 |
| AUD-13 | Contratos HTTP incompletos | Alta | Antes da implementação das APIs | §14 | AUD-01..05 |
| AUD-14 | Proteção remota da `main` sem confirmação independente | Alta | Antes de autorizar escrita por agentes | §3.2, §5.5 | Q11 |
| AUD-15 | SLO, RPO e RTO indefinidos | Alta | Antes do piloto operacional | §13.3, §21 | Q12, H12 |
| AUD-16 | Referências visuais e contraste incompletos | Média | Antes da homologação de interface | §23 | DEC-03, DEC-05/06, H24 |
| AUD-17 | README insuficiente | Baixa | Próxima revisão documental | §3.1 | — |

### 2.2 Solução proposta, responsável e evidência de encerramento

| AUD | Solução proposta (onde está) | Responsável | Evidência necessária para encerrar |
|---|---|---|---|
| AUD-01 | ADR-0019: conceitos financeiros separados, fórmula de saldo com reversões e ledger de partidas dobradas operacional (seções 3, 5.2, 7) | Buddy especifica; Claude Code detalha; Codex revisa; PO homologa | ADR-0019 aceita. Na 01-A: testes AC02/AC41 + cenário 700/200/500. Na 01-B: AC21/AC22 + cenário da taxa de R$ 15 [AUD §11.3], com Σ débitos = Σ créditos verificado em teste |
| AUD-02 | ADR-0015: par físico explícito; OS 0..1 por par; refação por ciclo (seções 3, 4.2) | Buddy + Claude Code; PO homologa | ADR aceita. Testes AC03 (2 pares → 2 OS), caso “2 armações + 2 pares de lentes + 2 AR = 2 OS” e AC60 (pronto sem OS). AC57 fica na Fatia 02 |
| AUD-03 | ADR-0006 (3 níveis) + pagamento canônico com observações (seção 7) | Claude Code; Codex revisa | Teste de integração do cenário de 7 etapas [AUD §12.1]: um único efeito econômico. Testes AC43 (01-A), AC08/AC09 (01-B) |
| AUD-04 | ADR-0014 (fronteira jurídica + grafo de escopos) + matriz mínima (seção 9) | Buddy (matriz); PO homologa H17; Claude Code (modelo) | Matriz homologada e registrada. Testes pgTAP de isolamento entre entidades e escopos; negativos AC49, AC47, AC69 (base); AC13/AC51 na Fatia 02 |
| AUD-05 | ADR-0005 revisada: papéis, ausência de `BYPASSRLS`, ownership, `SET LOCAL`, classes de revalidação | Claude Code; Codex revisa | Teste automatizado no CI que falha se o papel da API tiver `rolbypassrls` ou for dono de tabela. Teste de vazamento de contexto com conexão reutilizada. Teste de revogação AC27 |
| AUD-06 | ADR-0017: banco + Storage + inventário de hashes + restauração com workers suspensos | Claude Code; PO aprova custos | Ensaio de restauração registrado (AC32): contagens, invariantes de ledger e estoque, amostra de hashes de anexos, envios externos suspensos, RPO/RTO medidos |
| AUD-07 | Procedimento de fechamento manual com dados mínimos (Q3, seção 11) | PO decide; Buddy documenta | Procedimento homologado e registrado antes do piloto real; matriz de permissões coerente com ele (AC44) |
| AUD-08 | `AGENTS.md` + `CLAUDE.md` v1.1 (Anexos A e B) | PO aprova; Claude Code aplica em PR `docs/*` | Os dois arquivos na `main` por merge do PO; Codex confirma que carrega o `AGENTS.md` |
| AUD-09 | Atributo **fase de entrega** na matriz de requisitos e extração explícita do **núcleo P0** embutido em requisitos P1/P2 (seção 10.3) | Buddy + Claude Code; PO homologa | `docs/product/REQUIREMENTS.md` com os 115 requisitos, prioridade original intacta e núcleo P0 explícito para FIN-05, CPR-02, TSK-01, PAT-01, IA-01, FRQ-01, TEC-06, RDE-01, CFG-05 |
| AUD-10 | ADR-0009: M0/M1/M2, política offline por operação [AUD §18.2] e matriz de dispositivos | Claude Code; PO homologa o recorte | Política aprovada. Testes AC09/AC29 e cenários de dispositivo [AUD §18.3] em aparelhos reais da equipe (01-B) |
| AUD-11 | Investigação técnica na 00-A, **sem ativar**, para WhatsApp Business oficial, ElevenLabs e Meta (seção 10) | Claude Code (investigação); PO (acesso às contas) | Relatório `docs/handoffs/INVESTIGACAO_INTEGRACOES.md` com capacidades confirmadas **em documentação oficial**, contas e titularidade, sandbox, custos e lacunas. Nenhum disparo |
| AUD-12 | Inspeção do CRM Viver de IA antecipada para a 00-A, só leitura. TEC-01 mantido | Claude Code; PO dá acesso | Relatório `docs/handoffs/INSPECAO_CRM.md` (dados, identidade de cliente, APIs, sobreposição). A DEC-01 só é homologada depois dele |
| AUD-13 | Plano OpenAPI (seção 8): 16 elementos por operação, catálogo de erros, rate limiting e URLs sem dados sensíveis | Buddy + Claude Code; Codex revisa | `docs/api/openapi.yaml` com lint limpo, cada operação homologada antes de implementar e testes de contrato no CI |
| AUD-14 | Proteção da `main` tratada como **NÃO VERIFICADA**; mitigação procedimental e técnica do lado dos agentes | PO | Evidência conclusiva da configuração (proteção ou regra ativa), exibida pelo proprietário, **ou** decisão registrada de aceitar o risco com mitigação. Até lá, nenhum agente tem permissão de merge |
| AUD-15 | Metas candidatas [AUD §13.3] levadas como proposta (RPO ≤ 15 min, RTO ≤ 4 h, 99,5%, p95 300/800 ms), mais a disponibilidade em janela de evento | PO homologa | Metas registradas em DECISIONS. Medição no piloto em staging (K §6) |
| AUD-16 | Token de texto secundário ≥ 4,5:1; Muted **fora** de texto normal e de placeholder; semânticos com texto grafite; imagens de referência versionadas | PO / design | `docs/design/tokens.json` aprovado + `docs/design/screens/` + teste de contraste no CI |
| AUD-17 | README com apresentação, estado real e navegação documental | Claude Code | PR `docs/*` aprovado (00-A.2) |

### 2.3 Achados adicionais desta missão (não constam como AUD numerado)

| ID | Achado | Severidade proposta | Tratamento |
|---|---|---|---|
| ADC-01 | Dados clínicos sem fronteira técnica definida para a Fatia 01 (FOP-01/02, CFG-04, H18) | Alta | Proposta: **nenhum dado clínico na 01-A**. O par guarda só o *status* “especificação óptica pendente/registrada” e uma referência opaca. Schema clínico segregado na ADR-0013 (Q7) |
| ADC-02 | Imutabilidade técnica da trilha de auditoria não especificada (CTL-04) | Alta | `audit_event` append-only por **privilégio** (sem UPDATE/DELETE para os papéis de aplicação), com teste no CI |
| ADC-03 | Inexistência de matriz requisito → AC → teste → evidência | Média | REQUIREMENTS/ACCEPTANCE na 00-A.2. Um AC só vira TESTADO com execução registrada [AUD §24] |
| ADC-04 | Corrida WhatsApp × voz no instante do disparo (AC37) | Alta | Revalidação do estado da conversa, do opt-out e da janela no momento da execução do job, com cancelamento de jobs vencidos [AUD §16.2]. Entra no escopo da investigação (AUD-11) |
| ADC-05 | Mídia e tokens sensíveis em URL; ausência de limites de consumo | Média | Plano OpenAPI (seção 8.4–8.5) [AUD §14.3, §14.6] |

### 2.4 Tratamento das revisões que a auditoria pede ao diagnóstico F [AUD §22.2]

Todas as 25 revisões são **aceitas**. F não será homologado integralmente na versão atual. As correções valem para os artefatos derivados, e F permanece como registro histórico da proposta.

| Ref. F | Revisão pedida | Resolução nesta missão |
|---|---|---|
| l. 124 | 114 × 115 IDs | Contagem oficial: **115** (inclui `B2B-01`) |
| l. 217 | Governança Codex/Claude como risco baixo | Elevado a Alta (AUD-08); Anexo A |
| l. 218 | Anexos só como contexto | Corrigido na seção 0.3 (reincorporações) |
| l. 265 | “Elimina riscos de legado” | Retirado: o CRM e os processos externos são legado a inspecionar (AUD-12) |
| l. 312–316 | Comparação categórica de alternativas | ADR-0001 rev. usa critérios equivalentes; Next.js, Django e Laravel são legítimos [AUD §7.3] |
| l. 408 | UUID gerado na origem = idempotência | Separados: identidade ≠ efeito (ADR-0006, seção 7) |
| l. 435 | Uma OS por item | OS por par (ADR-0015) |
| l. 444 | Uma reserva por item | Reserva por unidade serializada ou quantidade fungível (ADR-0018) |
| l. 448 | Pagamento–transação simplificado | Tentativas, observações e transações N:1 (ADR-0019) |
| l. 457 | Chave de idempotência genérica | Operação, escopo, ator, hash, estado, resultado, expiração e reautorização (ADR-0006) |
| l. 459 | Reserva única por SKU-local | Índice único parcial só para unidade serializada (ADR-0018) |
| l. 461 | Σ alocações ≤ total | Também o saldo alocável do pagamento, reversões e concorrência (INV-F03/F04) |
| l. 462 | Unicidade (provedor, id) | (provedor, ambiente, conta comercial, id externo) (INV-F08) |
| l. 472 | Papel de serviço + RLS | Papéis explícitos, sem bypass (ADR-0005) |
| l. 473 | Cache de escopos | Classes de risco; revalidação nas operações sensíveis (ADR-0005) |
| l. 478 | Backup/PITR | Storage incluído (ADR-0017) |
| l. 506 | Busca por telefone/CPF na URL | `POST /customers/search` com corpo (seção 8.4) |
| l. 514 | Token QR na URL | `POST /work-orders/resolve-qr` (seção 8.4) |
| l. 548 | Muted em placeholder | Reprovado; placeholder usa o token acessível (AUD-16) |
| l. 566 | “Existe teste de contraste” | Corrigido para proposta futura (00-C) |
| l. 617 | Carga “modesta” | Hipótese a medir; nenhuma decisão depende dela |
| l. 696 | AC01 reinterpretado | **AC01 = lead duplicado (origem Meta) → um registro lógico.** A 01-A não encerra o AC01 |
| l. 700 | AC06 no check-in | **AC06 = QR repetido → uma movimentação** (Fatia 02). O check-in idempotente é o AC38 |
| l. 710 | Offline para 01-B | Recorte submetido explicitamente ao PO; aceite integral só após 01-B |
| l. 779 | Adiar a inspeção do CRM | Não aprovado; inspeção antecipada (AUD-12) |

---

## 3. ADRs prioritários

### 3.1 Índice e prioridade (ordem da auditoria §5.6)

Os números de F (0001–0013) são mantidos quando o assunto coincide. Os assuntos novos recebem números a partir de 0014. Todas as ADRs estão em **PROPOSTO**. Os arquivos individuais em `docs/architecture/adr/` só serão criados na 00-A.2, depois da homologação.

| Prioridade | ADR | Título | Achados | Status |
|---|---|---|---|---|
| Imediata | ADR-0001 (rev.) | Monólito modular: limites e dependências entre domínios | AUD-12 (stack condicionada) | PROPOSTO |
| Imediata | ADR-0014 | Identidade organizacional, grafo de escopos e isolamento | AUD-04 | PROPOSTO |
| Imediata | ADR-0015 | Modelo canônico venda → item → par físico → OS | AUD-02 | PROPOSTO |
| Imediata | ADR-0016 | Limites transacionais da venda | AUD-02, AUD-03 | PROPOSTO |
| Imediata | ADR-0005 (rev., absorve 0004) | Autorização, RLS, sessões e revogação | AUD-04, AUD-05 | PROPOSTO |
| Imediata | ADR-0006 (rev.) | Idempotência e identidade de efeitos econômicos | AUD-03 | PROPOSTO |
| Imediata | ADR-0003 (rev.) | Migrations, rollback e correção de dados | AUD-06 | PROPOSTO |
| Antes da 1ª fatia | ADR-0018 | Estoque: disponibilidade, custódia e propriedade | AUD-02 | PROPOSTO |
| Antes da 1ª fatia | ADR-0009 (antecipada) | Operação manual, offline e sincronização | AUD-03, AUD-10 | PROPOSTO |
| Antes da 1ª fatia | ADR-0019 | Modelo financeiro, ledger e conciliação | AUD-01 | PROPOSTO |
| Antes das integrações | ADR-0011 (rev.) | Adaptadores, webhooks, filas e indisponibilidade | AUD-03, AUD-11 | PROPOSTO |
| Antes de produção | ADR-0017 | Backup integrado, continuidade e saída de fornecedor | AUD-06, AUD-15 | PROPOSTO |
| Antes da IA executora | ADR-0010 | Ferramentas de IA, permissões e autonomia | — | PROPOSTO (posterior) |
| Mantidas de F | ADR-0002, 0007, 0008, 0012, 0013 | Supabase; HTTP; tokens; ambientes/segredos; dados clínicos | AUD-05/13/16, ADC-01 | PROPOSTO, com os ajustes desta missão |

Cada ADR registra: contexto, alternativas, decisão, consequências, custos, riscos, responsável, data, status e critério de reconsideração [AUD §5.6]. O autor é o Claude Code, o revisor independente é o Codex e quem aceita é o PO, salvo indicação.

### ADR-0001 (rev.) — Monólito modular: limites e dependências entre domínios

- **Contexto.** Várias operações alteram dados de vários domínios de forma consistente (venda, OS, estoque, financeiro) [AUD §7.1]. F propôs 19 módulos.
- **Alternativas.**
  - (a) Monólito tradicional: limites fracos.
  - (b) **Monólito modular**: proposta.
  - (c) Microsserviços: coordenação distribuída sem demanda [AUD §7.1, §8.3].
  - (d) 19 pacotes físicos já de início: abstração prematura.
- **Decisão proposta.**
  - Um repositório, uma API e um worker, que pode rodar separado e compartilha o código.
  - 14 domínios lógicos [AUD §7.4] como pastas com fronteiras verificadas por regra de dependência (lint). Separação em pacotes físicos só quando houver regra própria e necessidade de isolamento.
  - **Cada domínio escreve apenas as próprias tabelas.** Mutações entre domínios acontecem por orquestração de aplicação (comando) ou por evento da outbox.
  - Dashboards, Kanban e IA nunca escrevem estado de domínio (TEC-05).
  - Os ciclos potenciais da [AUD §7.5] têm a direção definida: a venda orquestra estoque e OS; a comissão lê pagamentos elegíveis; a agenda é a autoridade de capacidade.
- **Stack.** A combinação TypeScript, React/Vite, Node e PostgreSQL continua sendo a recomendação [AUD §7.3]. A homologação (DEC-01) fica **condicionada ao relatório de inspeção do CRM** (AUD-12). Next.js, Django e Laravel são alternativas legítimas e serão comparadas pelos mesmos critérios: competência, segurança, produtividade, custo e manutenção.
- **Consequências.** Transações locais simples e um único deploy. Exige disciplina de fronteiras desde o primeiro commit.
- **Custos e riscos.** Custo baixo. O risco é o acoplamento acidental, mitigado por um teste de dependências entre módulos no CI.
- **Reconsiderar quando** surgir qualquer gatilho da [AUD §8.3] com evidência medida.

### ADR-0014 — Identidade organizacional, grafo de escopos e isolamento

- **Contexto.**
  - Equipes itinerantes atuam em eventos de várias cidades.
  - Uma cidade pode ter eventos simultâneos de equipes diferentes (EVT-04).
  - Laboratórios atendem várias praças; representantes e revendedores operam carteiras de pontos (RDE-01, REV-01).
  - Franquias exigem isolamento por entidade jurídica desde a fundação (FRQ-01, AC69).
  - Uma árvore rígida (entidade → unidade → cidade → evento) não representa esses vínculos [AUD §9.4]. A **correção 6 do PO** pede escopos sem hierarquia rígida.
- **Alternativas.**
  - (a) Árvore rígida com herança: falha com equipe em várias cidades e laboratório em várias praças.
  - (b) Tenant único sem fronteira jurídica: viola FRQ-01.
  - (c) RBAC sem escopo: viola ACL-03.
  - (d) **Fronteira jurídica dura + grafo tipado**: proposta.
- **Decisão proposta.**
  1. **Fronteira dura:** `legal_entity_id NOT NULL` em toda tabela operacional. As FKs entre tabelas operacionais são **compostas** (`legal_entity_id`, `id`), e o banco recusa vínculo entre entidades [AUD §9.4]. A RLS usa essa coluna como filtro obrigatório.
  2. **Nós de escopo:** `scope_node` tipado (`legal_entity`, `unit`, `city`, `team`, `event`, `point`, `representative`, `lab`, `portfolio`). Cada entidade de negócio desses tipos tem exatamente um nó.
  3. **Relações:** `scope_relation` (origem, destino, tipo, `valid_from`, `valid_to`) é **N:N e com vigência**. Exemplos: `team —operates→ event`, `event —located_in→ city`, `representative —serves→ point`, `lab —serves→ city`, `unit —owns→ team`. Não há herança implícita: o alcance segue só os tipos de relação declarados na concessão.
  4. **Concessão** (`role_grant`): vínculo (membership) + papel + **nó âncora** + **regra de alcance**, com vigência. Há quatro regras:
     - `SELF`: o próprio nó;
     - `VIA(tipos de relação)`: nós alcançados pelas relações listadas;
     - `ASSIGNED`: só registros atribuídos ao ator ou ao nó;
     - `ENTITY_WIDE`: toda a entidade jurídica, para direção autorizada.
  5. **Atribuição de registro:** `record_assignment` cobre a OS atribuída ao laboratório pelo romaneio, a carteira do representante e o chamado atribuído ao pós-venda.
  6. **Escopo do registro:** cada registro operacional carrega as referências de escopo pertinentes (venda: entidade, evento, equipe, cidade, vendedor). Uma leitura é permitida se alguma referência pertence ao conjunto efetivo da concessão ou se o registro está atribuído.
  7. **Conceitos separados:** propriedade (`owner`), localização e custódia (`custodian`) são dimensões distintas e não derivam do escopo [AUD §9.4, §10.3].
  8. **Cadastro único de cliente:** o escopo de deduplicação é uma decisão do PO (Q5). O telefone **não** é chave única obrigatória. Possíveis duplicidades vão para uma fila de revisão, e a fusão preserva histórico e autoria e pode ser corrigida [AUD §9.5].
- **Exemplos de concessões.**
  - Gerente da equipe A: âncora `team:A`, alcance `VIA(operates)` → só os eventos da equipe A, ainda que outra equipe opere na mesma cidade (AC49).
  - Laboratório X: âncora `lab:X`, alcance `ASSIGNED` → só as OS atribuídas (AC13).
  - Representante R: âncora `representative:R`, alcance `VIA(serves)` → seus pontos.
- **Consequências.** O conjunto efetivo de nós precisa ser calculado e cacheado por concessão, com invalidação quando uma relação ou concessão muda (ver as classes de revalidação na ADR-0005). Os testes cobrem eventos simultâneos na mesma cidade.
- **Riscos.** Grafo mal modelado amplia o acesso. Mitigação: só os tipos de relação declarados propagam alcance; cada tipo novo passa por PR revisado pelo Codex; há testes negativos.
- **Reconsiderar quando** o cálculo de escopo se mostrar gargalo medido.

### ADR-0015 — Modelo canônico venda → item comercial → par físico → OS

- **Contexto.** Duas armações, dois pares de lentes e dois tratamentos AR devem gerar **duas** OS. Uma OS por linha geraria três; uma OS por quantidade, seis [AUD §9.2]. Regras: VND-02, VND-04, AC03, AC57, AC60, QLD-02 e Ajuste 17.
- **Alternativas.**
  - (a) OS por `sale_item` (F): ambígua.
  - (b) OS por venda: viola “uma OS por par”.
  - (c) **Par físico explícito**: proposta.
- **Decisão proposta.**
  - `sale`: cliente, evento de origem, vendedor, entidade jurídica, estado comercial (cap. 19) e totais derivados dos itens.
  - `sale_item`: componente comercial com tipo (armação, lente, tratamento, adicional, pronto/solar, serviço), SKU, `price_version_id`, preço de lista, desconto, preço efetivo e custo conhecido, todos congelados no fechamento.
  - `optical_pair` (par físico): agrupa os componentes de um óculos. **Todo componente de par pertence a exatamente um par e tem quantidade 1.** A interface coleta “Par 1” e “Par 2” e nunca expande quantidades. Itens sem par (estojo, solar/pronto, armação avulsa) podem ter quantidade N.
  - `work_order` (OS): **0..1 por par**, criada só quando o par exige laboratório (`kind = sob_encomenda`). Óculos pronto não gera OS (AC60). A OS tem código humano, referência QR opaca, foto da armação e eventos de venda e de retirada em campos próprios (LOG-01).
  - `production_cycle`: o ciclo 1 é a produção original; a **refação abre um novo ciclo na mesma OS**, com causa, nova custódia, nova aprovação e custo, sem nova venda nem nova receita (QLD-02, VND-05, AC57).
  - `physical_tag`: vínculo ativo único com um par (H07, AC45).
  - Especificação óptica: só uma referência opaca a partir do par. Os dados ficam no domínio clínico (ADR-0013, ADC-01).
  - Venda fechada é **imutável**. Cancelamento parcial ou total, troca e ajuste de preço viram `sale_amendment`, com aprovação quando exigida (CTL-03), e geram compensações (estoque, reversão de alocação/estorno e, futuramente, comissão) (VND-05).
- **Consequências.** Contagens distintas para pedidos, pares, clientes e recebimentos (DSH, cap. 05). A conversão conta por cliente (cap. 06, Recepção [D]).
- **Depende de** H09 e Q7: campos mínimos, armação trazida pelo cliente, combinações válidas.
- **Reconsiderar quando** surgir uma modalidade de produto que não se encaixe em par nem em item avulso.

### ADR-0016 — Limites transacionais da venda

- **Decisão proposta.** Um **único comando de fechamento** coordenado pelo backend [AUD §10.1]: `POST /api/v1/sales` (seção 6).
- **Dentro de uma transação local:**
  - validação de autorização, evento, preço e condições;
  - baixa e reserva de estoque;
  - venda, itens, pares e OS;
  - condição financeira e intenção de pagamento;
  - pagamentos manuais informados;
  - ledger, auditoria e outbox;
  - registro de idempotência.
- **Fora da transação:** toda comunicação com adquirente, financeira, WhatsApp, fiscal e IA.
- **Concorrência:**
  - isolamento READ COMMITTED;
  - atualização condicional atômica de saldo (`UPDATE … WHERE disponível ≥ q RETURNING`);
  - locks em **ordem determinística** (venda → saldos de estoque por (SKU, local) em ordem → unidades serializadas por id);
  - `lock_timeout` e `statement_timeout` curtos;
  - em deadlock ou timeout, retentativa automática com a mesma chave de idempotência;
  - `version` com `If-Match` nas transições de estado posteriores (AC55).
- **Alternativas.**
  - Gravações independentes pela interface: vedado por K §5.
  - Saga distribuída: desnecessária no monólito.
  - SERIALIZABLE global: possível, mas exige retentativas amplas. Fica como opção pontual.
- **Consequências.** Uma indisponibilidade de provedor nunca mantém transação aberta. A regra de liberação para produção e entrega continua dependendo de H05 (Q no registro, Fatia 02).

### ADR-0005 (rev.) — Autorização, RLS, sessões e revogação

- **Contexto.** [AUD §17.1, §17.3]:
  - o `service_role` do Supabase ignora RLS;
  - superusuário, `BYPASSRLS` e, normalmente, o dono da tabela também ignoram;
  - um JWT só com expiração mantém uma janela de acesso após a revogação.
  - A **correção 5 do PO**: nenhuma janela universal de 60 s. Operações sensíveis revalidam.
- **Decisão proposta — autorização (PDP único na API, negar por padrão).**
  - Cadeia da [AUD §17.2]: identidade → vínculo vigente → papel → entidade jurídica → escopo (ADR-0014) → atribuição → ação → campos → estado e alçada.
  - Permissões em tabela versionada por migration. Classes de campo: `clinical`, `financial_sensitive`, `salary`, `pii_document` (CPF). A projeção de resposta é feita por classe, nunca escondendo só na interface.
  - **Classes de revalidação** (os parâmetros finais entram na homologação do H17):

| Classe | Exemplos | Verificação |
|---|---|---|
| R0 — leitura de baixo risco | listas de agenda do próprio evento, catálogo | Sessão ativa + vínculo vigente consultados no banco a cada requisição. Cache de **escopo efetivo** permitido, com TTL curto por classe (valor a homologar) e invalidação por evento de mudança |
| R1 — mutação operacional | criar venda, check-in, registrar pagamento manual | Sessão, vínculo, concessão e escopo lidos **sem cache** dentro da transação do comando |
| R2 — sensível | confirmar/estornar pagamento, exportar, dados clínicos, aprovar, alterar papéis, ver caixa/margem | Tudo do R1 + MFA (AAL2) + alçada + segregação de funções (CTL-03, AC31), **revalidados no instante da execução**. O mesmo vale para **replay idempotente** de resposta sensível [AUD §12.2], **jobs da outbox** que executam em nome de alguém e **comandos offline sincronizados**: se o ator perdeu a autorização, o comando vai para revisão e não é executado [AUD §17.3] |

  - **Sessões:** a API valida a assinatura do token **e** a existência e o estado da sessão persistida, correlacionando o identificador de sessão do token [AUD §17.3, cita a documentação do Supabase]. Desligamento (ACL-05): o vínculo fica inativo e as sessões são revogadas na hora. Downloads e links assinados são revalidados na emissão, com expiração curta.
- **Decisão proposta — banco e RLS.**

| Papel | Uso | Restrições |
|---|---|---|
| `olhai_migrator` | Migrations no CI e nos ambientes | Dono dos objetos. Nunca usado pela API nem pelo worker |
| `olhai_app` | API (caminho de requisição) | **Sem `BYPASSRLS`, não é dono de tabela**, DML mínimo por tabela, sem UPDATE/DELETE em tabelas append-only |
| `olhai_worker` | Worker de outbox e inbox | Mesmas restrições. Executa em nome do ator original ou de um ator de sistema com permissões explícitas |
| `service_role` (Supabase) | Operação administrativa excepcional | **Fora do caminho de requisição**, nunca no cliente, uso auditado |

  - `ENABLE` + `FORCE ROW LEVEL SECURITY` em todas as tabelas de domínio, com política padrão negando tudo.
  - Contexto por `SET LOCAL app.actor_id / app.legal_entity_id / app.scope_set` **dentro da transação**. Sem contexto, as políticas negam.
  - Os schemas de domínio não ficam expostos à Data API nem ao Realtime. Os papéis `anon` e `authenticated` não têm grants neles.
- **Testes obrigatórios.**
  - CI falha se `olhai_app` ou `olhai_worker` tiver `rolbypassrls` ou for dono de tabela.
  - Teste de **pool**: duas transações seguidas na mesma conexão com atores diferentes não herdam contexto.
  - pgTAP de vazamento por tabela.
  - Negativos de API (AC47, AC49, AC33) e revogação (AC27).
- **Alternativas.**
  - RLS como única barreira: lógica crítica espalhada.
  - Só API: sem defesa em profundidade.
  - Janela fixa de revogação: rejeitada pela correção 5.
- **Custos e riscos.** Uma leitura extra de sessão e vínculo por requisição, aceitável no volume previsto [INF]. O risco de latência é mitigado por índices e por cache só no R0.

### ADR-0006 (rev.) — Idempotência e identidade de efeitos econômicos

Três níveis [AUD §12.1]. O detalhamento entre canais está na seção 7.

| Nível | Mecanismo |
|---|---|
| Comando | `idempotency_record` (`legal_entity_id`, operação, ator, chave, hash normalizado do corpo, estado `em_andamento/concluído/falha_final`, referência ao resultado, `expires_at`). Único por (entidade, operação, ator, chave). Mesma chave e mesmo hash → replay **com reautorização** (ADR-0005). Mesma chave e hash diferente → 409 `IDEMPOTENCY_KEY_REUSED`. Em andamento → 409 com `Retry-After`. O registro é gravado **na mesma transação** do efeito. A identidade canônica do registro (UUID gerado no cliente) é independente da chave e **não garante idempotência sozinha** [AUD §9.6] |
| Evento externo | Inbox `inbound_event`, único por (provedor, **ambiente**, **conta comercial/endpoint**, id do evento), com hash do payload. Assinatura verificada **antes** de persistir. Processamento assíncrono com máquina de estados monotônica: evento atrasado ou fora de ordem não regride estado e fica registrado (PGT-03, AC08) |
| Efeito de negócio | Chave natural única por efeito: lançamento de ledger por (fonte, id da fonte, tipo de lançamento); alocação por (pagamento, alvo, origem do comando); movimento de estoque por (fonte, id, linha); evento de custódia por (OS, ciclo, transição, origem); tarefa ativa por (regra, entidade, ciclo) (AC52); comissão por (alocação, versão da regra); mensagem externa por (template, entidade, ciclo). Outbox transacional + `processed_event` (consumidor, id do evento) |

### ADR-0003 (rev.) — Migrations, rollback e correção de dados

- Migrations SQL versionadas, revisadas e aplicadas em sequência (local → dev → staging → prod).
- **Evolução compatível** em cinco passos [AUD §13.1]: adicionar → implantar o código → migrar dados → validar → remover só com autorização.
- Três operações distintas, com procedimentos próprios:
  - **rollback de aplicação**: volta a versão do software;
  - **correção de dados**: lançamento compensatório auditado;
  - **recuperação de desastre**: ADR-0017.
- Uma falha da aplicação **não** justifica restaurar o banco e perder vendas posteriores.
- Toda migration descreve rollback ou *forward-fix*. Migration destrutiva exige autorização do PO, backup verificado e plano de recuperação (C §08).
- O CI aplica as migrations em banco efêmero e roda os testes de invariantes.

### ADR-0018 — Estoque: disponibilidade, custódia e propriedade

- **Contexto** (B l. 168, 175–178, 192; [AUD §10.2, §10.3]):
  - a reserva reduz a disponibilidade;
  - a venda baixa a peça do estoque do evento [D];
  - o despacho muda a custódia;
  - unidades serializadas e fungíveis se comportam de formas diferentes.
- **Decisão proposta.**
  - Três dimensões independentes: **disponibilidade comercial**, **localização e custódia** e **propriedade econômica**.
  - `stock_movement`: ledger append-only, com chave única de origem. `stock_balance` (SKU, local, proprietário) é uma projeção atualizada na mesma transação (`on_hand`, `reserved`, `in_transit`, `blocked`), com `CHECK` de não negatividade e atualização condicional atômica.
  - **Unidade serializada** (armação rastreável): `stock_unit` com estado comercial (`disponível`, `reservada`, `vendida`, `bloqueada`). A reserva ativa é exclusiva, por **índice único parcial** em (`stock_unit_id`) onde ativa.
  - **Item fungível:** várias reservas simultâneas são permitidas enquanto houver saldo, verificado atomicamente. **Não há restrição única por SKU-local** [AUD §10.2].
  - **No fechamento da venda:**
    - a unidade serializada vira `vendida` (baixa comercial no evento de origem, [D]) e é vinculada ao par/OS;
    - a localização e a custódia continuam no evento até o despacho, que é registrado como `custody_event` da OS, **sem nova redução de estoque**;
    - a contagem de fechamento mostra separadamente as disponíveis e as vendidas ainda sob custódia no evento (Ajuste 09);
    - o item fungível entregue ao cliente sai do `on_hand` no ato.
  - **Transferência com aceite parcial:** saem 30, chegam 28; 28 ficam disponíveis e 2 viram pendência (cap. 10 [D]).
  - **Propriedade ≠ custódia:** a consignação (P2) muda o custodiante, não o proprietário (CSG-01, AC61).
  - **Reserva em rascunho/orçamento:** política do PO (Q4). **Offline:** nenhuma reserva é confirmada sem conexão. Rascunhos revalidam ao sincronizar; havendo conflito, revisão explícita (AC29).
- **Testes:** AC04 (última unidade); duas unidades diferentes do mesmo SKU; reenvio sem efeito; reserva expirada com pagamento tardio (exceção); transferência 30/28; AC64 na Fatia 02.

### ADR-0009 (antecipada) — Operação manual, offline e sincronização

- **Etapas com critérios próprios** (correção do recorte offline):

| Etapa | Escopo | Critérios |
|---|---|---|
| M0 — Manual (fase inicial [D]) | Anotação em campo + lançamento posterior por pessoa autorizada | AC43; procedimento homologado (Q3, AUD-07) |
| M1 — Online com reenvio seguro | App conectado; falhas de rede tratadas por idempotência | Nenhum “sucesso” sem confirmação do servidor (TEC-03); reenvio sem duplicidade |
| M2 — Rascunho local e fila | Dados mínimos autorizados, fila de comandos com IDs estáveis, sincronização por **replay de comandos** | AC09, AC29; política por operação [AUD §18.2]; testes em dispositivos reais [AUD §18.3] |

- **Identidade compartilhada entre as etapas.** Todo registro carrega:
  - `origin_channel` (`app_online`, `app_offline_sync`, `lancamento_posterior`, `integracao`, `importacao`);
  - `origin_ref`, a referência anotada em campo (talão, OS manual), **única por (entidade, evento, tipo de origem)**;
  - `device_command_id`;
  - `occurred_at` (fuso do evento), `recorded_at`, `recorded_by` e `verified_by` (gerente que conferiu).
- **Política offline:** a tabela da [AUD §18.2] é adotada como proposta. Pix, crédito, estorno e ajuste de estoque ficam bloqueados offline. Não há cache clínico local. Na sincronização, autorização e estado são revalidados.
- **Limites da PWA** [AUD §18.3]: armazenamento sujeito a remoção e sincronização em segundo plano limitada. O piloto testa a matriz de dispositivos da equipe. **Reconsiderar aplicativo nativo** se a PWA não demonstrar as garantias exigidas.
- **Alternativa rejeitada agora:** banco local-first/CRDT, por complexidade sem evidência de necessidade.

### ADR-0019 — Modelo financeiro, ledger e conciliação

Detalhado aqui e nas seções 5.2 e 7.

- **Conceitos e entidades distintos** (correção 3):

| Conceito | Entidade | Significado | Estados (resumo) |
|---|---|---|---|
| Condição acordada | `payment_agreement` → `receivable` | O que foi pactuado na venda (entrada opcional, saldo na entrega, 100% boleto, crédito parceiro) (PGT-05, AC41) | vigente → quitado / renegociado (nova versão) |
| Intenção / tentativa | `payment_intent`, `payment_attempt` | Cobrança iniciada (Pix gerado, link, boleto, pedido à financeira) | criada → aguardando → expirada / cancelada / convertida |
| **Confirmação operacional** | `operational_confirmation` | Atestado de quem viu a aprovação: via da maquininha, comprovante, contagem de espécie. **Não é dinheiro liquidado** | registrada → aceita / contestada |
| **Pagamento** | `payment` | Fato econômico canônico: o cliente pagou X por meio Y | pendente → confirmado → (revertido parcial / total) |
| Observação | `payment_observation` | Cada fonte que informa o pagamento: manual, offline, webhook, extrato (seção 7) | vinculada / candidata / rejeitada |
| **Alocação** | `payment_allocation` | Quanto de um pagamento quita qual venda/título | efetiva → revertida (parcial/total) |
| Transação do provedor | `provider_transaction` | Registro no adquirente/financeira, com identidade qualificada | autorizada → capturada → cancelada / contestada |
| **Liquidação** | `settlement`, `settlement_item` | Quando e quanto o provedor credita (bruto, taxa, líquido, antecipação) | prevista → liquidada → conciliada / divergente |
| **Repasse** | `payout` | Transferência efetiva de recursos: provedor/financeira → conta Olhaí!, ou Olhaí! → parceiro (EVT-05) | previsto → executado → conciliado |
| **Conciliação** | `reconciliation_match` | Correspondência nos 3 níveis (pedido × transação; transação × liquidação; liquidação × extrato), com correspondência **parcial** e diferença classificada | aberta → conciliada / com diferença tratada |
| **Estorno** | `refund` | Devolução parcial ou total ao cliente, por alçada (PGT-04, AC12) | solicitado → aprovado → executado → conciliado |
| **Chargeback** | `chargeback` | Contestação iniciada pelo portador ou emissor | aberto → em disputa → perdido / revertido |

- **Separação obrigatória:** crédito aprovado ≠ confirmação ≠ liquidação ≠ repasse ≠ conciliação (PGT-04). A sequência do cap. 19 (iniciado → … → conciliado) é mantida como **resumo de interface**, derivado das entidades acima [AUD §11.1].
- **Política de confirmação por meio** (proposta; quem confirma é a Q2):

| Meio | Pagamento passa a `confirmado` quando | Fonte |
|---|---|---|
| Dinheiro | Registrado e conferido no caixa do evento (confirmação operacional); divergência no fechamento vira ocorrência | Cap. 09 [D] |
| Cartão na maquininha | Confirmação operacional com via ou comprovante anexado (+ NSU/StoneID quando houver). Liquidação e repasse seguem em separado | Cap. 08 [D], Ajuste 07 |
| Pix | Crédito verificado em fonte confiável (extrato ou provedor). **Captura de tela não confirma** | PGT-03 |
| Boleto | Compensação informada pelo provedor ou banco | PGT-01/03 |
| Crédito de financeira | Retorno de contratação confirmado pela financeira (aprovação ≠ repasse) | PGT-02, AC21 |

- **Fórmula do saldo do cliente** (por venda):

```
valor_devido     = total_fechado − Σ cancelamentos/abatimentos comerciais aprovados (sale_amendment)
valor_quitado    = Σ alocações efetivas de pagamentos confirmados
                   − Σ reversões de alocação (estorno, chargeback perdido, pagamento revertido)
saldo_cliente    = valor_devido − valor_quitado
```

- **Leitura da fórmula:**
  - Pagamentos pendentes **não** reduzem o saldo. Aparecem como “em conferência” (VND-03, AC21).
  - `saldo_cliente < 0` nunca é aceito silenciosamente: o excedente vira **crédito do cliente** ou estorno devido, conforme política (Q8).
  - O saldo do cliente é independente de repasse pendente e de conciliação [AUD §11.3].
- **Ledger:** partidas dobradas operacional, append-only, com Σ débitos = Σ créditos por `ledger_transaction` (verificado em constraint diferida). Correções só por reversão rastreável. Lançamento idempotente por (fonte, id, tipo) [AUD §11.4].
  - Nesta fase, o plano de contas é **gerencial e operacional**, de controle. Mapeamento contábil e DRE ficam com o contador (H10, FIN-05).
  - Contas mínimas propostas: `clientes_a_receber`, `contrapartida_vendas` (gerencial), `caixa_especie_evento`, `pix_e_boleto_banco`, `adquirente_a_receber`, `financeira_a_receber`, `banco_conta`, `taxas_meios_pagamento`, `estornos_a_devolver`, `chargeback_em_disputa`, `credito_cliente`.
- **Exemplo de referência** [AUD §11.3]: venda de R$ 700, Pix de R$ 200, cartão de R$ 500 na retirada, taxa ilustrativa de R$ 15.

| # | Fato | Débito | Crédito |
|---|---|---|---|
| 1 | Venda fechada | `clientes_a_receber` 700 | `contrapartida_vendas` 700 |
| 2 | Pix 200 confirmado | `banco_conta` 200 | `clientes_a_receber` 200 |
| 3 | Cartão 500 confirmado na retirada | `adquirente_a_receber` 500 | `clientes_a_receber` 500 |
| 4 | Liquidação do cartão | `banco_conta` 485 + `taxas_meios_pagamento` 15 | `adquirente_a_receber` 500 |
| Resultado | Saldo do cliente 0; repasse 0 pendente após #4; banco 685 | Σ D = Σ C em cada transação | — |

  Entre #3 e #4, o cliente está **quitado** e o repasse **pendente**, como na [AUD §11.3].
- **Comissão** (F03): base em alocações efetivas de pagamentos confirmados e elegíveis. Lançamento único por (alocação, versão da regra). Reversão segue a regra versionada (AC28, AC42). Os pontos abertos da [AUD §11.6] ficam no registro H02/RH-04.
- **Alternativas.**
  - (a) Status único de pagamento: insuficiente [AUD §11.1].
  - (b) Movimentos de caixa só com entrada simples: não representa trânsito, taxa e repasse.
  - (c) **Partidas dobradas operacional enxuta**: proposta.
  - (d) Contabilidade geral completa: prematura.
- **Riscos.** Confundir ledger gerencial com contabilidade oficial. Mitigação: nomenclatura “gerencial” e validação do contador antes de qualquer DRE oficial.

### ADR-0011 (rev.) — Adaptadores, webhooks, filas e indisponibilidade

- **Portas internas por domínio:** `PaymentProvider`, `MessagingChannel`, `VoiceAgent`, `FiscalIssuer`, `LabPortal`. **Nenhum endpoint de fornecedor é presumido**: as operações dos adaptadores só são escritas a partir de documentação oficial e sandbox (C §09, TEC-06).
- **Fluxo do webhook** [AUD §15.1]: recepção → autenticidade → registro durável → deduplicação → processamento assíncrono → validação do estado de negócio → atualização transacional → auditoria e conciliação.
- **Retentativas** [AUD §15.2]: espera progressiva com variação aleatória e limite; a janela do fornecedor é respeitada.
  - Credencial inválida interrompe e alerta.
  - **Resultado desconhecido → consultar e reconciliar antes de nova cobrança.**
  - Fila de exceções, com reprocessamento manual auditado.
- **Identidade:** sandbox e produção, e contas comerciais distintas, nunca colidem (INV-F08).

### ADR-0017 — Backup integrado, continuidade e saída de fornecedor

- **Banco:** backups do provedor + PITR quando contratado (o custo depende de aprovação do PO) + dump lógico cifrado em armazenamento sob titularidade Olhaí! (TEC-07).
- **Arquivos privados:** os backups do banco **não incluem os objetos do Storage**, só os metadados [AUD §13.2, cita a documentação do Supabase]. Por isso:
  - réplica independente dos buckets privados, com versionamento;
  - `attachment` no banco com `sha256`, tamanho, tipo, bucket, caminho e `legal_entity_id`;
  - job de inventário que compara banco e objetos;
  - comprovantes e evidências são *write-once*.
- **Restauração** (runbook):
  1. ambiente isolado;
  2. **workers, outbox e envios externos suspensos** por padrão no ambiente restaurado;
  3. verificação de invariantes (Σ do ledger, ledger de estoque = projeção, amostra de hashes de anexos, contagens);
  4. **reconciliação de pagamentos e mensagens** antes de reativar, para não repetir cobranças nem disparos;
  5. medição do RPO/RTO obtido.
  - Frequência: trimestral e após mudança estrutural [AUD §13.3].
- **Saída de fornecedor:** SQL padrão, migrations próprias, cópia de objetos por API compatível e exportação de identidades, para uma eventual migração a Postgres gerenciado em outro provedor (opção E de F).

### ADR-0010 — Ferramentas de IA (posterior)

- A IA usa só as operações autorizadas da API, com a identidade do solicitante.
- Níveis de autonomia [AUD §19.2]. Aprovação crítica vinculada a operação, valor, destinatário, versão do registro e prazo; qualquer mudança exige nova aprovação.
- Documentos e mensagens são entradas não confiáveis.
- Na fundação: `ai_action` no modelo de auditoria e nenhuma credencial privilegiada. A ordem de evolução segue a [AUD §19.3].

### Ajustes às ADRs mantidas de F

- **ADR-0002 (Supabase):** aprovação condicionada a AUD-05, AUD-06, TEC-07 (titularidade), região, DPA, custos e plano de saída.
- **ADR-0007 (HTTP):** seção 8 desta missão.
- **ADR-0008 (tokens):** AUD-16.
- **ADR-0012 (ambientes/segredos):** agentes de desenvolvimento **sem credenciais de produção** [AUD §5.5].
- **ADR-0013 (clínico):** ADC-01.

---

## 4. ERD conceitual revisado

Os diagramas são conceituais. Nomes físicos, tipos e índices serão definidos em `docs/architecture/ERD.md` e nas migrations, depois da homologação. Toda entidade operacional tem `legal_entity_id`, `created_at/by`, `updated_at/by`, `version` e trilha em `audit_event`. Valores em centavos (`bigint`) com moeda; horários em `timestamptz` UTC.

### 4.1 Organização, identidade e escopos

```mermaid
erDiagram
    LEGAL_ENTITY ||--o{ SCOPE_NODE : "contém"
    SCOPE_NODE ||--o{ SCOPE_RELATION : "origem"
    SCOPE_NODE ||--o{ SCOPE_RELATION : "destino"
    UNIT ||--|| SCOPE_NODE : "representa"
    TEAM ||--|| SCOPE_NODE : "representa"
    CITY ||--|| SCOPE_NODE : "representa"
    EVENT ||--|| SCOPE_NODE : "representa"
    POINT ||--|| SCOPE_NODE : "representa"
    LAB ||--|| SCOPE_NODE : "representa"
    REPRESENTATIVE ||--|| SCOPE_NODE : "representa"
    EVENT ||--|{ EVENT_SHIFT : "turnos com capacidade"
    USER_ACCOUNT ||--o{ MEMBERSHIP : "vínculos"
    LEGAL_ENTITY ||--o{ MEMBERSHIP : "vincula"
    USER_ACCOUNT ||--o{ AUTH_SESSION : "sessões revogáveis"
    MEMBERSHIP ||--o{ ROLE_GRANT : "concessões com vigência"
    ROLE ||--o{ ROLE_GRANT : "papel"
    SCOPE_NODE ||--o{ ROLE_GRANT : "nó âncora + alcance"
    ROLE ||--o{ ROLE_PERMISSION : "agrega"
    PERMISSION ||--o{ ROLE_PERMISSION : "ação e classe de campo"
    USER_ACCOUNT ||--o{ RECORD_ASSIGNMENT : "atribuições"
    SCOPE_NODE ||--o{ RECORD_ASSIGNMENT : "atribuições a nó"
```

### 4.2 Núcleo comercial

```mermaid
erDiagram
    CUSTOMER ||--o{ CUSTOMER_CONTACT : "contatos (sem unicidade forçada)"
    CUSTOMER ||--o{ LEAD : "origem preservada"
    CUSTOMER ||--o{ DUPLICATE_REVIEW : "suspeitas de duplicidade"
    CUSTOMER ||--o{ APPOINTMENT : "agenda"
    EVENT_SHIFT ||--o{ APPOINTMENT : "ocupa vaga"
    APPOINTMENT ||--o| ATTENDANCE : "Chegou (idempotente)"
    CUSTOMER ||--o{ SALE : "compra"
    EVENT ||--o{ SALE : "evento de origem"
    SALE ||--|{ SALE_ITEM : "componentes comerciais"
    SALE ||--o{ OPTICAL_PAIR : "pares físicos"
    OPTICAL_PAIR ||--|{ SALE_ITEM : "componentes do par (qtd 1)"
    SALE_ITEM }o--|| PRICE_VERSION : "preço e custo congelados"
    OPTICAL_PAIR ||--o| WORK_ORDER : "OS só se sob encomenda"
    WORK_ORDER ||--|{ PRODUCTION_CYCLE : "ciclo 1 + refações"
    WORK_ORDER ||--|| QR_REFERENCE : "referência opaca"
    OPTICAL_PAIR }o--o| PHYSICAL_TAG : "vínculo ativo único"
    OPTICAL_PAIR }o--o| OPTICAL_SPEC_REF : "ref. opaca ao domínio clínico"
    SALE ||--o{ SALE_AMENDMENT : "cancelamentos e ajustes"
    SALE ||--|| PAYMENT_AGREEMENT : "condição acordada"
```

### 4.3 Financeiro e ledger

```mermaid
erDiagram
    PAYMENT_AGREEMENT ||--o{ RECEIVABLE : "títulos"
    PAYMENT_AGREEMENT ||--o{ PAYMENT_INTENT : "cobranças"
    PAYMENT_INTENT ||--o{ PAYMENT_ATTEMPT : "tentativas"
    PAYMENT ||--o{ PAYMENT_OBSERVATION : "fontes: manual, offline, webhook, extrato"
    PAYMENT ||--o{ OPERATIONAL_CONFIRMATION : "atestado operacional"
    PAYMENT ||--o{ PAYMENT_ALLOCATION : "aloca"
    SALE ||--o{ PAYMENT_ALLOCATION : "recebe"
    RECEIVABLE ||--o{ PAYMENT_ALLOCATION : "quita"
    PAYMENT_ALLOCATION ||--o{ ALLOCATION_REVERSAL : "reversões"
    PAYMENT }o--o| PROVIDER_TRANSACTION : "identidade qualificada"
    PROVIDER_TRANSACTION ||--o{ SETTLEMENT_ITEM : "liquidada em"
    SETTLEMENT ||--|{ SETTLEMENT_ITEM : "lote"
    SETTLEMENT ||--o{ PAYOUT : "repasse"
    PAYOUT ||--o{ RECONCILIATION_MATCH : "conciliado com"
    BANK_STATEMENT_LINE ||--o{ RECONCILIATION_MATCH : "linha do extrato"
    PAYMENT ||--o{ REFUND : "estornos"
    PAYMENT ||--o{ CHARGEBACK : "contestações"
    PAYMENT_OBSERVATION ||--o{ MATCH_CANDIDATE : "chave fraca vai a revisão"
    LEDGER_TRANSACTION ||--|{ LEDGER_ENTRY : "partidas (soma zero)"
    LEDGER_ACCOUNT ||--o{ LEDGER_ENTRY : "conta"
```

### 4.4 Estoque e custódia

```mermaid
erDiagram
    SKU ||--o{ STOCK_UNIT : "unidades serializadas"
    SKU ||--o{ STOCK_BALANCE : "saldo por local e proprietário"
    STOCK_LOCATION ||--o{ STOCK_BALANCE : "local"
    STOCK_BALANCE ||--o{ STOCK_MOVEMENT : "ledger append-only"
    STOCK_UNIT ||--o{ STOCK_RESERVATION : "reserva ativa exclusiva"
    STOCK_BALANCE ||--o{ STOCK_RESERVATION : "reserva fungível por saldo"
    SALE_ITEM ||--o| STOCK_UNIT : "armação vendida"
    WORK_ORDER ||--o{ CUSTODY_EVENT : "custódia física"
    STOCK_TRANSFER ||--|{ TRANSFER_LINE : "enviado x aceito"
    STOCK_LOCATION ||--o{ STOCK_TRANSFER : "origem e destino"
```

### 4.5 Plataforma (transversal)

| Entidade | Finalidade | Unicidade e regras |
|---|---|---|
| `idempotency_record` | Replay de comandos | (entidade, operação, ator, chave); hash; estado; expiração |
| `inbound_event` | Inbox de eventos externos | (provedor, ambiente, conta/endpoint, id do evento) |
| `outbox_event` | Efeitos assíncronos | `dedupe_key` única; gravado na transação do fato |
| `processed_event` | Idempotência do consumidor | (consumidor, id do evento) |
| `audit_event` | Trilha de auditoria (CTL-04) | Append-only por privilégio (ADC-02); correlação |
| `attachment` | Metadados de arquivos privados | `sha256`, bucket, caminho, entidade; *write-once* para evidências |
| `sync_submission` | Lote de comandos sincronizados (M2) | `device_command_id` único; resultado por comando |
| `approval` | Alçadas e segregação (CTL-03) | Vinculada a operação, valor, versão e prazo |

---

## 5. Invariantes

**Mecanismos de garantia:** **DB** = constraint, índice ou privilégio no banco; **TX** = transação do comando; **DOM** = regra de domínio testada; **TST** = verificação periódica ou teste.

### 5.1 Comerciais

| ID | Invariante | Garantia | Ref. |
|---|---|---|---|
| INV-C01 | Todo componente de par pertence a exatamente um par e tem quantidade 1 | DB (FK + CHECK) | VND-02, AC03 |
| INV-C02 | Par sob encomenda tem exatamente uma OS ativa; pronto/solar não tem OS | DB (único parcial) + DOM | VND-04, AC03, AC60 |
| INV-C03 | OS nunca é excluída; cancelamento é estado com motivo | DB (sem DELETE) + DOM | VND-05 |
| INV-C04 | Refação = novo ciclo na mesma OS; não cria venda nem receita | DOM + TST | QLD-02, AC57 |
| INV-C05 | Venda fechada é imutável; alteração só por `sale_amendment` aprovado | DB (gatilho de imutabilidade) + DOM | VND-05, CTL-03 |
| INV-C06 | Totais da venda recalculados no servidor a partir dos itens; nunca confiar no total do cliente | TX | TEC-05 |
| INV-C07 | `price_version` vigente na data do fechamento; fora da vigência → bloqueio/revisão | TX | AC59 |
| INV-C08 | Presença única por agendamento; check-in repetido não cria nova presença | DB (único) | COM-05, AC38 |
| INV-C09 | Agendamentos confirmados ≤ capacidade do turno, salvo encaixe autorizado registrado | TX (atualização condicional) | COM-05, AC20 |
| INV-C10 | Venda, OS e QR pertencem à mesma entidade jurídica do cliente e do evento | DB (FKs compostas) | FRQ-01, AC69 |
| INV-C11 | QR é referência aleatória, não enumerável, sem dados pessoais; não serve de credencial | DOM + TST | cap. 11, AC26 |
| INV-C12 | Conversão conta por cliente; pares e pedidos têm contagens próprias | DOM (projeção) | cap. 05, cap. 06 |

### 5.2 Financeiras

| ID | Invariante | Garantia | Ref. |
|---|---|---|---|
| INV-F01 | Valores em centavos inteiros com moeda; rateios somam exatamente o total | DB + DOM | cap. 19, FIN-04 |
| INV-F02 | Σ débitos = Σ créditos em cada `ledger_transaction` | DB (constraint diferida) | TEC-05 |
| INV-F03 | Σ alocações efetivas líquidas de um pagamento ≤ valor confirmado do pagamento | TX (lock no pagamento) | AC22 |
| INV-F04 | `saldo_cliente` da fórmula da ADR-0019 ≥ 0; excedente vira crédito ou estorno devido, nunca negativo silencioso | TX + DOM | AC02, AC22 |
| INV-F05 | Pagamento pendente não reduz saldo; só confirmado | DOM | VND-03, AC21 |
| INV-F06 | Ledger, alocações e reversões são append-only; correção só por reversão | DB (privilégios) | CTL-04 |
| INV-F07 | Um único pagamento canônico por fato econômico; observações duplicadas não criam pagamento | DB (chaves fortes) + DOM (fila de revisão) | AUD-03, AC08, AC43 |
| INV-F08 | `provider_transaction` única por (provedor, ambiente, conta comercial, id externo); `inbound_event` idem com id do evento | DB (único) | PGT-03, AC08 |
| INV-F09 | Extrato não cria pagamento; concilia liquidação ou repasse | DOM | FIN-03 |
| INV-F10 | Crédito aprovado ≠ confirmação ≠ liquidação ≠ repasse ≠ conciliação: estados em entidades distintas | DB (modelo) | PGT-04 |
| INV-F11 | Lançamento de ledger idempotente por (fonte, id, tipo) | DB (único) | TEC-02 |
| INV-F12 | Comissão no máximo uma vez por (alocação, versão da regra) | DB (único) | RH-04, AC42 |
| INV-F13 | Estorno e ajuste exigem aprovação com alçada; solicitante ≠ aprovador quando exigido | DOM + DB (CHECK) | CTL-03, AC12, AC31 |

### 5.3 Operacionais e de plataforma

| ID | Invariante | Garantia | Ref. |
|---|---|---|---|
| INV-O01 | Unidade serializada tem no máximo uma reserva ativa | DB (único parcial) | EST-02, AC04 |
| INV-O02 | Saldo disponível fungível nunca negativo; verificação atômica | DB (CHECK) + TX (atualização condicional) | EST-02, AC04 |
| INV-O03 | Saldo = projeção exata do ledger de movimentos | TST (verificação periódica e no ensaio de restauração) | EST-03 |
| INV-O04 | Baixa comercial e custódia física não reduzem estoque duas vezes | DOM + TST | cap. 10 [D] |
| INV-O05 | Aceite de transferência só do recebido; diferença vira pendência | DOM | cap. 10 [D], AC46 |
| INV-O06 | Transição de OS validada no servidor (estado, papel, custódia, `version`) | DOM + `If-Match` | AC54, AC55 |
| INV-O07 | `physical_tag` vinculada a no máximo um item ativo | DB (único parcial) | AC45 |
| INV-O08 | `occurred_at` ≠ `recorded_at`; autor do lançamento e conferente registrados | DB (NOT NULL) | TEC-03, AC43 |
| INV-O09 | `origin_ref` único por (entidade, evento, tipo de origem) | DB (único) | AC43 |
| INV-P01 | Toda mutação gera `audit_event` na mesma transação | TX + TST | CTL-04 |
| INV-P02 | Nenhum papel da API ou do worker tem `BYPASSRLS` nem é dono de tabela | TST (CI) | AUD-05 |
| INV-P03 | Sem contexto de transação, a RLS nega | DB (políticas) + TST (pool) | ACL-03 |
| INV-P04 | Outbox gravada na mesma transação do fato; consumidores idempotentes | TX + DB | TEC-02 |
| INV-P05 | Arquivo de evidência é *write-once*; hash conferível | DB + TST (inventário) | AUD-06 |
| INV-P06 | Dados clínicos fora de logs, dashboards, busca irrestrita e QR | DOM + TST | FOP-02, CFG-04 |

---

## 6. Sequência transacional da primeira venda

**Cenário de referência:**
- João, cliente já cadastrado, fez check-in no turno da manhã do evento E.
- Compra dois óculos sob encomenda (Par 1 e Par 2): total R$ 700.
- Acordo: entrada Pix de R$ 200 e saldo de R$ 500 na retirada.
- Dados sintéticos.

```mermaid
sequenceDiagram
    autonumber
    participant V as App do vendedor
    participant API as API (PDP + comandos)
    participant DB as PostgreSQL
    participant W as Worker (outbox)
    V->>API: POST /api/v1/sales (sale_id gerado no cliente, Idempotency-Key)
    API->>DB: verificar sessão persistida e vínculo vigente
    API->>API: autorizar sale:create (R1) no escopo do evento + alçada de desconto
    API->>DB: BEGIN + SET LOCAL contexto (ator, entidade, escopos)
    API->>DB: inserir idempotency_record (em andamento) ou devolver replay/409
    API->>DB: validar evento aberto, cliente na entidade, price_version vigente
    API->>DB: recalcular totais no servidor
    API->>DB: travar saldos e unidades (ordem determinística), baixar armações
    API->>DB: inserir sale, sale_items, optical_pairs (2)
    API->>DB: inserir work_orders (2), QR opacos, production_cycle 1, custódia inicial
    API->>DB: inserir payment_agreement + receivables (200 entrada, 500 na retirada)
    API->>DB: inserir payment Pix 200 (pendente) + observação manual + evidência
    API->>DB: ledger: D clientes_a_receber 700 / C contrapartida_vendas 700
    API->>DB: audit_event (todas as mutações) + outbox_event (sale.closed, work_order.created x2)
    API->>DB: idempotency_record concluído com referência ao resultado
    API->>DB: COMMIT
    API-->>V: 201 venda (700 / quitado 0 / em conferência 200 / saldo 700), 2 OS, QR
    W->>DB: consumir outbox (projeções do painel; nada externo na 01-A)
    Note over API,DB: Depois, o perfil autorizado confirma o Pix (R2) - payment confirmado, alocação 200, ledger D banco_conta 200 / C clientes_a_receber 200, saldo 500 (AC02)
```

### 6.1 Fora da transação

| Etapa | Momento |
|---|---|
| Confirmação do Pix | Comando separado (`POST /api/v1/payments/{id}/confirm`, R2, `If-Match`) |
| Cobrança pelo provedor | 01-B: intenção registrada na transação; chamada externa pelo worker; resultado pelo webhook (inbox) |
| Comprovante ao cliente, WhatsApp | Após a homologação das integrações, nunca dentro da transação |
| Painel do evento | Projeção atualizada pela outbox, com horário de corte exibido (DSH-02, AC18) |

### 6.2 Cenários de falha

| Situação | Resultado esperado |
|---|---|
| Rede cai após o COMMIT e o app reenvia com a mesma chave | Replay da resposta (com reautorização); nenhum efeito adicional (AC43, M1) |
| Reenvio com a mesma chave e corpo diferente | 409 `IDEMPOTENCY_KEY_REUSED`; nada gravado |
| Dois vendedores disputam a última armação serializada | Um commit; o outro recebe 409 `STOCK_UNIT_UNAVAILABLE` e o app oferece alternativa (AC04) |
| Deadlock ou `lock_timeout` | Rollback completo; retentativa automática com a mesma chave |
| `price_version` expirou entre a seleção e o fechamento | 422 `PRICE_VERSION_EXPIRED`; nova cotação (AC59) |
| Evento já encerrado | 409 `EVENT_NOT_OPEN` |
| Vendedor desligado entre o rascunho e o fechamento | 401/403; nada gravado (AC27) |
| Falha ao gravar a auditoria | Rollback de toda a venda: não existe venda sem auditoria |
| Upload do comprovante falhou | Venda fechada com pagamento `pendente` sem evidência; pendência visível (sem falso sucesso) |
| Cliente suspeito de duplicidade no cadastro | O fechamento usa o cadastro escolhido; a suspeita segue em `duplicate_review`, sem fusão automática |

---

## 7. Deduplicação de efeitos econômicos entre canais

**Problema** [AUD §12.1]: o mesmo pagamento econômico pode chegar por até sete caminhos, cada um com identificador técnico próprio.

**Decisão proposta:** existe um **pagamento canônico**. Cada caminho produz uma **observação** (`payment_observation`) que se **vincula** ao pagamento existente ou, quando a identidade não é provada, vira **candidata em fila de revisão**. O ledger, as alocações e a comissão partem só do pagamento canônico.

### 7.1 Chaves por fonte

| Fonte | Chave forte (vincula automaticamente) | Chaves de apoio (nunca vinculam sozinhas) |
|---|---|---|
| App online | `payment_id` gerado no cliente + `Idempotency-Key` | — |
| Sincronização offline (M2) | `device_command_id` + `payment_id` do rascunho | Evento, valor, horário local |
| Lançamento manual posterior | `origin_ref` anotado em campo (talão ou referência da venda/OS) + evento + meio | Valor, data da ocorrência, gerente que conferiu |
| Comprovante de maquininha | NSU/StoneID ou id da adquirente **qualificado por (provedor, ambiente, conta comercial, terminal)** | Valor, parcelas, horário, terminal, evento |
| Webhook do provedor | (provedor, ambiente, conta comercial, id da transação) — e (…, id do evento) para a inbox | Valor, horário |
| Importação de extrato / liquidação | (conta bancária, id da linha ou hash normalizado da linha) | Valor, data, descrição |

### 7.2 Regras de correspondência

1. Ao chegar uma observação, procura-se o pagamento canônico por **chave forte**.
   - Achou: vincula, sem novo pagamento nem novo efeito.
   - Encontrou conflito (mesma chave forte, valor diferente): gera ocorrência (CTL-02).
2. Sem chave forte, procura-se candidato por **chaves fracas**: mesma venda ou evento, mesmo valor, meio compatível, janela de tempo, mesmo terminal.
   - **Um ou mais candidatos:** a observação fica `candidata` em `match_candidate` e **não cria pagamento**. Um perfil autorizado decide vincular ou declarar fato novo, com justificativa e auditoria.
   - **Nenhum candidato:** cria pagamento novo, salvo para extrato (regra 4).
3. Valor, horário e terminal **nunca** provam identidade sozinhos quando há colisão [AUD §12.1].
4. **Extrato e liquidação nunca criam pagamento de cliente.** Eles conciliam `settlement`/`payout`. Uma linha sem correspondência vira pendência de conciliação (FIN-03, AC16).
5. Quando a chave forte chega depois (o webhook aparece após o lançamento manual), ela **qualifica** o pagamento existente, preenchendo `provider_transaction`, sem gerar efeito novo.
6. Todo reenvio, replay ou sincronização **revalida a autorização** do ator (ADR-0005, R2).

### 7.3 Cenário das 7 etapas [AUD §12.1] resolvido

| # | Evento | Efeito no modelo |
|---|---|---|
| 1 | Vendedor registra o cartão na maquininha; o app tenta enviar | Rascunho local com `payment_id` P e `device_command_id` D |
| 2 | Internet cai | Comando fica na fila (M2) ou não sai (M1) |
| 3 | Gerente envia o comprovante ao pós-venda | Fora do sistema; procedimento da Q3 |
| 4 | Pós-venda lança o pagamento manualmente | Observação manual com `origin_ref` R. Sem chave forte comum com P → busca candidato. Nada encontrado no servidor → **cria o pagamento canônico P′** (confirmação operacional anexada) |
| 5 | Webhook da adquirente chega | Inbox deduplica a entrega. A transação qualificada não casa por chave forte; NSU no comprovante de #4 → **vincula** a P′ e cria `provider_transaction`. Sem NSU → candidata a P′ em revisão. **Nenhum novo pagamento** |
| 6 | Financeiro importa o extrato | Linha concilia a **liquidação** do lote do adquirente; não toca pagamento de cliente |
| 7 | Dispositivo original sincroniza P | Busca por chave forte falha (P ≠ P′), mas P′ é candidato forte (mesma venda, valor, terminal, janela) → `match_candidate`; **P não é criado**. A revisão vincula D como observação de P′ |

**Resultado:** um pagamento, uma alocação, um lançamento de ledger e, depois, uma comissão. Esse cenário vira teste de integração obrigatório na 01-B, e as etapas 1, 4 e 7 (sem webhook) já na 01-A.

---

## 8. Plano de contratos OpenAPI da Fatia 01

### 8.1 Convenções

| Tema | Proposta |
|---|---|
| Formato | OpenAPI 3.1 em `docs/api/openapi.yaml`, prefixo `/api/v1` |
| Elementos por operação | Os 16 da [AUD §14.4]: `operationId` estável, método/caminho, autenticação, autorização (ação, escopo, campo, classe R0/R1/R2), entrada e limites, validações comerciais, sucesso, erros, idempotência, concorrência, efeitos transacionais, eventos gerados, auditoria, limites de consumo, exemplos **sintéticos** e ACs vinculados |
| Erros | `application/problem+json` (RFC 9457) com `code` estável, mensagem ao usuário e `correlation_id`; status conforme [AUD §14.5] (400, 401, 403, 404, 409, 412, 422, 429, 503) |
| Concorrência | `version` no recurso e `If-Match` nas transições (412 quando a pré-condição falha) |
| Idempotência | `Idempotency-Key` obrigatória em todo POST de comando; ADR-0006 |
| Paginação | Por cursor |
| Versionamento | Mudança aditiva fica na `v1`; mudança incompatível vai para nova versão com prazo de descontinuação; eventos internos e formatos de importação também versionados [AUD §14.7] |
| Tipos | Os tipos do frontend são **gerados do contrato**, sem interpretações paralelas |
| Mocks | A interface (00-C) usa mocks compatíveis com o contrato, rotulados (K §4) |

### 8.2 Operações candidatas

| # | `operationId` | Método e rota | Classe | Idempotência / concorrência | ACs |
|---|---|---|---|---|---|
| 1 | `getMe` | `GET /me` | R0 | — | AC27 |
| 2 | `listEvents` / `getEvent` | `GET /events`, `GET /events/{id}` | R0 | — | AC49 |
| 3 | `listEventShifts` | `GET /events/{id}/shifts` | R0 | — | AC20, AC38 |
| 4 | `searchCustomers` | `POST /customers/search` (termo no **corpo**) | R1 | — (leitura auditada) | AC01 (base) |
| 5 | `createCustomer` | `POST /customers` | R1 | Chave + `customer_id` do cliente; suspeita → `duplicate_review` | AC01 (base) |
| 6 | `createAppointment` | `POST /appointments` | R1 | Chave; capacidade atômica | AC20 |
| 7 | `checkInAppointment` | `POST /appointments/{id}/check-in` | R1 | Natural (presença única) | AC38 |
| 8 | `registerWalkIn` | `POST /events/{id}/walk-ins` | R1 | Chave; encaixe registrado | AC20 |
| 9 | `listEventCatalog` | `GET /events/{id}/catalog` | R0 | — | AC59 |
| 10 | `closeSale` | `POST /sales` | R1 (+ alçada de desconto) | Chave + `sale_id`; seção 6 | AC02, AC03, AC04, AC34, AC41, AC59 |
| 11 | `getSale` | `GET /sales/{id}` | R1 (campo financeiro por classe) | — | AC02 |
| 12 | `listEventSales` | `GET /events/{id}/sales` | R0/R1 | — | AC18 |
| 13 | `recordManualPayment` | `POST /sales/{id}/payments` | R1 | Chave + `payment_id` + `origin_ref`; seção 7 | AC02, AC41, AC43 |
| 14 | `confirmPayment` / `rejectPayment` | `POST /payments/{id}/confirm`, `…/reject` | **R2** | Chave + `If-Match` | AC02, AC21 |
| 15 | `listSalePayments` | `GET /sales/{id}/payments` | R1 (financeiro) | — | AC02 |
| 16 | `createAttachmentUpload` | `POST /attachments` (URL assinada curta) | R1 | Chave; `sha256` declarado | — |
| 17 | `getWorkOrder` | `GET /work-orders/{id}` | R1 (campos clínicos ausentes na 01-A) | — | AC03 |
| 18 | `resolveWorkOrderQr` | `POST /work-orders/resolve-qr` (referência no **corpo**) | R1 + limite de taxa | — | AC26 (base) |
| 19 | `getEventDashboard` | `GET /dashboard/event-summary?event_id=` | R0 | — | AC18, AC71 |
| 20 | `listAuditEvents` | `POST /audit-events/search` | **R2** | — | CTL-04 |
| 01-B | `receiveProviderWebhook` | `POST /webhooks/{provider}/{environment}` | Assinatura | Inbox (INV-F08) | AC08 |
| 01-B | `submitSyncBatch` | `POST /sync/submissions` | R1/R2 por comando | `device_command_id` | AC09, AC29 |
| 01-B | `resolveMatchCandidate` | `POST /payment-match-candidates/{id}/resolve` | **R2** | Chave + `If-Match` | AUD-03 |

**Notas:**
- As rotas de K §5 (`/events`, `/customers`, `/appointments`, `/sales`, `/work-orders/{id}`, `/sales/{id}/payments`, `/dashboard/summary`) continuam como referência.
- Há duas alterações com justificativa: busca de cliente e resolução de QR saem da URL (ADC-05), e o painel recebe o sufixo `event-summary`.
- **Fatia 02:** `POST /work-orders/{id}/transitions`.

### 8.3 Catálogo inicial de códigos de erro

`AUTH_SESSION_REVOKED`, `SCOPE_DENIED`, `FIELD_DENIED`, `MFA_REQUIRED`, `APPROVAL_REQUIRED`, `SEGREGATION_VIOLATION`, `IDEMPOTENCY_KEY_REUSED`, `IDEMPOTENCY_IN_PROGRESS`, `VERSION_CONFLICT`, `EVENT_NOT_OPEN`, `SHIFT_FULL`, `PRICE_VERSION_EXPIRED`, `STOCK_UNIT_UNAVAILABLE`, `STOCK_INSUFFICIENT`, `DUPLICATE_SUSPECTED`, `PAYMENT_MATCH_AMBIGUOUS`, `ALLOCATION_EXCEEDS_PAYMENT`, `RATE_LIMITED`, `PROVIDER_UNAVAILABLE`.

### 8.4 Dados sensíveis fora da URL [AUD §14.3]

- Telefone, CPF, nome buscado e referências de QR viajam no **corpo** de `POST`.
- Logs HTTP com redação de corpo e parâmetros.
- Links públicos de rastreio (POS-02) usam token **separado**, aleatório, revogável e expirável. O QR interno não serve de credencial.

### 8.5 Limites de consumo [AUD §14.6] — valores a calibrar no piloto

| Recurso | Controle proposto |
|---|---|
| Login e recuperação | Limites progressivos por conta e origem + alerta |
| Busca de clientes | Por usuário e janela; volume anômalo vira alerta à Controladoria |
| Resolução de QR | Por usuário e dispositivo |
| Uploads | Tamanho, tipo e frequência |
| Exportações (posterior) | Cota + R2 |
| Webhooks | Capacidade de recepção; fila protege o núcleo |
| WhatsApp, voz, IA, OCR (posterior) | Cotas **financeiras** por organização e dia, além de frequência |

### 8.6 Sequência de entrega do contrato

1. `v0.1` (rascunho): convenções, erros, `getMe` e as operações 2–9.
2. Revisão do Buddy (produto e UX) e do Codex (segurança e consistência).
3. Homologação do PO **por operação**.
4. `v0.2`: `closeSale`, pagamentos e OS.
5. Lint do contrato e testes de contrato no CI (00-B).

Nenhuma operação é implementada antes de homologada.

---

## 9. Matriz mínima candidata de permissões (Fatia 01-A)

> **Esta matriz não concede permissões.** Ela parte da matriz da [AUD §17.2], restrita às operações da 01-A, e precisa de homologação do PO (H17, Q9). Enquanto isso, vale **negar por padrão** e não há acesso amplo provisório (K §3).

**Legenda:**
- ✓ = permitido no escopo indicado;
- ✗ = negado;
- **A** = só dentro da alçada ou com aprovação;
- **P** = pendente de decisão do PO;
- escopos conforme a ADR-0014.

| Operação (classe) | Vendedor | Gerente itinerante | Pós-venda / recepção | Financeiro | Diretoria | Controladoria | Admin técnico |
|---|---|---|---|---|---|---|---|
| Ver eventos e turnos (R0) | ✓ eventos da equipe | ✓ eventos da equipe | ✓ evento atribuído | ✓ entidade | ✓ entidade | ✓ entidade | ✗ |
| Buscar cliente (R1) | ✓ contexto do atendimento | ✓ eventos da equipe | ✓ evento atribuído | ✓ necessidade financeira | P | ✓ investigação | ✗ |
| Ver CPF completo (R2, `pii_document`) | ✗ (mascarado) | P | ✗ (mascarado) | P | P | ✓ com motivo | ✗ |
| Cadastrar cliente (R1) | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Agendar / encaixe (R1) | ✗ | ✓ encaixe autorizado | ✓ | ✗ | ✗ | ✗ | ✗ |
| Check-in “Chegou” (R1) | ✗ | ✓ | ✓ evento próprio (B cap. 18) | ✗ | ✗ | ✗ | ✗ |
| Fechar venda (R1) | ✓ eventos da equipe | ✓ eventos da equipe | P (INC-11/Q) | ✗ | ✗ | ✗ | ✗ |
| Aplicar desconto (R1/R2) | A (Q6) | A | ✗ | ✗ | A | ✗ | ✗ |
| Registrar pagamento manual (R1) | ✓ na própria venda | ✓ eventos da equipe | ✓ saldo da venda atribuída | ✓ | ✗ | ✗ | ✗ |
| Confirmar Pix/boleto manual (R2) | ✗ | P (Q2) | ✗ | ✓ (proposta) | ✗ | ✗ | ✗ |
| Ver venda e saldo individual (R1) | ✓ própria | ✓ equipe | ✓ venda atribuída | ✓ | ✓ | ✓ | ✗ |
| Ver OS (R1) | ✓ própria venda | ✓ equipe | ✓ atribuída | ✓ (sem clínico) | ✓ (sem clínico) | ✓ | ✗ |
| Painel do evento (R0) | P (faturamento comercial, ACL-04/H16) | ✓ eventos da equipe | ✗ faturamento (AC44) | ✓ | ✓ consolidado | ✓ | ✗ |
| Caixa e conciliação (R2) | ✗ | ✓ fechamento do próprio evento | ✗ | ✓ | ✓ | ✓ | ✗ |
| Consultar auditoria (R2) | ✗ | ✗ | ✗ | ✗ | P | ✓ | ✗ |
| Gerir usuários e papéis (R2 + MFA) | ✗ | ✗ | ✗ | ✗ | P | ✗ | ✓ **sem** acesso a dados de negócio (B cap. 18) |
| Dados clínicos | ✗ na 01-A (ADC-01) | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |

**MFA obrigatório (proposta):** Financeiro, Diretoria, Controladoria, Admin técnico e toda operação R2 (ACL-01).

**Segregação (proposta):** quem registra um pagamento manual não o confirma (Q2). Ninguém aprova a própria solicitação (CTL-03, AC31).

---

## 10. Plano executável das fases

### 10.1 Conciliação de nomenclatura

| Esta missão / AUD §25 | Adendo V2.3 | Diagnóstico F |
|---|---|---|
| 00 — Diagnóstico (entregue, PROPOSTO) | §3 “Fase 0 — primeira entrega” | Documento F |
| **00-A — Governança e decisões** | §3 (aprovação do diagnóstico) + §2 (governança entre agentes) | F0-01 (documentos de fundação) |
| **00-B — Fundação de engenharia** | §3, 2º parágrafo (ambiente, CI, testes, seeds, autorização, auditoria, logs, erros) | F0-02, F0-03, F0-04, F0-06 |
| **00-C — Validação da experiência** | §3 (tokens, shell, componentes, roteamento, dashboard mock identificado) + **§4 trabalho paralelo de design e contrato** | F0-05 |
| **01-A / 01-B — Fatia 01** | §5 Fatia vertical 01 (aceite único) | Fatia 01-A / 01-B |

**Regra de independência (correção 8):** a trilha de **UX, Design System e prototipação** (00-C, design) começa já e corre em paralelo, porque não depende de stack, Supabase nem matriz de permissões. Só a **implementação em código** do shell depende do scaffold da 00-B.

### 10.2 Fases

| Fase | Objetivo | Entregáveis | Depende de | Critério de saída verificável | Responsáveis |
|---|---|---|---|---|---|
| **00-A.1** (esta entrega) | Resolver os achados | Este documento + auditoria preservada | — | Revisão do Buddy e do Codex; parecer do PO | Claude Code; Codex revisa |
| **00-A.2** — Formalização | Registrar decisões e governança | `AGENTS.md`, `CLAUDE.md` v1.1, `docs/product/DECISIONS.md`, `REQUIREMENTS.md` (115, com fase de entrega e núcleo P0), `docs/qa/ACCEPTANCE.md` (76), ADRs aceitas em arquivos, `ERD.md`, matriz de permissões homologada, README (AUD-17), template de PR | Homologação do PO (Q1, Q9 e as ADRs) | PRs `docs/*` mergeados pelo PO; contagem 115/76 verificada por script; ADRs com status ACEITO | Claude Code (autor); Buddy e Codex (revisão); PO |
| **00-A.3** — Investigações (sem ativar) | Desbloquear stack e integrações | `INSPECAO_CRM.md`; `INVESTIGACAO_INTEGRACOES.md` (WhatsApp Business oficial, ElevenLabs, Meta), só documentação oficial e contas existentes | Acesso concedido pelo PO (Q10) | Relatórios com fatos [OBS]/[DOC], lacunas e riscos; nenhum disparo, chamada ou credencial no repositório | Claude Code; Codex revisa; PO |
| **00-B** — Fundação de engenharia | Base executável segura | Monorepo, lint, typecheck, testes, CI, varredura de segredos; Supabase **local**; migrations base (entidade, escopos, identidade, auditoria, idempotência, inbox, outbox, núcleo do ledger); RLS deny-all com papéis da ADR-0005; API (`/me`, PDP, problem+json, correlação); `openapi.yaml` v0.1; regra de dependências entre módulos; runbook de restauração (rascunho) | DEC-01 (após 00-A.3), DEC-02, ADR-0001/0003/0005/0006/0014 aceitas | CI verde; pgTAP de isolamento; teste de privilégios (INV-P02); teste de pool (INV-P03); teste de revogação AC27; teste de ledger Σ = 0 | Claude Code; Codex revisa migrations e segurança |
| **00-B (nuvem)** | Ambientes dev e staging | Projetos dev e staging (sem prod) | B-02/B-03 de F (titularidade, região, custo, DPA) | Autorização do PO registrada; segredos fora do repositório | PO autoriza; Claude Code executa |
| **00-C** — Experiência | Design homologável | **Design (já):** fluxos e protótipos da venda móvel, shell, navegação, estados, tokens acessíveis. **Código (após o scaffold da 00-B):** shell PWA, componentes base, 11 estados universais, dashboard sintético rotulado | Design: nenhuma decisão técnica. Código: scaffold da 00-B; referências visuais versionadas (DEC-03) | Screenshots desktop/mobile; axe sem violação; teste de contraste dos tokens; nada aparenta estar pronto sem estar | Buddy (design); Claude Code (código); PO homologa |
| **01-A** — Núcleo da venda rastreável | Venda real com dados sintéticos, pagamento manual | Evento/turno, cliente (cadastro único), agenda, check-in, encaixe, catálogo mínimo, venda com 2 pares, 2 OS + QR, baixa de estoque, acordo de pagamento, pagamento manual + confirmação, painel do evento; M0 + M1 | 00-B; contratos `v0.2` homologados; Q2, Q4, Q5, Q6, Q7; matriz homologada | Testes executados: **AC02, AC03, AC04, AC20, AC38, AC41, AC43, AC49, AC59 (mínimo), AC18 e AC71 (painel, parcial), AC34 (protocolo de medição definido)**; etapas 1, 4 e 7 da seção 7.3; evidência por commit. *AC01 só na base de cadastro (o AC01 de lead Meta não é encerrado); AC06 e AC13 ficam na Fatia 02; AC60 depende do catálogo-piloto* | Claude Code; Codex revisa; Buddy valida UX; PO homologa |
| **01-B** — Robustez | Integração e falhas | Adaptador sandbox (após H04), inbox de webhooks, deduplicação econômica completa, M2 (rascunho e fila), ensaio de recuperação em staging | H04; documentação oficial e sandbox do provedor; ADR-0009/0011/0017 aceitas | **AC08, AC09, AC21, AC22, AC29**; cenário completo da seção 7.3; cenários combinados da [AUD §24.2]; testes em dispositivos reais | Idem |
| **Gate Fatia 01** | Aceite integral (K §6, CF-17) | — | 01-A + 01-B | Piloto em staging com perfis representativos; medição da meta de 5 min | PO |

### 10.3 Recorte do P0 sem reprioridade (AUD-09)

- A prioridade original de cada requisito é **preservada**. A matriz de requisitos ganha dois atributos:
  - **fase de entrega** (00-B, 01-A, 01-B, Fatia 02…, “antes do piloto real”, “antes de produção”);
  - **núcleo P0 embutido**, para os requisitos com obrigação P0 dentro de rótulo P1/P2 [AUD §2.2]. Exemplos:
    - FIN-05: “controles mínimos de caixa, custo e conciliação são P0”;
    - CPR-02: “recebimento manual rastreável é P0”;
    - TSK-01: mínimo P0 para exceções;
    - PAT-01: controle básico P0;
    - IA-01 e FRQ-01: P0 de arquitetura;
    - TEC-06: P0/P2;
    - RDE-01: D/P0 fundação;
    - CFG-05: P1/P2, com isolamento desde a fundação.
- Filtros automáticos pela etiqueta ficam **proibidos** como única fonte de escopo.

---

## 11. Questões que dependem do Product Owner

Só decisões de negócio, governança ou risco. As escolhas técnicas estão nas ADRs.

| Q | Decisão | Recomendação da engenharia | Bloqueia | Quando |
|---|---|---|---|---|
| Q1 | Homologar o `AGENTS.md` (Anexo A), os papéis (Eduardo PO; Buddy produto e arquitetura; Claude Code implementa; Codex revisa) e o `CLAUDE.md` v1.1 com `@AGENTS.md` (Anexo B) | Aprovar | Programação paralela por agentes (AUD-08) | Agora |
| Q2 | Política de confirmação por meio (ADR-0019) e **quem confirma** Pix e boleto manuais; segregação registro × confirmação no piloto | Financeiro confirma; quem registra não confirma; cartão com comprovante e dinheiro seguem [D] | 01-A (pagamento) | Antes da 01-A |
| Q3 | **Fechamento manual × permissões (AUD-07, CF-19).** O Ajuste 13 [D] manda o balanço ao pós-venda; o cap. 18 e o AC44 o restringem | **(a)** dividir: pós-venda recebe só referências e comprovantes individuais das vendas que vai lançar; o consolidado (faturamento, totais, comissões) vai ao Financeiro; anexos dentro do sistema, WhatsApp só para coordenação. (b) Exceção formal na matriz. (c) Gerente lança direto no app | Piloto real | Antes do piloto real |
| Q4 | Rascunho/orçamento reserva estoque? Com que prazo? | Rascunho não reserva na 01-A; reserva só no fechamento | 01-A | Antes da 01-A |
| Q5 | Quantas entidades jurídicas (CNPJ) operam no piloto e qual a fronteira do cadastro único de cliente (controlador LGPD) | Cadastro único por entidade jurídica; compartilhamento entre entidades só com base legal | Migrations base (00-B) | Antes da 00-B |
| Q6 | Desconto na 01-A: desabilitado ou limite por perfil (B-09 de F) | Desabilitado na 01-A, com alçada na sequência | 01-A | Antes da 01-A |
| Q7 | Campos mínimos de OS, par e catálogo-piloto (H09/H18); confirmar **01-A sem dados clínicos** (ADC-01); armação trazida pelo cliente | Confirmar sem dados clínicos; Buddy + comercial definem os campos | 01-A | Antes da 01-A |
| Q8 | Excedente pago pelo cliente: crédito do cliente ou estorno | Crédito registrado, com estorno sob solicitação e alçada | 01-B (pode ficar bloqueado na 01-A) | Antes da 01-B |
| Q9 | Homologar a matriz mínima (seção 9), as classes R0/R1/R2 e o TTL do cache R0 (H17) | Aprovar a matriz com os “P” resolvidos | PDP com permissões reais (00-B, 01-A) | Antes da 01-A |
| Q10 | Conceder acesso **só para inspeção** ao CRM Viver de IA e às contas de WhatsApp Business e ElevenLabs (titularidade TEC-07) | Conceder com credenciais fora do repositório, papel de leitura e prazo | 00-A.3 → DEC-01 | Agora |
| Q11 | Proteção da `main`: apresentar evidência da configuração atual ou decidir plano e mitigação (AUD-14) | Exibir a configuração; se não houver proteção disponível, avaliar plano pago ou aceitar risco documentado; agentes sem permissão de merge | Escrita por agentes em paralelo | Antes da 00-B |
| Q12 | Metas candidatas de SLO, RPO e RTO [AUD §13.3], inclusive disponibilidade em janela de evento | Aceitar como metas iniciais a medir no piloto | Piloto operacional; ADR-0017 | Antes do piloto |
| Q13 | DEC-01/DEC-02 (stack e Supabase), já abertas em F | Decidir **após** o relatório da 00-A.3, sob as condições da ADR-0002 | 00-B | Após 00-A.3 |

Continuam abertas no registro do Blueprint, sem bloquear a 00-A/00-B: H04 (bloqueia a 01-B), H05 (liberação produção/entrega, Fatia 02), H10, H12, H16, H24 e os demais H.

---

## 12. Atividades independentes liberáveis em paralelo

| Atividade | Responsável | Depende de | Pode começar |
|---|---|---|---|
| Revisão independente deste documento e de F | Codex | — | **Já** |
| Especificação UX e protótipos na ordem de K §4 (shell → CRM/cliente → agenda/check-in → venda/OS/QR) | Buddy | — | **Já** |
| Tokens acessíveis (texto secundário, borda de campo, semânticos com texto grafite) para aprovação | Buddy / PO | — | **Já** |
| Versionar as referências visuais (captura 19.33.37, IMG_0591.jpeg) | PO | — | **Já** |
| Definir campos mínimos de OS, par e catálogo-piloto (Q7) | Buddy + comercial + profissional habilitado | — | **Já** |
| Especificar a matriz de permissões final (Q9) | Buddy | — | **Já** |
| Inventários REQUIREMENTS (115) e ACCEPTANCE (76), só documentais | Claude Code | Aprovação deste plano (são extrações, sem decisão) | **Já, em PR `docs/*`** |
| Inspeção do CRM e investigação WhatsApp/ElevenLabs/Meta (sem ativar) | Claude Code | Q10 (acesso) | Assim que houver acesso |
| Validação do plano de contas gerencial (H10) | Contador | — | **Já** (não bloqueia a 01-A) |
| LGPD/RIPD para dados de saúde e retenção (H12) | Jurídico | — | **Já** (bloqueia produção, não o desenvolvimento) |
| Avaliação de provedores de pagamento pelo checklist da [AUD §16.3] (H04) | Financeiro / PO | — | **Já** (bloqueia a 01-B) |

---

## 13. Parecer de liberação por frente

| Frente | Parecer | Condição ou bloqueio real |
|---|---|---|
| Revisão do Codex (este documento, F, auditoria) | **LIBERADO** | — |
| UX, Design System e prototipação (00-C, trilha de design) | **LIBERADO** | Independe de decisões técnicas (correção 8) |
| Inventários de requisitos e aceite (documental) | **LIBERADO** | PR `docs/*`, sem alterar significado ou prioridade |
| Contrato OpenAPI `v0.1` (rascunho) | **LIBERADO como rascunho** | Homologação por operação antes de implementar |
| Investigações CRM / WhatsApp / ElevenLabs (00-A.3) | **LIBERADO, aguardando acesso** | Q10; sem ativação, disparo ou credencial no repositório |
| Aplicar `AGENTS.md` e `CLAUDE.md` v1.1 | **BLOQUEADO** | Q1 |
| ADRs em arquivos e DECISIONS.md | **BLOQUEADO** | Homologação das ADRs pelo PO |
| Programação paralela por mais de um agente | **BLOQUEADO** | AUD-08 (Q1) e AUD-14 (Q11) |
| Fundação de engenharia 00-B (código, Supabase local) | **BLOQUEADO** | DEC-01 após a 00-A.3; DEC-02; Q5; ADRs imediatas aceitas |
| Ambientes em nuvem (dev/staging) | **BLOQUEADO** | Titularidade, região, custo e DPA (B-02/B-03 de F) |
| Shell em código (00-C, trilha de código) | **BLOQUEADO** | Scaffold da 00-B; DEC-03 |
| PDP com permissões reais | **BLOQUEADO** | Q9 (H17) |
| Fatia 01-A | **BLOQUEADO** | 00-B + contratos `v0.2` + Q2, Q4, Q6, Q7, Q9 |
| Fatia 01-B | **BLOQUEADO** | H04 + sandbox oficial + Q8 |
| Integrações reais, disparos, dinheiro real | **BLOQUEADO** | Homologação específica por integração (C §16) |
| Piloto real | **BLOQUEADO** | Q3 (AUD-07), Q12 (AUD-15), gate da Fatia 01 |
| Produção | **BLOQUEADO** | Gate de produção (B cap. 24, K §6), AUD-06, H10, H12 |

**Proteção da `main`:** **NÃO VERIFICADA.** Nenhum agente realiza merge; todo merge é do PO.

---

## Anexo A — Texto proposto do `AGENTS.md`

> Proposta para aplicação na 00-A.2, **após homologação do PO (Q1)**. Arquivo na raiz do repositório.

```markdown
# AGENTS.md — OLHAÍ! OS

Versão 0.1.0 (proposta) · Confidencial — Propriedade intelectual Olhaí!

Regras comuns a todos os agentes de IA que leem ou alteram este repositório
(Claude Code, Codex e outros). Instruções específicas de cada ferramenta ficam
em arquivos próprios (ex.: CLAUDE.md), que importam este arquivo e não podem
contrariá-lo.

## 1. Papéis

- Eduardo Hannari — Product Owner. Autoridade final sobre produto, negócio,
  design, mudanças estruturais, merges e liberação.
- OpenAI / Buddy — Produto e arquitetura: especificações, UX/UI, design
  system, contratos candidatos, modelagem conceitual, critérios de aceite,
  revisão de evidências.
- Claude Code — Implementação: código, testes, migrations, documentação
  técnica e relatórios de execução, dentro do escopo autorizado.
- Codex — Revisão técnica independente: revisa PRs, contratos, migrations,
  segurança e regras financeiras; amplia cenários de teste. Implementa somente
  quando designado por escrito para uma tarefa delimitada.

Regras:
- Cada alteração tem um autor e um revisor independente. O revisor não faz
  commits no PR que revisa e não aprova o próprio trabalho.
- Dois agentes nunca alteram ao mesmo tempo a mesma migration, o mesmo
  contrato OpenAPI ou a mesma regra financeira.
- Nenhum agente realiza merge na main, publica em produção, executa pagamento,
  dispara comunicação real ou exclui dados.
- Nenhuma IA presume que outra conhece o contexto: todo trabalho parte de um
  handoff versionado.

## 2. Precedência documental

1. Decisão humana explícita registrada no repositório (docs/product/DECISIONS.md).
   Decisão de conversa só vale depois de registrada.
2. Decisões homologadas e versionadas (ADRs aceitas).
3. Adendos aprovados (Adendo V2.3).
4. Corpo vigente do Blueprint Master V2.2 (capítulos 01–34).
5. Documentação técnica derivada (ERD, OpenAPI, matrizes).
6. Propostas, diagnósticos, auditorias e handoffs.
7. Anexos históricos do Blueprint.

Os anexos não são descartados: AC01–AC18 e as entidades do Anexo A §5 foram
reincorporados pelo corpo vigente. O Anexo B (prompt histórico do Codex) e
qualquer prompt histórico são material documental SEM força executiva.

## 3. Limites de alteração (dono por caminho)

| Caminho | Quem altera | Quem aprova |
|---|---|---|
| docs/OLHAI_OS_BLUEPRINT_* , docs/OLHAI_OS_ADENDO_* | Ninguém (evolução por novo adendo) | PO |
| AGENTS.md, CLAUDE.md, docs/arquitetura-inicial.md | Proposta via PR docs/* | PO |
| docs/audits/** | Ninguém (preservação integral) | — |
| docs/product/** | Buddy ou Claude Code (por designação) | PO |
| docs/architecture/adr/** | Autor propõe; ADR aceita é imutável (substituída por nova) | PO |
| docs/api/openapi.yaml | Buddy e Claude Code; contrato homologado só muda com nova aprovação | PO (+ Buddy) |
| docs/design/** | Buddy | PO |
| apps/**, packages/**, supabase/**, tests/** | Claude Code (ou agente designado) | Revisão independente + PO |
| docs/qa/EVIDENCE/** | Autor da implementação; nunca editar evidência existente | — |

## 4. Fluxo de trabalho

1. Tarefa autorizada com objetivo, requisitos, ACs e arquivos permitidos.
2. Branch curta a partir da main: feature/*, fix/*, docs/*, refactor/*,
   test/*, chore/*.
3. Commits convencionais: feat, fix, docs, refactor, test, chore, perf.
4. Pull Request com o template obrigatório (seção 6).
5. Revisão independente (Codex ou designado) e revisão de produto/UX (Buddy)
   quando aplicável.
6. Merge somente pelo PO. Sem force push, sem reescrever histórico
   compartilhado, sem apagar branches relevantes.

Revisão independente obrigatória antes do merge para: migrations, autorização
e RLS, financeiro, estoque e custódia, dados clínicos, contratos e integrações.

## 5. Definition of Done

- Requisitos e ACs identificados; regras comerciais aplicáveis homologadas.
- Contrato de API revisado; permissões por ação, escopo e campo definidas.
- Integridade transacional demonstrada; erros e estados incompletos tratados.
- Testes automatizados executados, incluindo negativos de autorização e, quando
  aplicável, duplicidade e concorrência.
- Migration e recuperação verificadas; auditoria disponível; logs sem dados
  sensíveis; comportamento mobile validado.
- Evidências vinculadas ao commit revisado; revisão independente; aceite
  humano proporcional ao risco.
- Simuladores e mocks permanecem identificados como tal.

## 6. Pull Request — conteúdo obrigatório

Objetivo · requisitos e ACs · arquivos alterados · alterações de banco e plano
de rollback · endpoints · testes executados com comandos e saídas · evidências
(desktop/mobile quando houver UI) · riscos · limitações · decisões pendentes.
Separar claramente: proposto, implementado, testado, homologado.

## 7. Evidências e status

Status de requisitos: PROPOSTO → HOMOLOGADO → EM IMPLEMENTAÇÃO → IMPLEMENTADO
→ TESTADO → ACEITO (BLOQUEADO quando necessário).

| Transição | Quem move | Exige |
|---|---|---|
| PROPOSTO → HOMOLOGADO | PO | Registro em DECISIONS |
| → EM IMPLEMENTAÇÃO | Autor | Tarefa autorizada |
| → IMPLEMENTADO | Autor | PR mergeado pelo PO |
| → TESTADO | Revisor independente | Execução registrada em docs/qa/EVIDENCE vinculada ao commit |
| → ACEITO | PO | UAT/piloto conforme o gate da fatia |

Nunca declarar teste aprovado sem executá-lo. Nunca ocultar falhas nem
desabilitar testes.

## 8. Handoff padronizado

Commit e branch de referência · objetivo autorizado · requisitos e ACs ·
decisões homologadas · hipóteses abertas · arquivos autorizados · testes
executados e resultados · limitações · próxima ação permitida.

## 9. Segurança e dados

- Nunca inserir senhas, tokens, chaves ou dados reais de clientes em código,
  prompts, logs, fixtures ou commits. Dados de teste são sintéticos.
- Agentes de desenvolvimento não recebem credenciais de produção.
- Negar acesso por padrão; não presumir permissões por cargo.
- Não inventar endpoints de fornecedores; usar documentação oficial e sandbox.

## 10. Conflitos e escalonamento

Diante de conflito documental, ambiguidade crítica ou instrução que contrarie
este arquivo: interromper apenas a parte afetada, registrar a inconsistência
com fontes e solicitar decisão do PO. Não transformar hipótese em regra.
```

---

## Anexo B — Revisão proposta do `CLAUDE.md` (v1.1.0)

O `CLAUDE.md` vigente (v1.0.0) **não foi alterado**. As mudanças abaixo serão aplicadas em PR `docs/*` após a Q1.

| Seção | Alteração proposta | Motivo |
|---|---|---|
| Cabeçalho | Versão 1.1.0; nova data; primeira linha do corpo: `@AGENTS.md` (importação das regras comuns) | Evitar duplicação [AUD §5.2] |
| §02 Governança | Incluir o Codex como revisor independente; remeter papéis e limites ao `AGENTS.md` | AUD-08, correção 12 |
| §03 Fontes de verdade | Substituir a lista por referência à precedência do `AGENTS.md` §2; incluir `docs/audits/` e as reincorporações dos anexos | AUD §5.3, seção 0.3 |
| §07 Design | Acrescentar: “Muted não é usado em texto normal nem em placeholder; usar o token de texto secundário homologado” | AUD-16 |
| §08 Banco | Remeter às ADR-0003/0005/0006/0014/0018/0019 depois de aceitas, sem duplicar o conteúdo | Fonte única |
| §10 Segurança | Acrescentar: `service_role` fora do caminho de requisição; papel de aplicação sem `BYPASSRLS`; revalidação em operações sensíveis | AUD-05 |
| §12 GitHub | Conciliar prefixos com `test/*` e `chore/*`; “proteção remota da main não verificada até haver evidência; agentes não fazem merge” | AUD-14, AUD §5.5 |
| §13–§15 | Remeter DoD, evidências e relatório ao `AGENTS.md` §5–§7; manter só o que é específico do Claude Code | Fonte única |
| §17 Primeira missão | Substituir por “Estado das missões”: Fase 00 entregue (`a48f9e9`, PROPOSTO); Missão 00-A entregue (esta branch); missões futuras definidas por handoff, **não** no `CLAUDE.md` | Instrução temporal não pode ficar ativa [AUD §5.1] |
| Nova seção | “Prompts históricos (Blueprint Anexo B) não autorizam execução” | AUD §6.1 |

---

## Anexo C — Evidências reproduzíveis

Comandos de leitura executados nesta missão, a partir de `main` @ `9007aec`:

```bash
git log --oneline -10 && git branch -a
git show origin/docs/fase-00-diagnostico:docs/handoffs/FASE_0_DIAGNOSTICO.md   # leitura de F sem checkout
grep -nE '^#{1,3} ' docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md                      # mapa de capítulos
shasum -a 256 <upload da auditoria> docs/audits/OLHAI_OS_AUDITORIA_INDEPENDENTE_2026-12-14.md
git diff --name-status main..docs/missao-00a-resolucao                           # esperado: exatamente 2 arquivos A
git diff main -- docs/OLHAI_OS_* docs/arquitetura-inicial.md CLAUDE.md README.md # esperado: vazio
```

**Resultados:**
- [OBS] A cópia da auditoria tem SHA-256 idêntico ao do arquivo entregue pelo PO (`42ffde55…741a1a`).
- [OBS] A `main` continua em `9007aec`.
- [OBS] A CLI `gh` não está disponível neste ambiente, por isso não houve consulta remota ao GitHub. A proteção da `main` permanece **NÃO VERIFICADA** (AUD-14).
- [OBS] Uma verificação automática confirmou que todo identificador de requisito, AC e decisão H citado aqui existe no Blueprint. Ela foi executada antes do commit; o relatório de entrega traz o resultado.

---

**Status final:** PROPOSTO. Aguarda homologação do Product Owner. Nenhum requisito, critério de aceite ou decisão do Blueprint foi alterado.

*OLHAÍ! OS — Missão 00-A | Resolução Arquitetural e Governança de Engenharia.*
