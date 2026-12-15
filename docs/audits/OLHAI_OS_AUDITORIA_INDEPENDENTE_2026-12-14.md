# OLHAÍ! OS — Auditoria Técnica Independente e Benchmark de Arquitetura

**Data de referência:** 14 de dezembro de 2026  
**Repositório auditado:** `olhai-os`  
**Branch principal:** `main`  
**Commit de referência:** `9007aec`  
**Modalidade:** Auditoria exclusivamente de leitura  
**Classificação:** Confidencial — Uso interno Olhaí!

---

# 1. Parecer executivo

## Minha recomendação principal

**Aprovar a direção arquitetural de um monólito modular com PostgreSQL, mantendo a escolha definitiva da stack e da infraestrutura condicionada à resolução das lacunas identificadas nesta auditoria.**

O OLHAÍ! OS apresenta uma especificação funcional acima da média para um projeto em fase pré-implementação. Existe uma preocupação consistente com rastreabilidade individual dos produtos, integridade financeira, operação itinerante, permissões, controle de qualidade e crescimento futuro.

Entretanto, a maturidade da documentação funcional é significativamente superior à maturidade da arquitetura técnica.

O maior risco atual é iniciar a programação com decisões aparentemente resolvidas que ainda possuem ambiguidades capazes de comprometer dinheiro, estoque, privacidade e consistência operacional.

Identifiquei cinco questões particularmente importantes.

1. **A modelagem proposta ainda permite interpretações incompatíveis sobre venda, item, par físico e ordem de serviço.**
2. **A arquitetura financeira precisa representar pagamentos, liquidações, repasses, conciliações e estornos como processos relacionados e independentes.**
3. **A combinação entre operação manual, sincronização offline e integrações automáticas pode produzir duplicidades mesmo com chaves de idempotência.**
4. **A proposta de segurança com Supabase possui detalhes técnicos que precisam ser corrigidos antes da homologação.**
5. **A governança multiagente precisa evoluir para impedir que diferentes agentes implementem interpretações divergentes do mesmo requisito.**

Também encontrei e auditei o diagnóstico técnico produzido pelo Claude Code, disponível em uma referência Git separada da `main`. Há boas recomendações nesse documento, mas **eu não recomendaria sua aprovação integral na versão atual**.

## 1.1 Avaliação de maturidade

As notas abaixo representam minha avaliação da qualidade documental e da preparação arquitetural. Não são resultados de testes de software nem certificações de segurança.

| Dimensão | Nota | Avaliação |
|---|---:|---|
| Visão estratégica do produto | 9,0/10 | Muito boa |
| Conhecimento da operação óptica | 9,0/10 | Muito bom |
| Especificação funcional | 8,5/10 | Muito boa |
| Governança de desenvolvimento | 7,0/10 | Boa, com lacunas |
| Governança multiagente | 5,5/10 | Incompleta |
| Arquitetura proposta | 7,5/10 | Direção adequada |
| Modelagem conceitual de dados | 6,5/10 | Necessita refinamento |
| Integridade financeira | 6,5/10 | Riscos relevantes |
| Segurança por desenho | 7,0/10 | Bons princípios |
| Contratos de API | 4,5/10 | Ainda preliminares |
| Resiliência e operação offline | 5,0/10 | Insuficientemente definida |
| Rastreabilidade de requisitos | 6,5/10 | Boa base documental |
| Preparação para escala | 7,0/10 | Adequada ao estágio |
| Implementação funcional verificada | 0/10 | Inexistente no repositório |
| Prontidão para produção | 0/10 | Sem implementação ou evidências |

**Resultado geral:** favorável à continuidade da fundação, com ressalvas técnicas importantes.

Não recomendo iniciar a implementação integral da primeira fatia funcional antes de resolver as decisões estruturais relacionadas a identidade, autorização, venda, estoque e pagamentos.

---

# 2. Imersão documental e evidências

## 2.1 Documentos efetivamente inspecionados

Realizei a leitura integral dos cinco documentos Markdown presentes na `main`, incluindo todos os capítulos e anexos históricos do Blueprint.

Também processei o conteúdo textual das 84 páginas do PDF, comparei-o com o Markdown, inspecionei visualmente as páginas renderizadas e examinei individualmente a referência visual incorporada ao documento.

| Ref. | Documento | Extensão | Situação |
|---|---|---:|---|
| R | :codex-file-citation{path="/Users/edha/Documents/OLHAI - SAAS/OLHAI-OS/OLHAI-OS GITHUB/olhai-os/README.md" purpose="source"} | 2 linhas | Lido integralmente |
| C | :codex-file-citation{path="/Users/edha/Documents/OLHAI - SAAS/OLHAI-OS/OLHAI-OS GITHUB/olhai-os/CLAUDE.md" purpose="source"} | 451 linhas | Lido integralmente |
| A | :codex-file-citation{path="/Users/edha/Documents/OLHAI - SAAS/OLHAI-OS/OLHAI-OS GITHUB/olhai-os/docs/arquitetura-inicial.md" purpose="source"} | 256 linhas | Lido integralmente |
| B | :codex-file-citation{path="/Users/edha/Documents/OLHAI - SAAS/OLHAI-OS/OLHAI-OS GITHUB/olhai-os/docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md" purpose="source"} | 1.833 linhas | Lido integralmente |
| K | :codex-file-citation{path="/Users/edha/Documents/OLHAI - SAAS/OLHAI-OS/OLHAI-OS GITHUB/olhai-os/docs/OLHAI_OS_ADENDO_V2_3_KICKOFF.md" purpose="source"} | 63 linhas | Lido integralmente |
| PDF | :codex-file-citation{path="/Users/edha/Documents/OLHAI - SAAS/OLHAI-OS/OLHAI-OS GITHUB/olhai-os/docs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.pdf" purpose="source"} | 84 páginas | Conteúdo integral conferido |

### Documento adicional identificado

Existe uma referência Git local relevante que merece atenção.

| Propriedade | Resultado |
|---|---|
| Referência | `origin/docs/fase-00-diagnostico` |
| Commit | `a48f9e9` |
| Arquivo adicional | `docs/handoffs/FASE_0_DIAGNOSTICO.md` |
| Extensão | 1.007 linhas |
| Tamanho | 78.846 bytes |
| Autoria declarada | Claude Code |
| Versão documental | 0.1.0 |
| Status declarado | PROPOSTO |
| Incorporado à `main` | Não |
| Leitura | Integral |

Esse documento será identificado como **F** nas referências seguintes.

Foi possível consultá-lo diretamente pelos objetos Git disponíveis localmente, sem checkout, criação de branch ou comunicação com o GitHub.

Ao todo, foram examinadas **3.612 linhas de Markdown**, além do PDF.

### Limitações da imersão

- Nenhum documento existente na árvore principal ou na referência adicional identificada ficou sem leitura integral.
- O CRM Viver de IA não está disponível no repositório.
- A captura desktop homologada em 14/12, identificada como `19.33.37`, não está disponível.
- Os documentos originais anteriores à consolidação existem parcialmente como anexos históricos. Não foi possível confrontá-los com seus arquivos-fonte independentes.
- O Anexo C está reproduzido como extração textual nas páginas 77–84. A disposição original das tabelas não está integralmente preservada, apesar da declaração presente no Blueprint.
- Não consultei configurações remotas do GitHub, contas de fornecedores, bancos ou ambientes externos.

A mensagem recebida termina no título `### E`. Portanto, esta auditoria cobre integralmente as frentes A–D recebidas. Incluí segurança, privacidade, IA, recuperação e qualidade como avaliações transversais adicionais, sem presumir o conteúdo de uma eventual continuação.

## 2.2 Conferência quantitativa do Blueprint

Realizei uma contagem independente dos identificadores presentes no corpo vigente.

| Elemento | Quantidade confirmada |
|---|---:|
| Capítulos vigentes | 34 |
| Anexos históricos | 4 |
| Requisitos com identificador próprio | 115 |
| Prefixos de requisitos | 34 |
| Requisitos com etiqueta exclusivamente P0 | 78 |
| Requisitos com etiqueta P0 parcial ou combinada | 6 |
| Total com menção a P0 na etiqueta | 84 |
| Critérios de aceite individuais | 76 |
| Registros de decisões H01–H24 | 24 |
| Clusters de navegação vigentes | 12 |
| Módulos funcionais originais | 15 |

Os critérios AC01–AC76 estão presentes, sem lacunas na sequência.

Há uma ressalva importante. Alguns requisitos marcados como P1 contêm obrigações P0 em seu texto. É o caso de `FIN-05` e `CPR-02`.

Por isso, uma filtragem automática baseada exclusivamente na etiqueta de prioridade produziria um escopo incompleto.

**Evidências:** B, linhas 15, 156, 172, 397–436, 692–721 e 1267–1284.

## 2.3 Equivalência entre PDF e Markdown

A comparação textual normalizada encontrou equivalência do conteúdo substantivo. As diferenças observadas decorrem de formatação, cabeçalhos repetidos de tabelas, caracteres tipográficos e marcações Markdown.

Os 115 identificadores foram localizados no PDF.

Encontrei ainda duas particularidades.

- A página 41 contém uma imagem de referência de Kanban. Ela pode apoiar o entendimento da direção visual, embora o arquivo JPEG original não esteja disponível separadamente.
- A página 63 apresenta código Mermaid como texto, sem renderizar graficamente o fluxo histórico.

O diagnóstico anterior menciona uma extração de 114 identificadores em determinada comparação. A diferença é reproduzível utilizando uma expressão regular que aceite somente letras no prefixo, deixando `B2B-01` de fora. O inventário final de 115 está correto.

---

# 3. Estado efetivo do repositório

## 3.1 Estrutura real da `main`

```text
olhai-os/
├── .git/
├── CLAUDE.md
├── README.md
└── docs/
    ├── arquitetura-inicial.md
    ├── OLHAI_OS_ADENDO_V2_3_KICKOFF.md
    ├── OLHAI_OS_BLUEPRINT_MASTER_V2_2.md
    └── OLHAI_OS_BLUEPRINT_MASTER_V2_2.pdf
```

**AGENTS.md está ausente.**

Também não encontrei arquivos equivalentes de instruções específicos do Codex dentro do repositório.

## 3.2 Configurações Git verificadas

| Verificação | Resultado |
|---|---|
| Branch ativa | `main` |
| HEAD | `9007aec` |
| Referência local de `origin/main` | `9007aec` |
| Diferença para o upstream armazenado | 0 à frente, 0 atrás |
| Commits alcançáveis pela `main` | 6 |
| Commits alcançáveis por todas as referências | 7 |
| Branches locais de desenvolvimento | Nenhuma |
| Branch documental adicional conhecida | `origin/docs/fase-00-diagnostico` |
| Tags | Nenhuma |
| Stashes | Nenhum |
| Alterações locais | Nenhuma |
| Hooks locais ativos identificados | Nenhum, apenas exemplos |
| Configuração de diferenças de caixa | `core.ignorecase=true` |
| Clone superficial | Não |
| Final de linha dos Markdown | LF |

A sequência de commits da `main` é inteiramente documental.

O diagnóstico anterior relata que o repositório é privado e que uma consulta à proteção da branch recebeu HTTP 403. Essas informações permanecem como evidências históricas daquele relatório.

**Não é possível concluir, com base apenas na cópia local, se a `main` está atualmente protegida no GitHub.** Uma resposta 403 também não comprova, isoladamente, a inexistência de proteção.

## 3.3 Implementação versus especificação

| Elemento | Documentado | Implementado na `main` |
|---|---|---|
| Governança de produto e engenharia | Sim | Documentação existente |
| Blueprint funcional | Sim | Documentação existente |
| Design system | Parcialmente | Não |
| Arquitetura modular | Sim | Não |
| Frontend | Proposto | Não |
| Backend | Proposto | Não |
| Banco relacional | Proposto | Não |
| Supabase | Candidato | Não |
| Autenticação | Especificada | Não |
| Autorização e RLS | Especificadas parcialmente | Não |
| Schema e migrations | Previstos | Não |
| OpenAPI | Exigido | Não |
| Endpoints | Exemplos candidatos | Não |
| WhatsApp e ElevenLabs | Previstos | Não |
| Pagamentos e conciliação | Especificados | Não |
| Integrações laboratoriais | Previstas | Não |
| IA e OCR | Especificados | Não |
| Testes automatizados | Critérios previstos | Não |
| CI/CD | Previsto | Não |
| Backup e recuperação | Exigidos | Não |
| ADRs formalizados | Previstos | Não |
| AGENTS.md | Mencionado | Não |

O projeto encontra-se efetivamente em **pré-implementação**.

Não existe aplicação executável que permita realizar testes de performance, avaliação de dependências, análise de código, testes de integração ou validação prática de segurança.

Seria incorreto atribuir qualquer funcionalidade ao sistema neste momento.

---

# 4. Principais riscos identificados

Utilizo uma classificação de risco própria desta auditoria, independente das prioridades P0–P3 do Blueprint.

| Severidade | Significado |
|---|---|
| Crítica | Pode comprometer valores financeiros, integridade, acesso ou recuperação |
| Alta | Pode gerar retrabalho estrutural, indisponibilidade ou inconsistência relevante |
| Média | Pode prejudicar manutenção, governança ou experiência |
| Baixa | Melhoria localizada, sem risco estrutural imediato |

| ID | Achado | Severidade | Momento de resolução |
|---|---|---|---|
| AUD-01 | Modelo financeiro insuficiente para conciliação complexa | Crítica | Antes do modelo físico financeiro |
| AUD-02 | Ambiguidade entre venda, item, par e OS | Crítica | Antes das migrations comerciais |
| AUD-03 | Duplicidade entre operação manual, offline e webhook | Crítica | Antes da primeira fatia |
| AUD-04 | Isolamento e permissões sem matriz homologada | Crítica | Antes dos dados operacionais |
| AUD-05 | Configuração proposta de RLS exige correções | Crítica | Antes da adoção do Supabase |
| AUD-06 | Recuperação incompleta de banco e arquivos | Crítica | Antes de produção |
| AUD-07 | Envio de balanços pelo WhatsApp pode contrariar permissões | Alta | Antes do piloto real |
| AUD-08 | Ausência de governança compartilhada entre agentes | Alta | Antes da programação paralela |
| AUD-09 | P0 excessivamente amplo e com prioridades sobrepostas | Alta | Antes do planejamento de execução |
| AUD-10 | Estratégia offline sem política de conflitos completa | Alta | Antes da homologação da venda móvel |
| AUD-11 | Integrações do primeiro evento sem plano compatibilizado | Alta | Durante a fundação |
| AUD-12 | Inspeção do CRM existente pendente | Alta | Antes da escolha definitiva da stack |
| AUD-13 | Contratos HTTP incompletos | Alta | Antes da implementação das APIs |
| AUD-14 | Proteção remota da `main` sem confirmação independente | Alta | Antes de autorizar escrita por agentes |
| AUD-15 | SLO, RPO e RTO indefinidos | Alta | Antes do piloto operacional |
| AUD-16 | Referências visuais e contraste incompletos | Média | Antes da homologação de interface |
| AUD-17 | README insuficiente | Baixa | Próxima revisão documental |

Esses achados representam riscos no desenho e nas propostas. Não constituem vulnerabilidades confirmadas em uma aplicação em funcionamento.

---

# 5. Frente A — Governança e desenvolvimento multiagente

## 5.1 Avaliação das instruções existentes

O `CLAUDE.md` é um bom documento inicial de governança.

### Pontos fortes

- Estabelece a autoridade final do Product Owner.
- Limita a autonomia técnica do agente.
- Exige autorização para mudanças materiais.
- Proíbe pagamentos e comunicações reais sem autorização.
- Exige testes proporcionais ao risco.
- Exige evidências reproduzíveis.
- Diferencia proposta, implementação, teste e homologação.
- Evita microsserviços prematuros.
- Estabelece a primeira missão exclusivamente documental.

Esses princípios devem ser preservados.

### Fragilidades

O arquivo mistura responsabilidades permanentes de engenharia, decisões de produto, identidade visual, regras de segurança e instruções específicas da primeira missão.

Com o crescimento do sistema, isso aumenta o risco de instruções antigas permanecerem ativas em sessões futuras.

Por exemplo, a Fase 00 é uma missão temporal. Quando ela for homologada, o documento precisará distinguir claramente as regras permanentes das instruções já concluídas.

**Evidências:** C, linhas 21–76, 326–365 e 390–431.

## 5.2 Necessidade de um AGENTS.md

**Recomendação de alta prioridade: criar um AGENTS.md compartilhado após aprovação humana.**

O projeto já possui mais de um agente envolvido em especificação, revisão e engenharia. A ausência de uma política compartilhada representa risco operacional.

Além disso, existe uma incompatibilidade documental.

- O Blueprint atribui entregáveis ao Codex.
- O Adendo e a arquitetura inicial atribuem implementação ao Claude Code.
- A função OpenAI/Buddy aparece como responsável por produto, arquitetura e revisão.
- O diagnóstico F sugere interpretar Codex como papel genérico de engenharia.

Essa equivalência não está formalmente estabelecida pelo Product Owner.

Eu não presumiria que Buddy, Codex e Claude Code possuem as mesmas responsabilidades ou autorizações.

### Estrutura de governança recomendada

| Documento | Responsabilidade proposta |
|---|---|
| `AGENTS.md` | Regras comuns, limites, precedência, segurança e fluxo de trabalho |
| `CLAUDE.md` | Instruções complementares específicas do Claude Code |
| `README.md` | Apresentação, estado real, navegação documental e execução futura |
| Blueprint | Especificação funcional e decisões de produto |
| Adendos | Evoluções explicitamente identificadas |
| ADRs | Decisões arquiteturais homologadas |
| Matriz de requisitos | Estado e rastreabilidade |
| OpenAPI | Contratos HTTP homologados |
| Handoffs | Contexto operacional entre sessões |

A orientação compartilhada deve ser carregada explicitamente pelos dois agentes.

A documentação oficial do Codex descreve a descoberta hierárquica do `AGENTS.md`. A documentação do Claude Code também explica a coexistência dos dois arquivos e permite importar as instruções comuns com `@AGENTS.md`. [OpenAI — AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) e [Anthropic — Project instructions](https://code.claude.com/docs/en/memory).

Não recomendo duplicar centenas de linhas entre os arquivos.

## 5.3 Hierarquia documental recomendada

A precedência atual existe, mas está distribuída entre diferentes documentos.

Recomendo formalizar uma hierarquia por assunto.

| Ordem | Fonte | Aplicação |
|---:|---|---|
| 1 | Decisão humana explícita e registrada | Escopo e autorização específicos |
| 2 | Decisões homologadas e versionadas | Negócio, arquitetura, segurança e produto |
| 3 | Adendos aprovados | Alterações expressamente identificadas |
| 4 | Corpo vigente do Blueprint V2.2 | Requisitos funcionais |
| 5 | Documentação técnica derivada | Implementação dos requisitos homologados |
| 6 | Propostas, diagnósticos e handoffs | Referência técnica sujeita à revisão |
| 7 | Anexos históricos | Histórico e referências incorporadas pelo corpo vigente |

Uma ressalva essencial é que os anexos não podem ser descartados integralmente.

Os critérios AC01–AC18 e o inventário detalhado de entidades do Anexo A foram reincorporados expressamente pelo corpo vigente.

**Evidências:** B, linhas 13–15, 324, 397 e 752–760.

## 5.4 Separação de responsabilidades

Minha proposta de divisão, sujeita à aprovação de Eduardo, seria a seguinte.

| Atividade | Eduardo | Buddy | Claude Code | Codex |
|---|---|---|---|---|
| Estratégia e produto | Aprova | Especifica | Consulta | Revisa |
| Regras comerciais | Aprova | Documenta | Implementa | Questiona e valida |
| Arquitetura | Aprova mudanças materiais | Propõe | Analisa e executa | Audita e compara alternativas |
| Modelagem de dados | Homologa regras | Especifica | Implementa | Revisa integridade |
| Implementação | Autoriza | Acompanha | Autor principal sugerido | Implementação delimitada quando designado |
| Segurança | Aprova risco residual | Define requisitos | Implementa controles | Revisão independente |
| Testes | Homologa operação | Define aceite | Executa | Amplia e revisa cenários |
| Merge e produção | Autoriza | Recomenda | Sem autorização autônoma | Sem autorização autônoma |

A divisão pode ser invertida em tarefas específicas.

O princípio importante é manter **um responsável pela alteração e outro pela revisão independente**, evitando que dois agentes modifiquem simultaneamente a mesma migration, contrato ou regra financeira.

## 5.5 Branches e pull requests

A estratégia proposta de branches é adequada para a fase atual. Não vejo necessidade de GitFlow completo.

Recomendo manter branches curtas, derivadas da `main`, com PRs pequenos e objetivos.

A política futura deveria contemplar:

- Revisão obrigatória antes de merge.
- Invalidação de aprovações quando o conteúdo revisado mudar.
- CI obrigatório.
- Proibição de force push.
- Restrição de exclusão da branch principal.
- Revisores específicos para segurança, migrations, contratos e regras financeiras.
- Ausência de credenciais de produção em agentes de desenvolvimento.
- Aprovação humana independente para publicação.

A documentação do GitHub prevê controles para invalidar aprovações antigas e exigir revisão de alterações posteriores. A disponibilidade desses recursos depende da configuração e do plano contratado. [GitHub — Protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

O `CLAUDE.md` também deveria conciliar os prefixos de branches permitidos com as branches `chore/*` propostas no diagnóstico F.

## 5.6 Architecture Decision Records

O relatório do Claude Code propõe 13 ADRs. A iniciativa é adequada.

Eu acrescentaria algumas decisões que considero mais importantes que a seleção de bibliotecas específicas.

| Prioridade | Decisão arquitetural recomendada |
|---|---|
| Imediata | Limites do monólito modular e dependências entre domínios |
| Imediata | Identidade organizacional e isolamento por entidade jurídica |
| Imediata | Modelo canônico de venda, pedido, item e par físico |
| Imediata | Limites transacionais da venda |
| Imediata | Autorização, RLS, sessões e revogação |
| Imediata | Idempotência e identidade de efeitos financeiros |
| Imediata | Estratégia de migrations e recuperação |
| Antes da primeira fatia | Reserva, baixa e custódia de estoque |
| Antes da primeira fatia | Operação manual, offline e sincronização |
| Antes da primeira fatia | Modelo financeiro e conciliação |
| Antes das integrações | Webhooks, filas e indisponibilidade |
| Antes de produção | Backup integrado, continuidade e saída de fornecedor |
| Antes da IA executora | Ferramentas, permissões e autonomia |

Cada ADR deveria registrar contexto, alternativas avaliadas, decisão, consequências, custos, riscos, responsável, data, status e critérios para reconsideração.

Não vejo necessidade de produzir todos esses documentos detalhadamente antes de qualquer trabalho. A formalização deve acompanhar o momento em que a decisão passa a produzir consequências difíceis de reverter.

## 5.7 Definition of Done

O Adendo já apresenta uma boa base nas linhas 52–57.

Minha proposta de Definition of Done para uma funcionalidade operacional inclui:

- [ ] Requisitos e critérios de aceite identificados.
- [ ] Regras comerciais aplicáveis homologadas.
- [ ] Contrato de API revisado.
- [ ] Permissões por ação, escopo e campo definidas.
- [ ] Integridade transacional demonstrada.
- [ ] Tratamento de erros e estados incompletos.
- [ ] Testes automatizados executados.
- [ ] Testes negativos de autorização.
- [ ] Testes de duplicidade e concorrência, quando aplicáveis.
- [ ] Migration e recuperação verificadas.
- [ ] Auditoria operacional disponível.
- [ ] Logs sem informações sensíveis.
- [ ] Comportamento mobile validado.
- [ ] Evidências vinculadas ao commit efetivamente revisado.
- [ ] Revisão independente.
- [ ] Aceite humano correspondente ao risco.

Uma implementação que ainda utiliza simuladores deve permanecer identificada como tal.

## 5.8 Prevenção de perda de contexto

O Blueprint possui aproximadamente 204 KB. Sua leitura integral é importante na imersão inicial, mas depender exclusivamente dessa leitura em todas as sessões futuras será caro e sujeito a omissões.

Recomendo um handoff padronizado com:

- Commit e branch de referência.
- Objetivo autorizado.
- Requisitos e critérios de aceite envolvidos.
- Decisões homologadas.
- Hipóteses ainda abertas.
- Arquivos autorizados para alteração.
- Testes executados e resultados.
- Limitações conhecidas.
- Próxima ação permitida.

Isso reduz a dependência da memória de conversas anteriores e permite que outro agente retome o trabalho com contexto verificável.

---

# 6. Divergências entre versões e documentos

A auditoria identificou conflitos diretos e ambiguidades que podem gerar implementações diferentes.

| Assunto | Divergência | Parecer |
|---|---|---|
| Identidade visual | Paleta V2.2 versus tokens de 14/12 | Prevalecem os tokens expressamente aprovados em 14/12 |
| Navegação | 15 módulos históricos, 12 clusters atuais e seis grupos propostos | Definir rotas e visibilidade separadamente da organização visual |
| Responsabilidade dos agentes | Blueprint menciona Codex, documentos posteriores atribuem engenharia ao Claude | Formalizar responsabilidades |
| Primeira entrega | Prompt histórico permite implementação automática | Prevalece o diagnóstico limitado da governança atual |
| Venda e pagamento | Figura da venda apresenta pagamento antes da reserva, roadmap apresenta ordem inversa | Separar seleção da condição, intenção e processamento efetivo |
| Operação offline | Contingência manual aprovada e fila automática prevista como P0 | Definir etapas e critérios de aceite distintos |
| IA | OCR de despesas com prioridade P0, IA ampla em P1 e Fase 04 | Delimitar capacidade mínima necessária ao piloto |
| WhatsApp e voz | Previstos desde o primeiro evento, integrações concentradas na Fase 03 | Antecipar validação técnica |
| Identificação física | Etiqueta histórica, QR digital e embalagem numerada em teste | Preservar identificação lógica independente do suporte físico |
| Comissão | Regras parcialmente determinadas e percentuais ilustrativos | Não transformar exemplos em configuração |
| Fiscal | Emissão automática nos anexos históricos | Aplicar regras fiscais somente após validação |
| CRM existente | TEC-01 exige inspeção prévia, diagnóstico recomenda permitir adiamento | Resolver formalmente antes da decisão definitiva |

## 6.1 Conflito particularmente perigoso

O Anexo B contém um prompt histórico que instrui o Codex a iniciar implementação, construir os módulos e prosseguir automaticamente com trabalho reversível.

O `CLAUDE.md` atual limita a missão ao diagnóstico e exige aprovação posterior.

O próprio Blueprint estabelece a natureza histórica desse anexo.

Um agente que leia o conteúdo fora de contexto pode interpretar o prompt antigo como autorização vigente.

**Recomendação:** identificar explicitamente os prompts históricos como material documental sem autorização executiva.

**Evidências:** B, linhas 1302–1329, C, linhas 390–431, K, linhas 38–40.

---

# 7. Frente B — Arquitetura de software

## 7.1 Monólito modular versus microsserviços

**Recomendo o monólito modular para o OLHAÍ! OS.**

A decisão é especialmente adequada porque várias operações precisam alterar dados de diferentes domínios de maneira consistente.

Uma venda pode envolver simultaneamente:

- Cliente.
- Evento.
- Vendedor.
- Catálogo e preço.
- Desconto.
- Item comercial.
- Par físico.
- Ordem de serviço.
- Estoque.
- Condição financeira.
- Auditoria.

Distribuir essas responsabilidades prematuramente entre serviços independentes introduziria problemas de coordenação transacional, comunicação, observabilidade e recuperação.

Esses custos são reconhecidos também nas orientações de arquitetura distribuída da Microsoft. [Microsoft — Microservices architecture](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices).

### Benchmark arquitetural

| Critério | Monólito tradicional | Monólito modular | Microsserviços |
|---|---|---|---|
| Velocidade inicial | Alta | Alta | Menor |
| Integridade transacional | Boa | Excelente | Mais complexa |
| Separação de responsabilidades | Variável | Alta | Alta |
| Custo operacional | Baixo | Baixo a moderado | Elevado |
| Complexidade de testes | Moderada | Controlável | Elevada |
| Escala independente | Limitada | Parcial | Alta |
| Facilidade para equipe pequena | Alta inicialmente | Alta | Baixa |
| Adequação atual | Média | **Muito alta** | Baixa |

Não identifiquei justificativa técnica ou econômica para Kubernetes, Kafka, service mesh, event sourcing integral ou bancos independentes por módulo nesta fase.

## 7.2 Arquitetura de referência recomendada

A representação abaixo é exclusivamente conceitual.

```text
                  INTERFACES
       ┌────────────────────────────┐
       │ PWA · Desktop · Mobile     │
       │ Portais externos restritos │
       └─────────────┬──────────────┘
                     │
             API HTTP / OpenAPI
                     │
       ┌─────────────▼──────────────┐
       │ Identidade e autorização   │
       │ Validação e idempotência   │
       │ Orquestração transacional  │
       └─────────────┬──────────────┘
                     │
       ┌─────────────▼──────────────┐
       │     MONÓLITO MODULAR       │
       │                            │
       │ CRM · Agenda · Eventos     │
       │ Vendas · Catálogo · OS     │
       │ Estoque · Custódia         │
       │ Pagamentos · Financeiro    │
       │ Laboratório · Qualidade    │
       │ Pessoas · Controladoria    │
       └──────────┬─────────┬───────┘
                  │         │
          PostgreSQL     Arquivos privados
                  │
          Outbox transacional
                  │
          Worker assíncrono
                  │
       ┌──────────▼─────────────────┐
       │ Adaptadores de terceiros   │
       │ Banco · Pagamentos · IA    │
       │ WhatsApp · Voz · Fiscal    │
       │ Laboratórios · Logística   │
       └────────────────────────────┘
```

Auditoria, segurança, métricas, correlação e gestão de credenciais devem atravessar todas as camadas.

O worker pode compartilhar o mesmo código e o mesmo repositório da API, com execução separada quando necessário.

Isso permite controlar o processamento assíncrono sem antecipar uma arquitetura distribuída complexa.

## 7.3 Benchmark da stack proposta pelo Claude Code

O diagnóstico F recomenda React, Vite, TypeScript, Node.js, PostgreSQL e Supabase.

Minha avaliação é favorável à combinação geral, com ressalvas.

| Tecnologia | Parecer | Observação |
|---|---|---|
| TypeScript | Favorável | Boa escolha para compartilhar conhecimento entre frontend e backend |
| React | Favorável | Adequado às interfaces operacionais previstas |
| Vite | Favorável | Compatível com uma aplicação operacional autenticada |
| PWA | Favorável com condições | Exige validação real em dispositivos de campo |
| Node.js | Favorável | Adequado à API e integrações |
| Fastify | Candidato adequado | Comparar produtividade, manutenção e experiência da equipe |
| PostgreSQL | Fortemente favorável | Excelente aderência ao modelo relacional e financeiro |
| Supabase | Favorável sob condições | Avaliar segurança, recuperação, custos e dependência |
| RLS | Favorável | Defesa adicional mediante configuração correta |
| Fila em PostgreSQL | Favorável | Reduz infraestrutura inicial |
| pnpm workspaces | Favorável | Útil se houver separação real de pacotes |
| Kysely ou Drizzle | Em avaliação | Selecionar após validar migrations e consultas críticas |
| n8n | Uso delimitado | Apropriado para automações externas não críticas |
| Redis | Adiar | Nenhuma necessidade demonstrada |
| Kubernetes | Não recomendado agora | Complexidade operacional sem demanda comprovada |

### Discordância em relação ao diagnóstico anterior

O relatório F caracteriza algumas alternativas de maneira excessivamente categórica.

Next.js pode hospedar uma arquitetura com domínio separado e contratos HTTP bem definidos. Django e Laravel também são alternativas legítimas para um ERP.

O fator decisivo será a combinação de competência da equipe, segurança, produtividade, custo operacional e capacidade de manutenção.

Eu manteria TypeScript com API modular própria como opção preferencial, sujeita à inspeção do CRM existente exigida pelo TEC-01.

## 7.4 Limites entre os domínios

A proposta anterior identifica 19 módulos técnicos. É uma boa referência conceitual.

Não recomendo criar 19 pacotes independentes imediatamente. A separação física deve acontecer quando houver regras próprias, responsabilidade clara e necessidade efetiva de isolamento.

| Domínio | Responsabilidade principal |
|---|---|
| Identidade e organização | Usuários, vínculos, escopos, unidades e entidades jurídicas |
| CRM | Clientes, leads, histórico e relacionamento |
| Eventos e agenda | Capacidade, turnos, reservas e comparecimento |
| Catálogo | Produtos, versões de preço, lentes e combinações |
| Vendas | Acordo comercial, itens e condições |
| Clínico | Prescrição, medidas e revisões autorizadas |
| Ordens de serviço | Unidade óptica produzida e histórico |
| Estoque | Disponibilidade, reserva, movimentação e inventário |
| Laboratório e logística | Custódia, produção, transporte e qualidade |
| Pagamentos | Intenções, transações e devoluções |
| Financeiro | Títulos, caixa, lançamentos e conciliação |
| Pessoas | Vínculos, metas, regras e comissões |
| Controladoria | Divergências, investigações e aprovações |
| Inteligência | Ferramentas autorizadas, execução e avaliação |

### Regra arquitetural fundamental

Cada domínio deve controlar a escrita de seus próprios registros.

Uma funcionalidade de dashboard não deve atualizar pagamentos. O módulo de comissão não deve alterar vendas. Uma tarefa concluída no Workspace não deve aprovar uma operação de qualidade.

O Kanban deve continuar sendo uma projeção dos estados reais, conforme o `TEC-05`.

## 7.5 Dependências circulares

Não existe código para comprovar ciclos de dependência atualmente. Entretanto, o desenho apresenta áreas propensas a esse problema.

| Ciclo potencial | Solução proposta |
|---|---|
| Vendas ↔ Estoque | Orquestração do fechamento da venda |
| Vendas ↔ Pagamentos | Intenção financeira e alocação explícita |
| Pagamentos ↔ Financeiro | Eventos financeiros com identidade estável |
| Financeiro ↔ Comissões | Cálculo a partir de pagamentos elegíveis |
| OS ↔ Laboratório ↔ Logística | Transições de custódia formalizadas |
| CRM ↔ Agenda ↔ Voz | Agenda como autoridade sobre capacidade |
| Todos os módulos ↔ IA | IA consumindo operações autorizadas |

Recomendo testes automatizados de dependências entre módulos quando a estrutura de código existir.

## 7.6 Comunicação síncrona e assíncrona

| Operação | Estratégia recomendada |
|---|---|
| Validação de permissão | Síncrona |
| Reserva da última vaga | Síncrona e transacional |
| Fechamento da venda | Síncrona e transacional |
| Reserva de estoque | Síncrona e transacional |
| Geração das OS | Mesma transação da venda |
| Envio de WhatsApp | Assíncrona |
| Ligação de voz | Assíncrona e cancelável |
| OCR | Assíncrona |
| Atualização de indicadores | Assíncrona quando necessário |
| Importação de extratos | Assíncrona e reconciliável |
| Comunicação com adquirente | Fora da transação de banco |
| Retentativas fiscais | Assíncronas conforme regras homologadas |

A adoção do **Transactional Outbox** é adequada. O registro da operação e da pendência de processamento ocorre dentro da mesma transação de banco.

A entrega assíncrona pode produzir repetição. Os consumidores precisam reconhecer eventos já processados. [AWS — Transactional Outbox Pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html).

---

# 8. Escalabilidade e sustentabilidade em 1, 3 e 5 anos

O Blueprint menciona até cinco eventos no mesmo dia e utiliza cenários com centenas de OS.

Esses números são hipóteses de planejamento. Ainda não existem medições de carga, concorrência ou volume real.

| Horizonte | Estratégia recomendada |
|---|---|
| 1 ano | Monólito modular, PostgreSQL gerenciado, armazenamento privado, API e worker |
| 3 anos | Otimização de consultas, escalabilidade horizontal da API, workers adicionais e projeções analíticas |
| 5 anos | Separação seletiva de componentes com gargalos comprovados, evolução de isolamento e analytics |

## 8.1 Escala vertical

Antes de distribuir serviços:

- Corrigir consultas lentas.
- Ajustar índices.
- Controlar conexões com o banco.
- Otimizar processamento de imagens.
- Isolar relatórios pesados.
- Dimensionar memória e processamento.
- Medir latência das operações críticas.

## 8.2 Escala horizontal

A API deve ser preparada para múltiplas instâncias sem depender de estado exclusivo em memória.

Os workers devem suportar concorrência controlada, com trabalhos persistentes e mecanismos de deduplicação.

Uma réplica de leitura poderá ser considerada quando os relatórios interferirem mensuravelmente nas operações transacionais.

## 8.3 Quando considerar microsserviços

Eu autorizaria um estudo de extração somente mediante evidência de pelo menos uma necessidade concreta:

- Escala muito diferente entre módulos.
- Falhas de integração prejudicando o núcleo operacional.
- Necessidade de isolamento regulatório ou contratual.
- Equipes distintas com ciclos independentes.
- Gargalos persistentes após otimizações convencionais.
- Redução mensurável de custo ou risco operacional.

Os candidatos mais naturais seriam processamento de documentos, comunicação, inteligência artificial e analytics.

Eu preservaria o núcleo de vendas, estoque e integridade financeira integrado pelo maior tempo tecnicamente razoável.

---

# 9. Frente C — Banco de dados e integridade

## 9.1 Decisão recomendada

**PostgreSQL é a tecnologia de dados que eu priorizaria para o OLHAÍ! OS.**

O problema central é fortemente relacional, com vínculos entre entidades, transações compostas, integridade referencial, histórico e necessidade de conciliação.

Não vejo justificativa para utilizar um banco NoSQL como fonte primária das vendas, ordens de serviço ou movimentações financeiras.

## 9.2 Problema crítico — Venda, item, par físico e OS

O Blueprint estabelece uma OS por par físico sob encomenda.

O diagnóstico anterior propõe uma relação conceitual na qual um `SALE_ITEM` possui zero ou uma `SERVICE_ORDER`.

**Essa cardinalidade é insuficiente sem uma definição adicional sobre o que constitui um item de venda.**

Considere uma compra:

| Item comercial | Quantidade |
|---|---:|
| Armação | 2 |
| Par de lentes | 2 |
| Tratamento antirreflexo | 2 |

Quantas OS devem ser geradas?

A resposta esperada é duas.

A geração automática de uma OS por linha comercial poderia produzir três. Uma implementação baseada exclusivamente na quantidade das linhas poderia produzir seis.

### Modelo conceitual recomendado

```text
Venda
 ├── Itens comerciais
 ├── Pares físicos
 │    ├── Par 01
 │    │    ├── Armação e componentes
 │    │    ├── Especificação óptica
 │    │    └── OS individual
 │    └── Par 02
 │         ├── Armação e componentes
 │         ├── Especificação óptica
 │         └── OS individual
 ├── Condições financeiras
 └── Pagamentos e alocações
```

O vínculo entre componentes comerciais e par físico precisa ser explicitamente modelado.

Uma venda de óculos prontos deve seguir a regra do AC60 e dispensar uma OS laboratorial desnecessária.

Uma refação deve preservar a referência à OS original, conforme AC57.

**Evidências:** B, linhas 121–134, 511, 603, 702–705. F, linhas 434–448.

## 9.3 Modelo canônico de dados

Recomendo que o primeiro ERD físico seja composto pelos seguintes agrupamentos.

| Grupo | Entidades candidatas |
|---|---|
| Estrutura empresarial | Entidade jurídica, organização, unidade, ponto, local |
| Identidade | Usuário, vínculo, papel, permissão, escopo |
| CRM | Cliente, contato, lead, origem, consentimento |
| Agenda | Evento, turno, capacidade, agendamento, presença |
| Comercial | Venda, item, componente, par físico, preço versionado |
| Clínico | Prescrição, versão, medida, revisão |
| Produção | OS, ciclo de produção, qualidade, refação |
| Estoque | SKU, unidade física, saldo, movimento, reserva |
| Custódia | Remessa, volume, item, transferência, aceite |
| Pagamentos | Intenção, tentativa, pagamento, alocação, evidência |
| Financeiro | Título, lançamento, liquidação, extrato, conciliação |
| Governança | Auditoria, aprovação, ocorrência, idempotência, outbox |

A relação completa pode crescer por fatias. Construir todas essas tabelas de uma vez seria prematuro.

## 9.4 Identidade organizacional e isolamento

A arquitetura precisa distinguir pelo menos seis conceitos.

| Conceito | Exemplo |
|---|---|
| Entidade jurídica | Empresa responsável pela operação econômica |
| Organização | Estrutura administrativa autorizada |
| Unidade | Loja, base ou divisão operacional |
| Evento | Operação comercial em data e local específicos |
| Ponto | Local próprio, parceiro ou canal de venda |
| Custodiante | Pessoa ou organização que possui fisicamente a peça |

Esses conceitos podem coincidir em algumas operações, mas possuem responsabilidades diferentes.

Uma cidade não é uma fronteira suficiente de segurança. O Blueprint admite eventos simultâneos na mesma cidade.

Uma unidade também não determina necessariamente quem é proprietário da mercadoria ou quem poderá consultar o registro.

### Recomendação de integridade

- IDs canônicos e estáveis.
- Identificação organizacional obrigatória nas entidades aplicáveis.
- Chaves estrangeiras que preservem o escopo organizacional.
- Restrições que impeçam relacionamentos cruzados indevidos.
- Separação entre propriedade, localização e custódia.
- Permissões com vigência e atribuição.
- Testes com organizações e eventos simultâneos.

A utilização de chaves estrangeiras compostas, incluindo o escopo da entidade quando pertinente, oferece proteção adicional contra vínculos inconsistentes.

## 9.5 Cadastro único de clientes

A decisão de reaproveitar o cadastro desde o primeiro lead é correta.

A expressão “cadastro único” ainda precisa definir sua fronteira organizacional.

Um mesmo cliente pode:

- Comprar em diferentes eventos.
- Utilizar o telefone de um familiar.
- Retornar em outra cidade.
- Comprar para mais de uma pessoa.
- Ser atendido por uma operação própria e, futuramente, por um franqueado.

Não recomendo utilizar telefone como chave única obrigatória de identificação.

A associação deve considerar identificação interna, evidências disponíveis e um processo de revisão de possíveis duplicidades.

Uma eventual fusão de cadastros deve preservar histórico e autoria, com possibilidade de correção controlada.

**Evidências:** B, linhas 48, 104, 109, 327, 523 e 613.

## 9.6 Estratégia de identificadores

O diagnóstico F recomenda UUIDv7.

É uma escolha razoável para identificadores canônicos, especialmente quando registros podem começar em dispositivos desconectados.

Entretanto, um UUIDv7 gerado pelo dispositivo não garante sozinho a idempotência da operação.

Também recomendo separar os identificadores por finalidade.

| Finalidade | Identificador |
|---|---|
| Registro interno | UUID canônico |
| Operação humana | Código legível autorizado |
| Comando reenviado | Chave de idempotência |
| Evento externo | Identificador fornecido pelo integrador |
| QR interno | Referência opaca sujeita à autorização |
| Link público | Token separado, aleatório, revogável e expirável |
| Auditoria distribuída | Identificador de correlação |

A própria especificação UUID alerta que esses identificadores não devem funcionar como credenciais de acesso. [IETF — RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html#section-8).

## 9.7 Índices e performance

Não existe schema físico para analisar os planos de execução.

Como ponto de partida, eu avaliaria índices associados às seguintes consultas.

| Operação | Composição indicativa |
|---|---|
| Agenda do evento | Organização, evento, turno, status |
| Vendas do evento | Organização, evento, data |
| Busca de cliente | Organização, contato normalizado |
| Kanban laboratorial | Organização, laboratório, etapa, prazo |
| OS por venda | Organização, venda |
| Estoque disponível | Entidade, proprietário, local, SKU |
| Conciliação | Provedor, conta, referência externa |
| Contas a receber | Entidade, status, vencimento |
| Auditoria | Organização, entidade, identificador, data |
| Fila de processamento | Status, próxima execução |

Índices únicos parciais são candidatos úteis para impedir mais de uma reserva ativa da mesma unidade física ou mais de uma associação ativa da mesma embalagem.

O PostgreSQL possui suporte específico a esse tipo de índice. [PostgreSQL — Partial indexes](https://www.postgresql.org/docs/current/indexes-partial.html).

A decisão final deve considerar planos de execução, seletividade, volume e custo de escrita.

---

# 10. Integridade transacional e concorrência

## 10.1 Fechamento da venda

Este é o comando mais importante da primeira fatia.

Recomendo que a aplicação possua uma única operação de fechamento coordenada pelo backend.

### Dentro da transação local

1. Validar identidade e autorização.
2. Validar o evento e seu estado.
3. Verificar a chave de idempotência.
4. Validar preços, produtos e descontos.
5. Validar as condições comerciais.
6. Verificar e reservar o estoque.
7. Registrar venda e itens.
8. Registrar os pares físicos aplicáveis.
9. Gerar as ordens de serviço.
10. Registrar a condição financeira e a intenção de pagamento.
11. Gravar a auditoria.
12. Registrar as pendências de integração na outbox.
13. Confirmar a transação.

### Após a confirmação da transação

- Processar a integração financeira.
- Registrar o resultado recebido.
- Atualizar os estados correspondentes.
- Disponibilizar comprovantes conforme a situação real.
- Encaminhar notificações autorizadas.
- Atualizar projeções e indicadores.

Uma indisponibilidade da adquirente não deve manter uma transação de banco aberta indefinidamente.

A condição para liberar produção ou entrega continua dependendo da política comercial H05.

## 10.2 Estoque concorrente

Há uma diferença importante entre estoque serializado e estoque fungível.

Para uma armação individual identificada, uma reserva ativa exclusiva é adequada.

Para um SKU com cem peças disponíveis, várias reservas simultâneas devem ser possíveis, respeitando o saldo.

A formulação do diagnóstico F, linha 459, sobre reserva única por unidade física ou SKU-local precisa ser refinada.

Uma restrição única indiscriminada sobre SKU e localização poderia impedir operações legítimas.

| Cenário | Resultado esperado |
|---|---|
| Dois vendedores tentam reservar a última unidade física | Uma reserva aceita |
| Dois vendedores reservam unidades diferentes do mesmo SKU | Ambas aceitas se houver saldo |
| Reenvio de uma reserva já confirmada | Nenhum efeito adicional |
| Reserva expirada e pagamento tardio | Exceção tratada conforme política |
| Transferência de 30 peças com aceite de 28 | 28 disponíveis e duas pendentes |

A verificação de disponibilidade precisa ocorrer atomicamente. Uma consulta de saldo seguida de alteração independente é insuficiente para garantir exclusividade.

## 10.3 Reserva, baixa e custódia

O Blueprint apresenta três conceitos que precisam ser compatibilizados.

- Reserva reduz disponibilidade.
- A venda baixa a peça do estoque do evento.
- O despacho altera a custódia física.

**Evidências:** B, linhas 168, 175–178 e 192.

Minha recomendação é preservar três dimensões independentes.

| Dimensão | Pergunta respondida |
|---|---|
| Disponibilidade comercial | Essa peça ainda pode ser vendida? |
| Localização e custódia | Onde a peça está e quem responde por ela? |
| Propriedade econômica | A quem pertence a mercadoria? |

Uma armação vendida pode continuar fisicamente no evento até o despacho. A baixa comercial e a transferência física precisam evitar dupla redução do estoque.

Esse princípio também será essencial para consignação e operações B2B.

---

# 11. Integridade financeira — Análise aprofundada

Esta é uma das áreas em que eu mais recomendo elevar o nível de especificação antes da programação.

## 11.1 Modelo financeiro atual

O Blueprint reconhece corretamente que os seguintes conceitos são distintos:

- Venda.
- Recebimento do cliente.
- Crédito aprovado.
- Liquidação.
- Repasse.
- Conciliação.

Entretanto, a tabela de estados da linha 315 apresenta uma sequência única de pagamento.

Essa sequência é útil como resumo de interface, mas insuficiente como modelo financeiro completo.

Um pagamento pode estar confirmado para o cliente e parcialmente liquidado pela adquirente. Posteriormente, pode sofrer chargeback, estorno parcial ou diferença de taxa.

## 11.2 Arquitetura financeira recomendada

```text
VENDA
  │
  ├── Condição comercial
  ├── Títulos a receber
  │
  └── Intenções de pagamento
          │
          ├── Tentativas
          ├── Pagamentos confirmados
          │       ├── Alocações
          │       ├── Estornos
          │       └── Contestações
          │
          └── Transações do provedor
                  │
                  ├── Recebíveis e taxas
                  ├── Liquidações
                  └── Conciliação bancária
```

O sistema deve preservar a ligação entre cada efeito financeiro e sua origem.

## 11.3 Cenário financeiro de referência

Considerando o exemplo do Blueprint:

| Operação | Valor |
|---|---:|
| Venda original | R$ 700,00 |
| Pix confirmado | R$ 200,00 |
| Saldo do cliente | R$ 500,00 |
| Quantidade de pares | 2 |
| Ordens de serviço | 2 |
| Comissão ilustrativa de 2% sobre o valor elegível | R$ 4,00 |

Na retirada, supondo o pagamento dos R$ 500 em cartão e uma taxa hipotética de R$ 15:

| Indicador | Resultado esperado |
|---|---:|
| Total vendido | R$ 700,00 |
| Total pago pelo cliente | R$ 700,00 |
| Saldo do cliente | R$ 0,00 |
| Transação bruta do cartão | R$ 500,00 |
| Taxa ilustrativa | R$ 15,00 |
| Repasse líquido esperado do cartão | R$ 485,00 |
| Total líquido esperado dos dois meios, sem outras taxas | R$ 685,00 |

O cliente pode estar integralmente quitado enquanto o repasse ainda permanece pendente.

A comissão adicional dependerá da regra homologada para recebimentos posteriores.

## 11.4 Livro de lançamentos financeiros

**Recomendo avaliar a adoção de um livro financeiro de partidas dobradas para o núcleo econômico do sistema.**

Essa é uma recomendação nova, ainda não homologada.

O Blueprint já menciona `ledger_entry` e lançamentos compensatórios, mas não especifica integralmente o modelo de contabilização.

Um livro balanceado permitiria associar de maneira consistente:

- Valores a receber.
- Recebimentos.
- Caixa.
- Valores em trânsito.
- Taxas.
- Repasses.
- Estornos.
- Chargebacks.
- Obrigações de comissão.
- Ajustes autorizados.

A implementação pode permanecer enxuta, com regras determinísticas e validação contábil. Não é necessário construir um sistema contábil geral completo na primeira fase.

### Benchmark com ERPs consolidados

- O ERPNext preserva lançamentos originais e registra reversões rastreáveis em cancelamentos. [ERPNext — Immutable Ledger](https://docs.frappe.io/erpnext/immutable-ledger-in-erpnext).
- O Odoo contempla conciliações parciais, diferenças, taxas e contrapartidas. [Odoo — Bank reconciliation](https://www.odoo.com/documentation/20.0/applications/finance/accounting/bank/reconciliation.html).
- O Odoo também distingue estoque fisicamente armazenado de estoque pertencente à empresa, inclusive na avaliação de consignação. [Odoo — Consignment](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/owned_stock.html).

O OLHAÍ! OS já possui princípios compatíveis com esses padrões. A próxima evolução deve transformar esses princípios em invariantes verificáveis.

## 11.5 Alocações financeiras e concorrência

O diagnóstico F propõe que a soma das alocações seja menor ou igual ao total da venda.

Essa regra é necessária, porém incompleta.

É preciso validar também:

- Quanto do pagamento está disponível para alocação.
- Alocações que ocorreram simultaneamente.
- Cancelamentos parciais.
- Estornos.
- Valores recebidos em excesso.
- Pagamentos revertidos.
- Créditos de cliente, caso sejam posteriormente autorizados.

O PostgreSQL possui limitações explícitas para garantir invariantes entre várias linhas por meio de um simples `CHECK`. Esse tipo de operação exige desenho transacional específico. [PostgreSQL — Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html).

## 11.6 Comissão e competências financeiras

As regras documentais sobre comissão possuem uma boa base.

Ainda precisam ser homologados:

- Percentuais.
- Critério de enquadramento na faixa.
- Tratamento de pagamento parcelado.
- Elegibilidade de cartão com repasse pendente.
- Saldo recebido em semana posterior.
- Chargeback após comissão já paga.
- Cancelamento depois do fechamento.
- Mudança de vendedor ou desligamento.

A regra aplicada deve possuir versão.

Uma alteração futura de percentual não poderá recalcular silenciosamente o histórico de comissões já fechado.

**Evidências:** B, linhas 230, 432 e 482.

---

# 12. Idempotência — O risco que atravessa todo o produto

O Blueprint reconhece corretamente a necessidade de idempotência.

Minha principal preocupação é uma possível confiança excessiva na chave enviada pelo frontend.

## 12.1 Três níveis de idempotência

| Nível | Finalidade |
|---|---|
| Comando | Evitar que a mesma solicitação produza duas operações |
| Evento externo | Evitar processar novamente a mesma entrega de integração |
| Efeito de negócio | Evitar que caminhos diferentes produzam o mesmo efeito econômico ou físico |

O terceiro nível é particularmente importante para a Olhaí!.

### Cenário crítico

1. O vendedor registra um pagamento em uma maquininha.
2. A internet cai.
3. O gerente envia o comprovante ao pós-venda.
4. O pós-venda registra manualmente o pagamento.
5. A integração da adquirente envia um webhook.
6. O financeiro importa o extrato bancário.
7. O dispositivo original tenta sincronizar.

Essas sete etapas podem utilizar identificadores técnicos diferentes e representar um único pagamento econômico.

Uma implementação baseada exclusivamente em `Idempotency-Key` pode contabilizar o mesmo dinheiro várias vezes.

### Solução recomendada

- Referência estável de origem.
- Identificação do provedor e da conta comercial.
- Identificador externo da transação quando disponível.
- Registro das tentativas e evidências.
- Correspondência controlada entre pagamento manual e automático.
- Fila de revisão quando a correspondência for ambígua.
- Conciliação independente da confirmação comercial.

Valor, horário e terminal são informações úteis de conferência. Não devem ser considerados prova suficiente de identidade quando houver colisões.

A documentação da Stripe confirma, como exemplo de comportamento de mercado, que eventos distintos podem representar o mesmo objeto e tipo de ocorrência. [Stripe — Webhooks](https://docs.stripe.com/webhooks#handle-duplicate-events).

Isso não representa recomendação de contratação da Stripe.

## 12.2 Chave de idempotência proposta no diagnóstico F

A restrição apresentada em F, linha 457, utiliza organização e chave de idempotência.

Eu acrescentaria ao desenho:

- Tipo de operação.
- Escopo.
- Identidade do solicitante quando pertinente.
- Hash normalizado do conteúdo.
- Estado do processamento.
- Referência ao resultado.
- Política de expiração.
- Revalidação de autorização no reenvio.

Uma solicitação repetida depois da revogação do usuário não deve retornar automaticamente conteúdo financeiro ou clínico que ele já perdeu autorização para consultar.

---

# 13. Migrations, rollback e recuperação

## 13.1 Estratégia de migrations

Recomendo migrations SQL versionadas, revisáveis e executadas em sequência controlada.

Adotaria evolução compatível entre versões.

1. Adicionar estruturas novas de forma compatível.
2. Implantar o código capaz de utilizar a nova estrutura.
3. Migrar os dados existentes com acompanhamento.
4. Validar integridade e desempenho.
5. Remover estruturas antigas somente quando autorizado.

É necessário distinguir três operações:

| Operação | Finalidade |
|---|---|
| Rollback de aplicação | Retornar à versão anterior do software |
| Correção de dados | Compensar ou corrigir efeitos registrados |
| Recuperação de desastre | Restaurar o ambiente após perda ou indisponibilidade grave |

Uma indisponibilidade da aplicação não justifica automaticamente restaurar todo o banco e perder vendas posteriores.

## 13.2 Achado crítico sobre Supabase

O diagnóstico F recomenda backup e PITR do Supabase.

Existe uma lacuna significativa nessa proposta.

**Os backups do banco do Supabase não incluem os objetos armazenados pelo Storage API.** A documentação oficial esclarece que os metadados dos objetos permanecem no banco, enquanto os arquivos precisam de uma estratégia própria de recuperação. [Supabase — Database Backups](https://supabase.com/docs/guides/platform/backups).

Isso afeta diretamente:

- Fotos de armações.
- Receitas ópticas.
- Documentos fiscais.
- Comprovantes financeiros.
- Evidências de entrega.
- Contratos.
- Arquivos de auditoria.

Restaurar apenas o banco pode produzir um sistema com registros válidos apontando para documentos inexistentes.

### Estratégia recomendada

- Backup do banco.
- Recuperação pontual quando contratada e adequada.
- Backup independente dos arquivos privados.
- Inventário de objetos com identificadores e hashes.
- Recuperação segura de configurações e chaves.
- Teste periódico de restauração em ambiente isolado.
- Verificação dos vínculos entre registros e arquivos.
- Suspensão de envios externos durante a restauração.
- Reconciliação de pagamentos e mensagens antes da reativação dos workers.

Esse último ponto é essencial para impedir que uma restauração de estado antigo provoque nova cobrança ou novo disparo de mensagem.

A restauração periódica com verificação de integridade e medição de RPO/RTO é consistente com as práticas do AWS Well-Architected Framework. [AWS — Recovery testing](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html).

## 13.3 Metas iniciais para discussão

Os seguintes valores são propostas independentes para dimensionamento. Precisam de validação com a operação e de comparação de custos.

| Indicador | Meta candidata inicial |
|---|---|
| RPO do núcleo transacional | Até 15 minutos |
| RTO do núcleo operacional | Até 4 horas |
| Disponibilidade mensal inicial | 99,5% |
| Disponibilidade futura | 99,9%, mediante necessidade demonstrada |
| Latência p95 de leituras operacionais | Até 300 ms no servidor |
| Latência p95 de gravações locais | Até 800 ms, sem espera externa |
| Venda móvel de referência | Até 5 minutos |
| Frequência inicial do teste de restauração | Trimestral e após mudanças estruturais relevantes |

RPO representa a perda temporal máxima de dados tolerada. RTO representa o tempo máximo desejado para recuperar o serviço.

A disponibilidade deve ser analisada também durante as janelas reais de eventos. Uma média mensal satisfatória pode esconder uma indisponibilidade comercialmente desastrosa em um domingo de vendas.

---

# 14. Frente D — APIs, endpoints e integrações

## 14.1 Situação observada

O Adendo V2.3 apresenta oito combinações ilustrativas de método e rota, distribuídas em sete caminhos.

O diagnóstico F amplia a proposta para 18 combinações de método e rota, distribuídas em 16 caminhos.

Nenhum contrato OpenAPI foi implementado ou homologado.

Não existe confirmação de endpoints externos.

## 14.2 Avaliação das rotas candidatas

| Rota candidata | Parecer |
|---|---|
| `GET /api/v1/me` | Adequada para identidade e permissões efetivas |
| `GET /api/v1/events` | Adequada, condicionada ao escopo |
| `GET /api/v1/events/{id}/shifts` | Adequada |
| `GET /api/v1/customers` | Exige cuidado com pesquisas identificáveis |
| `POST /api/v1/customers` | Necessita política de duplicidade |
| `POST /api/v1/appointments` | Exige reserva transacional de capacidade |
| `POST /api/v1/appointments/{id}/check-in` | Adequada com idempotência natural |
| `POST /api/v1/sales` | Adequada como comando transacional único |
| `GET /api/v1/sales/{id}` | Exige autorização por campo |
| `POST /api/v1/sales/{id}/payments` | Separar registro manual de iniciação e confirmação externas |
| `GET /api/v1/sales/{id}/payments` | Adequada com restrição financeira |
| `GET /api/v1/work-orders/{id}` | Adequada |
| `GET /api/v1/work-orders/by-qr/{token}` | Reavaliar exposição do token em URLs |
| `POST /api/v1/work-orders/{id}/transitions` | Adequada com versão e autorização específica |
| `GET /api/v1/dashboard/summary` | Exige filtros autorizados e origem demonstrável |
| `GET /api/v1/audit-events` | Uso administrativo muito restrito |
| `POST /api/v1/webhooks/{provider}` | Exige autenticação e contrato próprios por integração |

A nomenclatura é razoável. Ainda faltam contratos completos de entrada, saída, efeitos, erros e permissões.

## 14.3 Problema de exposição de informações em URLs

O relatório F apresenta pesquisa de clientes com parâmetro `q` e consulta de OS por token incorporado ao caminho da URL.

Esses formatos exigem avaliação específica.

Telefones, CPF e tokens de acesso podem acabar registrados em históricos, proxies, ferramentas de observabilidade e logs HTTP.

Recomendo que buscas sensíveis e credenciais temporárias utilizem mecanismos que minimizem sua exposição, além de políticas explícitas de redação de logs.

A RFC 9110 aborda diretamente o risco de divulgação de informações sensíveis em URIs. [IETF — RFC 9110, seção 17.9](https://www.rfc-editor.org/rfc/rfc9110.html#section-17.9).

## 14.4 Contratos obrigatórios

Para cada operação HTTP, sugiro exigir um contrato contendo:

1. Identificador estável da operação.
2. Método e caminho.
3. Requisitos de autenticação.
4. Autorização por ação, escopo e campo.
5. Estrutura e limites da entrada.
6. Validações comerciais.
7. Respostas de sucesso.
8. Erros possíveis.
9. Regras de idempotência.
10. Controle de concorrência.
11. Efeitos transacionais.
12. Eventos gerados.
13. Auditoria.
14. Limites de consumo.
15. Exemplos sintéticos.
16. Critérios de aceite vinculados.

O OpenAPI deve ser a referência versionada para a interface HTTP.

Os tipos do frontend podem ser derivados desse contrato, evitando a criação de interpretações paralelas entre interface e backend.

## 14.5 Tratamento padronizado de erros

Concordo com a adoção de `application/problem+json`, proposta no diagnóstico anterior.

A RFC 9457 é uma referência adequada para esse formato. [IETF — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html).

| Status HTTP | Aplicação recomendada |
|---|---|
| 400 | Requisição estruturalmente inválida |
| 401 | Autenticação ausente ou inválida |
| 403 | Ação sem autorização |
| 404 | Recurso inexistente ou indisponível ao escopo |
| 409 | Conflito de negócio ou idempotência |
| 412 | Pré-condição de versão não atendida |
| 422 | Validação semântica |
| 429 | Excesso de solicitações |
| 503 | Indisponibilidade temporária |

O erro deve incluir código de negócio estável, explicação apropriada ao usuário e identificador de correlação.

Quando houver controle por `If-Match`, o tratamento de pré-condições deve seguir a semântica HTTP correspondente. [IETF — RFC 9110, If-Match](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1).

## 14.6 Rate limiting

Este é um ponto insuficientemente desenvolvido tanto no Blueprint quanto no diagnóstico F.

Recomendo limites por operação, usuário, organização, canal e origem, conforme o contexto.

| Recurso | Controle necessário |
|---|---|
| Login e recuperação | Limites progressivos e monitoramento |
| Busca de clientes | Volume e frequência por usuário |
| Consultas por QR | Limites e autorização contextual |
| Exportações | Cotas de volume e autorização |
| Uploads | Tamanho, frequência e tipos permitidos |
| WhatsApp | Frequência, destinatário e orçamento |
| Voz | Tentativas, duração, concorrência e custo |
| IA e OCR | Cotas financeiras e de processamento |
| Webhooks | Capacidade e proteção contra sobrecarga |
| Relatórios | Limites de intervalo e processamento |

A OWASP recomenda ajustar os limites ao significado econômico da operação e configurar limites de gastos em integrações externas. [OWASP API4 — Unrestricted Resource Consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/).

## 14.7 Versionamento

Recomendo manter o prefixo `/api/v1`, com uma política documentada de compatibilidade.

Alterações aditivas e compatíveis podem permanecer na mesma versão.

Mudanças incompatíveis devem possuir estratégia de transição, prazo de descontinuação e acompanhamento dos consumidores.

Também será necessário versionar os contratos de eventos internos e os formatos das importações.

---

# 15. Webhooks, retentativas e indisponibilidade

## 15.1 Arquitetura recomendada para webhooks

```text
Fornecedor externo
        │
        ▼
Recepção do webhook
        │
Validação de autenticidade
        │
Registro durável do evento
        │
Deduplicação
        │
Processamento assíncrono
        │
Validação do estado de negócio
        │
Atualização transacional
        │
Auditoria e conciliação
```

O evento recebido deve possuir identidade própria, vinculada ao ambiente, provedor e conta comercial.

O processamento precisa considerar eventos repetidos, atrasados, fora de ordem e recebidos após uma alteração manual.

A documentação da OWASP oferece recomendações específicas para autenticação, repetição, deduplicação e reconciliação de webhooks. [OWASP — Webhook Security](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html).

## 15.2 Política de retentativas

| Resultado | Comportamento recomendado |
|---|---|
| Falha temporária de comunicação | Retentativa controlada |
| Limite de solicitações | Respeitar janela informada pelo fornecedor |
| Credencial inválida | Interromper processamento e alertar |
| Dados comerciais inválidos | Encaminhar para correção |
| Crédito negado | Registrar recusa e oferecer alternativa autorizada |
| Cobrança com resultado desconhecido | Consultar e reconciliar antes de nova cobrança |
| Evento repetido | Reconhecer entrega anterior sem repetir o efeito |
| Falhas persistentes | Fila de exceções e intervenção autorizada |

Retentativas devem utilizar espera progressiva, variação aleatória e limite de tentativas.

O reprocessamento manual precisa ser auditado.

A AWS apresenta orientação semelhante para operações idempotentes submetidas a falhas transitórias. [AWS — Retry with backoff](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/retry-backoff.html).

---

# 16. Avaliação das integrações previstas

## 16.1 Matriz de integrações

| Integração | Situação documental | Recomendação |
|---|---|---|
| Meta Ads | Canal inicial previsto | Validar identificação e deduplicação de leads |
| WhatsApp Business oficial | Direção definida | Validar conta, permissões, templates e contingência |
| ElevenLabs | Provedor de voz escolhido | Antecipar prova técnica controlada |
| CRM Viver de IA | Existência externa mencionada | Inspecionar antes da decisão definitiva de arquitetura |
| Chatwoot | Possibilidade | Avaliar somente mediante necessidade |
| Pix e adquirentes | Fornecedores pendentes | Adaptador e sandbox |
| Crédito e boleto parcelado | Candidatos discutidos | Homologar contratos e responsabilidades |
| Bancos | Pendente | Conciliação por extrato e integração formal |
| Fiscal | Pendente | Validar com contador e fornecedor |
| Laboratórios | Fluxo previsto | Portal restrito e operação auditável primeiro |
| Correios | Fluxo previsto | Começar com lançamento controlado |
| Read AI | Referência | Adiar decisão |
| n8n | Opcional | Automações externas delimitadas |

Nenhuma dessas integrações foi validada tecnicamente nesta auditoria.

## 16.2 WhatsApp Business e IA de voz

O Blueprint estabelece que a Júlia atenderá pelo WhatsApp e que o ElevenLabs poderá realizar a ligação após dois minutos de silêncio.

Esse fluxo tem uma condição de concorrência relevante.

Imagine que o cliente responda após 119 segundos. A tarefa de voz já pode estar programada para execução.

O sistema deve decidir, no instante do disparo, se a ligação continua elegível.

### Controles recomendados

- Identificador único de conversa e ciclo de contato.
- Verificação da última resposta.
- Verificação de opt-out e finalidade autorizada.
- Verificação de janela de atendimento.
- Identificação de atendimento humano em curso.
- Cancelamento de trabalhos vencidos.
- Controle de tentativas.
- Limite de custo e duração.
- Registro do resultado na ficha canônica.
- Reavaliação da capacidade antes da confirmação da agenda.

A mesma agenda deve ser utilizada pelo atendimento humano, pelo WhatsApp, pela voz e pela recepção.

A IA não poderá reservar vagas a partir de uma disponibilidade desatualizada.

**Evidências:** B, linhas 103–117, 277 e 427–428.

### Divergência de roadmap

O primeiro evento pressupõe WhatsApp e voz, enquanto o roadmap concentra parte dessas integrações na Fase 03.

Minha recomendação é antecipar a investigação técnica e contratual dessas integrações para a fundação, preservando a ativação real para depois da homologação.

## 16.3 Integrações de pagamentos e bancárias

Não escolheria um fornecedor exclusivamente pela facilidade de gerar Pix ou boleto.

A avaliação deve considerar o ciclo financeiro completo.

| Critério de homologação | Importância |
|---|---|
| Identificador estável de transação | Crítica |
| Consulta de situação | Crítica |
| Webhooks autenticados | Crítica |
| Reconciliação de liquidações | Crítica |
| Relatório de taxas | Crítica |
| Estorno parcial e integral | Alta |
| Contestação e chargeback | Alta |
| Identificação da maquininha | Alta |
| Ambiente sandbox | Alta |
| Exportação e portabilidade dos dados | Alta |
| Contrato de tratamento de dados | Alta |
| Responsabilidade por inadimplência | Crítica para crédito |
| Custos e prazo de repasse | Crítica para o negócio |

A integração deve verificar a confirmação de pagamento por fonte confiável, incluindo valor, moeda, pedido e situação efetiva. [OWASP — Third Party Payment Gateway Integration](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.html).

## 16.4 Integração com laboratórios

A abordagem inicial mais econômica provavelmente será um portal externo restrito ou um processo manual auditável.

A criação de uma API dedicada dependerá da capacidade técnica e contratual dos laboratórios.

O laboratório deve consultar apenas:

- OS efetivamente atribuídas.
- Identificador da peça.
- Fotografia e informações técnicas necessárias.
- Especificação óptica autorizada.
- Prazo e instruções pertinentes.
- Histórico necessário à execução.

O laboratório não necessita de acesso amplo a:

- Receita comercial da empresa.
- Outros laboratórios.
- Histórico financeiro do cliente.
- Comissões.
- Dados de venda não pertinentes.
- Informações clínicas excedentes.

O aceite deve ser individualizado por peça.

O despacho de um lote não representa aceite automático pelo destinatário.

---

# 17. Segurança da aplicação e privacidade

## 17.1 Avaliação da proposta Supabase

O uso do Supabase é tecnicamente plausível e pode reduzir significativamente o esforço inicial de infraestrutura.

Entretanto, o desenho em F, linha 472, precisa de precisão adicional.

O relatório informa que a API usaria um papel de serviço restrito e propagaria o contexto do usuário ao PostgreSQL.

Essa abordagem exige distinguir cuidadosamente um papel personalizado da aplicação do papel privilegiado `service_role` do Supabase.

**O `service_role` possui capacidade de ignorar RLS.** A documentação oficial explicita esse comportamento. [Supabase — API Keys](https://supabase.com/docs/guides/getting-started/api-keys).

O PostgreSQL também documenta que superusuários, papéis com `BYPASSRLS` e, normalmente, proprietários das tabelas podem ignorar essas políticas. [PostgreSQL — Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html).

### Recomendação

- Papel de aplicação com privilégios mínimos.
- Papel de migrations separado.
- Ausência de `BYPASSRLS` na operação normal.
- Verificação de privilégios e propriedade das tabelas.
- Políticas de banco explicitamente testadas.
- Autorização de negócio realizada no backend.
- Contexto do usuário limitado à transação.
- Testes de isolamento com reutilização de conexões.

O último item é especialmente importante em ambientes com pool de conexões.

O PostgreSQL permite limitar configurações ao contexto da transação corrente, evitando que permaneçam disponíveis para operações posteriores da mesma sessão. [PostgreSQL — Configuration Settings Functions](https://www.postgresql.org/docs/current/functions-admin.html#FUNCTIONS-ADMIN-SET).

## 17.2 Matriz de permissões

O modelo recomendado combina papéis funcionais com atributos de contexto.

```text
Identidade
   ↓
Vínculo vigente
   ↓
Papel funcional
   ↓
Entidade jurídica
   ↓
Unidade / evento / equipe / ponto
   ↓
Atribuição do registro
   ↓
Ação solicitada
   ↓
Campos autorizados
   ↓
Estado e alçada
```

A política de negar acesso por padrão deve ser preservada.

A OWASP recomenda validar autorização em cada solicitação e para o objeto específico envolvido. [OWASP — Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

### Matriz mínima candidata para revisão humana

Esta tabela representa uma proposta de delimitação. Não concede permissões.

| Operação | Vendedor | Gerente | Pós-venda | Financeiro | Laboratório |
|---|---|---|---|---|---|
| Consultar cliente | Contextual | Equipe | Atendimento | Necessidade financeira | Mínimo técnico |
| Criar venda | Conforme vínculo | Conforme vínculo | Pendente | — | — |
| Registrar pagamento | Conforme política | Conforme política | Saldo atribuído | Conforme política | — |
| Aprovar estorno | — | Conforme alçada | — | Conforme alçada | — |
| Consultar caixa | — | Evento próprio | — | Escopo financeiro | — |
| Consultar margem | — | Pendente | — | Autorizado | — |
| Consultar prescrição | Mínimo autorizado | Pendente | Mínimo necessário | — | OS atribuída |
| Atualizar produção | — | — | — | — | OS atribuída |
| Aprovar qualidade | — | — | Somente se habilitado | — | Conforme procedimento |
| Exportar dados | Permissão específica | Permissão específica | Permissão específica | Permissão específica | Permissão específica |

O caractere `—` indica ausência de autorização proposta por padrão.

Até a homologação de H17, nenhuma dessas permissões deve ser presumida.

## 17.3 Revogação imediata de acesso

O AC27 e o AC50 exigem revogação após desligamento.

Uma API que apenas verifica a assinatura e a validade temporal de um JWT pode manter uma janela de acesso após a revogação da sessão.

Se o Supabase for escolhido, será necessário definir como a API verificará a situação da sessão e do vínculo quando a operação exigir revogação imediata. A documentação descreve a possibilidade de correlacionar o identificador da sessão no token com a sessão persistida. [Supabase — User sessions](https://supabase.com/docs/guides/auth/sessions).

A política precisa abranger também:

- Dispositivos desconectados.
- Trabalhos em fila.
- Downloads.
- Exportações.
- Links temporários.
- Ferramentas de IA.
- Mudanças de unidade.
- Expiração de contratos de parceiros.

## 17.4 Risco identificado no fechamento manual pelo WhatsApp

Este é um dos achados mais relevantes da auditoria.

O Blueprint prevê que o gerente envie o balanço e os comprovantes pelo WhatsApp ao pós-venda, responsável pelo lançamento posterior.

Entretanto, o mesmo Blueprint restringe o pós-venda ao saldo individual necessário ao atendimento e impede acesso a relatórios de faturamento e comissão.

**Evidências:** B, linhas 66, 146, 161, 298 e 434.

Existe o risco de que o processo manual entregue ao colaborador informações que o sistema foi desenhado para restringir.

### Recomendação

Submeter para homologação um procedimento que estabeleça:

- Quais campos podem ser enviados ao pós-venda.
- Quais informações ficam restritas ao financeiro.
- Quem pode visualizar comprovantes individuais.
- Onde os documentos serão armazenados.
- Qual é o período de retenção.
- Como eliminar informações excedentes dos comprovantes.
- Como preservar a separação entre conferência e lançamento.

Uma alternativa seria utilizar referências de registros e anexos privados dentro do sistema, limitando o WhatsApp à coordenação operacional autorizada.

Esse processo precisa ser resolvido antes da utilização com dados reais.

## 17.5 LGPD e dados clínicos

O OLHAÍ! OS deverá lidar com dados pessoais, financeiros, trabalhistas, documentos e informações de saúde.

A LGPD classifica dados referentes à saúde vinculados a uma pessoa natural como dados pessoais sensíveis. O tratamento possui requisitos próprios, inclusive quanto às hipóteses legais e às medidas de segurança. [Lei nº 13.709/2018, artigos 5º, 11 e 46](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm).

Minha recomendação técnica inclui:

- Separação de dados clínicos.
- Controle de acesso por finalidade.
- Registro de consultas sensíveis.
- Prescrições versionadas.
- Arquivos privados.
- Minimização dos dados disponíveis nos dispositivos.
- Política de retenção e descarte.
- Gestão dos operadores externos.
- Processo de atendimento aos direitos dos titulares.
- Procedimento de resposta a incidentes.

Um profissional jurídico especializado deverá validar as bases legais, responsabilidades e obrigações aplicáveis.

A auditoria não constitui parecer jurídico, fiscal, contábil ou sanitário.

---

# 18. Operação offline e resiliência

A operação itinerante é uma das principais características arquiteturais do OLHAÍ! OS.

Ela precisa influenciar o desenho desde o início.

## 18.1 Problema atual

O documento estabelece simultaneamente:

- Operação offline limitada.
- Rascunhos locais.
- Fila de sincronização.
- Reenvio idempotente.
- Fase inicial manual.
- Lançamento posterior pelo pós-venda.

Esses mecanismos podem coexistir, mas precisam compartilhar identidade e política de resolução.

O fluxo manual contempla o AC43. Ele não demonstra, sozinho, atendimento aos critérios AC09 e AC29 sobre sincronização e conflito de estoque.

## 18.2 Política offline candidata

| Operação | Comportamento recomendado sem conexão |
|---|---|
| Visualizar dados previamente autorizados | Limitado ao mínimo permitido |
| Criar rascunho de venda | Permitido sob política |
| Registrar referência de atendimento | Permitido sob política |
| Confirmar estoque compartilhado | Pendente de validação |
| Confirmar Pix | Bloqueado até fonte confiável |
| Aprovar crédito | Bloqueado |
| Autorizar estorno | Bloqueado |
| Ajustar estoque definitivo | Bloqueado |
| Aprovar qualidade | Condicionado ao procedimento homologado |
| Consultar dados clínicos armazenados localmente | Restringir por padrão |
| Sincronizar registros | Revalidar autorização e estado |

Um registro pendente deve permanecer visivelmente pendente.

## 18.3 Risco técnico da PWA

O armazenamento local do navegador pode estar sujeito a remoção por pressão de espaço e políticas do dispositivo. A sincronização em segundo plano também possui limitações de compatibilidade entre navegadores. [MDN — Storage quotas and eviction](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) e [MDN — Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API).

Portanto, não aprovaria a premissa de que instalar uma PWA resolve automaticamente a operação offline.

O piloto deve testar:

- Android e iPhone efetivamente utilizados pela equipe.
- Encerramento forçado do navegador.
- Reinicialização do dispositivo.
- Perda de conexão durante a confirmação.
- Troca de usuário no aparelho.
- Armazenamento insuficiente.
- Dispositivo perdido.
- Sincronização após desligamento do colaborador.
- Lançamento manual e sincronização do mesmo registro.

Se a operação exigir garantias offline mais fortes do que a PWA conseguir demonstrar, uma aplicação móvel dedicada poderá ser reconsiderada posteriormente.

---

# 19. Inteligência artificial e autonomia operacional

O conceito de IA transversal é adequado ao posicionamento do OLHAÍ! OS.

O principal requisito arquitetural é garantir que a IA utilize as mesmas operações autorizadas da aplicação.

## 19.1 Arquitetura recomendada

```text
Solicitação do usuário
        ↓
Interpretação da intenção
        ↓
Seleção de ferramenta permitida
        ↓
Validação dos parâmetros
        ↓
Identidade, escopo e alçada
        ↓
Confirmação ou aprovação humana
        ↓
Serviço de domínio
        ↓
Resultado e auditoria
```

O modelo não deve possuir acesso irrestrito ao banco, credenciais administrativas, terminal ou mecanismos de pagamento.

## 19.2 Níveis de autonomia

| Nível | Exemplo | Controle |
|---|---|---|
| Leitura autorizada | Consultar OS atribuída | Permissão e auditoria |
| Sugestão | Identificar possível atraso | Evidência e revisão |
| Rascunho | Extrair R$ 180 de uma despesa | Validação dos campos |
| Ação rotineira | Criar tarefa autorizada | Regra explícita e deduplicação |
| Ação sensível | Propor estorno | Aprovação humana |
| Ação proibida | Aprovar a própria solicitação | Bloqueio técnico |

Uma aprovação de ação crítica deve estar vinculada à operação, ao valor, ao destinatário, à versão do registro e ao prazo de validade.

Se algum desses elementos mudar, a aprovação deve ser reavaliada.

Documentos, mensagens e anexos precisam ser tratados como entradas não confiáveis. A OWASP recomenda validação de ferramentas, privilégios mínimos e controles independentes da interpretação do modelo. [OWASP — LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html).

## 19.3 Ordem recomendada de evolução

1. Consultas autorizadas.
2. Resumos com origem dos dados.
3. Identificação de pendências.
4. OCR com revisão humana.
5. Criação de rascunhos.
6. Ações rotineiras reversíveis.
7. Execução controlada sob alçadas.

Eu priorizaria essa sequência para evitar que a camada de IA introduza riscos financeiros ou operacionais antes da consolidação das regras de domínio.

---

# 20. Benchmark de arquitetura empresarial

Utilizei referências públicas de arquitetura, bancos relacionais, segurança e ERPs para avaliar os padrões propostos.

Não foram enviados documentos, credenciais, identificadores do repositório ou informações da operação para essas consultas.

## 20.1 Comparativo de capacidades

| Capacidade | Referência de arquitetura empresarial | Situação do OLHAÍ! OS |
|---|---|---|
| Cadastro canônico | Identidade estável e deduplicação | Bem especificado, fronteira pendente |
| Transação comercial | Atomicidade e concorrência | Direção adequada |
| Livro financeiro | Lançamentos preservados e reversões | Parcial |
| Conciliação | Correspondência parcial e múltiplas fontes | Boa intenção, modelo incompleto |
| Estoque | Movimentação histórica por local | Boa especificação |
| Consignação | Separação de propriedade e custódia | Muito boa direção |
| Autorização | Papel, atributo, objeto e campo | Boa direção, matriz pendente |
| Integração | Adaptadores, autenticação e reconciliação | Parcial |
| Eventos assíncronos | Outbox, deduplicação e reprocessamento | Proposto |
| Recuperação | Banco e objetos restauráveis | Incompleto |
| Observabilidade | Métricas, rastreamento e alertas | Conceitual |
| Governança de IA | Ferramentas restritas e avaliação | Boa direção |
| Engenharia de qualidade | Testes executáveis e rastreabilidade | Documental |

## 20.2 Diferenciais competitivos da especificação

O projeto já possui alguns diferenciais arquiteturais relevantes para a operação óptica.

- Rastreabilidade individual por par.
- Evento de venda separado do evento de retirada.
- Custódia independente da situação financeira.
- Controle de retorno parcial de laboratório.
- Refação vinculada à origem.
- Comissão baseada em pagamento elegível.
- Separação de receita própria e sell-out.
- Preparação para canais com propriedade e custódia distintas.
- Visibilidade comercial sem abertura financeira irrestrita.

Esses elementos devem receber prioridade sobre funcionalidades mais visuais ou experimentais.

Eles constituem parte importante do valor operacional proprietário que o sistema poderá entregar.

---

# 21. Performance, observabilidade e custo operacional

## 21.1 Métricas necessárias

| Área | Métrica recomendada |
|---|---|
| Venda | Tempo total, tempo ativo do operador e espera externa |
| Banco | Consultas lentas, contenção e conexões |
| API | Latência p50, p95, p99 e taxa de erro |
| Estoque | Conflitos de reserva |
| Pagamentos | Transações pendentes e tempo de conciliação |
| Webhooks | Eventos repetidos, rejeitados e atrasados |
| Filas | Idade do trabalho mais antigo |
| Offline | Registros pendentes e conflitos |
| Laboratório | Tempo por etapa e pendências |
| IA | Custo por operação, erro e intervenção humana |
| Comunicação | Custo por contato e agendamento |
| Recuperação | RPO e RTO efetivamente obtidos |

Logs técnicos e trilhas de auditoria possuem finalidades diferentes.

Os logs devem ajudar a diagnosticar problemas. A auditoria deve demonstrar quem realizou determinada ação, em qual contexto, com qual autorização e resultado.

Informações clínicas, tokens, senhas e dados pessoais excessivos não devem aparecer nos logs convencionais. [OWASP — Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

## 21.2 Eficiência econômica

A ausência de volumes reais impede uma estimativa financeira responsável de infraestrutura.

Os principais componentes de custo previstos são:

- Banco e capacidade computacional.
- Hospedagem da API.
- Processamento assíncrono.
- Armazenamento de imagens e documentos.
- Transferência de arquivos.
- Backups e recuperação.
- WhatsApp.
- Minutos de voz.
- OCR e modelos de IA.
- Integrações de pagamento.
- Monitoramento.
- Ambientes de homologação.

Recomendo medir custos por unidade econômica.

| Indicador | Utilidade |
|---|---|
| Custo tecnológico por venda | Eficiência global |
| Custo por evento | Rentabilidade operacional |
| Custo de comunicação por agendamento | Eficiência comercial |
| Custo de IA por atendimento | Controle de automação |
| Custo de armazenamento por OS | Sustentabilidade documental |
| Custo de conciliação por transação | Eficiência financeira |

Em um sistema com voz, mensagens e documentos, o custo variável por interação pode tornar-se mais relevante que o custo da API.

Essa hipótese deverá ser medida durante o piloto.

---

# 22. Revisão independente do diagnóstico produzido pelo Claude Code

Esta seção avalia diretamente o arquivo disponível em `origin/docs/fase-00-diagnostico`, commit `a48f9e9`.

## 22.1 Pontos que considero corretos

- Inventário do repositório documental.
- Conferência dos 115 requisitos.
- Identificação dos 76 critérios de aceite.
- Identificação dos 24 registros de decisões.
- Reconhecimento da ausência das referências visuais independentes.
- Proposta de monólito modular.
- PostgreSQL como banco central.
- API de domínio própria.
- RLS como defesa adicional.
- Uso de adaptadores.
- Outbox em PostgreSQL.
- Separação entre ambientes.
- Estratégia incremental.
- Dashboard inicialmente identificado como simulação.
- Reconhecimento de que a stack ainda exige aprovação.

O diagnóstico é tecnicamente útil e merece ser preservado como referência de trabalho.

## 22.2 Pontos que eu devolveria para revisão

| Referência F | Achado | Revisão recomendada |
|---|---|---|
| Linha 124 | Comparação menciona 114 IDs | Padronizar contagem incluindo `B2B-01` |
| Linha 217 | Governança Codex/Claude classificada como risco baixo | Elevar prioridade |
| Linha 218 | Anexos tratados apenas como contexto | Preservar referências reincorporadas |
| Linha 265 | Afirma eliminação de riscos de legado | Considerar CRM e processos externos existentes |
| Linhas 312–316 | Comparação de tecnologias excessivamente categórica | Avaliar critérios equivalentes |
| Linha 408 | UUID gerado na origem associado à garantia de idempotência | Separar identidade e efeito |
| Linha 435 | Uma OS por item comercial | Modelar o par físico |
| Linha 444 | Uma reserva por item | Avaliar reservas parciais e componentes |
| Linha 448 | Relação simplificada pagamento–transação | Permitir tentativas e efeitos adicionais |
| Linha 457 | Chave de idempotência genérica | Acrescentar operação, conteúdo e segurança |
| Linha 459 | Unicidade de reserva por SKU-local | Diferenciar peça e saldo fungível |
| Linha 461 | Soma de alocações limitada à venda | Acrescentar controle do pagamento e concorrência |
| Linha 462 | Unicidade por provedor e identificador | Incorporar conta, ambiente e contrato do integrador |
| Linha 472 | Papel de serviço e RLS | Especificar privilégios e evitar bypass |
| Linha 473 | Cache de escopos | Definir garantias de revogação imediata |
| Linha 478 | Backup e PITR | Cobrir objetos do Storage |
| Linha 506 | Pesquisa por telefone/CPF em URL | Minimizar exposição |
| Linha 514 | Token QR na URL | Reavaliar finalidade e exposição |
| Linha 548 | Muted permitido para placeholders | Corrigir requisito de contraste |
| Linha 566 | Declara existência de teste automatizado de contraste | Corrigir redação para proposta futura |
| Linha 617 | Inferência de carga modesta | Validar por medições |
| Linha 696 | AC01 reinterpretado como duplicidade de cliente | Preservar cenário original de lead Meta |
| Linha 700 | AC06 associado ao check-in | Manter distinção entre QR físico e presença AC38 |
| Linha 710 | Offline transferido para 01-B | Homologar explicitamente o recorte |
| Linha 779 | Adiamento da inspeção do CRM | Resolver conflito com TEC-01 |

## 22.3 Avaliação da proposta de Fase 01-A e 01-B

A divisão é tecnicamente interessante.

Separar operação comercial, pagamento manual e integração sandbox reduz o número de dependências simultâneas.

Entretanto, a Fase 01-A não deve ser apresentada como conclusão integral da primeira fatia prevista no Adendo V2.3.

A primeira fatia original contempla pagamento sandbox, falhas de conexão e comportamento sob reenvio.

Minha recomendação é formalizar:

- **01-A:** validação do núcleo transacional com dados sintéticos e registro financeiro controlado.
- **01-B:** integração sandbox, webhooks, concorrência, sincronização e recuperação.
- **Aceite integral da Fatia 01:** somente depois dos critérios homologados de ambas as etapas.

## 22.4 Avaliação das 13 decisões propostas ao Product Owner

| Decisão | Meu parecer |
|---|---|
| DEC-01 — Stack | Aprovação condicional |
| DEC-02 — Supabase | Revisar segurança, recuperação e portabilidade |
| DEC-03 — Referências visuais | Favorável |
| DEC-04 — Estrutura documental | Favorável |
| DEC-05 — Tokens de 14/12 | Favorável ao registro formal |
| DEC-06 — Acessibilidade | Favorável com correções |
| DEC-07 — Escala semântica | Manter sujeita à validação |
| DEC-08 — Matriz de permissões | Prioridade crítica |
| DEC-09 — Fatia 01-A | Favorável com redefinição de aceite |
| DEC-10 — Adiamento do CRM | Não aprovar na redação atual |
| DEC-11 — Proteção da main | Prioridade alta |
| DEC-12 — Hospedagem | Avaliar após previsão de carga e custo |
| DEC-13 — Modelo de IA | Adiar escolha definitiva |

Esses pareceres são recomendações desta auditoria. A homologação continua sendo responsabilidade humana.

---

# 23. Design system e acessibilidade

Embora a frente específica de design não tenha chegado na continuação da mensagem, encontrei questões objetivas que merecem registro.

## 23.1 Divergência visual

| Elemento | Blueprint V2.2 | Adendo V2.3 |
|---|---|---|
| Fundo | `#F6F5F1` | `#F7F7F7` |
| Superfície | `#FFFFFF` | `#FFFFFF` |
| Grafite | `#3D423E` | `#252525` |
| Borda | `#DAD8D1` | `#EAEAEA` |
| Texto secundário | `#626660` | `#858585` |

A direção visual de 14/12 possui precedência expressamente estabelecida.

O valor de um token aprovado, entretanto, não garante que ele seja adequado a qualquer aplicação visual.

## 23.2 Conferência independente de contraste

Recalculei as relações de contraste dos tokens.

| Combinação | Contraste aproximado | Texto normal AA |
|---|---:|---|
| Graphite sobre White | 15,33:1 | Aprovado |
| Graphite sobre Cloud | 14,31:1 | Aprovado |
| Muted sobre White | 3,69:1 | Reprovado |
| Muted sobre Cloud | 3,44:1 | Reprovado |
| Verde sobre White | 4,74:1 | Aprovado |
| Verde sobre Cloud | 4,43:1 | Reprovado |
| Vermelho sobre White | 4,38:1 | Reprovado |
| Amarelo sobre White | 2,30:1 | Reprovado |
| Tangerina sobre White | 2,74:1 | Reprovado |
| Roxo sobre White | 4,48:1 | Reprovado |
| Azul sobre White | 4,59:1 | Aprovado |
| Azul sobre Cloud | 4,29:1 | Reprovado |

O WCAG estabelece 4,5:1 para texto normal nas condições aplicáveis, sem arredondamento para atingir o limite. O critério inclui placeholders. [W3C — WCAG 2.2, Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

Portanto, a recomendação anterior de permitir `Muted` em placeholders comuns precisa ser corrigida.

É possível preservar a direção visual homologada definindo um token específico para texto secundário acessível e reservando os demais para usos compatíveis.

Nenhuma alteração visual foi realizada.

---

# 24. Testes e rastreabilidade

Os 76 critérios de aceite representam uma boa fundação.

Eles ainda precisam ser transformados em uma matriz de rastreabilidade que conecte requisito, regra técnica, contrato e evidência.

## 24.1 Exemplo de matriz candidata

| Requisito | Critério | Regra a demonstrar | Teste recomendado |
|---|---|---|---|
| VND-04 | AC03 | Uma OS por par | Integração transacional |
| EST-02 | AC04 | Nenhuma dupla reserva | Concorrência real |
| PGT-03 | AC08 | Evento repetido sem efeito duplicado | Integração de webhook |
| TEC-03 | AC09 | Sincronização sem duplicidade | E2E com perda de rede |
| ACL-03 | AC13 | Laboratório restrito | Autorização negativa |
| FIN-03 | AC16 | Divergência de repasse identificada | Reconciliação |
| COM-05 | AC20 | Capacidade por turno respeitada | Concorrência |
| ACL-05 | AC27 | Sessão revogada | Integração de identidade |
| TEC-04 | AC32 | Recuperação verificada | Restauração |
| RH-04 | AC42 | Comissão sobre base elegível | Teste determinístico |
| KPR-02 | AC55 | Conflito de alteração da OS | Concorrência |
| QLD-02 | AC57 | Refação sem nova venda | E2E |
| FRQ-01 | AC69 | Isolamento entre entidades | Autorização negativa |

## 24.2 Cenários adicionais recomendados

Abaixo estão cenários que complementam ou combinam os critérios existentes. Não atribuo novos códigos AC oficiais sem homologação.

| Cenário adicional | Resultado esperado |
|---|---|
| Lançamento manual, webhook e extrato para a mesma venda | Um único efeito financeiro |
| Pagamento confirmado após expiração de reserva | Exceção controlada |
| Dois pares vendidos, somente um retirado | Saldo e entrega coerentes com a política |
| Um dos pares cancelado após produção | Custo, histórico e estorno preservados |
| Dois produtos com quantidades iguais na mesma venda | Correspondência correta entre componentes e pares |
| Dois clientes utilizando o mesmo telefone | Nenhuma fusão indevida |
| Usuário desligado com registros offline pendentes | Sem execução indevida e sem perda silenciosa |
| Resposta no WhatsApp imediatamente antes da ligação | Disparo cancelado quando aplicável |
| Reenvio de importação bancária | Nenhuma duplicidade |
| Restauração de backup anterior a um pagamento confirmado | Nenhuma nova cobrança |
| Arquivo privado ausente após recuperação | Inconsistência detectada |
| Dois consumidores processam o mesmo evento | Um único efeito válido |
| Alteração de preço durante uma venda | Regra de vigência aplicada |
| Campo clínico consultado por relatório comercial | Acesso bloqueado |
| Mudança de equipe durante ciclo de comissão | Autoria e regra histórica preservadas |
| Aprovador altera valor após aprovação | Nova validação obrigatória |
| Vários eventos na mesma cidade | Estoque, caixa e permissões independentes |

A maior parte dos incidentes graves tende a surgir da combinação de fluxos que individualmente parecem corretos.

Recomendo que os testes integrados reproduzam jornadas completas de operação.

---

# 25. Roadmap técnico independente recomendado

## Fase 00-A — Governança e decisões

**Objetivo:** eliminar ambiguidades estruturais antes da programação.

Entregáveis propostos:

- Política compartilhada de agentes.
- Hierarquia documental.
- Registro de decisões.
- Matriz inicial de requisitos e aceite.
- Definição de domínios.
- Conceitos financeiros.
- Identidade organizacional.
- Escopo mínimo de permissões.
- Inspeção autorizada do CRM existente.
- Critérios de avaliação da stack.

## Fase 00-B — Fundação de engenharia

Após aprovação humana.

- Estrutura de código.
- Ferramentas de qualidade.
- CI.
- Ambientes segregados.
- Gestão de configuração.
- Autenticação.
- Autorização.
- Auditoria.
- Migrations.
- Contrato OpenAPI inicial.
- Tratamento padronizado de erros.
- Testes de isolamento.
- Identidade e rastreabilidade dos comandos.

## Fase 00-C — Validação da experiência

- Shell responsivo.
- Design system.
- Navegação homologada.
- Componentes base.
- Estados de indisponibilidade.
- Dashboard sintético identificado.
- Testes de contraste.
- Protótipos da venda móvel.

## Fase 01-A — Núcleo da venda rastreável

- Evento e turno.
- Cliente.
- Agenda.
- Check-in.
- Catálogo mínimo.
- Venda.
- Dois pares.
- Duas OS.
- QR.
- Reserva de estoque.
- Condição financeira.
- Registro manual com dados sintéticos.
- Painel operacional.

## Fase 01-B — Robustez da venda

- Pagamento sandbox.
- Webhooks.
- Duplicidade e concorrência.
- Sincronização.
- Controle de falhas.
- Pagamentos mistos.
- Conciliação mínima.
- Recuperação.

## Fase 02 — Custódia e entrega

- Lotes.
- Romaneios.
- Laboratório.
- Aceite parcial.
- Retorno.
- Qualidade.
- Refação.
- Retirada.
- Comprovação.
- Exceções.

## Fase 03 — Financeiro e operação comercial

- Caixa.
- Adquirentes.
- Conciliação bancária.
- Contas a pagar e receber.
- Fiscal.
- Comissões.
- Compras.
- WhatsApp e voz integrados.
- Controladoria.

As capacidades P0 necessárias ao primeiro evento real devem ser antecipadas e homologadas, mesmo que o desenvolvimento completo do domínio permaneça nesta fase.

## Fase 04 — Inteligência operacional

- Consultas autorizadas.
- OCR.
- Rascunhos.
- Alertas.
- Investigação de inconsistências.
- Recomendações.
- Automações progressivamente autorizadas.

## Fase 05 — Expansão

- Operações simultâneas em maior escala.
- Pontos parceiros.
- Revendedores.
- Consignação.
- B2B.
- Franquias.
- Evolução da infraestrutura baseada em métricas.

---

# 26. Condições de liberação

Recomendo separar quatro decisões humanas distintas.

| Decisão | Condições mínimas |
|---|---|
| Autorizar a fundação | Governança, escopo, decisões técnicas aplicáveis e titularidade |
| Autorizar desenvolvimento funcional | Contratos, modelo de dados, permissões e regras da fatia |
| Autorizar testes externos controlados | Contratos, ambiente adequado, autorização específica e contingência |
| Autorizar produção | Segurança, operações, conciliação, recuperação e homologação humana |

Essa separação também resolve uma ambiguidade existente entre exigir conciliação real antes de operar com dinheiro real e a necessidade de realizar testes reais controlados para validar a própria conciliação.

---

# 27. O que eu evitaria neste projeto

1. Criar todos os módulos simultaneamente.
2. Criar um pacote de código para cada item do menu.
3. Utilizar o banco diretamente pelo frontend para transações críticas sem a arquitetura de autorização definida.
4. Construir um mecanismo genérico de workflow antes de validar os processos.
5. Tratar o status de pagamento como representação completa do financeiro.
6. Usar o Kanban como fonte independente de verdade.
7. Transformar exemplos comerciais em regras permanentes.
8. Utilizar automações externas para controlar reservas ou integridade financeira.
9. Construir uma plataforma SaaS comercial genérica.
10. Adotar infraestrutura distribuída antes de medir gargalos.
11. Permitir que a IA escreva diretamente em tabelas críticas.
12. Confiar em backup sem teste de restauração.
13. Aceitar dashboards visualmente completos como evidência de funcionamento.
14. Permitir dois agentes alterando simultaneamente contratos e migrations relacionados.
15. Homologar o piloto exclusivamente com cenários de sucesso.

---

# 28. Decisões que eu priorizaria com o Product Owner

| Ordem | Decisão | Parecer desta auditoria |
|---:|---|---|
| 1 | Arquitetura de monólito modular | Recomendo aprovar a direção |
| 2 | PostgreSQL como banco central | Recomendo aprovar a direção |
| 3 | Governança compartilhada por AGENTS.md | Recomendo aprovar |
| 4 | Divisão de responsabilidades Codex/Claude/Buddy | Formalizar |
| 5 | Inspeção do CRM existente | Resolver antes da stack definitiva |
| 6 | Supabase | Aprovação condicionada |
| 7 | Modelo organizacional e isolamento | Homologar antes das migrations |
| 8 | Venda, par físico e OS | Refinar e homologar |
| 9 | Modelo financeiro | Refinar e homologar |
| 10 | Estratégia de estoque e custódia | Refinar e homologar |
| 11 | Escopo mínimo de permissões | Homologar |
| 12 | Operação manual e offline | Delimitar fases e critérios |
| 13 | WhatsApp e ElevenLabs | Antecipar validação técnica |
| 14 | Estratégia de recuperação | Definir antes da produção |
| 15 | Proteção da `main` | Confirmar antes da programação multiagente |

---

# 29. Conclusão final

O OLHAÍ! OS possui uma base funcional promissora e um nível de detalhamento operacional que justifica investir em uma fundação tecnológica profissional.

A maior qualidade do Blueprint é compreender que uma operação óptica envolve simultaneamente dinheiro, mercadoria, informação clínica, produção terceirizada, custódia física e relacionamento com o cliente.

A principal fragilidade é que essa riqueza funcional ainda não foi inteiramente convertida em contratos técnicos capazes de garantir consistência sob falhas, concorrência e crescimento.

**Meu parecer sobre o diagnóstico anterior é favorável com revisões obrigatórias antes da homologação técnica integral.**

Preservaria:

- A direção de monólito modular.
- A preferência por PostgreSQL.
- A arquitetura com API própria.
- A abordagem incremental.
- Os princípios de segurança e auditoria.
- A separação entre simuladores e operações reais.
- Os 115 requisitos e os 76 critérios de aceite.
- A direção visual homologada.

Revisaria prioritariamente:

- Modelagem financeira.
- Relação entre itens comerciais e pares físicos.
- Idempotência entre canais.
- Isolamento organizacional.
- Segurança do Supabase.
- Recuperação de arquivos.
- Política offline.
- Governança multiagente.

**Eu não recomendaria uma reescrita do Blueprint.** Recomendo uma camada complementar de decisões arquiteturais, contratos, matrizes e critérios verificáveis que permita implementar o produto com segurança e sem perder o conhecimento operacional já consolidado.

---

## 30. Declaração de conformidade da auditoria

| Restrição | Resultado |
|---|---|
| Arquivos criados por esta auditoria | Nenhum |
| Arquivos editados | Nenhum |
| Arquivos excluídos ou renomeados | Nenhum |
| Blueprints modificados | Nenhum |
| Código de aplicação implementado | Nenhum |
| Dependências instaladas | Nenhuma |
| Configurações alteradas | Nenhuma |
| Branches criadas ou trocadas | Nenhuma |
| Commits realizados | Nenhum |
| Pushes realizados | Nenhum |
| Alterações no GitHub | Nenhuma |
| Integrações externas acionadas | Nenhuma |
| Informações do projeto enviadas a serviços externos | Nenhuma |
| Testes funcionais executados | Nenhum, por ausência de implementação |
| Recomendações incorporadas | Nenhuma |

As verificações realizadas limitaram-se à leitura local, inspeção documental, análise de referências Git, comparação textual, cálculos em memória e consulta a referências técnicas públicas genéricas.

A verificação final confirmou a árvore de trabalho limpa, com a `main` permanecendo no commit `9007aec`.

**Auditoria concluída para as frentes recebidas. Todas as recomendações permanecem exclusivamente propostas e sujeitas à aprovação humana posterior.**