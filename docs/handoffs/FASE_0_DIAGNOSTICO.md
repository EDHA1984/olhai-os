# OLHAÍ! OS — Fase 0 | Diagnóstico Técnico e Arquitetural

**Missão:** 001 — Foundation
**Documento:** `docs/handoffs/FASE_0_DIAGNOSTICO.md`
**Versão:** 0.1.0
**Data:** 14/12/2026
**Autor:** Claude Code (Engenharia e Implementação)
**Classificação:** Confidencial — Propriedade intelectual Olhaí!
**Status:** PROPOSTO — aguardando homologação do Product Owner

> Este relatório é exclusivamente documental. Nenhum código funcional foi escrito, nenhuma dependência foi instalada, nenhum banco foi criado, nenhuma migration foi executada e nenhuma integração foi configurada. Nenhum documento oficial (Blueprint V2.2, Adendo V2.3, `arquitetura-inicial.md`, `CLAUDE.md`) foi alterado.
>
> Tudo o que aparece nas seções 6 a 10 (arquitetura, stack, ERD, contratos, roadmap) é **proposta técnica**. Nada aqui está aprovado só por constar no relatório.

### Legenda de evidência

| Marca | Significado |
|---|---|
| **[OBS]** | Fato observado diretamente no repositório ou no GitHub, com comando reproduzível no Anexo A |
| **[DOC]** | Consta nos documentos oficiais (o capítulo ou a seção é citado) |
| **[INF]** | Inferência da engenharia a partir de fatos ou documentos; precisa de confirmação |
| **[PROP]** | Proposta da engenharia; depende de homologação |

Status de requisitos (Adendo V2.3 §2): PROPOSTO → HOMOLOGADO → EM IMPLEMENTAÇÃO → IMPLEMENTADO → TESTADO → ACEITO (BLOQUEADO quando necessário). **Todos os requisitos estão hoje em PROPOSTO ou HOMOLOGADO no nível de direção. Nenhum foi implementado.**

---

## Sumário

1. Resumo executivo
2. Escopo, método e limites
3. Etapa 1: imersão documental
4. Inconsistências e lacunas documentais
5. Etapa 2: diagnóstico técnico
6. Etapa 3: proposta de arquitetura
7. Etapa 4: roadmap de implementação
8. Riscos
9. Decisões pendentes para o Product Owner
10. ADRs necessárias
11. Próximos passos recomendados
- Anexo A: evidências reproduzíveis
- Anexo B: inventário de requisitos por domínio
- Anexo C: mapa dos critérios de aceite AC01–AC76

---

## 1. Resumo executivo

**Situação atual [OBS].** O repositório `EDHA1984/olhai-os` é **exclusivamente documental**. São 6 arquivos versionados, nenhum deles com código-fonte, manifesto de dependências, configuração de build, CI, banco, migrations, testes ou integrações. Não existe stack instalada. O projeto está em *greenfield* técnico.

**Documentação [OBS/DOC].** As fontes oficiais exigidas pelo `CLAUDE.md` estão presentes, legíveis e íntegras:
- Blueprint Master V2.2 (Markdown com 1.833 linhas e PDF com 84 páginas). Os identificadores de requisitos e critérios de aceite são equivalentes nos dois formatos.
- Adendo V2.3.
- `arquitetura-inicial.md`.

Foram inventariados **115 requisitos identificados** no corpo vigente (84 com prioridade P0 total ou parcial), **76 critérios de aceite (AC01–AC76, sem lacunas)** e **24 decisões abertas (H01–H24)**.

**Faltam no repositório [OBS]** artefatos que o `CLAUDE.md` e o Adendo citam como fonte de verdade:
- a referência visual desktop homologada (captura "19.33.37");
- a referência Kanban `IMG_0591.jpeg`;
- ADRs, contratos de API (OpenAPI), matriz de requisitos e `ACCEPTANCE.md`;
- matriz de permissões.

**Inconsistência principal [DOC].** Os tokens de cor do Blueprint V2.2 (cap. 32: porcelana `#F6F5F1`, grafite orgânico `#3D423E` etc.) divergem dos tokens aprovados em 14/12 no Adendo V2.3 e no `CLAUDE.md` (`#FFFFFF`, `#F7F7F7`, `#EAEAEA`, `#858585`, `#252525`). Pela regra de precedência, valem os tokens de 14/12. Mesmo assim, a substituição precisa ser registrada formalmente. O cálculo de contraste mostra que **Muted `#858585` sobre branco tem 3,69:1 e reprova WCAG AA para texto normal**. Amarelo `#D4A41D` (2,30:1) e tangerina `#E98135` (2,74:1) também não podem receber texto branco.

**Governança no GitHub [OBS].** O repositório é privado e está no plano GitHub Free. A API negou a consulta de branch protection (403 "Resource not accessible by integration") e informou que rulesets exigem GitHub Pro em repositório privado. Por isso, **a proibição de merge/force push na `main` é hoje só procedimental, sem bloqueio técnico confirmado**.

**Recomendação de arquitetura [PROP].** Monólito modular em TypeScript, num monorepo com:
- PWA mobile-first (React + Vite);
- API HTTP própria com contrato OpenAPI, onde ficam a autorização e as regras de domínio;
- PostgreSQL gerenciado pelo **Supabase**, com Auth (MFA), Storage privado e RLS como **defesa em profundidade** (não como única camada de autorização);
- outbox/fila no próprio Postgres;
- adaptadores desacoplados para integrações.

Microsserviços não são recomendados nesta fase. Alternativas e trade-offs estão na seção 6.2. A decisão é material e exige ADR-001 aprovada.

**Primeira fatia vertical recomendada [PROP]** (alinhada ao Blueprint cap. 24 e ao Adendo §5), numa versão inicial mais estreita:
- **Fatia 01-A:** evento → cliente (cadastro único) → agendamento/check-in → venda de dois pares → duas OS com QR opaco → reserva de estoque → pagamento **registrado manualmente com evidência** (o simulador de provedor fica identificado como tal) → painel do evento.
- **Fatia 01-B:** pagamento via adaptador sandbox, depois da decisão H04.

**Bloqueios para começar a programar.** São 10 (seção 7.4). Os críticos são:
- aprovar a stack e o Supabase (ADR-001/002);
- aprovar a titularidade das contas e dos ambientes (TEC-07);
- definir a matriz mínima de permissões dos perfis da Fatia 01 (H17);
- definir os campos mínimos de OS, ficha óptica e catálogo (H09/H18);
- versionar no repositório a referência visual aprovada.

---

## 2. Escopo, método e limites

### 2.1 O que foi feito
1. Li integralmente `CLAUDE.md`, `README.md`, `docs/arquitetura-inicial.md`, `docs/OLHAI_OS_ADENDO_V2_3_KICKOFF.md` e `docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md`, incluindo o corpo V2.2 (capítulos 01–34) e os anexos históricos D, A, B e C.
2. Extraí o texto do PDF (`pdftotext`, só leitura) e comparei identificadores com o Markdown.
3. Inspecionei a árvore de arquivos, o histórico Git, as branches locais/remotas e as configurações do repositório via API REST do GitHub.
4. Calculei o contraste WCAG 2.x dos tokens de cor com um script local descartável, fora do repositório.

### 2.2 O que não foi feito (por restrição da missão)
- Não instalei dependências, não criei banco, não executei migrations e não configurei integrações.
- Não alterei documentos oficiais nem reorganizei a pasta `docs/`.
- Não executei testes de software, porque não há código nem suíte de testes no repositório [OBS].

### 2.3 Limites do diagnóstico
- **CRM Viver de IA** (citado em COM-03, CFG-02, TEC-01 e H11): não está no repositório e não foi inspecionado. O TEC-01 exige inspecioná-lo antes de escolher a stack; isso segue pendente (seção 7.4, B-08).
- **Contas externas** (Supabase, Meta, WhatsApp, ElevenLabs, adquirentes, fiscal, domínio, hospedagem): não verifiquei existência, titularidade nem configuração.
- **Configurações do GitHub:** a integração não tem permissão para ler branch protection (403). Os outros dados aparecem no Anexo A.
- **Figuras do PDF:** no Markdown, as figuras aparecem descritas em texto. Não fiz conferência visual página a página do PDF.

---

## 3. Etapa 1: imersão documental

### 3.1 Inventário e integridade dos arquivos [OBS]

| Arquivo (nome real) | Tamanho | SHA-256 (prefixo) | Integridade / observação |
|---|---|---|---|
| `CLAUDE.md` | 13.577 B | `19a1342e…` | Íntegro, UTF-8. Renomeado de `claude.md` no commit `9007aec` |
| `README.md` | 29 B | `9bb4f113…` | Íntegro. Conteúdo mínimo: "RP Interno Olhai" (provável erro de digitação de "ERP") |
| `docs/arquitetura-inicial.md` | 8.168 B | `f7870e5e…` | Íntegro, v0.1.0, 14/12/2026 |
| `docs/OLHAI_OS_ADENDO_V2_3_KICKOFF.md` | 10.026 B | `84a08598…` | Íntegro, 63 linhas, 14/12/2026 |
| `docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md` | 204.161 B | `2af282e2…` | Íntegro, UTF-8, 1.833 linhas, 34 capítulos + anexos D, A, B e C |
| `docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.pdf` | 599.091 B | `59766c36…` | PDF 1.4 com 84 páginas A4, criado em 12/12/2026 (HeadlessChrome/Skia). Abre e extrai texto normalmente |

**Equivalência PDF × Markdown [OBS].** O PDF tem o mesmo sumário (34 capítulos + anexos) e o mesmo conjunto de identificadores no formato `XXX-NN` (114 em todo o arquivo, incluindo anexos). As diferenças da primeira comparação (CFG-04, COM-07, CPR-02, LOG-02 e seis ACs) eram quebras de linha e de coluna da extração de texto; todos foram localizados no PDF. Não há indício de divergência de conteúdo, mas não foi feita comparação visual integral (seção 2.3).

**Nomes reais × nomes citados [OBS].**
- O `CLAUDE.md` cita `arquitetura-inicial.md`, `OLHAI_OS_BLUEPRINT_MASTER_V2_2.md` e `OLHAI_OS_ADENDO_V2_3_KICKOFF.md`; todos existem em `docs/`.
- O Adendo V2.3 sugere outra estrutura (`docs/product/BLUEPRINT_MASTER_V2_2.md` etc.), que **não foi adotada**. Ver INC-05.

### 3.2 Precedência das fontes [DOC]
1. Decisões explicitamente homologadas pelo Product Owner (`CLAUDE.md` §03; Adendo §1). Em conflito visual, vale a direção aprovada em 14/12.
2. Adendo V2.3 (14/12/2026). Complementa a V2.2 sem substituí-la.
3. Corpo do Blueprint Master V2.2 (capítulos 01–34, 12/12/2026).
4. Anexos D, A, B e C do Blueprint: históricos, **sem força de decisão** (Blueprint, linha 760 e cap. 34).
5. `arquitetura-inicial.md`: índice de governança; não substitui o Blueprint (§14).

### 3.3 Requisitos identificados [DOC]
O corpo vigente traz **115 requisitos com identificador** em 34 prefixos, agrupados abaixo em 21 famílias. O inventário completo, com prioridades, está no Anexo B. Resumo:

| Família | Qtde | Prioridades | Família | Qtde | Prioridades |
|---|---|---|---|---|---|
| DSH | 5 | P0 ×4, P1 ×1 | LAB/QLD | 7 | P0 ×6, P1 ×1 |
| COM | 8 | P0 ×8 | LOG/POS | 7 | P0 ×4, P1 ×3 |
| VND | 5 | P0 ×5 | EVT | 6 | P0 ×4, P1 ×2 |
| PGT | 5 | P0 ×5 | RH/PAT | 6 | P0 ×4, P1 ×1, P1/P0 básico ×1 |
| FIN/FIS | 8 | P0 ×7, P1 ×1 | CTL | 5 | P0 ×4, P1 ×1 |
| EST/CPR | 7 | P0 ×4, P1 ×3 | IA | 4 | P0 ×1, P0 arq./P1 ×1, P1 ×2 |
| FOP/CAT | 4 | P0 ×3, P1 ×1 | CFG | 5 | P0 ×4, P1/P2 ×1 |
| ACL | 5 | P0 ×5 | TSK/KPR/KBN | 5 | P0 ×2, P1 ×3 (TSK-01 com mínimo P0) |
| RDE/CSG/B2B/REV/PNT/ABS | 10 | P2 ×9, RDE-01 D/P0 fundação | FRQ | 2 | P0 arq./P3, P3 |
| TEC | 7 | P0 ×6, P0/P2 ×1 | UX | 3 | P0 ×2, P1 ×1 |
| PRFMC | 1 | P1 ×1 | — | — | — |

**Regras de negócio estruturantes [DOC]** (resumo; a fonte é o Blueprint):
- **Quatro controles independentes** por pedido/OS: comercial, financeiro, físico/custódia e qualidade. Um status nunca apaga outro (cap. 19).
- **Uma OS por par físico.** Os pagamentos ficam na venda original e não são duplicados por OS (VND-02/04, AC03).
- **Identidade transversal:** um ID interno de cliente desde o primeiro lead, sem duplicar cadastro (cap. 19; Ajuste 17).
- **Pagamento:** iniciado → pendente → confirmado → liquidado → conciliado. Crédito aprovado ≠ confirmação ≠ liquidação (PGT-04). A entrada é opcional e não tem piso (H05, decidido).
- **Valores em centavos ou decimal exato; timestamps em UTC** com fuso local (cap. 19).
- **Correções por lançamentos compensatórios**, sem sobrescrita nem exclusão silenciosa (EST-03, CTL-04).
- **Comissão** apenas sobre valor pago, confirmado e elegível, uma vez por pagamento (RH-04, AC42).
- **IA** não prescreve, não aprova qualidade, não decide crédito, não aprova a própria solicitação, e trata documentos e mensagens como dados não confiáveis (IA-01..04, AC11, AC31, AC75).
- **Kanban é projeção** de estados e eventos do domínio, não uma tabela de estado independente (TEC-05).
- **Fase manual:** data da ocorrência ≠ data/autor do lançamento; reenvio sem duplicidade (TEC-03, AC43).

### 3.4 Critérios de aceite [DOC]
São 76 critérios, AC01–AC76, contínuos e sem lacunas [OBS]:
- AC01–AC18 no Anexo A §13, resumidos no cap. 23;
- AC19–AC36 no cap. 23;
- AC37–AC46 no cap. 23 (Ajustes V2.1);
- AC47–AC76 no cap. 34.

O mapa por domínio e por fatia está no Anexo C. **Nenhum AC foi testado**, porque não existe implementação.

### 3.5 Decisões homologadas, nível direção [DOC]

| Decisão | Fonte |
|---|---|
| Software 100% proprietário e de uso interno; sem revenda, sem SaaS para terceiros, sem checkout de assinatura | Blueprint cap. 01, TEC-07, FRQ-02; `CLAUDE.md` §01 |
| Direção visual Organic Monochrome com os tokens White/Cloud/Border/Muted/Graphite de 14/12 e a referência desktop "19.33.37" | Adendo §1; `CLAUDE.md` §07 |
| Semântica de cor: verde = sucesso/vendas; amarelo = atenção; tangerina = risco elevado; vermelho = perigo/atraso/negativo; nunca só cor | Adendo §1; `CLAUDE.md` §07 |
| Canais iniciais: Meta Ads, WhatsApp **oficial**, Júlia no WhatsApp, BDR de voz ElevenLabs desde o 1º evento, com ligação manual possível | Blueprint cap. 01, COM-04, CFG-02 |
| Disparo de voz após ~2 min sem resposta, revalidando o estado antes | Blueprint cap. 06 [D], AC37 |
| Agenda por evento e por turno (manhã/tarde); check-in "Chegou" idempotente | COM-05, Recepção [D], AC38 |
| Entrada opcional sem piso; venda 100% no boleto permitida; saldo na retirada | H05, PGT-05, AC41 |
| Eventos de quarta a domingo; consolidação do malote no domingo no QG | cap. 04 [D], H07 |
| Frete dos Correios pago pelo cliente e postagem pelo QG | H08, cap. 12 [D] |
| Checklist de abertura fora do app inicial (nota externa) | EVT-02, Ajuste 15 |
| Faturamento comercial visível à equipe comercial autorizada | ACL-04 [D], PRFMC-01 |
| Fase inicial manual com lançamento posterior pelo pós-venda | cap. 20 [D], Ajuste 13 |

### 3.6 Decisões ainda abertas [DOC]
**H01–H24** (Blueprint caps. 25 e 34). Os pendentes do Adendo V2.3 são:
- mapa de navegação final;
- matriz de permissões e alçadas;
- stack;
- regras financeiras e clínicas;
- fornecedores e contratos;
- critérios de performance e de operação offline;
- tokens escuros e logo.

As que bloqueiam a Fase 0 e a Fatia 01 estão destacadas na seção 9.

---

## 4. Inconsistências e lacunas documentais

| ID | Tipo | Descrição | Evidência | Impacto | Encaminhamento proposto |
|---|---|---|---|---|---|
| INC-01 | Conflito | Tokens de cor V2.2 (cap. 32: Canvas `#F6F5F1`, superfície secundária `#E9E7E0`, texto `#3D423E`, borda `#DAD8D1`, semânticos `#28824B/#B64B45/#A47A25`) × tokens aprovados em 14/12 (`#FFFFFF/#F7F7F7/#EAEAEA/#858585/#252525`, complementares propostos `#278348/#D4A41D/#E98135/#D64545/#8962CD/#5275B5`) | Blueprint l. 643–653; Adendo §1; `CLAUDE.md` §07 | Design system e tokens | Pela precedência valem os tokens de 14/12. Registrar ADR/decisão de design que **substitua formalmente** o cap. 32 para o tema claro e manter os tokens escuros como pendentes (H24) |
| INC-02 | Conflito | O V2.2 não prevê tangerina nem roxo/azul; o V2.3 introduz tangerina (risco elevado) e roxo/azul (categorias/informação) | Blueprint cap. 32/UX-22; Adendo §1 | Semântica de status | Homologar a escala semântica completa (DEC-07) |
| INC-03 | Acessibilidade | Muted `#858585` sobre branco = 3,69:1 e sobre Cloud = 3,44:1; reprova AA para texto normal (4,5:1). `#D4A41D` = 2,30:1 e `#E98135` = 2,74:1 com texto branco; `#D64545` = 4,38:1 fica marginal | Cálculo no Anexo A, item A6 | Contraste e legibilidade | [PROP] Muted só em texto grande/placeholder/ícones; token de texto secundário ≥ 4,5:1 (ex.: `#6B6B6B` = 5,33:1); texto grafite sobre amarelo/tangerina. **Depende de aprovação de design** |
| INC-04 | Ausência | Referência visual desktop "captura 19.33.37" e `IMG_0591.jpeg` não estão no repositório, embora o Adendo §2 exija que "imagem aprovada deve ser preservada como referência no repositório" | `find` sem imagens (Anexo A, A1) | Fidelidade de UI; risco de divergir do layout homologado | Product Owner anexa as imagens em `docs/design/screens/` (DEC-03) |
| INC-05 | Estrutura | O Adendo sugere `docs/product/`, `docs/design/`, `docs/architecture/`, `docs/api/` e `docs/qa/`; os blueprints estão na raiz de `docs/` | Adendo §2; árvore atual | Organização; a migração mexeria em documentos oficiais | [PROP] **Não mover** os documentos oficiais; criar as novas pastas só para artefatos novos (decisão DEC-04) |
| INC-06 | Navegação | Há três mapas de navegação: 12 clusters (cap. 02), "menu desktop proposto" em 6 grupos (cap. 02 [P]) e 15 módulos (Anexo A/B, histórico); o dashboard recente simplifica a sidebar | Blueprint cap. 02; Adendo §1 | Shell, rotas, permissões | Já está como PENDENTE no Adendo. Para a Fase 0, propor o shell com os 12 clusters como **rotas canônicas** e o agrupamento visual configurável |
| INC-07 | Ausência | Fontes que o `CLAUDE.md` §03 lista e que não existem: ADRs, contratos de API, critérios de aceite em arquivo próprio, referências visuais | Árvore atual | Rastreabilidade | Criar como entregáveis da Fase 0 após aprovação (seção 7.2) |
| INC-08 | Governança | Os documentos de handoff do Blueprint (caps. 24, 26 e 34) se dirigem a "Codex" e citam `AGENTS.md`; o executor atual é Claude Code, e não existe `AGENTS.md` | Blueprint l. 455, 754; Anexo B | Baixo | Tratar "Codex" como papel de engenharia. Não criar `AGENTS.md` sem decisão |
| INC-09 | Histórico × vigente | O Anexo C (histórico) cita Google Ads, WhatsApp não oficial, sinal de 30–50%, NF-e emitida automaticamente e etiqueta QR colada na OS física. O corpo V2.2 decide: Google não é dependência, só WhatsApp oficial, entrada opcional sem piso, fiscal a validar e QR digital sem papel/adesivo | Anexo C × caps. 01, 07, 08, 27 | Risco de implementar premissa antiga | Implementar **somente o corpo vigente**; anexos servem apenas como contexto |
| INC-10 | Ambiguidade | QR "digital, sem papel ou adesivos" (Ajuste 01) × "etiqueta resistente vinculada ao óculos/embalagem" (Anexo A §4.2) × embalagem numerada em teste (cap. 07 [P]) | Blueprint caps. 07, 11; Anexos | Fluxo físico de custódia | Já está aberto em H07. Modelar como `PhysicalTag` desacoplada da OS, permitindo qualquer formato (seção 6.5) |
| INC-11 | Ambiguidade | Perfil Pós-venda/recepção: o Anexo C atribui a recepção ao vendedor; o corpo V2.2 atribui ao pós-venda | cap. 04 × Anexo C p. 2 | Permissões | Seguir o corpo V2.2 (pós-venda) |
| INC-12 | Documentação | O `README.md` não descreve o projeto ("RP Interno Olhai") | `README.md` | Baixo | Atualizar o README num PR de docs autorizado |
| INC-13 | Datas | `CLAUDE.md` v1.0.0 e `arquitetura-inicial.md` v0.1.0 têm a mesma data; o `CLAUDE.md` cita o Blueprint "V2.2" e a `arquitetura-inicial` dá a V2.2 como de 12/12; o PDF tem metadado 12/12/2026 07:11 UTC | Metadados | Nenhum | Coerente. Só registro |
| INC-14 | Lacuna técnica | Não há SLO, RPO/RTO, volume esperado nem latência-alvo (TEC-04 exige definir antes de produção) | Blueprint TEC-04, H12 | Dimensionamento | Coletar volumes do piloto. Não bloqueia a Fase 0 |
| INC-15 | Lacuna de negócio | A meta de "venda em até 5 min" não tem protocolo de medição definido | cap. 01, AC34 | Aceite da Fatia 01 | Definir o protocolo de medição (início/fim, exclusões) no aceite da fatia |

---

## 5. Etapa 2: diagnóstico técnico

### 5.1 Estado do repositório [OBS]
- **Visibilidade:** privado. Branch padrão `main`. Sem licença declarada (coerente com software proprietário). Issues habilitadas.
- **Histórico:** 6 commits, todos documentais, de 14/12/2026 (`1de3acf` → `9007aec`), feitos pelo Product Owner.
- **Branches:**
  - `main` (`9007aec`);
  - `claude/brave-galileo-2r8n4v` (branch de sessão, igual a `main`);
  - `docs/fase-00-diagnostico` (esta entrega).
- **Pull Requests:** nenhum até esta entrega. **GitHub Actions:** 0 workflows.
- **Branch protection:** leitura negada à integração (403). Rulesets indisponíveis no plano atual para repositório privado.

### 5.2 Matriz Existe × Documentado × A construir

| Aspecto | Existe no repositório [OBS] | Documentado [DOC] | A construir |
|---|---|---|---|
| Estrutura | `CLAUDE.md`, `README.md`, `docs/` com 4 arquivos | Estrutura sugerida no Adendo §2 | Estrutura de código e docs (seção 6.4) |
| Stack | **Ausente.** Sem `package.json`, `pyproject`, `go.mod`, `Dockerfile` etc. | TEC-01 sugere PWA TypeScript + PostgreSQL/Supabase como opção | ADR-001 e scaffolding |
| Dependências | **Nenhuma** | — | Lista mínima justificada por ADR |
| Frontend | Ausente | Caps. 21, 22, 32; UX-22/23/24; tokens 14/12 | Shell PWA, design system, telas |
| Backend | Ausente | Caps. 19, 20, 33; TEC-02/05 | API modular, serviços de domínio |
| Banco de dados | Ausente. Sem schema nem migrations | Entidades (Anexo A §5; cap. 33), estados (cap. 19) | ERD físico, migrations versionadas, RLS |
| Autenticação | Ausente | ACL-01 (conta individual, MFA para privilegiados, convite, revogação) | Supabase Auth ou equivalente (ADR-004) |
| Autorização | Ausente | ACL-02/03, cap. 18, cap. 28 (matriz **não homologada**) | Motor RBAC + escopo, negar por padrão |
| Auditoria | Ausente | CTL-04, Audit First | Trilha append-only |
| Integrações | Nenhuma | Meta, WhatsApp oficial, ElevenLabs, pagamentos, fiscal, laboratórios, Correios, CRM Viver de IA, Read AI | Portas/adaptadores; sandbox; **nenhuma contratada/verificada** |
| IA | Ausente | IA-01..04, níveis de autonomia, ferramentas internas | Gateway de ferramentas, auditoria de ações |
| Offline | Ausente | TEC-03, PNT-03, fase manual | Rascunho local mínimo + fila idempotente (posterior) |
| Testes | **Nenhum teste nem framework** | AC01–AC76; tipos de teste no `CLAUDE.md` §13 | Pirâmide de testes e matriz de rastreabilidade |
| CI/CD | Nenhum workflow | TEC-01 (CI, dev/staging/prod) | GitHub Actions (lint, type, testes, migrations) |
| Ambientes | Nenhum | dev/staging/prod segregados | Estratégia (seção 6.10) |
| Segurança/LGPD | Nenhum controle técnico; nenhum segredo encontrado na varredura [OBS, Anexo A, A8] | CFG-03/04, ACL, `CLAUDE.md` §10 | Controles, RIPD/DPIA, política de retenção |
| Design system | Tokens só em texto | `CLAUDE.md` §07; Adendo §1; cap. 32 | `tokens.json`, componentes e validação de contraste |
| Contratos API | Nenhum | Rotas ilustrativas (Adendo §5) | `docs/api/openapi.yaml` (candidato) |
| Documentação técnica | Governança e produto | — | ADRs, ERD, matriz de requisitos, ACCEPTANCE |

### 5.3 Conclusão do diagnóstico técnico
O projeto parte de zero em código. Isso **elimina riscos de legado** (nada a preservar ou migrar) e **desloca o risco para decisões**: stack, permissões, regras clínicas e financeiras, fornecedores. Pelo TEC-01 e pelo Adendo §3, a stack não deve ser escolhida de forma irreversível sem homologação. Por isso, a seção 6 apresenta alternativas com trade-offs e uma recomendação, não uma escolha consumada.

---

## 6. Etapa 3: proposta de arquitetura [PROP]

### 6.1 Drivers arquiteturais (derivados dos requisitos)

| Driver | Requisitos de origem | Consequência arquitetural |
|---|---|---|
| Autorização no servidor, escopo fino, negar por padrão | ACL-03, CFG-03, AC13/33/47/49/51/69/75 | API própria como ponto único de decisão; RLS como segunda barreira; testes de vazamento |
| Transações consistentes e idempotentes (venda → itens → OS → reserva → pagamento) | VND-04, TEC-02, AC02–04/06/08/09/43/46 | Comandos de domínio transacionais, chaves de idempotência, constraints únicas, locking otimista |
| Estados independentes e históricos imutáveis | Cap. 19, EST-03, CTL-04, TEC-05 | Tabelas de estado + eventos/ledger append-only; correções compensatórias |
| Auditoria transversal | CTL-04, Audit First | `audit_event` em toda mutação, com ator, escopo, antes/depois, correlação |
| Mobile first + rede instável | TEC-03, PNT-03, AC09/29/67 | PWA, rascunho local mínimo, fila com IDs estáveis do cliente, sem confirmar pagamento offline |
| Integrações desacopladas e não verificadas | PGT-03, CFG-02, TEC-06 | Portas/adaptadores, simuladores rotulados, webhooks assinados, outbox |
| IA restrita às mesmas permissões | IA-01, ACL-05, AC11/30/31/75 | IA chama as mesmas operações da API com a identidade do usuário; nunca acesso direto ao banco |
| Dados clínicos segregados | FOP-01/02, CFG-04 | Schema/tabelas separados, acesso mínimo, fora de logs, dashboards e prompts |
| Multientidade e franquias futuras | FRQ-01, RDE-01, CFG-05 | `legal_entity`/`organization` em todas as entidades operacionais desde o início |
| Equipe enxuta, governança forte | `CLAUDE.md` §04/05 | Monólito modular, uma linguagem, pouca infraestrutura |

### 6.2 Stack: recomendação e alternativas

**Recomendada: Opção A, monólito modular TypeScript + Supabase como plataforma de dados.**

| Camada | Proposta | Justificativa |
|---|---|---|
| Linguagem | TypeScript (strict), em todo o stack | Tipagem explícita (`CLAUDE.md` §06); tipos compartilhados entre contrato, API e UI; alinhada ao TEC-01 |
| Monorepo | pnpm workspaces (sem orquestrador extra no início) | Simplicidade; sem dependência redundante |
| Frontend | React + Vite como **PWA** (SPA), roteamento client-side, service worker para shell e fila offline | Offline e PWA mais simples que em framework SSR; UI 100% autenticada, sem necessidade de SEO; desacoplada da API (Contract First) |
| API | Node.js LTS com framework HTTP leve (Fastify, a confirmar na ADR-001) e validação de esquema que gera OpenAPI (ex.: Zod + gerador OpenAPI), **ou** OpenAPI escrito à mão com validação | Contract First; autorização centralizada; serviços de domínio testáveis sem banco |
| Domínio | Pacotes por bounded context (seção 6.3), sem dependência de framework | Separação de responsabilidades (`CLAUDE.md` §05) |
| Banco | PostgreSQL gerenciado (Supabase) | Relacional, constraints, transações, RLS, JSONB para metadados; TEC-01 |
| Migrations | SQL versionado pelo Supabase CLI (`supabase/migrations`) e query builder tipado (ex.: Kysely ou Drizzle, a decidir na ADR-003) | Migrations legíveis/revisáveis; rollback documentado por migration |
| Auth | Supabase Auth (convite, MFA TOTP, sessões revogáveis); a API valida o JWT e carrega memberships/escopos do banco | ACL-01; não confiar só em claims do token para escopo |
| Arquivos | Supabase Storage em buckets **privados**, URLs assinadas de curta duração, caminho por organização/evento/ano/mês/categoria | IA-02, FIN-06, CFG-04 |
| Jobs/outbox | Fila sobre o próprio Postgres (ex.: pg-boss ou graphile-worker, a decidir na ADR-006) e worker Node | Sem nova infraestrutura; outbox transacional |
| Testes | Vitest (unidade/integração), testes de RLS em SQL (pgTAP), Playwright (E2E desktop/mobile), axe-core (acessibilidade), validação de contrato contra o OpenAPI | `CLAUDE.md` §13 |
| CI | GitHub Actions: lint, typecheck, testes, migrations em banco efêmero, build | Sem custo adicional no volume inicial (confirmar cota do plano) |
| Observabilidade | Logs JSON estruturados com correlação e redação de dados sensíveis; health checks; ferramenta de APM a decidir | TEC-02 |

> As versões exatas e as bibliotecas finais serão fixadas na ADR-001, depois da aprovação, e registradas em lockfile. Esta proposta **não instala nada**.

**Alternativas avaliadas**

| Opção | Descrição | Prós | Contras | Avaliação |
|---|---|---|---|---|
| **A (recomendada)** | PWA React/Vite + API Node/TS modular + Supabase (Postgres/Auth/Storage) | Autorização e regras num só lugar testável; Contract First; RLS como defesa extra; uma linguagem; offline viável | Mais código que a opção B; exige operar e hospedar a API (decisão de hospedagem) | Melhor equilíbrio entre segurança, auditoria e simplicidade |
| B | "Supabase-cêntrica": cliente fala direto com PostgREST/RPC; regras em RLS, funções SQL e Edge Functions | Muito rápido para CRUD; menos infraestrutura | Regras críticas espalhadas em SQL/RLS/Edge; testes e auditoria de comandos compostos mais difíceis; OpenAPI derivado do schema, não de comandos de domínio; maior acoplamento ao fornecedor | Arriscada para venda/OS/pagamento/custódia. Útil só para leituras simples |
| C | Next.js full-stack (Server Actions/Route Handlers) + Supabase | Um único deploy; SSR | UI e domínio acoplados; Server Actions não formam contrato OpenAPI; PWA/offline mais complexo; atualizações frequentes do framework | Viável, mas pior para Contract First e para a IA consumir a mesma API |
| D | Backend Python (Django/FastAPI) ou PHP (Laravel) + PWA TS | Ecossistema maduro; admin pronto (Django) | Duas linguagens; tipos não compartilhados; diverge da sugestão TEC-01 | Só se houver preferência da equipe |
| E | Postgres sem Supabase (RDS/Cloud SQL + Auth próprio/Keycloak) | Controle total; sem dependência de BaaS | Mais trabalho de infraestrutura e auth; mais custo operacional | Manter como **plano de saída** (TEC-07); a opção A preserva a portabilidade porque usa SQL padrão |

**Por que não microsserviços:** o `CLAUDE.md` §05 e o TEC-01 proíbem antecipá-los. Os módulos se comunicam em processo, por interfaces e eventos de domínio (outbox), o que permite extrair serviços no futuro, se for necessário.

### 6.3 Arquitetura modular

```
┌─────────────────────────────────────────────────────────────────────┐
│ Apresentação: PWA (apps/web) · shell · design system · fila offline  │
└───────────────▲─────────────────────────────────────────────────────┘
                │ HTTPS + JWT · OpenAPI /api/v1 · Idempotency-Key
┌───────────────┴─────────────────────────────────────────────────────┐
│ Aplicação (apps/api): rotas → autenticação → AUTORIZAÇÃO (policy)    │
│   → comandos/consultas → transação → audit_event + outbox           │
├─────────────────────────────────────────────────────────────────────┤
│ Domínio (packages/domain-*): entidades, máquinas de estado,          │
│   invariantes, regras determinísticas (sem I/O)                      │
├─────────────────────────────────────────────────────────────────────┤
│ Persistência: PostgreSQL (Supabase) · RLS (defesa em profundidade)   │
│   · Storage privado                                                  │
├─────────────────────────────────────────────────────────────────────┤
│ Integrações (packages/adapters-*): portas + adaptadores + simuladores│
│   rotulados · webhooks assinados · worker de outbox/retentativas     │
├─────────────────────────────────────────────────────────────────────┤
│ IA (packages/ai-gateway): intenção → ferramenta = mesma API/policy   │
│   → nível de autonomia → auditoria (ai_action)                       │
└─────────────────────────────────────────────────────────────────────┘
Transversais: identity-access · audit · idempotency · files · observability
```

**Módulos (bounded contexts), em ordem de necessidade:**

| Módulo | Clusters | Entidades centrais | Fase |
|---|---|---|---|
| `identity-access` | CFG/ACL | user, membership, role, permission, scope_grant, session | F0 |
| `organization` | CFG/EVT/RDE | legal_entity, organization, unit, location, team, point, partner | F0/F1 |
| `audit` | CTL | audit_event (append-only) | F0 |
| `events` | EVT | event, event_shift (manhã/tarde), capacity | F1 |
| `crm` | COM | customer, customer_contact, lead, lead_source, consent_record | F1 |
| `scheduling` | COM | appointment, attendance (check-in), queue_entry | F1 |
| `catalog` | CFG/CAT | product, sku, lens_variant, price_version | F1 (mínimo) |
| `sales` | VND | sale, sale_item, discount_approval | F1 |
| `service-orders` | OPE/OS | service_order, custody_event, physical_tag, qr_token | F1 |
| `inventory` | EST | stock_location, stock_movement (ledger), stock_reservation | F1 (reserva) / F2 |
| `payments` | FIN/PGT | payment, payment_allocation, provider_transaction, evidence | F1 (manual) / F1-B |
| `clinical` | FOP | optical_prescription, measurement (schema segregado) | F1 (mínimo, sob H18) / F2 |
| `lab-logistics` | OPE/LAB/LOG | shipment_batch, shipment_item, quality_check, rework, delivery | F2 |
| `finance` | FIN | receivable, payable, expense, cash_session, reconciliation | F3 |
| `people` | RH | employee, shift, goal, commission_rule_version, commission_entry | F3 |
| `control` | CTL | incident, approval | F1 (mínimo) / F3 |
| `tasks` | WKS | task, task_event, rule | P1 |
| `intelligence` | IA | ai_action, document, extraction | F4 |
| `network` | RDE | channel, agreement_version, consignment_batch, settlement | P2 |

### 6.4 Estrutura de diretórios proposta

Ela adapta a sugestão do Adendo §2. **Os documentos oficiais não serão movidos** sem decisão (DEC-04).

```
olhai-os/
├── CLAUDE.md                         # governança (inalterado)
├── README.md                         # atualizar em PR autorizado
├── docs/
│   ├── OLHAI_OS_BLUEPRINT_MASTER_V2_2.md / .pdf   # oficiais, no lugar atual
│   ├── OLHAI_OS_ADENDO_V2_3_KICKOFF.md            # oficial
│   ├── arquitetura-inicial.md                     # oficial
│   ├── product/   REQUIREMENTS.md · DECISIONS.md · BACKLOG.md
│   ├── design/    tokens.json · screens/ (referências homologadas) · flows/
│   ├── architecture/ ERD.md · adr/ADR-0001-*.md …
│   ├── api/       openapi.yaml
│   ├── qa/        ACCEPTANCE.md (matriz AC → teste) · EVIDENCE/
│   └── handoffs/  FASE_0_DIAGNOSTICO.md
├── apps/
│   ├── web/       # PWA (React + Vite)
│   └── api/       # API HTTP + worker de outbox
├── packages/
│   ├── domain-<módulo>/   # regras puras por bounded context
│   ├── contracts/         # tipos gerados/validados a partir do OpenAPI
│   ├── ui/                # design system (tokens → componentes)
│   ├── adapters-<provedor>/ # portas, adaptadores e simuladores rotulados
│   └── config/            # lint, tsconfig, regras compartilhadas
├── supabase/
│   ├── migrations/        # SQL versionado (forward + plano de rollback)
│   ├── tests/             # testes de RLS (pgTAP)
│   └── seed/              # dados SINTÉTICOS ópticos
├── tests/e2e/             # Playwright (desktop + mobile)
└── .github/workflows/     # CI
```

### 6.5 Modelagem conceitual de dados (ERD) [PROP]

Convenções:
- IDs canônicos UUID v7 gerados na origem; o cliente pode gerar o ID em rascunho offline, para garantir idempotência.
- Toda entidade operacional tem `organization_id` (e `legal_entity_id` quando aplicável), `created_at/by`, `updated_at/by` e `version` para concorrência otimista.
- Dinheiro em `bigint` centavos + `currency`.
- Timestamps `timestamptz` UTC, com `occurred_at` separado de `recorded_at`/`recorded_by` (AC43).
- Movimentos físicos e financeiros em ledger append-only.

**Núcleo da Fatia 01:**

```mermaid
erDiagram
    LEGAL_ENTITY ||--o{ ORGANIZATION : possui
    ORGANIZATION ||--o{ UNIT : possui
    ORGANIZATION ||--o{ TEAM : possui
    ORGANIZATION ||--o{ EVENT : planeja
    EVENT ||--|{ EVENT_SHIFT : "manhã/tarde (capacidade)"
    USER ||--o{ MEMBERSHIP : tem
    MEMBERSHIP }o--|| ROLE : concede
    MEMBERSHIP ||--o{ SCOPE_GRANT : "org/unidade/evento/equipe"
    CUSTOMER ||--o{ CUSTOMER_CONTACT : tem
    CUSTOMER ||--o{ LEAD : "origem preservada"
    CUSTOMER ||--o{ APPOINTMENT : agenda
    EVENT_SHIFT ||--o{ APPOINTMENT : "ocupa vaga"
    APPOINTMENT ||--o| ATTENDANCE : "Chegou (idempotente)"
    CUSTOMER ||--o{ SALE : compra
    EVENT ||--o{ SALE : "evento de origem"
    USER ||--o{ SALE : vendedor
    SALE ||--|{ SALE_ITEM : contém
    SALE_ITEM ||--o| SERVICE_ORDER : "1 OS por par (quando aplicável)"
    SERVICE_ORDER ||--|| QR_TOKEN : "identificador opaco"
    SERVICE_ORDER ||--o{ CUSTODY_EVENT : "trilha física"
    SERVICE_ORDER }o--o| PHYSICAL_TAG : "embalagem numerada (H07)"
    SERVICE_ORDER }o--o| OPTICAL_PRESCRIPTION : "ref. restrita (schema clínico)"
    SALE_ITEM }o--|| PRICE_VERSION : "preço/custo vigentes"
    PRICE_VERSION }o--|| SKU : de
    SKU ||--o{ STOCK_MOVEMENT : ledger
    STOCK_LOCATION ||--o{ STOCK_MOVEMENT : "origem/destino"
    SALE_ITEM ||--o| STOCK_RESERVATION : reserva
    SALE ||--o{ PAYMENT_ALLOCATION : recebe
    PAYMENT ||--|{ PAYMENT_ALLOCATION : aloca
    PAYMENT ||--o{ PAYMENT_EVIDENCE : comprovante
    PAYMENT }o--o| PROVIDER_TRANSACTION : "NSU/StoneID quando houver"
    AUDIT_EVENT }o--|| USER : ator
    IDEMPOTENCY_KEY }o--|| USER : "escopo do comando"
    OUTBOX_EVENT }o--|| ORGANIZATION : escopo
```

**Estados independentes** (do cap. 19, preservados): pedido, pagamento, OS física, qualidade, exceções da OS, despesa, ocorrência, aprovação e sincronização. Cada um tem coluna e trilha próprias. O Kanban (KPR) é uma consulta sobre `service_order` + `custody_event` + `quality_check` (TEC-05).

**Invariantes candidatas a constraint no banco:**
- `UNIQUE (organization_id, idempotency_key)` em comandos (AC06/08/09/43/46).
- `attendance` única por `appointment` (AC38).
- Reserva ativa única por unidade física/SKU-local, com verificação de saldo disponível na mesma transação (AC04).
- `physical_tag` vinculada a no máximo um item ativo (cap. 07, AC45).
- `Σ payment_allocation ≤ total da venda`, com saldo derivado e nunca armazenado de forma divergente (AC02/22).
- `provider_transaction` única por `(provider, external_id)` (AC08).
- `qr_token` aleatório e não enumerável, sem dados pessoais (cap. 11, AC26).

**Domínios posteriores:** as tabelas do Anexo A §5 e do cap. 33 ficam preservadas como inventário lógico (lab/logística, financeiro, RH, controladoria, IA, rede). O ERD detalhado de cada fatia será produzido em `docs/architecture/ERD.md` antes da respectiva migration.

### 6.6 Estratégia de utilização do Supabase [PROP]

| Recurso | Uso proposto | Não usar para |
|---|---|---|
| Postgres | Fonte única de verdade; constraints; transações; ledger | Lógica de domínio complexa em triggers |
| RLS | **Defesa em profundidade:** toda tabela com RLS habilitada e política "negar tudo" + políticas por `scope_grant`; a API usa um papel de serviço restrito ao schema da aplicação **e** propaga o contexto do usuário (`set_config('app.user_id'…)`) para que o RLS também filtre | Ser a única barreira (a autorização principal fica na API) |
| Auth | Contas individuais, convite, MFA TOTP para privilegiados, revogação de sessão no desligamento (AC27/50) | Armazenar papéis/escopos em claims longos (escopo vem do banco a cada requisição, com cache curto) |
| Storage | Buckets privados por organização; URLs assinadas curtas; metadados no banco | Buckets públicos; QR com dados pessoais |
| PostgREST/Realtime | Inicialmente **desabilitados ou restritos** para tabelas de domínio; Realtime só em projeções seguras (ex.: painel do evento) após ADR | Acesso direto do cliente a tabelas transacionais |
| Edge Functions | Não previstas no início (evitar dois runtimes de backend) | Regras críticas |
| Projetos | Um projeto por ambiente (dev, staging, prod); local via Supabase CLI | Compartilhar projeto entre ambientes |
| Backups | PITR/backup do plano escolhido + **teste de restauração** documentado (AC32) | Presumir backup sem testar |

**Condições para homologar o Supabase** (DEC-02):
- titularidade da conta na organização Olhaí! (TEC-07);
- região de dados (preferência Brasil, por LGPD/latência; confirmar disponibilidade);
- plano e custo (**nenhum serviço pago será criado sem autorização**);
- DPA/contrato de operador (LGPD);
- plano de saída para Postgres padrão (opção E).

### 6.7 Contratos de API e endpoints candidatos [PROP]

São **candidatos**: não são definitivos até a homologação (Adendo §4/§5; `arquitetura-inicial` §08).

**Convenções propostas:**
- Prefixo `/api/v1`; JSON; versionamento por caminho.
- Autenticação Bearer (JWT); autorização por ação + escopo + campo.
- Erros em `application/problem+json` (RFC 9457) com `code` estável e `correlation_id`.
- Paginação por cursor; filtros explícitos.
- **Idempotência:** header `Idempotency-Key` obrigatório em todo POST de comando. Repetir com o mesmo corpo devolve a mesma resposta; repetir com corpo diferente devolve `409`.
- **Concorrência:** `version`/`If-Match` em transições (AC55).
- Toda mutação gera `audit_event`.
- Respostas nunca retornam campos fora da permissão do usuário.

| # | Método e rota | Finalidade | Autorização (candidata) | Idempot. | AC |
|---|---|---|---|---|---|
| 1 | `GET /api/v1/me` | Perfil, memberships, escopos efetivos e permissões | Autenticado | — | AC27/50 |
| 2 | `GET /api/v1/events` · `GET /api/v1/events/{id}` | Eventos no escopo | `event:read` + escopo | — | AC49 |
| 3 | `GET /api/v1/events/{id}/shifts` | Turnos, capacidade e ocupação | `schedule:read` | — | AC20/38 |
| 4 | `GET /api/v1/customers?q=` | Busca autorizada (nome, telefone, ref.); CPF só se permitido | `customer:search` | — | AC01/13 |
| 5 | `POST /api/v1/customers` | Cadastro mínimo; detecção de duplicidade → revisão | `customer:create` | Sim | AC01 |
| 6 | `POST /api/v1/appointments` | Reserva de vaga no turno | `appointment:create` | Sim | AC20 |
| 7 | `POST /api/v1/appointments/{id}/check-in` | "Chegou": presença única; aviso se o agendamento for de outro evento | `attendance:create` + evento próprio | Sim (natural) | AC38 |
| 8 | `POST /api/v1/sales` | **Comando único transacional**: venda + itens + OS por par + QR + reservas + acordo de pagamento | `sale:create` + evento; desconto por alçada | Sim | AC02/03/04/34/41 |
| 9 | `GET /api/v1/sales/{id}` | Venda com totais, pago, saldo e OS vinculadas | `sale:read` + escopo | — | AC02 |
| 10 | `POST /api/v1/sales/{id}/payments` | Registro **manual** de pagamento com evidência e referência externa opcional; status pendente até conferência quando incerto | `payment:record` | Sim | AC02/21/22/41/43 |
| 11 | `GET /api/v1/sales/{id}/payments` | Pagamentos e alocações | `payment:read` | — | AC02 |
| 12 | `GET /api/v1/work-orders/{id}` · `GET /api/v1/work-orders/by-qr/{token}` | OS com estados independentes e timeline; campos clínicos só com permissão | `work_order:read` + campo | — | AC13/26 |
| 13 | `POST /api/v1/work-orders/{id}/transitions` | Transição validada no servidor (estado, papel, custódia, versão) | `work_order:transition:<tipo>` | Sim + `If-Match` | AC06/54/55 |
| 14 | `GET /api/v1/dashboard/summary?event_id=&period=` | KPIs reproduzíveis com recorte, origem, atualização e pendências | `dashboard:read` + escopo | — | AC18/48/49/71 |
| 15 | `GET /api/v1/audit-events` | Consulta de auditoria | `audit:read` | — | CTL-04 |
| 16 | `POST /api/v1/webhooks/{provider}` | **Futuro (Fatia 01-B)**: recebimento assinado; dedupe por ID externo | Assinatura do provedor | Sim | AC08 |

As rotas 2, 4, 5, 6, 8, 11, 12 e 14 reaproveitam os exemplos ilustrativos do Adendo §5. As demais são acréscimos propostos.

**Integrações externas:** nenhum endpoint de fornecedor foi ou será inventado. Os contratos ficam como **portas internas** (ex.: `PaymentProvider.createCharge`, `.getStatus`, `.refund`, `.parseWebhook`) até existirem a documentação oficial e o sandbox do fornecedor escolhido.

### 6.8 Design system e componentes reutilizáveis [PROP]

**Tokens aprovados (14/12) [DOC]:** `white #FFFFFF`, `cloud #F7F7F7`, `border #EAEAEA`, `muted #858585`, `graphite #252525`.

**Contraste medido (WCAG 2.x) [OBS, cálculo]:**

| Par | Razão | AA texto normal (4,5) | AA texto grande/UI (3,0) |
|---|---|---|---|
| Graphite sobre White | 15,33:1 | Aprova | Aprova |
| Graphite sobre Cloud | 14,31:1 | Aprova | Aprova |
| White sobre Graphite (botão primário) | 15,33:1 | Aprova | Aprova |
| Muted `#858585` sobre White | **3,69:1** | **Reprova** | Aprova |
| Muted `#858585` sobre Cloud | **3,44:1** | **Reprova** | Aprova |
| Border `#EAEAEA` sobre White | 1,20:1 | — | **Reprova** para borda de campo essencial (WCAG 1.4.11) |
| Verde `#278348` sobre White | 4,74:1 | Aprova | Aprova |
| Vermelho `#D64545` sobre White | 4,38:1 | **Reprova (marginal)** | Aprova |
| Amarelo `#D4A41D` sobre White | 2,30:1 | Reprova | Reprova |
| Tangerina `#E98135` sobre White | 2,74:1 | Reprova | Reprova |
| Graphite sobre Amarelo | 6,66:1 | Aprova | Aprova |
| Graphite sobre Tangerina | 5,59:1 | Aprova | Aprova |
| Roxo `#8962CD` / Azul `#5275B5` sobre White | 4,48:1 / 4,59:1 | Marginal / Aprova | Aprova |

**Recomendações (sujeitas à aprovação de design, sem alterar o layout homologado):**
- Criar `text-secondary` ≥ 4,5:1 (ex.: `#6B6B6B`, 5,33:1).
- Restringir Muted a texto ≥ 18,66 px em negrito/24 px, placeholders e ícones decorativos.
- Campos de formulário com borda de contraste ≥ 3:1, ou realce de foco claro.
- Amarelo e tangerina como fundo/realce com texto grafite.
- Vermelho para texto só em tamanho grande, ou ajustado.
- Todo status com ícone + texto.

**Componentes base (Fase 0):**
- AppShell (sidebar recolhível + topbar com nova ação, busca, alertas, seletor de escopo e indicador de conexão/pendências);
- Button (primário grafite, secundário, ghost, destrutivo com confirmação), IconButton;
- Input/Select/Combobox com label e erro;
- Card; StatusBadge (ícone + texto + cor semântica);
- Table/List com estados; EmptyState, Skeleton, ErrorState, ForbiddenState, OfflineBanner, SyncBadge;
- Drawer (Smart Drawer é **proposta** a homologar), Tabs, Toast, ConfirmDialog;
- KPI Card (recorte, origem, atualização, "não aplicável" para divisão por zero);
- QR Display/Scanner (posterior).

Os **11 estados universais** do cap. 21 viram contrato de componente: carregando, vazio, erro recuperável, sem permissão, offline, pendente de sync, conflito/duplicidade, sucesso confirmado, aguardando aprovação, bloqueado e cancelado.

**Fonte de verdade:** `docs/design/tokens.json` (formato W3C Design Tokens), que gera variáveis CSS. Há um teste automatizado de contraste dos pares de tokens no CI.

### 6.9 Segurança, LGPD e isolamento de dados [PROP]
- **Identidade:** conta individual; proibido login compartilhado; MFA obrigatório para administração, financeiro e controladoria; sessões revogáveis; convite com expiração (ACL-01/05).
- **Autorização:** RBAC (papéis acumuláveis) + ABAC por escopo (entidade jurídica, organização, unidade, evento, equipe, ponto, registro atribuído) + permissões por campo (clínico, financeiro, salarial). Matriz em **tabela versionada**, não em código. Padrão: **negar**.
  - Enquanto a matriz não for homologada (H17), só serão configurados os perfis estritamente necessários à fatia, com permissões explicitamente aprovadas. **Sem acesso amplo provisório** (Adendo §3).
- **Validação em todas as superfícies:** API, busca, exportação, anexos/URLs assinadas, IA, cache e links diretos (ACL-03). Testes negativos automatizados (AC13/33/47/49/51/69/75).
- **Dados clínicos:** schema `clinical` separado, acesso mínimo, nunca em logs, dashboard, busca irrestrita, QR ou prompts de IA sem necessidade (FOP-02, CFG-04).
- **Auditoria:** `audit_event` append-only, sem UPDATE/DELETE para o papel da aplicação; registra leituras de dados sensíveis e exportações (CTL-04).
- **Segredos:** nunca no repositório; variáveis por ambiente; `.env.example` sem valores; varredura de segredos no CI.
- **Logs:** estruturados, com redação de PII (CPF, telefone, receita), `correlation_id`.
- **LGPD:** mapa de dados e bases legais, RIPD/DPIA para dados de saúde, retenção/descarte, contratos de operador (Supabase, WhatsApp, ElevenLabs etc.), atendimento a direitos do titular. **Depende de validação jurídica (H12).** Este relatório não é parecer jurídico.
- **GitHub:** sem branch protection técnica confirmada no plano atual (R-03). Recomenda-se avaliar plano que permita proteger `main`, ou outra mitigação equivalente.

### 6.10 Estratégia de ambientes [PROP]

| Ambiente | Finalidade | Dados | Integrações | Deploy |
|---|---|---|---|---|
| Local | Desenvolvimento | Seeds **sintéticos** | Simuladores rotulados | Manual |
| Dev (compartilhado) | Integração contínua de PRs | Sintéticos | Simuladores/sandboxes | Automático a partir de branch de integração (a definir) |
| Staging/homologação | UAT, piloto com perfis representativos (Adendo §6) | Sintéticos; dados reais só com autorização e base legal | **Sandboxes** oficiais | Manual, com aprovação |
| Produção | Operação | Reais | Reais, ligadas uma a uma após homologação | **Somente com autorização expressa do PO** (`CLAUDE.md` §16) |

Cada ambiente tem projeto Supabase, credenciais e domínio próprios. As migrations são aplicadas na ordem local → dev → staging → prod, com plano de rollback por migration e backup antes de produção.

### 6.11 Integrações externas [DOC + PROP]

| Integração | Status documental | Abordagem proposta | Bloqueio |
|---|---|---|---|
| Pix/cartão/boleto/crédito (ResultPay, Luri, SouFácil são candidatos; Stone citada) | Não homologado (H04) | Porta `PaymentProvider` + simulador rotulado; Fatia 01-A com registro manual + evidência | H04 |
| WhatsApp oficial / Júlia | Decidido como canal; integração não validada | Porta `MessagingChannel`; **nenhum disparo real** sem autorização (`CLAUDE.md` §16) | H11, opt-out (AC19) |
| ElevenLabs (voz) | Provedor decidido; conexão não testada | Porta `VoiceAgent`; webhooks assinados | H11 |
| Meta Ads (leads) | Canal inicial | Importação por API ou planilha validada | H11 |
| CRM Viver de IA / Chatwoot | A inspecionar | **Inspeção antes** de qualquer integração; não duplicar cadastro | H11, TEC-01 |
| Fiscal (NF-e/NFC-e) | Regras pendentes | Porta `FiscalIssuer`; bloqueio/contingência, nunca emissão simulada (AC35/74) | H10 |
| Laboratórios | Não homologados | Portal restrito (LAB-04) antes de API | H06 |
| Correios | Evolução futura | Manual primeiro | H08 |
| Read AI (atas) | Referência | Fora do escopo inicial | — |
| n8n | Opcional para automações externas | **Não** para transações críticas (TEC-01) | — |

Padrões obrigatórios: assinatura de webhook, deduplicação por ID externo, retentativas com backoff, fila de falhas, eventos fora de ordem, reconciliação, credenciais só no servidor, nenhum PAN/CVV (PGT-03).

### 6.12 Inteligência artificial [PROP]
- **Gateway de ferramentas** (`packages/ai-gateway`): cada ferramenta é um wrapper de um comando ou consulta da API, executado **com a identidade e o escopo do usuário solicitante**. Não há credencial privilegiada para a IA.
- **Níveis de autonomia 1/2/3** (IA-01) como metadado obrigatório de cada ferramenta. Nível 3 exige aprovação humana com alçada e segregação (AC31).
- **Defesa contra prompt injection:** conteúdo de documentos e mensagens marcado como dado não confiável; ferramentas não aceitam instruções de elevação; testes de AC11 e AC75.
- **Auditoria:** `ai_action` (intenção, ferramenta, entradas resumidas sem dados clínicos, resultado, aprovação, custo, erro, correlação).
- **Provedor de modelo:** **não decidido**. A escolha (e o tratamento de dados pessoais pelo provedor) é decisão material (ADR-010, H11/H12).
- **Fase:** a arquitetura de permissões nasce na F0 (IA-01 é P0 de arquitetura). As ferramentas executoras entram na F4. Nenhuma interface de IA deve anunciar capacidade não implementada (Anexo A, Fase 4).

### 6.13 Performance e escalabilidade [PROP]
- **Escala esperada no piloto [INF]:** até cinco eventos simultâneos/dia (EVT-04); lotes da ordem de centenas de OS por semana (exemplos do cap. 12). Volumes modestos para um Postgres único. Os números reais ainda faltam (INC-14).
- **Metas a definir com dados (TEC-04):** p95 de API, tempo de carregamento do PWA em 4G, SLO de disponibilidade, RPO/RTO. Proposta inicial para discussão: p95 < 300 ms em leituras de tela operacional; venda registrada (excluindo espera de provedor) dentro da meta de 5 min (AC34).
- **Técnicas:**
  - índices por escopo + status + data;
  - paginação por cursor;
  - projeções para Kanban e dashboard com registro de corte e atualização (TEC-05);
  - bundle do PWA dividido por rota;
  - imagens (foto de armação) comprimidas no cliente e servidas por URL assinada.
- **Escala futura:** réplicas de leitura e extração de módulos só com evidência de necessidade.

### 6.14 Testes e versionamento [PROP]
- **Pirâmide:**
  - unidade (domínio puro: máquinas de estado, cálculos de saldo e comissão);
  - integração (API + Postgres real efêmero);
  - **testes de RLS e de autorização negativa**;
  - contrato (requisições e respostas validadas contra `openapi.yaml`);
  - E2E Playwright em viewport desktop e mobile;
  - acessibilidade (axe);
  - concorrência (reservas e transições simultâneas);
  - falha de rede e reenvio (idempotência).
- **Rastreabilidade:** `docs/qa/ACCEPTANCE.md` liga cada AC → requisito → teste(s) → evidência (commit + saída de CI). Um AC só é marcado TESTADO com execução registrada.
- **Dados:** seeds sintéticos ópticos rotulados (`SYNTHETIC`). Proibidos dados reais em seeds, fixtures e logs.
- **Versionamento:**
  - SemVer no produto;
  - commits convencionais (`feat/fix/docs/refactor/test/chore/perf`);
  - branches `feature/*`, `fix/*`, `docs/*`, `refactor/*`;
  - PR obrigatório; sem merge na `main` sem autorização; sem force push;
  - ADRs numeradas e imutáveis (substituídas por nova ADR).
- **CI mínimo:** lint, typecheck, testes, migrations em banco efêmero, contraste de tokens e varredura de segredos.

### 6.15 Estimativa de complexidade por etapa [PROP]

A escala é relativa: **P** (pequena), **M** (média), **G** (grande), **GG** (muito grande). **Não é compromisso de prazo.** Depende das decisões pendentes e será refinada por fatia.

| Etapa | Complexidade | Principais fatores |
|---|---|---|
| F0.1 Documentos de fundação (ADRs, REQUIREMENTS, ACCEPTANCE, tokens.json) | P–M | Depende das decisões DEC-01..07 |
| F0.2 Scaffolding monorepo + CI + qualidade | M | Escolhas de ferramentas |
| F0.3 Supabase local/dev + baseline de schema (org, identidade, escopo, auditoria, idempotência, outbox) + RLS deny-all + testes | G | Segurança e testes de vazamento |
| F0.4 Shell PWA + design system base + estados universais + dashboard **mock identificado** | M–G | Fidelidade à referência visual (ausente: INC-04) |
| F0.5 OpenAPI base + modelo de erro + `/me` | P–M | — |
| Fatia 01-A (venda rastreável, pagamento manual) | GG | Transação composta, concorrência, offline mínimo, 2 pares, autorização |
| Fatia 01-B (pagamento sandbox) | G | Depende de H04 e da qualidade do sandbox |
| Fatia 02 (custódia, lote, laboratório, qualidade, retirada, Kanban) | GG | Muitos estados e permissões externas (lab) |
| Fatia 03 (conciliação, caixa, despesas, compras, comissões, DRE, CRM/WhatsApp/voz, fiscal) | GG+ | Integrações reais e regras contábeis/fiscais |
| Fatia 04 (IA: consulta, OCR com revisão, ocorrências) | G | Avaliação, segurança de prompt, custo |
| Fatia 05 (escala, canais P2/P3) | GG | Contratos, fiscal e multi-entidade |

---

## 7. Etapa 4: roadmap de implementação [PROP]

### 7.1 Princípios do roadmap
- Seguir o roadmap documental (Blueprint caps. 24 e 34; Adendo §4–§6). Este plano o **detalha em PRs**, sem substituí-lo.
- A ordem de homologação de design P0 do Adendo §4 é seguida: (1) shell → (2) CRM/cliente → (3) agenda/check-in → (4) venda/OS/QR → (5) laboratório/qualidade/entrega → (6) conciliação → (7) dashboards.
- Segurança, auditoria e mobile mínimo são fundação, não extras.
- Cada PR é pequeno, reversível, testado e documentado.

### 7.2 Fase 0: sequência de PRs proposta (somente após aprovação deste diagnóstico)

| PR | Branch sugerida | Conteúdo | Depende de | Gate |
|---|---|---|---|---|
| F0-01 | `docs/fundacao-adrs` | ADR-001..00N; `REQUIREMENTS.md` (Anexo B), `ACCEPTANCE.md` (Anexo C), `DECISIONS.md` (H01–H24 + DEC), `tokens.json`, README atualizado | Aprovação deste relatório + DEC-01..07 | Revisão do PO e do Buddy |
| F0-02 | `chore/monorepo-ci` | Monorepo, lint/format/typecheck, Vitest, CI, varredura de segredos, `.env.example` | ADR-001 | CI verde |
| F0-03 | `feature/db-baseline` | Supabase local, migrations de organização/identidade/escopo/auditoria/idempotência/outbox, RLS deny-all, seeds sintéticos, testes pgTAP | ADR-002/003/004/005 | Testes de vazamento verdes |
| F0-04 | `feature/api-baseline` | API com auth, policy engine, problem+json, correlação, health, `/me`; `openapi.yaml` base; testes de contrato | F0-03 | Testes de autorização negativa |
| F0-05 | `feature/web-shell` | PWA, AppShell responsivo, componentes base, estados universais, rotas canônicas dos 12 clusters (só os autorizados aparecem; o restante fica rotulado "planejado"), **dashboard mock identificado** | F0-02, referência visual (INC-04) | Screenshots desktop/mobile + axe |
| F0-06 | `chore/environments` | Projetos dev/staging (sem prod), pipeline de migrations, documentação de execução local | DEC-02 (titularidade/custos) | Aprovação do PO para criar recursos |

### 7.3 Primeira fatia vertical recomendada: Fatia 01-A, "venda rastreável com pagamento manual"

**Fluxo:** evento (com turnos) → busca/cadastro único do cliente → agendamento → check-in "Chegou" → venda com 2 pares → 2 OS com QR opaco → reserva de estoque das armações no local do evento → pagamento de entrada registrado manualmente com evidência (Pix R$ 200), saldo R$ 500 em aberto → painel do evento (agendados, confirmados, presentes, vendas, pago × saldo).

**Requisitos cobertos (parcial, recorte mínimo):** EVT-02, COM-05, COM-07, VND-01..04, EST-02 (reserva), PGT-05, DSH-01/02 (evento), ACL-01/03, CTL-04, TEC-02, LOG-01 (campos de origem e retirada).

**ACs-alvo da fatia:**

| AC | Cenário |
|---|---|
| AC01 | Cliente duplicado → revisão, um registro lógico |
| AC02 | 700/200/500 |
| AC03 | Dois pares → duas OS |
| AC04 | Dupla reserva → conflito |
| AC06 | QR repetido no check-in ou na transição → uma movimentação |
| AC13/AC49 | Escopo de evento e praça |
| AC20 | Turno lotado e encaixe |
| AC34 | Medição do tempo de venda (protocolo a definir) |
| AC38 | Eventos simultâneos e presença idempotente |
| AC41 | Venda sem sinal ou 100% boleto mantém o acordo |
| AC43 | Lançamento posterior preserva datas e autores; reenvio único |

**Fora da Fatia 01-A (vai para 01-B ou depois):**
- cobrança via provedor e webhooks (AC08, AC21);
- offline com fila no dispositivo (AC09; na 01-A só idempotência de reenvio pelo servidor);
- ficha óptica completa (somente referência restrita, sob H18);
- fiscal; WhatsApp/voz reais; laboratório.

**Pré-requisitos de negócio mínimos da fatia:**
- campos obrigatórios da OS e do item (armação/lente);
- regra de desconto e alçada (ou "sem desconto" na fatia);
- perfis vendedor, gerente itinerante, pós-venda/recepção e diretoria com permissões explícitas;
- política de reserva (quando reservar e quando liberar);
- protocolo de medição dos 5 minutos.

### 7.4 Bloqueios que precisam ser resolvidos antes de programar

| ID | Bloqueio | Bloqueia | Responsável sugerido |
|---|---|---|---|
| B-01 | Aprovação da stack (ADR-001) | Todo código | PO + Buddy |
| B-02 | Homologação do Supabase: titularidade das contas, região, plano/custos, DPA (ADR-002, TEC-07) | F0-03, F0-06 | PO |
| B-03 | Autorização para criar recursos de nuvem (projetos dev/staging), mesmo gratuitos | F0-06 | PO |
| B-04 | Matriz **mínima** de permissões para os perfis da Fatia 01 (subconjunto de H17) | F0-04 (policy), Fatia 01 | PO + Buddy |
| B-05 | Referência visual homologada versionada no repo (INC-04) | F0-05 (fidelidade) | PO |
| B-06 | Tokens finais de texto secundário, borda e semânticos com contraste resolvido (INC-01..03) | F0-05 | PO/design |
| B-07 | Campos mínimos de OS/item/ficha óptica e catálogo-piloto (H09/H18) | Fatia 01 | Comercial + profissional habilitado |
| B-08 | Decisão sobre a inspeção do CRM Viver de IA (TEC-01): inspecionar antes ou registrar formalmente que não bloqueia a fundação | ADR-001 (formalmente) | PO |
| B-09 | Política de desconto e alçada na Fatia 01 (ou desconto desabilitado) | Fatia 01 | Comercial |
| B-10 | Mapa de rotas e navegação para o shell (INC-06): aceitar os 12 clusters como rotas canônicas provisórias | F0-05 | PO + Buddy |

### 7.5 Atividades reversíveis que podem começar logo após a aprovação do diagnóstico
- F0-01 (documentação: ADRs em rascunho, matriz de requisitos, matriz de aceite, `tokens.json` em proposta).
- F0-02 (scaffolding e CI), assim que a ADR-001 for aprovada. Não depende de contas externas.
- Protótipos de UI com **mocks rotulados** compatíveis com o contrato candidato (Adendo §4), sem regra pendente embutida.

---

## 8. Riscos

| ID | Risco | Prob. | Impacto | Mitigação proposta |
|---|---|---|---|---|
| R-01 | Começar a codificar com a matriz de permissões não homologada e criar acessos amplos "provisórios" | Média | Alto (vazamento de dados clínicos/financeiros) | Negar por padrão; permissões só por perfil aprovado; testes negativos no CI |
| R-02 | Implementar premissas históricas dos anexos (Google Ads, WhatsApp não oficial, sinal 30–50%, NF-e automática) | Média | Alto | Rastrear cada requisito ao corpo V2.2 (Anexo B); revisar PRs com essa checagem |
| R-03 | `main` sem proteção técnica confirmada (plano Free, repositório privado) | Média | Alto (merge ou force push acidental) | Avaliar plano que permita branch protection; enquanto isso, só PR com revisão do PO; nenhum agente faz merge |
| R-04 | Divergência visual por falta da referência homologada no repo | Alta | Médio | Versionar as imagens antes da F0-05 |
| R-05 | Contraste reprovado nos tokens atuais | Alta (medido) | Médio (acessibilidade, AC73) | Tokens complementares aprovados pelo PO |
| R-06 | Dependência de fornecedores não homologados (pagamentos, fiscal, WhatsApp, voz) atrasar a Fatia 01 | Alta | Médio | Pagamento manual com evidência na 01-A; adaptadores com simulador rotulado |
| R-07 | Duplicidade de venda/pagamento/OS em reenvio ou instabilidade de rede | Média | Alto (financeiro) | Idempotency-Key + constraints únicas + testes de concorrência e reenvio |
| R-08 | Lógica crítica espalhada em RLS/triggers (se adotada a opção B) | Média | Alto | Opção A: regras na API; RLS só como defesa extra |
| R-09 | Dados pessoais/clínicos reais em seeds, logs ou prompts | Baixa | Muito alto (LGPD) | Seeds sintéticos rotulados; redação de logs; revisão de PR; varredura |
| R-10 | Dependência do fornecedor de BaaS (Supabase) | Média | Médio | SQL padrão, migrations próprias, plano de saída (opção E), titularidade Olhaí! |
| R-11 | Escopo amplo (115 requisitos, 76 ACs) pressionar entregas grandes | Alta | Médio | Fatias finas; gate de aceite por fatia (Adendo §6) |
| R-12 | Meta de venda em 5 min não atingida pela UX | Média | Médio | Medir desde a Fatia 01 (AC34); poucos campos; reaproveitar dados do agendamento |
| R-13 | Integração com CRM Viver de IA exigir remodelagem do cadastro de cliente | Baixa–Média | Médio | Inspecionar cedo (B-08); manter `customer` canônico com IDs externos mapeados |
| R-14 | Ausência de SLO/RPO/RTO impedir gate de produção | Alta | Médio | Definir com dados do piloto (H12) antes do gate de produção |

---

## 9. Decisões pendentes para o Product Owner

Cada item tem uma recomendação da engenharia. **Nenhuma está aprovada.**

| ID | Decisão | Recomendação [PROP] | Urgência |
|---|---|---|---|
| DEC-01 | Stack tecnológica | Opção A (seção 6.2), formalizada na ADR-001 | Bloqueante |
| DEC-02 | Supabase: homologar, com titularidade da conta Olhaí!, região, plano e DPA | Homologar com as condições da seção 6.6; criar dev/staging só com autorização | Bloqueante para o banco |
| DEC-03 | Versionar no repositório as referências visuais (desktop 19.33.37; IMG_0591.jpeg) | Anexar em `docs/design/screens/` | Bloqueante para o shell |
| DEC-04 | Estrutura de `docs/` | Manter os oficiais no lugar; criar subpastas só para novos artefatos | Alta |
| DEC-05 | Substituição formal dos tokens do cap. 32 pelos de 14/12 (tema claro) | Registrar como decisão de design; escuro segue pendente (H24) | Alta |
| DEC-06 | Tokens complementares de acessibilidade (texto secundário ≥ 4,5:1; borda de campo ≥ 3:1; texto grafite sobre amarelo/tangerina) | Aprovar ajuste sem alterar o layout homologado | Alta |
| DEC-07 | Escala semântica completa (verde, amarelo, tangerina, vermelho, roxo e azul para categorias) | Homologar os hex propostos no Adendo após o ajuste de contraste | Média |
| DEC-08 | Matriz mínima de permissões da Fatia 01 (vendedor, gerente itinerante, pós-venda/recepção, diretoria) | Buddy especifica; PO homologa | Bloqueante para a Fatia 01 |
| DEC-09 | Recorte da Fatia 01-A (pagamento manual; offline adiado para 01-B) | Aprovar o recorte da seção 7.3 | Alta |
| DEC-10 | Inspeção do CRM Viver de IA antes da stack (TEC-01) | Registrar que a fundação não depende dele e inspecionar antes da integração comercial (Fatia 03) | Alta |
| DEC-11 | Proteção da `main` (plano GitHub) | Avaliar habilitar branch protection; até lá, merge só pelo PO | Média |
| DEC-12 | Hospedagem da API e do PWA (custos) | Decidir em ADR própria; **nenhum serviço pago criado sem autorização** | Antes da F0-06 |
| DEC-13 | Provedor de modelo de IA em runtime | Adiar para a Fatia 04; registrar critérios (LGPD, custo, região) | Baixa agora |

As decisões de negócio H01–H24 seguem no registro do Blueprint. As que afetam as primeiras fatias são H04, H05 (já decidida em parte), H09, H11, H12, H14, H17, H18 e H24.

---

## 10. ADRs necessárias

| ADR | Título | Status |
|---|---|---|
| ADR-0001 | Stack e arquitetura: monólito modular TypeScript (PWA + API) | Proposta |
| ADR-0002 | Plataforma de dados: Supabase (Postgres, Auth, Storage) e plano de saída | Proposta |
| ADR-0003 | Estratégia de migrations, acesso a dados e rollback | Proposta |
| ADR-0004 | Identidade, autenticação, MFA e sessões | Proposta |
| ADR-0005 | Modelo de autorização (RBAC + escopo + campo; deny-by-default; RLS como defesa em profundidade) | Proposta |
| ADR-0006 | Auditoria, idempotência, outbox e fila no Postgres | Proposta |
| ADR-0007 | Contratos HTTP: OpenAPI, versionamento, problem+json, paginação, concorrência | Proposta |
| ADR-0008 | Design tokens e acessibilidade (fonte única `tokens.json`, testes de contraste) | Proposta |
| ADR-0009 | Estratégia offline e sincronização (escopo por fatia) | Proposta (posterior) |
| ADR-0010 | Gateway de IA: ferramentas, autonomia, auditoria e provedor | Proposta (posterior) |
| ADR-0011 | Padrão de adaptadores de integração e simuladores rotulados | Proposta |
| ADR-0012 | Ambientes, CI/CD e gestão de segredos | Proposta |
| ADR-0013 | Dados clínicos: segregação, acesso e retenção | Proposta (depende de H12/H18) |

---

## 11. Próximos passos recomendados
1. **PO:** revisar este diagnóstico e homologar, ajustar ou rejeitar as decisões DEC-01..DEC-13.
2. **PO:** anexar as referências visuais homologadas ao repositório (DEC-03).
3. **Buddy (Produto e Arquitetura):** revisar as propostas técnicas (seções 6–7), especificar a matriz mínima de permissões e os campos mínimos de OS/catálogo da Fatia 01.
4. **Claude Code**, após aprovação: abrir o PR F0-01 (ADRs + matrizes de requisitos/aceite + tokens) e seguir a sequência da seção 7.2, um PR por vez, com evidências.
5. **Nenhuma** programação funcional, instalação de dependências, criação de banco ou integração até a homologação explícita do PO.

---

## Anexo A: evidências reproduzíveis

Comandos executados na branch `docs/fase-00-diagnostico`, a partir do commit base `9007aec`. Todos são de leitura, exceto a criação deste arquivo.

**A1. Árvore e estado Git**
```bash
git status && git branch -a && git log --oneline
find . -path ./.git -prune -o -type f -print
```
Resultado:
- 6 arquivos: `CLAUDE.md`, `README.md` e 4 em `docs/`. Nenhum arquivo oculto além de `.git`.
- 6 commits: `1de3acf`, `8206c91`, `5968776`, `5adf161`, `24c33c1`, `9007aec`.
- Nenhuma imagem (`.png/.jpg/.jpeg`) no repositório.

**A2. Integridade**
```bash
sha256sum CLAUDE.md README.md docs/*
file docs/*
pdfinfo docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.pdf
```
Resultado:
- Hashes na seção 3.1.
- Markdown UTF-8 válido.
- PDF 1.4 com 84 páginas, título "OLHAI OS - Blueprint Master V2.2", criado em 12/12/2026 07:11:50 UTC.

**A3. Requisitos, ACs e decisões**
```bash
head -756 docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md | grep -oE '\*\*[A-Z0-9]{2,5}-[0-9]{2}( \[[^]]*\])?' | sort -u
grep -oE 'AC[0-9]{2}' docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md | sort -u | wc -l   # 76
grep -oE '^\| H[0-9]{2}' docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md | sort -u          # H01..H24
```

**A4. Equivalência PDF × Markdown**
```bash
pdftotext -layout docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.pdf <scratch>/bp.txt
```
Resultado:
- Os identificadores `XXX-NN` coincidem.
- A diferença inicial em CFG-04, COM-07, CPR-02 e LOG-02 vinha de quebra de linha ("CFG- 04"), confirmada no texto normalizado.
- AC03/04/06/12/16/17 aparecem quebrados em coluna ("AC0 … 4"), confirmados pelos textos dos cenários.

**A5. GitHub (API REST)**
```bash
gh api repos/EDHA1984/olhai-os --jq '{private,visibility,default_branch,license}'
gh api repos/EDHA1984/olhai-os/branches/main/protection
gh api repos/EDHA1984/olhai-os/rulesets
gh api "repos/EDHA1984/olhai-os/pulls?state=all" --jq length
gh api repos/EDHA1984/olhai-os/actions/workflows --jq .total_count
```
Resultado:
- `private: true`, `default_branch: main`, `license: null`.
- Protection: HTTP 403 "Resource not accessible by integration".
- Rulesets: HTTP 403 "Upgrade to GitHub Pro or make this repository public".
- PRs: 0. Workflows: 0.

**A6. Contraste WCAG.** Fórmula de luminância relativa WCAG 2.x, executada com Python local descartável fora do repositório. Resultados na seção 6.8.

**A7. Ausência de stack**
```bash
ls -la ; ls -la docs
```
Resultado: nenhum `package.json`, lockfile, `Dockerfile`, `supabase/`, `.github/`, `.env*` ou arquivo de código.

**A8. Varredura simples de segredos**
```bash
grep -rniE '(api[_-]?key|secret|password|token)\s*[:=]\s*\S{8,}|-----BEGIN' --exclude-dir=.git .
```
Resultado: nenhuma ocorrência nos arquivos preexistentes. É uma varredura heurística; ela não substitui uma ferramenta dedicada no CI.

---

## Anexo B: inventário de requisitos por domínio (corpo V2.2) [DOC]

Prioridades como constam no Blueprint. Status de todos: **PROPOSTO** (especificação) e **não implementado**.

| Domínio | Requisitos (prioridade) |
|---|---|
| DSH | DSH-01 (P0), DSH-02 (P0), DSH-03 (P1), DSH-04 (P0), DSH-05 (P0) |
| COM | COM-01 a COM-08 (P0) |
| VND | VND-01 a VND-05 (P0) |
| PGT | PGT-01 a PGT-05 (P0) |
| FIN/FIS | FIN-01 (P0), FIN-02 (P0), FIN-03 (P0), FIN-04 (P0), FIN-05 (P1), FIN-06 (P0), FIN-07 (P0), FIS-02 (P0) |
| EST/CPR | EST-01 (P0), EST-02 (P0), EST-03 (P0), EST-04 (P1), CPR-01 (P0), CPR-02 (P1; recebimento manual rastreável P0), CPR-03 (P1) |
| LAB/QLD | LAB-01 a LAB-05 (P0), LAB-06 (P1), QLD-02 (P0) |
| LOG/POS | LOG-01 a LOG-03 (P0), POS-01 (P0), POS-02 (P1), POS-03 (P1), POS-04 (P1) |
| EVT | EVT-01 (P0), EVT-02 (P0), EVT-03 (P0), EVT-04 (P1), EVT-05 (P0), EVT-06 (P1) |
| RH/PAT | RH-01 a RH-04 (P0), RH-05 (P1), PAT-01 (P1; controle básico P0) |
| CTL | CTL-01 a CTL-04 (P0), CTL-05 (P1) |
| IA | IA-01 (P0 arquitetura; P1 execução ampliada), IA-02 (P0), IA-03 (P1), IA-04 (P1) |
| CFG | CFG-01 a CFG-04 (P0), CFG-05 (P1/P2) |
| FOP/CAT | FOP-01 (P0), FOP-02 (P0), FOP-03 (P1), CAT-02 (P0) |
| ACL | ACL-01 a ACL-05 (P0) |
| TSK/KPR/KBN | TSK-01 (P1; mínimo P0 para exceções), TSK-02 (P1), KPR-01 (P0), KPR-02 (P0), KBN-01 (P1) |
| RDE e distribuição | RDE-01 (D/P0 fundação), RDE-02 (P2), CSG-01 (P2), CSG-02 (P2), B2B-01 (P2), REV-01 (P2), PNT-01 a PNT-03 (P2), ABS-01 (P2) |
| PRFMC | PRFMC-01 (P1) |
| FRQ | FRQ-01 (P0 arquitetura; P3 interfaces), FRQ-02 (P3) |
| TEC | TEC-01 a TEC-05 (P0), TEC-06 (P0/P2), TEC-07 (P0) |
| UX | UX-22 (P0), UX-23 (P0), UX-24 (P1) |

Total: 115 requisitos identificados no corpo vigente (84 com prioridade P0 total ou parcial; ver comando A3). Os módulos sem ID próprio (ex.: barra global, recepção [D], fechamento em campo [D]) são regras descritivas dos capítulos 02–20 e ficam preservados por referência ao capítulo.

---

## Anexo C: mapa dos critérios de aceite AC01–AC76 [DOC]

Fatia sugerida [PROP]: **F01** = Fatia 01 (A/B); **F02** = custódia; **F03** = controladoria/comercial; **F04** = IA; **P1/P2/P3** = evoluções; **F0** = fundação (transversal).

| AC | Tema resumido | Fatia sugerida |
|---|---|---|
| AC01 | Lead duplicado → um registro lógico | F01 (cliente) / F03 (Meta) |
| AC02 | Pedido 700/200/500 → saldo correto | F01 |
| AC03 | Dois óculos → duas OS | F01 |
| AC04 | Dupla reserva → conflito | F01 |
| AC05 | 300/285 → 15 OS identificadas | F02 |
| AC06 | QR repetido → uma movimentação | F01/F02 |
| AC07 | Reprovados → bloqueio/refação | F02 |
| AC08 | Webhook repetido/fora de ordem | F01-B |
| AC09 | Venda offline sem duplicidade | F01-B |
| AC10 | Nota repetida → revisão | F03/F04 |
| AC11 | Instrução maliciosa em documento | F04 (testes de base em F0) |
| AC12 | Estorno sem alçada → negado | F03 |
| AC13 | Laboratório de outra praça → negado | F0/F02 |
| AC14 | Entrega com saldo → regra | F02 |
| AC15 | Fechamento com OS abertas → pendências | F02/F03 |
| AC16 | Repasse divergente → ocorrência | F03 |
| AC17 | Cancelamento pós-produção → histórico | F02/F03 |
| AC18 | KPI reproduzível | F01 (painel) |
| AC19 | Opt-out WhatsApp | F03 |
| AC20 | Agenda lotada/encaixe | F01 |
| AC21 | Crédito negado/pendente | F01-B |
| AC22 | Parcelas/estorno parcial | F01-B/F03 |
| AC23 | Despesa já paga e rateada | F03 |
| AC24 | Lote parcial com QR inesperado | F02 |
| AC25 | Entrega duplicada/item reprovado | F02 |
| AC26 | Link de rastreio enumerado/revogado | P1 (QR opaco desde F01) |
| AC27 | Desligamento → sessão revogada | F0 |
| AC28 | Comissão após cancelamento | F03 |
| AC29 | Evento sem rede e conflito de estoque | F01-B/F02 |
| AC30 | IA com valor incerto → revisão | F04 |
| AC31 | Aprovação sem segregação → bloqueio | F03/F04 |
| AC32 | Backup restaurado | F0 (antes de produção) |
| AC33 | Exportação fora de escopo | F0/F03 |
| AC34 | Venda de referência em 5 min | F01 |
| AC35 | Fiscal falha → pendente | F03 |
| AC36 | Compra parcial | F03 |
| AC37 | Voz após 2 min | F03 |
| AC38 | Eventos simultâneos/check-in idempotente | F01 |
| AC39 | 3 previstas/2 despachadas/1 recebida | F02 |
| AC40 | Lembrete de véspera/Correios | F02/F03 |
| AC41 | Sem sinal/100% boleto/cartão no saldo | F01 |
| AC42 | Fechamento/comissão 2% de 200 | F03 |
| AC43 | Lançamento manual posterior | F01 |
| AC44 | Pós-venda sem relatórios restritos | F0/F02 |
| AC45 | Armações iguais/vínculo físico | F02 |
| AC46 | Compra 980 + 20 | F03 |
| AC47 | Vendedor tenta extrato/DRE de outra equipe | F0/F03 |
| AC48 | Ranking sem dados restritos | P1 |
| AC49 | Filtro de praça não autorizada | F0/F01 |
| AC50 | Desligamento redistribui tarefas | F0/P1 |
| AC51 | Parceiro/lab/franqueado em outro ponto | F02/P2 |
| AC52 | Regra dispara duas vezes → uma tarefa | P1 |
| AC53 | Tarefa vencida escalona | P1 |
| AC54 | Kanban pula etapas → bloqueio | F02 |
| AC55 | Dois operadores na mesma OS | F02 |
| AC56 | Recebimento parcial; Kanban = lista | F02 |
| AC57 | Refação reprova par | F02 |
| AC58 | OCR com eixo incerto | F04 |
| AC59 | Catálogo incompatível/preço fora de vigência | F01 (mínimo) |
| AC60 | Solar pronto sem OS | F01/P2 |
| AC61 | Remessa consignada não gera venda | P2 |
| AC62 | 32 de 50 → giro 64% | P2 |
| AC63 | Atacado + sell-out sem dupla receita | P2 |
| AC64 | Inventário 16 × 18 | F02/P2 |
| AC65 | Reposição parcial em trânsito | P2 |
| AC66 | Carrinho com caixa divergente | P2 |
| AC67 | Rede cai no quiosque | P2 |
| AC68 | Revendedor encerra parceria | P2 |
| AC69 | Franquia acessa outra entidade | F0 (isolamento) / P3 |
| AC70 | Venda cancelada após ranking | P1 |
| AC71 | 315 × R$ 700 = R$ 220.500 | F01 (painel) / P1 |
| AC72 | Semântica positiva de queda de refação | F0 (design system) |
| AC73 | Tema, zoom, teclado e contraste | F0 (design system) |
| AC74 | Documento fiscal não homologado → bloqueio | F03 |
| AC75 | IA fora do escopo → nega e registra | F04 (arquitetura em F0) |
| AC76 | Sell-out × receita própria × custódia | P2 |

---

**Status final deste documento:** PROPOSTO. Aguarda homologação do Product Owner antes de qualquer implementação.

*OLHAÍ! OS — Missão 001 | Foundation · Fase 0 — Diagnóstico.*
