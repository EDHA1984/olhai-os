# Olhaí! OS · Backlog da fundação

> Revisão de 23/12/2026. Conferir [estado da fundação](../governance/FOUNDATION_STATUS.md) e [decisões aplicáveis](../governance/DECISION_LOG.md) antes de executar. PR 01 designa o primeiro PR de código.

**15 de dezembro de 2026 · V2.3 · Confidencial · Fila proposta para o Gate 0B**

Liberações e donos em [ENGINEERING_READINESS.md](ENGINEERING_READINESS.md). Critérios de integração em [QUALITY_GATES.md](../quality/QUALITY_GATES.md). Todos os PRs, testes e tarefas de execução abaixo estão **propostos e pendentes de autorização**. A base corrente do repositório ainda precisa ser confirmada.

## 1. Caminho crítico

~~~mermaid
flowchart TD
  L["Leitura autorizada e aceite B01–B04"]
  J["PR 01 · Bootstrap"]
  G["B05 · Revisão e integração"]
  K["PR 02 · Núcleo com escopo sintético"]
  P["PR 03 · Provas de fundação"]
  A["B08 · Aceite 0B e liberação da fatia"]
  L --> J --> G --> K --> P --> A
~~~

A matriz sintética B06 antecede o PR 02. As políticas de ensaio B07 precedem os lotes afetados do PR 03. A revisão de acesso, operação e custo ocorre à medida que o risco entra no escopo. O fundador pode autorizar só um PR ou um conjunto expresso de atos condicionados aos marcos. Cada abertura ainda valida base, condições e paths.

**Evidência do caminho crítico:** B01–B04 → diff do bootstrap com checks e confirmação B05 → relatório do núcleo e matriz B06 → lote de provas B1–B7 com limites e riscos → aprovação B08. O responsável técnico registra horário, SHA e pessoas designadas em cada passagem.

## 2. Três PRs autorizáveis

### PR 01 · Engineering Bootstrap

| Campo | Definição |
|---|---|
| Resultado | Criar uma base de engenharia mínima que compile, verifique o recorte, documente instruções compartilhadas, descubra testes, valide fronteiras e produza evidência de CI sem segredos. Preparar ambiente local dedicado e runner efêmero, se autorizado. Sem funcionalidades de produto |
| Entrada | B01–B04. Trabalhar sobre SHA verificado. Se houver material compatível, completar lacunas observadas. Se a árvore contiver implementação ou instrução conflitante não inventariada, pedir ajuste específico de recorte |
| Arquivos previstos | Existentes equivalentes ou, após registrar allowlist, README.md, AGENTS.md, CLAUDE.md, .gitignore, .node-version, package.json, lockfile único, tsconfig*.json, eslint.config.mjs, vitest.config.ts, configuração do grafo, src/index.ts, tests/bootstrap/**, scripts/quality/** e .github/workflows/quality-gates.yml. Opcional .github/CODEOWNERS com nomes e competência aprovados. Evidências preferencialmente no PR autorizado |
| Aceite | Fresh checkout autorizado instala de forma reproduzível, build/type/lint passam, teste smoke real passa, controle negativo reprova, scanner e política de dependências registram resultado, grafo bloqueia ciclo/import indevido. Validação independente da política e da revisão candidata. Nenhuma dependência de segredo, ambiente permanente ou modelo externo |
| Testes | QG-01 a 05, QG-08, QG-11 e QG-12; smoke do pipeline, exemplo de fronteira válida e duas inválidas, simular falha do gate com fixture, demonstrar detecção de segredo por fixture não funcional. Registrar FF-01/16 e ST-14 apenas até cobertura demonstrada. QG-06/07/09/10 sem capacidade no PR ficam justificados e visíveis |
| Parar | Base mudou ou está suja com alterações não pertencentes à tarefa. Ferramenta de implementação sem origem/destino aprovado. Lockfile ou dependência gera risco crítico. Autor precisaria alterar credencial, permissão remota, build existente fora de escopo ou implantar ambiente permanente. QG-12 nunca pode ser removido para avançar |
| Reversão | Antes de integrar, encerrar candidato e guardar diff para revisão, preservando trabalho local alheio. Após integração, revert por commit em PR revisado. Manter a proteção e a checagem anterior vigentes. Se o próprio workflow falhar, corrigir em alteração separada com B05. Nenhuma migração ou dado de aplicação envolvido |

### PR 02 · Core Foundation

| Campo | Definição |
|---|---|
| Resultado | Identidades sintéticas, organizações, entidades e unidades, vínculo temporal, escopo por ação, auditoria mínima, chaves e fronteiras públicas internas. Um banco PostgreSQL efêmero dedicado ao teste. Incluir catálogo de portas e contratos internos mínimos do núcleo |
| Entrada | PR 01 aceito, B06, revisão e autorização expressa para este recorte. Infra de teste, engine e versão aprovadas no contexto isolado. Aprovar a sequência de migração e dono da base |
| Arquivos previstos | src/kernel/**, src/modules/identity/**, src/modules/organizations/**, src/modules/authorization/**, src/modules/audit/**, src/contracts/foundation/**, db/migrations/<ordem-aprovada>*, tests/unit/foundation/**, tests/integration/foundation/** e fixtures/foundation/**. Alterar CI somente por caminho previamente autorizado para ligar os jobs obrigatórios, sujeito a QG-12 |
| Aceite | IDs e vínculo governam o escopo. Duas entidades com unidades e dados sintéticos comparáveis. Permite leitura/ação autorizada e nega fora do escopo, sem contexto, expirado e revogado. Trilha registra ator, hora, ação, escopo e correlação, sem dados reais. Escrita passa pela porta do dono. Banco e permissões testados com papel de execução, sem usar o proprietário/administrador para simular cliente. Starter sem regra comercial |
| Testes | QG-01–12 aplicáveis. FF-01/02/03/04/05/13/23 no que o núcleo expõe, FF-24 com migração incremental/reconstrução. ST-12 e ST-22 no recorte do núcleo. Controle válido e negativos, 100 alternâncias de escopo com pool/erro/contexto ausente conforme FF-04. Recusas de autoaprovação se essa guarda integra a prova; reservar B7 para superfícies sensíveis futuras |
| Parar | Conceder privilégio global para fazer teste passar, resultado negando tudo, escopo por hierarquia sem delimitar entidade, migração colide ou exige contração no formato base, credencial real ou vazamento em logs. Abrir divergência quando ferramenta ou stack existente exigirem outro desenho |
| Reversão | Rejeitar merge enquanto falhar a invariante. Em teste isolado e descartável, recriar cópia sintética sem atingir terceiros. Após integração, voltar o leitor compatível ou corrigir para frente com migração aditiva e prova. Não aplicar down destrutivo como reversão automática |

### PR 03 · Foundation Proof

| Campo | Definição |
|---|---|
| Resultado | Provas reproduzíveis dos mecanismos da fundação. Lotes B1–B7 do Gate 0B em modelos sintéticos mínimos. Incluir concorrência, falha/rollback, idempotência, contratos, restauração, nova área, troca de adaptador e leitura consolidada. Capturar contagens, saldos, tempos, versão e negativa |
| Entrada | PR 02 aceito, B07 e autorização expressa do recorte. A2, A3, A4 e A6 decididos como hipóteses das provas pertinentes. Fixar arquivos e responsabilidades de cada lote |
| Arquivos previstos | proofs/foundation/{transaction,providers,evolution,recovery,analytics,policies}/**, tests/proofs/{transaction,providers,evolution,recovery,analytics,policies}/**, fixtures/proofs/**, arquivos de schema sintético em proofs/foundation/recovery/schema/** quando aprovados. Reusar núcleo e contratos aceitos. Alteração no núcleo ou migração canônica pede PR específico antes de retomar o teste. Evidências do ensaio no PR e armazenamento autorizado |
| Aceite | Cada lote crítico da tabela seguinte demonstra o mecanismo, a negativa, o corte de falha, o estado após recuperação e o alcance. Nenhuma integração com fornecedor real, implantação de módulo comercial ou acionamento de capacidade clínica, fiscal ou financeira real. Achado P0 da fatia impede B08 |
| Testes | QG-01–14 nos caminhos aplicáveis e evidência por lote. Regressões comandadas com fixtures fixas. Cada prova declara o que cobre e o que resta por validar nas fatias. Isolar a auditoria de desempenho e recuperação dos testes rápidos |
| Parar | Corte produz órfão, segunda baixa, acesso cruzado, perda sem reconciliação, resultado sem reprovação prevista ou aprovação por ausência de prova. Interromper só o lote dependente quando a base comum estiver íntegra. Prova de indisponibilidade que compromete base comum bloqueia B08 |
| Reversão | Descartar somente ambientes de prova dedicados dentro da autorização. Registrar os estados e evidências primeiro. Reverter componentes sintéticos por diff revisado. Se a falha estiver no núcleo, congelar a referência afetada, corrigir em alteração controlada e reexecutar lotes dependentes |

### Matriz de prova do PR 03 e saída

A composição dos lotes remete a "GATE_ZERO_HOMOLOGATION.md" §4. Reutilizar evidência ainda válida dos PRs 01/02, ligada à árvore do PR 03 e reexecutar quando o código, contrato, permissões ou esquema aplicável mudar. Critérios completos estão nas fichas FF/ST da V2.3.

| Lote | Prova e amostra mínima | Evidência para liberar |
|---|---|---|
| B1 · Governança e fronteiras | FF-01/02/03/16, ST-14. Incluir um domínio sintético de royalties por contrato publicado (ST-03) sem mudar regras centrais. Quebra de contrato e acesso interno indevido falham. Consumidor da versão anterior continua | Grafo antes/depois, diff dos pontos de registro e versões suportadas, saída negativa, parecer independente |
| B2 · Identidade e escopo | FF-04/05/13/23, ST-12/22. Reusar a mesma conexão com duas entidades, simular revogação e operação válida. Superfícies ainda ausentes ficam inventariadas | Matriz positivo/negativo, concessões do papel de execução, zero ação cruzada e trilha coerente |
| B3 · Transação e física | FF-06/07/11/14, ST-07/09/23. Tentar reservar uma armação com dois vendedores, provar 1 vencedor, nenhum saldo negativo. Injetar interrupções **controladas na prova de aplicação**, com estado observado antes/depois. Dois pares encomendados em uma linha geram duas OS. Pronto e acessório não geram OS. Simular custódia/inspeção sem física real | Exatamente um estado válido por corte, zero órfão e versão vigente. Identificar 15 OS ausentes numa amostra de 300 enviadas/285 retornadas e bloquear as 5 reprovadas |
| B4 · Dinheiro e adaptadores | FF-08/09/10/22, ST-01/08/21/24. Pedido R$ 700, efeito R$ 200, saldo R$ 500 após dez avisos. Seis ordens de chegada manual/offline/retorno preservam um efeito; dois efeitos legítimos iguais permanecem dois. Taxa/repasse/estorno separados e ambiguidade em revisão. Trocar adaptador A por B para novas intenções, consultar histórico pelo original | Contagens, identidade econômica, saldos por centavo e rollback por roteamento sem duplicar emissão. Declarar escopo da prova de comissão, com versão anterior preservada. Aprovação externa não constitui depósito |
| B5 · Recuperação e protocolo offline | FF-15/24/26, ST-06/10/11/17. Restaurar cópia fictícia de banco, objetos e acesso da prova; conferir versões, hashes, saldos e ausência de novos efeitos na reabertura. Versão anterior e fila convivem com adição de esquema. Para sincronização usar 800 itens sintéticos rastreáveis e limiar 792 respostas/conflitos em 10 min nas condições acordadas | RPO/RTO observados e escopo da medida, inventário comparado, quarentena de saídas antes de reabrir, reconciliação sem perda silenciosa |
| B6 · Leitura e carga | FF-12/25, ST-13/18. Dois pares × dois pagamentos, total de venda R$ 700 uma vez. Coorte de 315 × R$ 700 totaliza R$ 220.500. Recriar recortes por origem autorizada. Comparar transação com e sem painel concorrente. Se o painel ficar indisponível, provar venda sintética independente | Totais e contagens exatos, corte e versão, baseline e tempos nas condições acordadas. Relatório de impacto local e limites |
| B7 · Capacidades sensíveis | FF-17/18, ST-20/25. Ferramentas de IA, revisão clínica e protocolo fiscal simulados. Validar recusa sem revisão, versão de política, suspensão de uma capacidade sem parar as independentes. Documento ou entrada externa é dado na prova. Sem conta real ou acesso clínico | Trilhas de recusa e controle positivo no mecanismo permitido. Capacidades não demonstradas ficam desligadas e fora da fatia autorizada |

**Condição B08.** O responsável técnico e o revisor confirmam os lotes relevantes com resultado reproduzível e nenhum P0 exposto na primeira fatia. O fundador aprova a saída e a execução da fatia. Um lote fora do recorte de lançamento exige justificativa expressa e capacidade isolada/bloqueada, sem declarar cumprimento parcial como sucesso total.

## 3. Fila de tarefas

Os caminhos abaixo são **candidatos** no repositório ou equivalentes identificados no inventário. A autorização deve fixar paths concretos do candidato antes de editar. Leitura de contexto pode ser mais ampla dentro do repositório aprovado. Alteração em glob compartilhado exige dono único da seção 2 da esteira.

| ID e prioridade | Objetivo | Agente / dono humano | Depende de | Escrita autorizável | Critério e testes exigidos | Paralelo e parada |
|---|---|---|---|---|---|---|
| RD-01 · P0 | Capturar base e controles | Responsável técnico, leitura | Cópia autorizada ou sessão GitHub permitida | Nenhum arquivo do repo | Roteiro somente leitura B02, SHA, governança, workflows, proteção, implementação | Em paralelo a RD-02/03. Sem acesso, permanece pendente |
| RD-02 · P0 | Nomear donos, revisar limites, aceitar A1/A7 e autorização | Edu, técnico, Work Astra e revisor humano | V2.3 e escopo do PR 01; SHA chega de RD-01 | Registro privado aprovado de liberação, fora das áreas de código | B01/B03 assinados e revisão do recorte sem P0 exposto. Sem teste de software | Em paralelo à captura. Sem autorização, nenhuma execução |
| RD-03 · P0 | Decidir candidato, ferramenta, isolamento e quota | Técnico, arquitetura e segurança | RD-01 para fechar candidata, revisão do ambiente | Registro da decisão autorizado | B04 aprovado com alternativas e condições. Verificação de versões/origem e ambiente, sem teste da aplicação | Levantamento em paralelo. Fechamento condiciona PR 01 |
| RD-04 · P1 | Inventariar CRM e fronteiras externas | Técnico/CRM e Codex para revisão de evidência | Acesso a documentação ou responsável do CRM | Nenhuma mudança de integração | Ficha H11-CRM com dados sintéticos e limites. Conferir autoridade e portabilidade | Em paralelo aos três PRs se desligado. Bloqueia sincronização e stack definitiva |
| BE-01 · P0 | Reconciliar instruções e colocar a base reprodutível | OpenClaude/Claude Code, técnico | B01–B04 | README.md, AGENTS.md, CLAUDE.md, .gitignore, .node-version, package.json, lockfile, tsconfig*.json, eslint.config.mjs, src/index.ts | Build e tipo/lint em checkout limpo. Confirmar carregamento de instruções e licença/origem do seletor | Escritor único da raiz. Colisão com instruções/histórico pausa |
| BE-02 · P0 | Preparar verificação, smoke e CI sem segredo | Implementador, técnico | BE-01 decide comandos, versões e caminhos | vitest.config.ts, config do grafo, scripts/quality/**, tests/bootstrap/**, .github/workflows/quality-gates.yml e CODEOWNERS se decidido | QG do PR 01. Teste de controle positivo/negativo, scanner, lockfile e resultado da CI | Pode preparar fixtures enquanto BE-01 fecha. Não alterar lockfile em paralelo |
| BE-03 · P0 | Revisar bootstrap e integrar | Codex leitura, revisor humano e integrador | BE-01/02, B05 | Parecer ou PR autorizado pelo humano; nenhum patch do auditor | Concordância de base/head/árvore, evidência independente, controle antienfraquecimento | Revisar enquanto aparecem diffs. Integração bloqueada sem B05 |
| CF-01 · P0 | Definir contrato mínimo, matriz e migração | Técnico/segurança, Work Astra e revisor | PR 01 e B06 | src/contracts/foundation/** e área de decisões previamente autorizada, apenas após liberação | Positivo/negativo, revisão de escopo temporal, grafo e compatibilidade | Preparar especificação e fixtures antes do PR 02, sem código. Contrato tem dono único |
| CF-02 · P0 | Implementar núcleo organizacional, autorização e auditoria | OpenClaude/Claude Code, dono do banco | CF-01, PR 02 autorizado | src/kernel/**, src/modules/{identity,organizations,authorization,audit}/**, db/migrations/<ordem-aprovada>* | Inicialização/upgrade, FF-01/02/04/05/13, autorização efetiva e trilha protegida | Serializar migrações e guardas. Interromper se só passa com privilégio amplo |
| CF-03 · P0 | Provar e revisar isolamento do núcleo | Implementador em testes, Codex em leitura, segurança | CF-01; prova final após CF-02 | tests/{unit,integration}/foundation/**, fixtures/foundation/**. Auditor só parecer | QG-06/07/09/10/12, FF-23/24 aplicáveis, ST-12/22. Zero exposição/alteração indevida | Preparar negativos em paths separados. Parar resultados do núcleo com base misturada |
| PF-01 · P0 | Provar atomicidade, reserva, OS e dinheiro | Implementador, FIN/operação e técnico | PR 02, B07, A2/A3/A4 | proofs/foundation/{transaction,providers}/**, tests/proofs/{transaction,providers}/**, fixtures/proofs/{transaction,providers}/** | B3 e B4, incluindo troca de adaptador. Valores, concorrência, efeito único, recuperação | Paralelo a PF-02/03 com fixtures isoladas. Pausar por falha física ou financeira |
| PF-02 · P0 | Provar reversão, migração e restauração | Implementador e operação técnica | PR 02, B07 e metas A6 | proofs/foundation/recovery/**, tests/proofs/recovery/**, fixtures/proofs/recovery/** | B5, leitura anterior, sincronização e RTO/RPO no cenário aceito. Reconciliação e ausência de nova saída | Runner e base dedicados a esse lote. Parar se destino não for sintético |
| PF-03 · P0 | Provar novo domínio, leituras e guardas | Implementador, dados e segurança | PR 02, portas versionadas, B07 | proofs/foundation/{evolution,analytics,policies}/**, tests/proofs/{evolution,analytics,policies}/**, fixtures/proofs/{evolution,analytics,policies}/** | B1/B2/B6/B7 complementares, dados cruzados, desempenho e limites. Verificar distinção entre teste artificial e fluxo real | Paralelo a PF-01/02. Sem alteração de núcleo ou contrato congelado |
| PF-04 · P0 | Consolidar saída da fundação | Codex revisor, humano independente, Edu e técnico | Provas PF-01–03 e itens B1–B7, caminho da fatia | Parecer e registro de liberação autorizados | B08, referências aos AC, P0 fechado na fatia, restrições do piloto e ata distinta | Auditoria profunda começa antes. Sem cumprimento, bloquear só o fluxo dependente ou todo 0B se transversal |

**Primeiros trabalhos simultâneos.** Rodar RD-01, levantamento de RD-03 e RD-04 em paralelo com a análise RM/decisões de RD-02. Depois da liberação, o implementador monta o bootstrap, o Codex revisa a política e o diff, e Work Astra prepara matriz sintética e critérios A2–A4. Após PR 01, fixtures do PR 02 podem evoluir disjuntas do núcleo com o contrato congelado. Após PR 02, separar PF-01, PF-02 e PF-03 somente com dono por caminho, fixtures/ambientes isolados e sem alterar a mesma migração. A integração final do PR 03 tem um integrador responsável pelo candidato completo.

**Pré-requisitos funcionais.** B08 também comprova que a construção autorizável tem um recorte concreto de evento, cadastro, agenda/presença, pedido/pares, OS/QR, estoque, pagamento de teste, leitura autorizada e reenvio offline. Aprovar a política mínima H05/H09/H17 e os critérios da fatia com seus donos. Tratar A5 se AC44 entrar nesse recorte. Registrar o que continua desligado e a regra de ativação. Evidenciar desempenho, acessibilidade e rotinas reais nos marcos próprios. Gate 0B ensaia os mecanismos da fundação. O aceite funcional e a liberação de piloto continuam decisões distintas.
