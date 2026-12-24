# OLHAÍ! OS — Arquitetura Inicial

**Versão documental:** 0.1.0  
**Atualização:** 14/12/2026  
**Classificação:** Confidencial — propriedade intelectual Olhaí!  
**Status:** Foundation — pré-implementação

## 01. Visão do produto

O OLHAÍ! OS é uma plataforma proprietária de inteligência e gestão operacional, desenvolvida exclusivamente para o ecossistema Óticas Olhaí!.

A plataforma deverá centralizar processos comerciais, financeiros, operacionais, logísticos, administrativos e de inteligência artificial.

O software não será comercializado como SaaS independente. Sua arquitetura deverá contemplar a expansão da operação própria, parceiros, revendedores, distribuição B2B e futuras franquias com acesso controlado.

## 02. Documentação oficial e precedência

A implementação deverá respeitar integralmente:

- Blueprint Master V2.2 — 12/12/2026.
- Adendo V2.3 — 14/12/2026.
- Referências visuais homologadas pelo Product Owner.
- Registros de decisões arquiteturais.
- Contratos de API homologados.
- Critérios de aceite e regras de negócio.

O Adendo V2.3 complementa o Blueprint V2.2, sem eliminar requisitos anteriores.

Nenhuma inteligência artificial poderá substituir decisões aprovadas por interpretações próprias.

## 03. Governança do projeto

### Eduardo — Product Owner

Responsável pela visão estratégica, aprovação de escopo, experiência do usuário, regras comerciais e decisões de negócio.

### OpenAI / Buddy — Produto e Arquitetura

Responsável pela especificação de produto, arquitetura proposta, blueprints, contratos de API, design system, critérios de aceite e revisão das evidências de implementação.

### Claude Code — Engenharia

Responsável pela implementação incremental, programação, testes, documentação técnica, identificação de riscos e manutenção da qualidade do código.

Alterações estruturais relevantes deverão ser submetidas à aprovação do Product Owner.

## 04. Princípios fundamentais

- Mobile First.
- AI First.
- Audit First.
- One Click First, quando seguro.
- Contract First.
- Design System First.
- Desenvolvimento incremental por fatias verticais.
- Segurança por padrão.
- Fonte única de verdade.
- Modularidade e desacoplamento.
- Rastreabilidade operacional e financeira.
- Performance e escalabilidade.
- Operação limitada offline, conforme homologação.

## 05. Arquitetura macro

### Camada de apresentação

Interfaces responsivas, dashboard, componentes reutilizáveis, navegação contextual e experiências específicas por perfil.

### Camada de aplicação

Orquestração dos processos, serviços, validações, regras de negócio e contratos entre módulos.

### Camada de dados

Persistência, relacionamentos, integridade, autenticação, autorização, auditoria e armazenamento seguro.

### Camada de integrações

Adaptadores independentes para pagamentos, comunicação, inteligência artificial, laboratórios e serviços externos.

### Camada de inteligência

Automações, análise de dados, agentes especializados, OCR, recomendações e execução controlada.

A stack tecnológica definitiva deverá ser homologada após diagnóstico técnico.

## 06. Domínios funcionais

- Dashboard e indicadores.
- Workspace e tarefas.
- Comercial e CRM.
- Marketing, Growth e BDR.
- Clientes e agendamentos.
- Vendas e ordens de serviço.
- Financeiro e OlhaíPay.
- Estoque, compras e fornecedores.
- Laboratórios e qualidade.
- Logística e expedição.
- Eventos e praças.
- Pós-venda e garantias.
- Pessoas, equipes e patrimônio.
- Controladoria.
- Olhaí! Intelligence.
- Rede e expansão.
- Configurações e integrações.

Esta relação representa domínios funcionais, não o mapa definitivo da sidebar.

## 07. Design System

Direção visual aprovada em 14/12/2026: Organic Monochrome.

### Tokens fundamentais

- White: #FFFFFF
- Cloud: #F7F7F7
- Border: #EAEAEA
- Muted: #858585
- Graphite: #252525

### Diretrizes

- Fundo neutro e cards brancos.
- Sidebar clara com seleção cinza.
- Botões principais em grafite.
- Tipografia e iconografia predominantemente monocromáticas.
- Bordas discretas.
- Hierarquia visual objetiva.
- Cores utilizadas semanticamente.
- Verde para sucesso e vendas.
- Amarelo para atenção.
- Tangerina para risco elevado.
- Vermelho para atraso, perigo e resultados negativos.
- Acessibilidade e contraste validados.
- Não depender exclusivamente de cores para comunicar estados.

Preservar a referência visual desktop homologada em 14/12/2026.

## 08. Contratos e APIs

Adotar documentação OpenAPI para contratos HTTP.

Nenhum endpoint candidato deverá ser considerado definitivo antes de homologação.

Cada contrato deverá contemplar, quando aplicável:

- Identificação e finalidade.
- Método e rota.
- Autenticação e autorização.
- Estrutura de entrada e saída.
- Validação.
- Tratamento de erros.
- Idempotência.
- Auditoria.
- Versionamento.
- Critérios de aceite.

Não inventar endpoints ou capacidades de fornecedores externos.

## 09. Segurança e dados

- Login individual.
- Autorização validada no servidor.
- Princípio do menor privilégio.
- Isolamento de dados por escopo operacional.
- Auditoria de ações críticas.
- Proteção de dados pessoais e clínicos.
- Adequação à LGPD.
- Segredos fora do GitHub.
- Dados sintéticos em desenvolvimento e testes.
- Ambientes segregados.
- Backup e recuperação homologados.

A matriz detalhada de permissões e alçadas permanece pendente de aprovação.

## 10. GitHub e versionamento

O GitHub será a fonte oficial de verdade para código, documentação, contratos e histórico de desenvolvimento.

Diretrizes propostas:

- Repositório privado: olhai-os.
- Branch principal: main.
- Desenvolvimento em branches independentes.
- Alterações revisadas por Pull Requests.
- Commits descritivos.
- Versionamento semântico.
- Registro de decisões arquiteturais.
- Proibição de credenciais e dados reais no repositório.
- Nenhuma publicação automática em produção sem autorização.

## 11. Roadmap macro proposto

### Fase 00 — Foundation

Diagnóstico, governança, arquitetura, ambiente, contratos, segurança e design system.

### Fase 01 — Commercial

CRM, clientes, eventos, agendamentos e venda rastreável.

### Fase 02 — Operational

Ordens de serviço, estoque, laboratório, qualidade, logística e entrega.

### Fase 03 — Financial & Management

Pagamentos, conciliação, controladoria, indicadores e gestão.

### Fase 04 — Olhaí! Intelligence

IA contextual, OCR, agentes e automações controladas.

### Fase 05 — Scale & Expansion

Distribuição, revendedores, B2B, novas unidades e franquias.

Controles financeiros, de segurança e auditoria indispensáveis ao piloto deverão ser implementados antecipadamente, independentemente da fase.

## 12. Qualidade e homologação

Cada entrega deverá possuir:

- Requisitos identificados.
- Critérios de aceite.
- Testes pertinentes.
- Evidências reproduzíveis.
- Registro de commit.
- Documentação atualizada.
- Riscos e limitações conhecidos.
- Aprovação antes da liberação.

Uma interface visual não comprova funcionalidade implementada.

## 13. Primeira missão da engenharia

Realizar exclusivamente o diagnóstico inicial do repositório.

Identificar estrutura, dependências, stack, ambientes, segurança, documentação existente e possibilidades de implementação.

Entregar relatório técnico com evidências, riscos, decisões pendentes e proposta de execução da Fase 00.

Não iniciar implementação funcional, migrações ou integrações sem autorização.

## 14. Status inicial

- Blueprint Master V2.2: recuperado.
- Adendo V2.3: recuperado.
- Direção visual desktop: aprovada.
- Stack definitiva: pendente.
- Matriz detalhada de permissões: pendente.
- Contratos de API: pendentes de homologação.
- Diagnóstico técnico: pendente.
- Implementação funcional: não verificada.

Este documento é o índice inicial de governança e arquitetura. Não substitui o Blueprint Master nem seus requisitos e critérios de aceite.
