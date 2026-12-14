# OLHAÍ! OS — Adendo V2.3 | Product Design & Engineering
**14/12/2026 · Confidencial · Uso interno · Proposta de execução**

## 1. Precedência e status
Este adendo complementa `OLHAI_OS_BLUEPRINT_MASTER_V2_2.md` (12/12/2026), não o substitui. Preservar requisitos, IDs, AC01–AC76, prioridades P0–P3 e decisões abertas. Em conflito visual, prevalece a direção expressamente aprovada pelo Product Owner em 14/12. Novas propostas não são homologadas por constarem neste arquivo. Nenhum código, integração ou teste é declarado concluído.

- APROVADO: referência visual desktop de 14/12 (captura 19.33.37), base neutra White #FFFFFF, Cloud #F7F7F7, Border #EAEAEA, Muted #858585, Graphite #252525; ação principal grafite; seleção de menu cinza; cor pequena e semântica. Verde somente para vendas/sucesso; amarelo atenção; tangerina risco elevado; vermelho atraso/resultado negativo/perigo. Roxo e azul discreto para categorias/informação. Nunca depender só de cor.
- PROPOSTA: tokens complementares #278348, #D4A41D, #E98135, #D64545, #8962CD, #5275B5. Testar contraste; não usar Muted #858585 para texto normal sobre branco sem ajuste. Modo escuro e logo de software ainda precisam validação específica.
- PROPOSTA: submenus contextuais, Smart Drawer, Command Center, dashboard personalizado, Timeline 360°, central de tarefas, drill-down, IA contextual, filtros persistentes, mobile e microinterações. Direção bem recebida; homologar os fluxos, estados, componentes e regras antes de liberá-los.
- PENDENTE: mapa de navegação final. A V2.2 tem 12 clusters e consolida 15 módulos originais; o dashboard recente simplifica a sidebar. Não eliminar Workspace, Rede & Expansão, Configurações, Growth, compras, qualidade, fiscal ou outros requisitos por não aparecerem no mockup. Definir rotas e visibilidade por perfil, inclusive funções futuras.
- PENDENTE: matriz detalhada de permissões/alçadas; arquitetura/stack após inspeção; regras financeiras e clínicas; fornecedores e contratos; critérios de performance e operação offline.

## 2. Governança entre agentes
Eduardo: Product Owner, decisões comerciais, aprovação de UX e regras de negócio. OpenAI/Buddy: especificação de produto, protótipos, contratos, critérios de aceite, revisão das evidências. Claude Code: inspeção, implementação, testes, documentação e relatório de execução. Revisão humana/técnica independente antes de produção em domínios críticos.

Fonte de verdade: repositório privado sob controle Olhaí!. O Blueprint V2.2 e este adendo são base; documentos menores versionados registram decisões e contratos. Nenhuma IA deve assumir que outra conhece o contexto. Não modificar contratos aprovados, regras, stack ou escopo sem registrar decisão e obter aprovação quando material. Não substituir instruções AGENTS.md/CLAUDE.md existentes sem conciliação.

Estrutura sugerida (adaptar à base existente):
```
CLAUDE.md
docs/product/BLUEPRINT_MASTER_V2_2.md
docs/product/ADENDO_V2_3_KICKOFF.md
docs/product/REQUIREMENTS.md
docs/product/DECISIONS.md
docs/product/BACKLOG.md
docs/design/tokens.json
docs/design/screens/
docs/design/flows/
docs/architecture/ERD.md
docs/architecture/adr/
docs/api/openapi.yaml
docs/qa/ACCEPTANCE.md
docs/qa/EVIDENCE/
docs/handoffs/
```
Usar IDs de requisitos e critérios de aceite; status: PROPOSTO → HOMOLOGADO → EM IMPLEMENTAÇÃO → IMPLEMENTADO → TESTADO → ACEITO (BLOQUEADO quando necessário). Registrar commit, versão, evidência e pendências. Imagem aprovada deve ser preservada como referência no repositório. Não inserir segredos, dados clínicos ou dados pessoais reais em código, prompts, logs ou fixtures.

## 3. Fase 0 — primeira entrega do Claude Code
Primeira execução somente diagnóstico, sem alteração funcional: inventariar repo, stack, autenticação, CRM, dependências, banco, migrations, UI, integrações, testes, ambientes, segurança, instruções locais e situação Git. Se vazio, registrar isso e propor alternativas com trade-offs; não escolher stack irreversivelmente. Apresentar riscos, lacunas, plano por PR/fatia, proposta ERD e decisões necessárias. Separar observado de inferido.
Após aprovação do diagnóstico: preparar ambiente dev/staging, CI, testes, seeds sintéticos, tokens, shell responsivo, componentes básicos, roteamento, abstrações de autorização e auditoria, logs, tratamento de erro, conexão e documentação. Permissões por padrão negadas; não criar acesso amplo provisório. Implementar apenas dashboard mock identificado e componentes sem regra pendente. Preferir arquitetura modular simples conforme V2.2, não antecipar microsserviços.

## 4. Trabalho paralelo de design e contrato
Ordem de homologação P0: (1) shell, sidebar, tabs, busca e ação rápida; (2) CRM/cliente + drawer/timeline; (3) agendamento/check-in; (4) venda móvel, itens, pagamento e emissão de OS/QR; (5) laboratório, custódia/qualidade e entrega; (6) conciliação e exceções; (7) dashboard por perfil, tarefas e drill-down. Relatórios avançados, personalização ampla, IA executora e canais futuros evoluem conforme prioridades V2.2. Segurança, mobile mínimo e auditoria são fundação, não extras.
Para cada fluxo: história do usuário, escopo e permissão, tela/estados (vazio, loading, erro, offline, conflito, sucesso), entidades, campos, estados independentes, transições, contrato API, erros, critérios de aceite, evidências e decisão do PO. One Click para ações frequentes seguras; confirmar ações irreversíveis e financeiras.
Contrato API: OpenAPI para interfaces HTTP; schema, autenticação, autorização por ação/escopo/campo, paginação, idempotência, erros, concorrência, exemplos sintéticos, versão e testes de contrato. Endpoints internos são candidatos até homologação e inspeção da stack. Nunca inventar endpoints de terceiros. UI usa mocks gerados/compatíveis com o contrato antes de API pronta.

## 5. Fatia vertical 01 — venda rastreável
Sequência V2.2: evento → cliente/agenda → venda → pedido/OS individual por par óptico → QR → reserva de estoque → pagamento sandbox → dashboard. Vincular identificadores canônicos (cliente, lead, evento, venda, item, OS, estoque e pagamento); não duplicar cadastros nem ledger. Regras de venda, preço, ficha óptica, cancelamento, meios mistos, reserva e offline precisam homologação. Testar dois pares, duplicação/reenvio, falta de conexão, pagamento parcial e autorização negada.
Rotas REST internas meramente ilustrativas (não especificação definitiva): GET /api/v1/events; GET/POST /api/v1/customers; POST /api/v1/appointments; POST /api/v1/sales; GET /api/v1/work-orders/{id}; GET /api/v1/sales/{id}/payments; GET /api/v1/dashboard/summary. A orquestração da venda e geração das OS deve ser consistente e idempotente; não presumir que a interface deve executar uma sequência de gravações independentes. Definir comandos e limites transacionais após ERD e regras homologadas.
Fatia 02: custódia/estoque/lotes/laboratório, qualidade/refação e entrega. Fatia 03: conciliação/controladoria/comercial e integrações uma a uma. Fatia 04: IA de leitura autorizada, OCR com revisão e, depois, execução controlada. Fatia 05: escala e canais conforme V2.2. Controles críticos P0 e conciliação real antes de ativar dinheiro real; nenhum disparo real sem autorização.

## 6. Gate de aceite por fatia
- Design e regras do fluxo aprovados; contratos e permissões definidos para aquele escopo.
- UI fiel, responsiva, acessível; fluxos de erro/offline e recuperação testados.
- API e banco com migração/rollback, autorização no servidor, audit trail e testes de contrato, unidade, integração e E2E pertinentes; negativos e concorrência quando aplicáveis.
- Evidência reproduzível: commit, comandos e saídas de teste, screenshots desktop/mobile, dados sintéticos, limitações, decisões pendentes e próximos passos. Sem confundir mock com implementação.
- Piloto em staging com pessoas representativas de cada perfil; medir meta de venda em até 5 min, erros, retrabalho, tarefas concluídas e tempo de resposta. Validar SLO/RPO/RTO e critérios de lançamento com operação real. Não publicar produção automaticamente.

## 7. Prompt inicial para Claude Code
Leia o Blueprint V2.2 integralmente, este adendo V2.3 e as instruções locais. Trabalhe como engenheiro responsável pela implementação incremental do Olhaí! OS, produto proprietário interno. Sua primeira tarefa é APENAS diagnosticar o repositório, sem reescrever a arquitetura ou iniciar módulos. Informe o que existe, o que funciona com evidência, o que falta, incompatibilidades, segurança, stack atual, versão dos componentes e testes executáveis. Proponha a Fase 0, ERD inicial, ADRs necessárias, contratos candidatos e o plano da primeira fatia vertical. Indique decisões que bloqueiam implementação e atividades reversíveis que podem começar após aprovação. Preserve os requisitos e IDs existentes. Não invente integração, regra de negócio, permissão ou endpoint externo; não use dados reais, credenciais, produção ou dinheiro real. Não assuma que a aparência dos mockups significa funcionalidade pronta. Entregue `docs/handoffs/FASE_0_DIAGNOSTICO.md` com fatos observados, evidências, recomendações, riscos, questões abertas e PRs sugeridos. Aguarde aprovação do Product Owner antes de alterações funcionais, migrações ou novos serviços.

## 8. Fontes e limites
Base: Blueprint Master V2.2, seções 02, 20, 24, 32, 33, 34; decisões de design e UX da conversa de 14/12/2026. Referências: https://code.claude.com/docs/en/overview (CLAUDE.md); https://openapis.org/what-is-openapi/ (contratos HTTP). Não houve inspeção do repositório nesta elaboração; stack, estimativas, contratos e permissões não são homologados. Este arquivo é um adendo separado; o original não foi alterado.
