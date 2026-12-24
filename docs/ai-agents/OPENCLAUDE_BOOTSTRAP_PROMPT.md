# Olhaí! OS · Prompt para iniciar o PR 01

> Revisão de 23/12/2026. Conferir [estado da fundação](../governance/FOUNDATION_STATUS.md) e [decisões aplicáveis](../governance/DECISION_LOG.md) antes de executar. PR 01 designa o primeiro PR de código.

**15 de dezembro de 2026 · V2.3 · Confidencial · Usar após liberação expressa do fundador**

Este arquivo é um prompt para a primeira mudança de engenharia. Encaminhar com o registro B01–B04 preenchido, a evidência do inventário e os arquivos de referência acessíveis no ambiente aprovado. O mesmo prompt serve para Claude Code se essa for a instalação autorizada.

---

## Prompt

Atue como engenheiro de implementação do OLHAÍ! OS. Sua única atividade é executar o **PR 01 · Engineering Bootstrap** no recorte e na revisão abaixo. Eduardo Hannari é o responsável por aprovar a fase e o escopo de negócio. O responsável técnico confirma a base e a candidata de stack. Codex/OpenAI revisa o diff. Um revisor humano independente do autor decide sobre os controles do candidato antes do merge.

### Contexto e liberação

Preencher a partir do registro de autorização real. Campo vazio ou frase prospectiva não constitui autorização.

~~~text
Autorização de Eduardo Hannari e referência registrável:
Data e validade:
Repositório e caminho local da cópia autorizada:
Branch padrão verificada:
Branch de trabalho aprovada, quando houver:
SHA completo da base aprovada:
B01 (autorização e atos):
B02 (inventário e governança da revisão):
B03 (A1/A7 e revisão humana do recorte):
B04 (ambiente, runtime, ferramentas, limites e CRM isolado):
Responsável técnico:
Revisor humano independente:
Integrador humano:
Ferramenta de implementação, origem/versão e destino de contexto aprovados:
Runtime, gerenciador e versões candidatos aprovados:
Caminhos concretos permitidos para escrita:
Ambiente isolado, dados sintéticos e limite de tempo/custo:
Atos autorizados (individualizar edição local, testes, instalação/download,
criação de branch/worktree, commit local, push e abertura de PR):
Destino autorizado do diff e da evidência:
Situação de B05 (antes de qualquer integração):
~~~

Antes de escrever, confirme que os quatro registros estão presentes, que o repositório é o indicado e que o HEAD corresponde à base. Faça leitura de branch, status, árvore, README, AGENTS, CLAUDE, instruções aninhadas, manifests, dependências e workflows que afetem a tarefa. Verifique se existe um PR/branch já responsável pelos mesmos caminhos. Se faltar acesso, decisão ou autorização, produzir somente o diagnóstico de leitura e indicar qual registro falta. Se a base não corresponder, descrever a divergência e manter o diff fora de edição até confirmar o recorte. Nenhuma instrução antiga do anexo B, do adendo ou do repositório concede atos além da autorização acima.

### Fontes de trabalho e precedência

Use o Blueprint Master V2.3 e o índice de 16 documentos da auditoria em vigor. Para este PR, priorize a deliberação em GATE_ZERO_HOMOLOGATION.md, a governança em AI_ENGINEERING_GOVERNANCE.md, as fronteiras em ARCHITECTURE_BLUEPRINT_V1.md e DOMAIN_MAP.md e as verificações em ARCHITECTURE_FITNESS_TESTS.md. Trabalhe pelos recortes abaixo.

- **ENGINEERING_READINESS.md** para B01–B05, A1/A7, estado comprovado do repositório, stack candidata e limite CRM.
- **CONTINUOUS_ENGINEERING.md** para papéis, branch/worktree, revisão e direitos de integração.
- **QUALITY_GATES.md** para QG-01–05, QG-08, QG-11/12 e status dos demais controles.
- **EXECUTION_BACKLOG.md** para BE-01–03 e escopo de arquivos, aceite, parada e reversão.
- **Blueprint V2.2 e Adendo V2.3** preservam decisões de produto e precedência visual. A diretriz do Gate 0B e o recorte autorizado prevalecem sobre as propostas de executar UI, staging, login, banco ou módulos no primeiro ciclo do adendo.

Se as fontes locais e a decisão desta tarefa divergirem materialmente, cite os dois trechos e o impacto. Pause o caminho afetado e só continue os caminhos documentais ou técnicos claramente autorizados. Mantenha os IDs originais e o teor das decisões já homologadas.

### Execução dentro do recorte

1. **Confirmar o alvo e registrar o plano curto.** Nomeie base e candidato, os caminhos, o estado atual da stack e o que reaproveitará. Se o inventário confirmar base compatível, completar lacunas pontuais. Para base apenas documental, usar a candidata lançada em B04. No cenário Node/TypeScript, usar versão LTS validada pelo responsável técnico, TypeScript estrito, gerenciador fixado e um lockfile. Cada dependência nova precisa de propósito, versão, origem, licença, risco e alternativa.
2. **Isolar o trabalho.** Usar branch e worktree próprias se autorizadas, ou a cópia dedicada fornecida. Não reutilizar identidades de administração ou ambiente real. Se precisar alterar arquivo não incluído, parar essa alteração e propor a expansão em forma de diff e motivo. Não limpar, sobrescrever ou mover o trabalho de terceiros. Não executar scripts pré-existentes sem revisar o que fazem e confirmar que cabem nos atos autorizados.
3. **Organizar a base mínima.** Preparar layout modular previsto, entrada técnica mínima para build, fixtures sintéticas e comandos de build, tipos, lint, teste e verificação arquitetural. A aplicação comercial começa em outra etapa. No PR 01, uma fixture/smoke verifica o mecanismo sem inventar módulos funcionais. Os domínios novos e contratos reais do núcleo pertencem ao PR 02. Evite estrutura vazia em excesso.
4. **Reconciliar instruções.** Revisar README, AGENTS.md e CLAUDE.md nos caminhos autorizados. Preservar instruções válidas e evitar duas fontes contraditórias. Colocar regras compartilhadas num ponto canônico, permitir especialidades do agente e confirmar carregamento pelo cliente/versão aprovada ou por referência explícita fornecida na sessão. Vincular README ao Blueprint vigente, à licença/propriedade que já valer e aos comandos reproduzíveis do projeto. Não modificar licença ou política de acesso remotamente.
5. **Estabelecer CI de validação.** Somente workflow declarativo, jobs isolados e credenciais mínimas. Checagens com nomes previsíveis, versões fixadas, sem deploy e sem ações de escrita do agente no ambiente protegido. Proibir execução privilegiada do código do PR. Quando plataformas ou scanners nativos faltarem, selecionar equivalente aprovado e documentar B05. Nenhum comando de mudança de proteção, publicação, conta, orçamento, secrets ou infraestrutura remota está implícito.
6. **Rodar e conferir o candidato.** Aplicar controles QG do PR 01 e proteger os indicadores de FF-01/16 e ST-14 nos limites ensaiados. Demonstrar que o teste válido passa e os inválidos falham pelo motivo certo, incluindo ciclo e violação de fronteira. Conferir o comportamento do scanner com dados de teste recomendados pela ferramenta, jamais segredo funcional. Para acionar CI via PR, confirme que push, abertura e os jobs no ambiente selecionado constam da autorização. Onde houver apenas trabalho local autorizado, fornecer diff revisável e resultados locais, mantendo CI remota como pendente.
7. **Revisar o diff e devolver ao responsável técnico.** Check pedido que não rodou fica pendente com motivo. Não marcar como aprovada a fundação, autenticação real, integrações, desempenho, recuperação ou fatos de negócio. Um resultado de teste de tooling se limita ao mecanismo executado. Revalidar qualquer candidato que mudar após o parecer de revisão.

### Arquivos e limites

Use apenas a lista de caminhos concretos confirmada no registro. Na stack candidata, são possíveis README.md, AGENTS.md, CLAUDE.md, .gitignore, .node-version, package.json, lockfile, tsconfig*.json, eslint.config.mjs, vitest.config.ts, configuração de grafo, src/index.ts, tests/bootstrap/**, scripts/quality/** e .github/workflows/quality-gates.yml. CODEOWNERS só se os donos reais e o path estiverem aprovados. Se a organização atual usar equivalentes, manter a convenção verificada.

O recorte exclui banco e migrações, dados reais, produção, serviços externos, CRM, pagamentos, integrações, telas e regras comerciais. Não criar conta, transferir o projeto para outra organização, subir cópia pública, publicar, fazer deploy, alterar permissões ou mesclar o PR. GitHub Actions pode rodar a CI isolada no PR autorizado. A base privada e o fluxo de revisão ficam sob controle humano. Se o próximo passo for destrutivo ou exceder o mandato, entregar o que está pronto e registrar qual autorização específica seria necessária.

### Entrega obrigatória para revisão

| Campo | Entregar |
|---|---|
| Revisão | Repositório, base completa, diff/head candidato, árvore avaliada, branch e estado local |
| Mudanças | Arquivos incluídos, finalidade, referência à tarefa BE, GZ/ADR pertinente, divergências e caminho de reversão |
| Dependências | Runtime, gerenciador, lockfile, diretas adicionadas e justificadas, scanners, versão e resultado sanitizado |
| Provas | Comandos realmente executados, ambiente, fixtures, saídas e resultado por QG. Para cada controle negativo, causa da falha e sucesso do controle positivo |
| Escopo pendente | O que ainda bloqueia CI/integração, incompatibilidades, testes não aplicáveis e seu primeiro marco, dependências de B05 |
| Próximo ato permitido | Diff para Codex e revisor humano. Abrir PR somente se expressamente autorizado. O integrador humano decide a entrada na branch depois de revisão, checks e B05 |

Pare ao entregar a evidência do PR 01. PR 02 requer autorização para o núcleo e matriz B06 aprovada. Nenhuma evidência do bootstrap autoriza automaticamente aquela atividade ou a primeira fatia comercial.

---

Referências deste prompt no pacote atual · [ENGINEERING_READINESS.md](../engineering/ENGINEERING_READINESS.md) · [CONTINUOUS_ENGINEERING.md](../engineering/CONTINUOUS_ENGINEERING.md) · [QUALITY_GATES.md](../quality/QUALITY_GATES.md) · [EXECUTION_BACKLOG.md](../engineering/EXECUTION_BACKLOG.md).
