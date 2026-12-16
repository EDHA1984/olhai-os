# Olhaí! OS · Governança de engenharia assistida por IA

**11 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Mandato em vigor.** G §§17, 21 e 26 restringem a etapa atual à documentação. Esta é uma proposta para uso futuro de Claude Code, Codex e revisores humanos. Não cria instruções ativas no repositório nem autoriza iniciar provas. O mesmo limite vale para instruções antigas preservadas como histórico.

## 1. Fonte única e precedência

O destino desejado é o repositório privado sob controle da Olhaí!. Até comparar versões e obter autorização de incorporação, o pacote constitui candidatura documental externa à árvore Git. A referência de A §§2–5 indicava CLAUDE.md, README e arquitetura-inicial.md, além do Blueprint e adendo. A ausência atual de AGENTS.md, o conteúdo atual de CLAUDE.md, as regras aninhadas, a proteção e o plano da conta não foram verificados. A referência pessoal recebida nesta sessão não substitui instruções do projeto.

| Ordem | Autoridade no projeto | Como resolver mudança |
|---|---|---|
| 1 | Limites de segurança, autorização explícita vigente e decisão registrada do responsável pelo produto no escopo de sua competência | Se houver conflito material, congelar o ato afetado e apresentar divergência com evidência |
| 2 | Direções homologadas de produto, B e alterações expressas de K. Uma futura V2.3 aceita passa a consolidar revisões aprovadas | Toda mudança aponta requisito, decisão, responsável, validade, teste e histórico |
| 3 | ADRs aceitos, política de segurança e contratos versionados | ADR proposto não revoga aceito. Se incompatíveis com produto, discutir antes de executar |
| 4 | Instruções locais aplicáveis de trabalho e padrões operacionais reconciliados | Respeitar o escopo de cada arquivo. Nenhum adaptador de agente amplia autorização |
| 5 | Backlog, planos, auditorias, exemplos, imagens ilustrativas, mensagens e anexos históricos | Servem de referência. O anexo A §13 tem os AC individuais reafirmados por B §23. Anexo B não autoriza execução |

Conflito não resolvido não se decide pela data do arquivo, pela ferramenta mais nova ou por maioria de modelos. Preservar o material anterior, registrar as duas interpretações e encaminhar apenas a decisão material. Este arranjo documental não altera regras de segurança ou precedência impostas pela plataforma de execução.

## 2. Estrutura proposta após inventário e autorização

| Destino lógico | Conteúdo canônico e ação |
|---|---|
| README.md | Índice, posição dos documentos, status de fase, responsáveis e forma de encontrar a versão aceita |
| AGENTS.md | Se ausente, propor documento comum curto com limites, precedência, área de mudança, verificação e entrega. Se existente, comparar e propor diff |
| CLAUDE.md | Preservar instruções específicas compatíveis. Referenciar a fonte comum e manter apenas particularidades do agente. Validar se a versão efetivamente carrega a referência |
| docs/product | Um mestre, matriz e histórico de alterações. Congelar a versão anterior com hash. Mapear K sem perder sua aprovação visual |
| docs/architecture | Mapa, dados, segurança, resiliência e ADRs aceitos ou propostos com estado. Reconciliar arquitetura-inicial.md antes de mover conteúdo |
| docs/contracts e docs/design | Contratos aprovados, exemplos sintéticos, versões da referência visual, tokens e fluxos. Uma origem por definição |
| docs/qa e docs/handoffs | Critérios, rastreio por commit, falhas, evidência sanitizada e handoff. Nunca guardar segredo ou dado clínico real |
| docs/governance | Política de revisão e checklists da fase. Evitar manter regras incompatíveis em duas árvores |

As pastas são sugestões de organização. O pacote atual usa nomes planos e links relativos. Se incorporado futuramente, atualizar links e validar referências em uma mudança exclusivamente documental. Registrar a linha de base dos arquivos existentes antes de promover qualquer versão.

## 3. Trabalho simultâneo controlado

**Antes de abrir trabalho**, identificar autor humano responsável, agente, branch e commit base completos, objetivo, IDs de requisitos e aceite, arquivos permitidos, restrições, domínios e contratos afetados, dependências, dados sintéticos, prova esperada e plano de reversão. Registrar bloqueios e declarar o que não será tocado. O papel de um agente é uma atribuição, não uma credencial.

| Frente futura | Pode trabalhar em paralelo | Condição de integração |
|---|---|---|
| Produto e experiência | Estados de tela e fluxos com exemplos rotulados | Mesmo contrato aceito, regras e permissões da fatia. Aceite visual do PO |
| Domínios distintos | Mudanças em superfícies disjuntas e testes do próprio domínio | Nenhuma escrita alheia ou alteração não negociada. Mesma base de contrato |
| Dados e segurança | Revisão de chaves, ameaças e cenários negativos | Um responsável serializa migrações, modelo de autorização e nomenclatura de eventos |
| Contrato compartilhado | Somente proposta e revisão até congelar a versão necessária | Um dono coordena PR de contrato antes dos consumidores. Testar versões N e N−1 |
| Revisão | Conferir diff, critérios e evidência de outro autor | Autor da proposta não concede aprovação final a si mesmo. Em domínio crítico, exigir revisão humana competente |

**Exemplo.** Uma pessoa define o contrato de fechamento. Quem desenha a interface e quem especifica o estoque podem usar os mesmos dois pares sintéticos. Se o contrato muda para incluir par individual, abrir alteração versionada, pausar consumidores incompatíveis, ajustar fixtures e retomar a partir da mesma revisão. Nenhum agente resolve a divergência editando silenciosamente as interfaces dos demais.

## 4. Branch, PR, CI e reversão

1. **Inventário.** Com acesso autorizado, confirmar instruções do diretório alvo, branch padrão, estado local, controles remotos, CI, responsáveis, padrões e dependências. Honrar nomes vigentes. Propor branches curtas por ID e intenção, como docs, feat ou fix. Reconciliar qualquer prefixo adicional com CLAUDE.md.
2. **Mudança mínima.** Separar alteração de contrato e esquema destrutivo, refatoração e mudança de comportamento. Proibir reescrita de história, alteração de workflow, permissão, dependência ou ambiente fora do escopo. Não remover trabalho alheio. Revisar diff completo, inclusive arquivos não esperados.
3. **Dependências.** Informar propósito, alternativa nativa, manutenção, licença, origem, versões fixadas, risco transitivo, impacto no pacote, reversibilidade e custo de saída. Atualização material requer revisão. Registrar inventário de componentes e titularidade. Ferramenta de IA não decide sozinha adoção de infraestrutura.
4. **CI futura.** Validar cadeia de documentos, dependências, ciclos e propriedade, contratos, compatibilidade, segredos, integridade de migração e testes de domínio. Em ambiente isolado, verificar escopo real de banco, concorrência, integração, reenvio e regressão. Usar credenciais mínimas e nenhum segredo de produção em execução não confiável. Execução de CI não concede autorização para publicar.
5. **Revisão.** PR identifica o que mudou, o que ficou de fora, risco, evidência reproduzível, dados sintéticos, antes/depois e reabertura. Revalidar após novo commit. Mudanças financeiras, clínicas, de autorização ou recuperação precisam de especialista adequado. Uma segunda IA pode apontar inconsistências. Ela não substitui aceite independente de quem responde pelo risco.
6. **Proteção.** Se disponível, exigir PR, aprovação vigente, checagens obrigatórias e restrição de exclusão, força e exceções administrativas. Se indisponível, limitar quem escreve, reter agentes em modo de leitura ou submissão de diff e exigir integração manual por responsável distinto com conferência do hash. Esse controle manual é inferior à imposição automática. Avaliar plano ou organização se não atender ao risco.
7. **Migração.** Registrar ordem global e dono, impacto de bloqueios, versões simultâneas, contagens e somas de controle, compatibilidade da aplicação anterior e ensaio de restauração. Expandir, migrar, validar e contrair em alteração separada. Nunca tratar uma migração inversa destrutiva como reversão automática.
8. **Saída.** Bloquear ativação que falhe em controle crítico. Em degradação, suspender a capacidade afetada, preservar evidência, reverter aplicação compatível ou corrigir para frente. Reconciliar eventos e aprovações pendentes. Credenciais, cópias, domínios, contas e transferência de conhecimento permanecem sob responsável da Olhaí!.

## 5. Ficha de passagem entre autores

| Campo obrigatório | Regra |
|---|---|
| Objetivo e autorização | Fase, escopo explícito, dono, limites e validade |
| Origem | Branch e commit base, versão documental, IDs B/AC/H, ADRs e contratos |
| Resultado | Arquivos e diffs, comportamento alterado, decisão que ampara cada mudança |
| Prova | Ambiente, revisão, comando futuro realmente utilizado, saída integral sanitizada, massa, tempo, falhas e links |
| Estado | Proposto, homologado documentalmente, em implementação, implementado, testado, aceito ou bloqueado. Indicar o nível da evidência |
| Pendências | Risco residual, decisão faltante, responsável, reversão e próxima ação permitida |

**Aplicação a este pacote.** Gate 0A documental. Sem branch alterada, código de produto, CI ou testes de software. Os 16 entregáveis são enumerados em [Blueprint Master V2.3](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md). Os estados de aceite seguem [Homologação do Gate Zero](GATE_ZERO_HOMOLOGATION.md).

**Referências consultadas em 15/12/2026.** [NIST SP 800-218, SSDF 1.1](https://csrc.nist.gov/Pubs/sp/800/218/Final) para preparação, proteção, produção segura e resposta. [GitHub, protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) para distinguir recursos da plataforma de configuração efetivamente verificada. Ver [Auditoria arquitetural](ARCHITECTURAL_AUDIT.md), [Verificações de arquitetura](ARCHITECTURE_FITNESS_TESTS.md) e [Registro de decisões arquiteturais](ARCHITECTURE_DECISION_RECORDS.md).
