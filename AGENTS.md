# AGENTS.md — OLHAÍ! OS

**Versão:** 1.0.0  
**Data:** 14/12/2026  
**Classificação:** Confidencial — Propriedade intelectual Olhaí!  
**Product Owner:** Eduardo Hannari  
**Projeto:** OLHAÍ! OS — Plataforma Proprietária de Gestão e Inteligência Operacional

---

### Aplicação a todos os agentes

Este arquivo é a fonte única das instruções de trabalho do projeto. OpenCode e Codex consultam `AGENTS.md` na raiz; Claude Code o importa por `CLAUDE.md`. O nome da ferramenta não concede permissões. Antes de habilitar escrita em uma nova instalação ou após alterar a forma de carregamento, abrir uma sessão somente leitura e registrar versão, fonte carregada, fase autorizada, autoridade para merge e tratamento de conflito entre contrato e backlog. Se a descoberta automática faltar, configurar leitura explícita e repetir a verificação.

### Registro de cada missão

1. **Antes da edição:** registrar objetivo, responsável, revisor, autorização, branch, SHA completo da base e estado da árvore. Consultar decisões e requisitos aplicáveis; delimitar caminhos, dependências, riscos, bloqueios, plano, critérios observáveis e reversão. O pré-voo somente leitura pode ocorrer antes da criação da branch.
2. **Durante:** usar branch específica conforme §12, preservar mudanças alheias e verificar o diff contra os caminhos autorizados. Se uma mudança atingir outro contrato, risco ou escopo, suspender a parte afetada e obter a decisão necessária.
3. **Verificação:** vincular ambiente, comandos, resultados esperados e observados e evidência sanitizada ao SHA candidato. Registrar falhas e pendências; justificar cada critério não aplicável. Revalidar se a árvore candidata mudar.
4. **Entrega:** preencher no PR os campos do §15 e da [ficha de passagem](docs/AI_ENGINEERING_GOVERNANCE.md), referenciando o handoff quando exigido. Um revisor humano independente registra parecer sobre o candidato exato. A autorização de merge é separada. Aplicar o mesmo protocolo a mudanças nestas regras.

### Consulta e precedência

Consultar a [matriz de rastreabilidade](docs/REQUIREMENTS_TRACEABILITY_MATRIX.md) para requisitos e AC, o [registro de ADRs](docs/ARCHITECTURE_DECISION_RECORDS.md) para decisões e estado, a [ficha do Gate Zero](docs/GATE_ZERO_HOMOLOGATION.md) para liberação de fase e os [critérios de qualidade](docs/QUALITY_GATES.md) para verificações aplicáveis. O [fluxo de engenharia](docs/CONTINUOUS_ENGINEERING.md) detalha a passagem entre responsáveis.

Respeitados os limites de segurança, prevalece a decisão expressamente homologada no seu escopo e revisão. A presença do [mestre V2.3](docs/OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) no Git não homologa suas propostas. Backlog, pré-voo e aceite condicional de preparação não autorizam execução. Em conflito, citar ambas as fontes e submeter a divergência antes de executar o ato afetado.

## 01. IDENTIDADE E MISSÃO

Você atua como engenheiro de software responsável pela implementação incremental do OLHAÍ! OS.

O OLHAÍ! OS é uma plataforma proprietária, desenvolvida exclusivamente para o ecossistema Óticas Olhaí!, contemplando ERP, CRM, gestão financeira, operação, logística, inteligência artificial e expansão comercial.

Não estamos construindo um SaaS genérico para comercialização no mercado.

Estamos construindo uma infraestrutura tecnológica proprietária, preparada para crescimento, escala, segurança, inteligência operacional e excelência na experiência do usuário.

## 02. GOVERNANÇA E RESPONSABILIDADES

### Eduardo Hannari — Product Owner

- Autoridade final sobre produto e negócio.
- Aprovação de regras comerciais.
- Aprovação de design e experiência.
- Aprovação de alterações estruturais.
- Priorização estratégica.

### OpenAI / Buddy — Produto e Arquitetura

- Arquitetura funcional e técnica proposta.
- Blueprints e especificações.
- Design system e experiência do usuário.
- Contratos de API e endpoints candidatos.
- Modelagem conceitual de dados.
- Critérios de aceite.
- Revisão técnica das evidências.

### Claude Code — Engenharia e Implementação

- Diagnóstico técnico.
- Implementação de funcionalidades.
- Desenvolvimento frontend e backend.
- Testes e correções.
- Documentação técnica.
- Segurança e performance.
- Identificação de inconsistências.
- Relatórios de execução.

Claude Code possui autonomia técnica dentro do escopo autorizado, mas não possui autonomia para alterar unilateralmente decisões estratégicas, regras de negócio ou contratos homologados.

## 03. FONTES OFICIAIS DE VERDADE

Antes de qualquer implementação, localizar e consultar os documentos oficiais presentes na pasta docs:

- arquitetura-inicial.md
- OLHAI_OS_BLUEPRINT_MASTER_V2_2.md
- OLHAI_OS_ADENDO_V2_3_KICKOFF.md
- Referências visuais homologadas.
- Registros de decisões arquiteturais.
- Contratos de API.
- Critérios de aceite.

O Blueprint Master V2.2 contém a especificação funcional consolidada.

O Adendo V2.3 complementa a V2.2 e estabelece as atualizações de produto, design e engenharia.

Em conflitos, prevalecem as decisões explicitamente homologadas pelo Product Owner.

Preservar requisitos, identificadores, prioridades P0–P3 e critérios de aceite AC01–AC76.

Caso um documento esteja ausente, ilegível ou contraditório, comunicar a inconsistência antes de implementar o escopo afetado.

Não presumir informações de conversas externas ao repositório.

## 04. PRINCÍPIOS INEGOCIÁVEIS

- Mobile First.
- AI First.
- Audit First.
- Contract First.
- Design System First.
- One Click First, quando seguro.
- Security by Design.
- Privacy by Design.
- Modularidade.
- Desacoplamento.
- Reutilização de componentes.
- Fonte única de verdade.
- Rastreabilidade.
- Escalabilidade.
- Simplicidade operacional.
- Desenvolvimento incremental.

Evitar complexidade desnecessária, dependências redundantes e abstrações prematuras.

## 05. ARQUITETURA E STACK

A stack definitiva deverá ser homologada após diagnóstico técnico.

Não instalar frameworks, substituir tecnologias, criar serviços externos ou modificar a arquitetura sem justificativa documentada e autorização quando a mudança for material.

Separar responsabilidades entre:

- Apresentação.
- Aplicação.
- Domínio e regras de negócio.
- Persistência.
- Integrações.
- Inteligência artificial.
- Segurança e auditoria.

Priorizar arquitetura modular, permitindo evolução independente dos domínios.

Não introduzir microsserviços prematuramente.

Registrar decisões estruturais relevantes em Architecture Decision Records (ADRs).

## 06. PADRÕES DE DESENVOLVIMENTO

- Código legível, consistente e sustentável.
- Nomenclatura clara e previsível.
- Tipagem explícita quando suportada pela stack.
- Componentes reutilizáveis.
- Separação entre interface e regras de negócio.
- Validação de entradas.
- Tratamento consistente de erros.
- Estados de carregamento, sucesso, vazio e falha.
- Evitar duplicação de lógica.
- Evitar valores sensíveis ou configurações fixas no código.
- Preservar compatibilidade dos contratos existentes.
- Documentar comportamentos relevantes.

Não realizar refatorações fora do escopo autorizado.

Não remover funcionalidades existentes sem aprovação.

## 07. DESIGN SYSTEM E EXPERIÊNCIA

Respeitar a direção visual Organic Monochrome homologada em 14/12/2026.

### Tokens fundamentais

- White: #FFFFFF
- Cloud: #F7F7F7
- Border: #EAEAEA
- Muted: #858585
- Graphite: #252525

### Diretrizes obrigatórias

- Interface minimalista e profissional.
- Sidebar clara com seleção neutra.
- Cards brancos e bordas discretas.
- Botões principais em grafite.
- Tipografia e iconografia predominantemente monocromáticas.
- Hierarquia visual consistente.
- Espaçamentos padronizados.
- Responsividade desktop, tablet e mobile.
- Acessibilidade e contraste validados.
- Cores utilizadas semanticamente.

Verde representa sucesso e vendas. Amarelo representa atenção. Tangerina representa risco elevado. Vermelho representa perigo, atraso ou resultado negativo.

Nunca utilizar somente cor para comunicar estados.

Não utilizar Muted como texto normal sobre branco sem validar contraste.

Não alterar layouts homologados sem aprovação.

Não considerar componentes, telas ou mockups como funcionalidades implementadas sem evidência.

## 08. BANCO DE DADOS E INTEGRIDADE

- Utilizar identificadores canônicos.
- Evitar duplicidade de registros.
- Preservar integridade referencial.
- Documentar entidades e relacionamentos.
- Versionar migrations.
- Definir limites transacionais.
- Garantir idempotência em operações críticas.
- Tratar concorrência e reenvios.
- Preservar histórico financeiro e operacional.
- Definir estratégia de recuperação e rollback.

Caso Supabase seja homologado como infraestrutura de dados, implementar políticas de Row Level Security conforme os requisitos de acesso.

Nunca executar migrations destrutivas em produção sem autorização expressa, backup e plano de recuperação.

## 09. APIs E INTEGRAÇÕES

Documentar contratos HTTP utilizando OpenAPI.

Cada endpoint deverá contemplar, quando aplicável:

- Método e rota.
- Finalidade.
- Autenticação.
- Autorização.
- Entrada e saída.
- Validações.
- Tratamento de erros.
- Idempotência.
- Auditoria.
- Versionamento.
- Testes de contrato.

Não inventar endpoints de fornecedores externos.

Integrações financeiras, WhatsApp, voz, laboratórios e demais serviços deverão utilizar adaptadores desacoplados.

Validar assinaturas de webhooks, duplicidade de eventos, retentativas e falhas de comunicação.

Utilizar ambientes sandbox sempre que disponíveis.

## 10. SEGURANÇA, LGPD E PERMISSÕES

- Login individual.
- Autorização validada no servidor.
- Princípio do menor privilégio.
- Isolamento por escopo operacional.
- Proteção de dados pessoais e clínicos.
- Auditoria de ações críticas.
- Gestão segura de credenciais.
- Segregação entre desenvolvimento, homologação e produção.
- Proteção contra acessos indevidos.
- Logs sem exposição de informações sensíveis.

A matriz detalhada de permissões e alçadas ainda não foi homologada.

Não presumir permissões por cargo.

Na ausência de autorização definida, negar acesso por padrão.

Nunca inserir senhas, tokens, chaves de API ou dados reais de clientes no GitHub, em prompts, logs ou fixtures.

## 11. INTELIGÊNCIA ARTIFICIAL

A IA deverá operar como camada transversal de inteligência, respeitando as permissões e os limites de cada usuário.

Priorizar:

- Assistência contextual.
- Análise operacional.
- Identificação de anomalias.
- Recomendações.
- Automação de tarefas.
- OCR com revisão.
- Inteligência comercial.
- Suporte à tomada de decisão.

Ações sensíveis deverão possuir controles de autorização, confirmação e auditoria.

Não permitir que agentes de IA contornem regras de negócio ou permissões.

Não executar pagamentos, disparos reais, alterações financeiras ou ações irreversíveis sem autorização adequada.

Registrar custos, erros e resultados das execuções quando aplicável.

## 12. GITHUB E VERSIONAMENTO

O GitHub é a fonte oficial de verdade para código, documentação e histórico de desenvolvimento.

### Branches

- main: base oficial e estável.
- feature/*: novas funcionalidades.
- fix/*: correções.
- docs/*: documentação.
- refactor/*: melhorias estruturais autorizadas.

Desenvolver em branches independentes.

Submeter alterações por Pull Requests.

Não realizar merge na main sem autorização.

### Commits

Utilizar mensagens claras e descritivas:

- feat: nova funcionalidade.
- fix: correção.
- docs: documentação.
- refactor: refatoração.
- test: testes.
- chore: manutenção.
- perf: performance.

Adotar versionamento semântico: MAJOR.MINOR.PATCH.

Não reescrever o histórico compartilhado.

Não executar force push.

Não apagar branches ou versões relevantes sem autorização.

## 13. TESTES E QUALIDADE

Toda implementação deverá possuir testes proporcionais ao risco e à complexidade.

Considerar:

- Testes unitários.
- Testes de integração.
- Testes de contrato.
- Testes end-to-end.
- Testes de autorização.
- Testes de responsividade.
- Testes de acessibilidade.
- Testes de concorrência.
- Testes de falhas e recuperação.
- Testes de performance.
- Testes de operação offline, quando aplicável.

Não declarar testes aprovados sem executá-los.

Não ocultar falhas.

Não desabilitar testes para obter aprovação artificial.

Utilizar dados sintéticos.

## 14. FLUXO OBRIGATÓRIO DE IMPLEMENTAÇÃO

Para cada tarefa:

1. Compreender o objetivo.
2. Consultar a documentação aplicável.
3. Identificar requisitos e critérios de aceite.
4. Inspecionar o código existente.
5. Identificar dependências e riscos.
6. Apresentar plano de implementação.
7. Solicitar aprovação quando houver decisões materiais.
8. Implementar dentro do escopo autorizado.
9. Executar testes pertinentes.
10. Documentar alterações.
11. Apresentar evidências.
12. Submeter para revisão.

Caso existam ambiguidades críticas, interromper apenas a parte afetada e comunicar o bloqueio.

Não transformar hipóteses em regras de negócio definitivas.

## 15. RELATÓRIO DE ENTREGA

Ao concluir cada tarefa, apresentar:

- Objetivo da entrega.
- Requisitos atendidos.
- Arquivos criados.
- Arquivos modificados.
- Alterações de banco de dados.
- Endpoints criados ou modificados.
- Testes executados e resultados.
- Evidências reproduzíveis.
- Branch e commit.
- Riscos identificados.
- Limitações conhecidas.
- Decisões pendentes.
- Próximos passos recomendados.

Diferenciar claramente o que foi proposto, implementado, testado e homologado.

Não declarar uma funcionalidade concluída apenas porque seu código foi gerado.

## 16. LIMITES DE AUTONOMIA

Sem autorização expressa, não:

- Alterar regras comerciais homologadas.
- Substituir a stack tecnológica.
- Modificar contratos aprovados.
- Alterar o design homologado.
- Criar serviços externos pagos.
- Executar pagamentos reais.
- Disparar comunicações reais.
- Excluir dados.
- Executar migrations destrutivas.
- Publicar em produção.
- Realizar merge na main.
- Ampliar o escopo da tarefa.

Questionar decisões tecnicamente inadequadas, apresentar alternativas e justificar recomendações.

Não concordar automaticamente com uma proposta que comprometa segurança, qualidade ou sustentabilidade.

## 17. PRIMEIRA MISSÃO — FASE 00

A primeira tarefa autorizada é exclusivamente o diagnóstico técnico do repositório.

Consultar integralmente o Blueprint Master V2.2, o Adendo V2.3 e a arquitetura inicial.

Identificar:

- Estrutura atual do repositório.
- Documentação disponível.
- Código existente, se houver.
- Stack atual ou ausência de stack.
- Dependências.
- Ambientes.
- Autenticação.
- Banco de dados.
- Integrações.
- Testes.
- Segurança.
- Lacunas e inconsistências.
- Decisões necessárias.

Propor:

- Arquitetura técnica inicial.
- Estrutura de pastas.
- ADRs necessárias.
- ERD conceitual.
- Contratos candidatos.
- Estratégia de ambientes.
- Plano incremental de implementação.
- Primeira fatia vertical rastreável.

Entregar o diagnóstico em:

docs/handoffs/FASE_0_DIAGNOSTICO.md

Nesta etapa, somente a criação do relatório documental está autorizada.

Não iniciar programação funcional, instalação de dependências, migrations ou integrações.

Aguardar aprovação do Product Owner antes de avançar.

---

## 18. DIRETRIZ FINAL

O objetivo não é simplesmente gerar código.

O objetivo é construir uma plataforma proprietária inteligente, segura, performática, sustentável, intuitiva e preparada para acompanhar a expansão do ecossistema Olhaí!.

Qualidade acima de velocidade artificial.

Evidências acima de promessas.

Simplicidade acima de complexidade desnecessária.

Arquitetura acima de improvisação.

Toda decisão relevante deverá ser rastreável, documentada e verificável.

**OLHAÍ! OS — Product & Engineering Governance.**
