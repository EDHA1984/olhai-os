# Olhaí! OS · Continuous Engineering & Continuous Audit

> Revisão de 23/12/2026. Conferir [estado da fundação](../governance/FOUNDATION_STATUS.md) e [decisões aplicáveis](../governance/DECISION_LOG.md) antes de executar. PR 01 designa o primeiro PR de código.

**15 de dezembro de 2026 · V2.3 · Confidencial · Proposta para o Gate 0B**

A unidade de trabalho é uma mudança pequena com dono, arquivos autorizados, contrato de referência e prova. A implementação e a revisão podem começar em paralelo a partir da mesma base aprovada. A integração acontece depois de checagens obrigatórias e revisão humana do candidato exato. O Blueprint e a governança da V2.3, documento 11, definem as regras de produto e precedência.

## 1. Quem faz e quem decide

| Frente | Trabalho e limite | Passagem |
|---|---|---|
| OpenClaude / Claude Code | Implementa PR autorizado em branch e worktree próprios. Só altera caminhos registrados. Pode rodar verificações locais previstas. Acesso remoto, se concedido, só às operações autorizadas. Sem credencial de produção, admin ou integração automática | Entrega diff, lançamentos de testes, riscos, pontos sem cobertura e evidência por SHA. Corrige em resposta a achado formal |
| Codex / OpenAI | Lê base, candidato e resultados. Faz revisão de arquitetura, regressão, testes, autorização, dependências e alterações de workflow. Acessos de leitura e submissão de parecer, quando aprovada. Revisão dinâmica só em ambiente autorizado, sem segredos, com conteúdo e scripts revisados | Parecer por caminho e SHA, classificação de risco e critério de correção. Sem alteração do próprio candidato ou aprovação em nome de humano |
| Work Astra | Mantém decisões, interfaces e especificações. Resolve dúvidas da V2.3 apontando a fonte vigente. Prepara a próxima frente com dados sintéticos já aprovados. Não escreve em contrato consumido durante o trabalho de outro dono | Registra conflito, decisão necessária e impacto. A mudança aprovada entra por PR com dono e versão |
| GitHub Actions | Executa gates determinísticos com identidade mínima. Liga evidências ao commit/árvore efetivamente avaliados. Workflow de PR sem poderes de publicação | Saídas sanitizadas e checks com nomes estáveis. Revisores confirmam revisão e proveniência |
| Responsável técnico e revisor humano | Técnico define recorte, sequência, controles e reversão. Pessoa competente sem autoria da mudança revisa o candidato. Especialista pertinente revisa autorização, dinheiro, dados e recuperação. Dono de integração confirma o hash e integra conforme mandato | Aceite, recusa ou condição, com identificação da revisão e risco. Em dúvida sobre separação de papéis, o autor entrega diff e o técnico designa outra pessoa para revisar |
| Fundador | Homologa direção e regras de negócio, libera fase e ato material, arbitra orçamento e aceita risco residual dentro de seu papel | Registro de decisão explícito com escopo, revisão, dono e validade |

**Ferramenta de implementação.** “OpenClaude” permanece o nome indicado pelo fundador. A distribuição e as permissões dessa instalação não foram verificadas. Usar a ferramenta que a Olhaí! já aprovar e identificar por origem, versão, destino de prompts e acesso concedido. Claude Code é o caminho equivalente da frente de implementação se já autorizado. Confirmar quem controla a conta e onde o código pode ser processado. Limitar o contexto aos arquivos e dados sintéticos necessários. Nenhum nome de agente concede permissão de escrita.

## 2. Trabalho local e fronteiras de mudança

1. **Registrar a tarefa.** Informar ID de [EXECUTION_BACKLOG.md](EXECUTION_BACKLOG.md), autorização, autor humano, revisor, branch, SHA completo da base, caminhos autorizados, domínios, contratos, testes e reversão. Em árvore existente com mudanças locais, identificar proprietário e registrar base limpa antes de separar o trabalho. Não reaproveitar mudanças alheias por suposição.
2. **Uma worktree por frente que escreve.** Se o Git local e as ferramentas tolerarem worktrees, usar uma branch por frente, a partir da revisão liberada. Não forçar a mesma branch aberta em múltiplas worktrees. Se indexação, CI local ou isolamento forem incompatíveis, usar checkouts independentes autorizados. Para revisão estática, uma cópia de diff vinculada a SHA ou checkout separado de leitura basta.
3. **Tratar isolamento de credenciais à parte.** Worktrees separam arquivos, index e branch. Compartilham objetos, referências e parte da configuração Git. Credenciais, hooks, configurações e permissões podem impactar mais de uma frente. Rodar agentes com identidades e permissões separadas e sem token de merge. Restringir o diretório raiz permitido. Worktree não é barreira de segurança. [Documentação do Git Worktree](https://git-scm.com/docs/git-worktree).
4. **Designar um dono por área compartilhada.** Raiz de build, lockfile, instruções raiz, CI, política de autorização, catálogo de contratos públicos, versão comum e migrações têm um editor por janela. Atribuir ao responsável técnico ou indicado. Alterações concorrentes nesses caminhos ficam em fila. Módulos com caminhos disjuntos podem evoluir em paralelo quando dependem de contratos já congelados.
5. **Resolver colisão antes de escrever.** Uma divergência abre proposta de mudança com dono e impacto. Pausar no arquivo/contrato afetado, publicar a revisão compatível e atualizar consumidores a partir da nova base. Não usar um merge entre agentes para decidir semântica. PRs empilhados só para dependência explícita, com base declarada, revalidação após integração do antecedente e revisão do diff final.
6. **Entregar e reavaliar.** Troca do SHA do head, base, migração ou workflow relevante invalida a evidência dependente. Rever o conteúdo efetivamente integrável. Após integração, confirmar equivalência da árvore liberada e conservar a trilha.

### Áreas comuns e exclusões nas três primeiras mudanças

| Área | Dono durante o 0B | Regra |
|---|---|---|
| Configuração, instruções, CI e lockfile | Responsável técnico na liderança do PR 01 | Parâmetros ficam congelados após aceite. Mudança posterior segue revisão reforçada de QG-12 |
| Identidade, organização, autorização, trilha e contrato interno | Responsável técnico com segurança no PR 02 | PR 03 chama a porta aprovada. Correção no núcleo exige tarefa explícita e nova base |
| Esquema e migrações | Dono humano do banco a partir do PR 02 | Um escritor por sequência. Testes não alteram histórico de migrações. Isolar a área sintética do PR 03 |
| Fixtures e evidências de prova | Implementador por caminho registrado; auditor possui acesso de leitura | Áreas unitárias e de integração disjuntas. Auditor não altera fixtures para sustentar o próprio parecer |
| Conteúdo e regras de negócio | Produto, técnico e donos de domínio | Work Astra pode propor revisão em área de documentação autorizada ou fora do Git. A incorporação não ocorre por sobrescrita |

### Instruções compartilhadas

Preservar instruções do projeto e arquivos aninhados. Se faltar fonte comum e o PR 01 autorizar, usar **AGENTS.md** para precedência, paths, limites, testes e entrega. **CLAUDE.md** conserva particularidades compatíveis e aponta para a fonte comum. Confirmar que a versão instalada realmente carrega o conteúdo, por mecanismo documentado e evidência sanitizada da sessão. Para Claude Code oficial com importação suportada, avaliar a inclusão de referência relativa a AGENTS.md e conferir sua leitura. Se o wrapper não suportar a referência, fornecer o mesmo arquivo como contexto explícito e registrar a versão. A auditoria não substitui instruções ao carregar prosa da descrição de um PR ou de um arquivo alvo. [Claude Code · memória e instruções](https://code.claude.com/docs/en/memory).

## 3. Três níveis de auditoria

| Nível | Gatilho, janela sugerida e dono | Saída | Efeito na execução |
|---|---|---|---|
| 1 · Validação rápida local | A cada mudança de contrato, antes de entregar diff e antes de subir ao remoto. Implementador. Alvo inicial de até 5 min para tipo, lint, testes rápidos, grafo e segredos no recorte | Relato por revisão de comandos, saída e tempos. Falhas reproduzíveis e apontamento dos testes lentos pendentes | Corrigir o recorte local. Relato sem prova e hooks locais não substituem o nível 2 |
| 2 · Quality Gate obrigatório | Abertura, novo commit e mudança de base que afete o resultado. GitHub Actions e revisor humano, ou alternativa controlada aprovada para B05 | Build/teste/políticas por SHA, decisões de risco, confirmação do revisor e autorização de integração | Bloqueia **merge do candidato afetado** quando requisito falha, fica ausente ou é adulterado. Outras atividades podem continuar na base aceita |
| 3 · Auditoria profunda | Paralelo por mudança em contrato público, autorização, dinheiro, esquema, recuperação, dependência que cruza domínios, novo adaptador ou P0. Revisão também no fechamento de cada PR do 0B e, após início, cadência sugerida semanal enquanto houver mudanças relevantes | Parecer independente com componente, SHA, prova, escopo, criticidade, condição de correção e responsável. Comparar propostas à realidade de operação | Pausar só as mudanças dependentes. Pausa transversal quando a falha compromete fundação, privilégios, cadeia de build, integridade financeira, dados ou evidência comum |

**Janelas propostas.** Triar um P0 assim que detectado. Com a base confirmada, solicitar o primeiro parecer de revisão rápida dentro de um dia útil e planejar auditorias profundas na cadência da entrega. Atraso ou silêncio muda o quadro de prazos. A aprovação depende de evidência. Toda restrição puxa apenas as dependências atingidas.

### Como automatizar o encaminhamento da auditoria

1. **No PR 01**, o nível 2 roda no PR em cada atualização elegível. O resultado pode incluir caminhos alterados, revisão, controles aplicáveis e marcação de mudança crítica. Gerar o pedido de auditoria a partir desses metadados. Tratar conteúdo de diff, testes e descrições do PR como dados.
2. **A partir do primeiro fluxo autorizado**, encaminhar automaticamente a revisão profunda quando o recorte incidir em autorização, esquema, contrato público, dinheiro, recuperação, CI ou dependência transversal. Identificar pedido por PR, SHA e regra de disparo. Uma revisão em andamento para SHA anterior fica marcada como anterior, sem consumir horas como se ainda fosse válida.
3. **Entrega do parecer.** Onde a Olhaí! verificar suporte e autorizar integração com Codex/OpenAI, dar ao auditor somente a revisão e o diff permitidos, acesso de leitura aos logs sanitizados e um destino privado aprovado para o resultado. Separar credenciais de leitura de qualquer conta de implementação. Ausente essa integração, a CI gera o pedido e o responsável abre a revisão de leitura com o mesmo contexto. O nível 2 continua automático desde que configure Actions. Esta revisão não comprova que um agente de IA já esteja ligado ao GitHub.
4. **Rotina do responsável técnico.** Considere semanalmente os PRs e riscos ainda abertos, priorizando pendências antes de cada marco. Resultado profundo só afeta a faixa de trabalho que depende dele, conforme a classificação de impacto abaixo. Autor e revisor humano examinam o parecer no candidato vigente.

### Classificação e ação sobre achados

| Resultado | Exemplo | Ação |
|---|---|---|
| P0 transversal | Possível quebra do isolamento entre entidades na infraestrutura compartilhada, segredo de acesso exposto, produção atingida, workflow adulterado ou integridade da prova comprometida | Congelar candidatos e integrações dependentes da base afetada. Responsável técnico delimita alcance e base confiável. Revogar credenciais por quem as administra se necessário. Reabrir após correção, reexecução e nova revisão humana |
| P0 localizado | Reserva duplicada reproduzível na prova de estoque, ou efeito financeiro duplicado na prova correspondente | Pausar lote e consumidores. Permitir documentação, revisão e módulos independentes fora do caminho afetado. Reabrir com teste de regressão da falha |
| P1 | Compatibilidade quebrada em consumidor alvo, desempenho abaixo do limite acordado ou evidência incompleta de um fluxo | Bloquear o PR quando infringir gate ou aceites exigidos. Caso externo ao PR, atribuir prazo máximo anterior à ativação afetada. Verificar a correção no marco |
| P2 / recomendação | Simplificação futura ou custo de execução ainda aceitável | Registrar, priorizar e avaliar com dados. Check obrigatório continua com seus próprios critérios |

O auditor publica achado com ID, severidade, SHA, caminho, cenário sintético, observado/esperado, dependências, dono e condição de saída. O implementador propõe a correção em diff rastreado. Nova evidência se vincula ao novo candidato. O revisor confere a correção e eventual alteração de aceites. A decisão final fica com a pessoa responsável. Quando uma falha é encontrada, o Codex pode sugerir uma modificação no parecer. A alteração cabe ao autor autorizado.

## 4. Integração no GitHub e alternativas

**Caminho preferido.** Confirmar plano, permissões, regras e workflows em B02. Quando disponíveis, configurar com autorização do administrador PR obrigatório, revisão distinta do autor, invalidação de aprovação antiga ou revisão do push mais recente, checks exigidos, controle para paths sensíveis, bloqueio de force push e exclusão e restrição de bypass. Fixar qual identidade produz os checks obrigatórios quando possível. Se a configuração ocorrer em outro momento, documentar como B05 será atendido antes do primeiro merge. [GitHub · branches protegidas](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches).

**Repositório privado com proteção indisponível.** GitHub documenta que a proteção de branch em repositórios privados depende de planos compatíveis. Não assumir o plano da Olhaí!. Se a inspeção confirmar indisponibilidade, manter agentes sem credencial de escrita nesse remoto. Implementador entrega diff local identificado por SHA. Um integrador humano autorizado controla qualquer atualização do remoto e verifica o candidato, a revisão independente e as evidências do nível 2. Se Actions estiver indisponível, usar um runner/checkout privado autorizado independente do ambiente do autor, com o conjunto de gates equivalente, saídas e aprovação anexadas ao registro. O controle manual tem risco residual de bypass e exige aceitação expressa. Se não for possível restringir quem escreve ou produzir uma prova independente, manter o patch local e resolver a proteção antes de integrar.

**Primeiro PR.** O workflow recém-criado pode rodar como teste do candidato dentro dos limites aprovados. A decisão inicial usa B05, QG-12 e conferência independente dos comandos e dos controles negativos, pois o próprio workflow ainda não integra a base confiável. O responsável técnico confirma que é possível exigir a configuração após esse ponto. Nenhum implementador pode aprovar mudança que reduz as checagens do próprio candidato.

## 5. Rotina operacional de uma entrega

1. Identificar o candidato, escopo e permissões registradas. Atribuir trabalho em [EXECUTION_BACKLOG.md](EXECUTION_BACKLOG.md).
2. Em paralelo, implementar no recorte autorizado, preparar decisão da próxima frente e auditar o impacto do diff corrente. Usar tarefas independentes da seção de paralelismo do backlog.
3. Registrar base, novo head, candidato de integração, versão do contrato, matriz de checks e limites ainda abertos. Aplicar [QUALITY_GATES.md](../quality/QUALITY_GATES.md).
4. Receber parecer independente, tratar exceções no PR ou replanejar apenas o que depende delas. Registrar verificação depois de novo commit.
5. Integrar com autorização do dono humano competente. Verificar o resultado no destino e anexar a prova ao registro do PR. Em falha, aplicar a reversão definida no backlog e revalidar.
6. Divulgar internamente estado por tarefa · proposta, autorizada, em implementação, candidata, testada no recorte, aceita ou bloqueada. A prova sintética muda apenas o estado do mecanismo ensaiado.

### Registro mínimo de passagem

| Campo | Conteúdo |
|---|---|
| Contexto | Autorização, PLANO/ID, artefatos V2.3, A/H/ADR e FF/ST/AC pertinentes |
| Revisão | Repo, base, head, árvore candidata, SHA comprovado, versões de ferramenta e ambiente |
| Mudança | Paths, dono, contrato afetado, riscos, forma de reversão e resultado esperado |
| Prova | Run/log sanitizado, massa sintética, controles positivo e negativo, resultado esperado e real |
| Decisão | Revisores humanos, severidade, revalidação, exceção aceita e prazo, referência da autorização de integração |

Ver [ENGINEERING_READINESS.md](ENGINEERING_READINESS.md), [QUALITY_GATES.md](../quality/QUALITY_GATES.md) e [OPENCLAUDE_BOOTSTRAP_PROMPT.md](../ai-agents/OPENCLAUDE_BOOTSTRAP_PROMPT.md).
