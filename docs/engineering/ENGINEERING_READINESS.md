# Olhaí! OS · Foundation Freeze Review

**15 de dezembro de 2026 · V2.3 · Confidencial · Revisão para decisão**

**GO CONDICIONAL para preparar e liberar apenas o PR 01. Execução aguardando as quatro condições da tabela abaixo.** PRs 02 e 03 têm liberações próprias. A primeira fatia comercial depende da saída do 0B e de autorização específica. Os 16 documentos V2.3 continuam como base e os ADRs já decididos só reabrem por divergência material, evidência contrária ou mudança de escopo.

## 1. Decisão de início

| Condição | Quem fecha | Risco | Evidência suficiente para abrir o PR 01 |
|---|---|---|---|
| B01 · Autorizar o recorte | Eduardo Hannari | Começar a execução com mandato documental | Aceite expresso com revisão, SHA base, atividade PR 01, ambiente, prazo, orçamento e atos concedidos. Trabalho local e PR remoto podem ser autorizados separadamente. A autorização de merge é outra decisão |
| B02 · Fixar a base | Responsável técnico | Sobrescrever trabalho, seguir governança antiga ou iniciar na árvore errada | Repositório verificado, branch padrão e branch de trabalho, SHA completo, árvore e diferenças locais revisadas, instruções aplicáveis, inventário de dependências/CI e classificação da proteção. Usar o roteiro da seção 2 |
| B03 · Fechar A1 e A7 no mínimo | Edu, responsável técnico e revisor humano distinto do autor | Decisão estrutural implícita ou aprovação pelo próprio executor | Registrar direção modular e limites do 0B. Nomear quem implementa, revisa, decide sobre P0 e pode integrar. Fazer revisão independente **do recorte do PR 01**, com ressalvas registradas e sem P0 exposto. A revisão maior segue em paralelo, conforme sequenciamento proposto abaixo |
| B04 · Aprovar caminho reversível | Responsável técnico, com limites aceitos por Edu | Dependência precoce, envio de dados a fornecedor ou execução em ambiente indevido | Runtime candidato justificado pela inspeção, worktree/checkout isolado, dataset sintético, identidade de ferramentas aprovada, sem dados/segredos de operação, limite de tempo/custo e destino da evidência. Se CRM seguir inacessível, registrar a decisão explícita de tratar todo CRM como externo e desligado nesse recorte |

**Liberar para começar** após B01–B04 com evidência registrável. A ausência de proteção nativa pode admitir trabalho local. **Integrar** depende também de B05 e dos controles do PR 01 em [QUALITY_GATES.md](../quality/QUALITY_GATES.md). Sem integração segura, entregar o diff para revisão no ambiente autorizado.

**Sequência da revisão independente proposta.** Resolver primeiro mudanças em governança, escrita, isolamento do ambiente e acesso do PR 01. Encomendar em paralelo as revisões de transação, autorização e dados para o PR 02, e de operação, dinheiro, continuidade e custo para o PR 03. Tratar cada P0 antes de abrir ou integrar o trabalho que o expõe. A revisão transversal da fundação deve estar concluída antes de liberar a fatia. Registrar este recorte no aceite do 0B, pois a ficha anterior listava sua revisão independente entre as condições gerais.

**Registro a preencher pelo fundador e responsável técnico**

> Decisão: [aguardando] · Base SHA: [ ] · B01–B04 e links: [ ] · A1/A7: [ ] · Responsável técnico: [ ] · Revisor independente: [ ] · Ambiente e massa: [ ] · Limite e validade: [ ] · Autoriza: [trabalho local / branch e PR remotos, discriminar] · Atos excluídos e P0 em aberto: [ ] · Data: [ ].

## 2. Repositório e CRM

### Situação verificada em 23/12/2026

A [base pós-PR #4](../governance/FOUNDATION_STATUS.md) foi lida e a escrita em branch foi demonstrada. Os erros 404/403 abaixo pertencem à consulta de 15/12. Revalidar o ambiente de execução, os controles e a revisão antes de fechar B02.

### Evidências históricas de 15/12/2026

| Item pedido | Evidência de 15/12 | Resultado e encaminhamento |
|---|---|---|
| Acesso e árvore local | O workspace contém o pacote V2.3. A verificação de raiz Git falhou e não foi localizada cópia de trabalho autorizada do Olhaí! OS | Inspeção direta da implementação indisponível |
| Consulta do GitHub | Sessão web sem login exibiu HTTP 404 em [EDHA1984/olhai-os](https://github.com/EDHA1984/olhai-os). O CLI não tinha autenticação utilizável. A consulta HTTP ao endpoint de API recebeu 403 | O acesso nesta sessão foi insuficiente. Os retornos não identificam estado da árvore, plano, visibilidade atual ou proteção |
| Branch e commit | "ARCHITECTURAL_AUDIT.md" §1 registra historicamente main em 9007aec e origin/docs/fase-00-diagnostico em a48f9e9 | Registrar HEAD atual e relação com a branch padrão pelo roteiro abaixo. Não usar as abreviações históricas para criar branch |
| Estrutura, README, AGENTS, CLAUDE, governança e documentação vigente | A auditoria anterior descreve arquivos históricos de README, Claude e docs. A V2.3 local não atesta sua incorporação ao Git | Ler instruções raiz, aninhadas e herdadas do diretório alvo. Determinar quais ADRs e documentos realmente valem no commit |
| Dependências, workflows, proteção, implementação e CI/CD | Sem árvore atual, controles e histórico de execução verificáveis | Classificar cada campo em observado, ausente na fonte inspecionada ou indisponível. A mera presença de YAML não comprova CI exigida nem deploy |
| CRM Viver de IA | Nenhuma cópia, inventário de campos ou contrato autorizado nesta sessão | H11-CRM segue em paralelo no recorte sintético. Fixar autoridade e direitos de exportação antes de escolher stack definitiva ou tocar dados/integração |

Foram consultados o pacote de 16 arquivos e suas referências de decisão. As cópias posteriores conhecidas do mestre, da ficha e da matriz conferem com os trechos correspondentes do pacote. O Markdown V2.2 recém-anexado tem o mesmo SHA-256 da versão preservada no mestre. O PDF V2.2 tem 84 páginas e serve de referência visual. O Adendo V2.3 §§3 e 7 prevê primeiro o diagnóstico. Seu §3 associa shell, roteamento e ambiente dev/staging a uma etapa posterior. Nesta proposta, componentes de produto e ambientes permanentes ficam para os marcos específicos, conforme a divisão 0A/0B. Os estados abaixo são documentais, com as provas técnicas ainda pendentes.

### Roteiro de leitura para a cópia autorizada

Executar no terminal da cópia de trabalho já autorizada. Preservar mudanças de terceiros. Revisar saídas localmente e compartilhar apenas inventário, SHAs, estados e trechos autorizados. A primeira parte lê Git e nomes de arquivo. Nenhum comando instala dependências, troca de branch, grava a árvore ou executa a aplicação.

~~~bash
export GIT_OPTIONAL_LOCKS=0
git rev-parse --show-toplevel
git branch --show-current
git rev-parse --verify HEAD
git log -1 --format='%H %cI %s'
git status --short --branch --untracked-files=normal
git branch -vv --no-abbrev
git worktree list --porcelain
git diff --no-ext-diff --no-textconv --name-status HEAD
git diff --no-ext-diff --no-textconv --cached --name-status
git ls-tree HEAD
git ls-tree -r --name-only HEAD | rg -i '(^|/)(readme[^/]*|agents\.md|claude\.md|codeowners|security\.md|package\.json|[^/]*lock[^/]*|pyproject\.toml|requirements[^/]*\.txt|go\.mod|cargo\.toml|dockerfile[^/]*|compose[^/]*\.ya?ml|\.nvmrc|\.node-version|tsconfig[^/]*\.json)$|(^|/)(\.github|\.claude|docs|src|apps|packages|tests|migrations|prisma|supabase)/'
git log -8 --format='%h %cI %s' -- README.md AGENTS.md CLAUDE.md docs .github
git grep -Il -Ei 'viver de ia|crm|elevenlabs|whatsapp|supabase' HEAD -- '*.md' '*.ts' '*.js' '*.py' '*.json' '*.yaml' '*.yml'
~~~

Na cópia correta, ler arquivos identificados, inclusive manifestos, lockfile, regras do agente e workflow. Exemplo de leitura de **arquivos confirmados presentes** no HEAD com controle de saída local. Repetir a leitura de arquivos em subpastas para o escopo do PR. Comparar manualmente as alterações locais relevantes com a versão lida do commit.

~~~bash
git show HEAD:README.md
git show HEAD:AGENTS.md
git show HEAD:CLAUDE.md
git ls-tree -r --name-only HEAD -- .github/workflows
~~~

Via CLI **já autenticado com direito de leitura**, confirmar a identidade do remoto na configuração local, evitando publicar URL com credenciais. Se o endpoint ou a competência para ver settings não estiver disponível, o admin pode consultar as telas de Branches, Rulesets e Actions, em leitura. Guardar data, origem e identidade do repositório, com dados restritos sanitizados.

~~~bash
export GH_PROMPT_DISABLED=1 GH_NO_UPDATE_NOTIFIER=1
repo='EDHA1984/olhai-os'
gh api --method GET "repos/$repo" --jq '{full_name,private,default_branch,archived}'
~~~

Ajustar a linha abaixo à branch padrão **observada**. Para branch com barra, codificar esse segmento da URL. Usar o mesmo recorte para comparar o SHA remoto com a referência local. Respostas 403/404, insuficiência de permissão ou suporte do plano ficam como **não verificadas** até confirmação do admin. Uma lista vazia de regras aplicadas precisa ser cotejada com a proteção clássica e regras herdadas.

~~~bash
branch='main' # Substituir se a leitura acima mostrar outro nome.
gh api --method GET "repos/$repo/branches/$branch" --jq '{name,protected,sha:.commit.sha}'
gh api --method GET "repos/$repo/branches/$branch/protection" \
  --jq '{required_status_checks,required_pull_request_reviews,enforce_admins,allow_force_pushes,allow_deletions,restrictions}'
gh api --method GET "repos/$repo/rules/branches/$branch" --paginate \
  --jq '.[] | {type,ruleset_id,ruleset_source_type,parameters}'
gh workflow list --repo "$repo" --all --limit 30
gh run list --repo "$repo" --branch "$branch" --limit 10 \
  --json databaseId,headSha,conclusion,status,workflowName,event,url
~~~

**Saída de B02.** Registrar data, repositório e branch padrão, SHA remoto e revisão local autorizada, divergências/árvore suja, docs em vigor e não incorporados, manifests e versões, diretórios já implementados, workflows e evidência de execução, quem escreve/integra, proteção confirmada ou desconhecida e qual alternativa de B05 pode ser aplicada. Se a inspeção revelar uma base já implementada, preservar o que serve e revisar a lista de arquivos do PR 01 antes de dar autorização. Ausência de Git autenticado ainda permite obter evidência equivalente com o responsável da cópia, sem enviar credenciais ao agente.

### Ficha mínima da fronteira do CRM

Dono técnico do CRM entrega para H11-CRM um inventário de entidades e IDs de origem, escritor por campo, finalidades, vínculo com entidade/unidade, canais, versões e erros de contrato, limites, exportação/reconciliação, desativação e responsabilidade por acesso. Usar dicionário e exemplos fictícios. Marcar como desconhecido o que não puder demonstrar. Registrar quem decide se cadastro, origem, conversa e atendimento são de autoridade do CRM ou da Olhaí!.

**Enquanto pendente.** Nos PRs 01–03 usar dados e referências sintéticas independentes. Se a prova exigir uma porta, modelá-la em vocabulário interno com duas implementações de teste. Não congelar formato de API, SDK, ID canônico ou esquema pelo comportamento presumido do CRM. O teste do adaptador prova a separação interna. A escolha que acople identidade, sincronização ou hospedagem ao CRM depende de inventário, portabilidade e ADR-08/09 aceito.

## 3. Homologação mínima A1–A7

| Decisão | Natureza e dono proposto | Decisão objetiva | Marco |
|---|---|---|---|
| A1 · Forma de evolução | Arquitetura · Edu e responsável técnico | Aceitar direção modular, dono único de escrita, contratos públicos por área e transação local. Aceitar runtime como candidato do 0B. Qualquer base existente adequada tem preferência após inspeção | **Agora** para princípio e recorte. Tecnologia definitiva após B02, H11 e provas |
| A2 · Unidade física | Produto/operação com arquitetura · Edu e operação | Aceitar para prova a regra de um par individual, uma OS por par sob encomenda e refação como ciclo. Pronto sem OS de laboratório | Antes da prova física/transacional no PR 03. Validar o recorte comercial H09 antes da fatia e o vínculo físico real em H06–H07/H18 |
| A3 · Pagamentos e comissões | Negócio/financeiro com dados · FIN e Edu | Aceitar para prova eixos independentes de acordo, efeito, saldo, repasse, conciliação e comissão. Valores, taxas, faixas e credores da prova fictícios | Antes da prova financeira do PR 03. Exceções de produção/entrega da fatia em H05. Parceiro e faixas reais nos marcos H04 e H02 |
| A4 · Queda de rede | Produto/operação e segurança · operação e Edu | Aprovar rascunho mínimo, origem estável, retorno à revisão e bloqueio de confirmação/reserva global sem evidência válida | Antes da prova de reenvio do PR 03. Contingência de campo com H05 antes da fatia |
| A5 · Fechamento de campo | Comercial, privacidade e FIN · Edu | Decidir Δ10. Recomendo aviso mínimo com referência e acesso protegido ao necessário. Preservar conferente e lançador distintos na trilha. Enquanto a decisão estiver aberta, manter o envio real fora do escopo | Antes de implementar ou habilitar o fluxo AC44. Pode aguardar o 0B se a prova usar apenas evidências sintéticas e o fluxo estiver desativado |
| A6 · Continuidade e custo | Operação técnica e negócio · técnico e Edu | Autorizar limite de execução do PR 01 em B04. Para PR 03, acordar metas da prova, medir núcleo e recuperação de objetos/chaves; referência 5 min/2 h para núcleo e 15 min/4 h para objetos críticos, com dependências do núcleo herdando o limite mais rígido | Limite **agora**. Objetivo de prova antes de recuperação/carga no PR 03. Compromisso de custo e serviço real antes do piloto |
| A7 · Autoridade e revisão | Governança · Edu | Nomear responsável técnico, revisor independente do recorte e dono humano de integração. Registrar quem decide pausa por P0 e quem aprova risco de produto | **Agora** no mínimo do PR 01. Alçadas reais junto às capacidades afetadas |

## 4. Readiness Matrix

Classe vale **para o início do 0B**, com bloqueio localizado anotado quando muda por marco. **BLOCKER** impede a atividade explicitada. **PARALLEL** tem dono e prazo, mas o PR 01 pode avançar dentro do recorte sem essa decisão. **DEFERRED** fica para a fase indicada. **RESOLVED** descreve uma direção ou especificação documentada, sem homologar implementação. Nenhuma pendência em aberto passa de estado por conveniência.

### Engenharia, risco e evidência

| ID e classe | Pendência, responsável e dependência | Risco | Evidência de fechamento e ação recomendada | Marco |
|---|---|---|---|---|
| B01–B04 · BLOCKER | Autorização, base, direção/revisor e isolamento. Donos na seção 1 | Atividade sem mandato, colisão ou acoplamento | Obter os quatro registros da seção 1. Tratar bloqueios de acesso por inventário local e rever a candidata após a leitura | Antes de iniciar PR 01 |
| B05 · BLOCKER | Integridade do merge. Admin e responsável técnico após B02 | Agente ou autor ignora revisão e muda CI | Demonstrar PR/revisor/checks na branch ou controle compensatório verificável da esteira. Sem controle, manter diff local. Identificar SHA/árvore do candidato e aprovação do revisor | Antes de integrar PR 01 e os seguintes |
| B06 · BLOCKER | Base de engenharia aceita e autorização mínima sintética. Segurança e responsável técnico após PR 01 | Validação falsa por credencial privilegiada ou contexto ausente | Matriz de dois escopos, papel limitado, vínculo expirado e teste positivo/negativo. Atribuir dono a contrato, esquema e migração. Revisar impacto transversal exposto | Antes de executar PR 02 |
| B07 · BLOCKER | Núcleo aceito, A2–A4 do ensaio e A6 da prova. Técnico, operação e FIN após PR 02 | Prova mede regras indefinidas ou ambiente sem integridade | Fixar massa, invariantes, metas e falha aceitável com revisão independente do recorte. Confirmar ensaios críticos, limites e reversão. Modelo fictício, sem aprovação de operação real | Antes de executar os respectivos lotes do PR 03 |
| B08 · BLOCKER | Saída do 0B e autorização da fatia. Edu, técnico e donos afetados após PR 03 | Entregar venda com P0 aberto ou aprovação aparente | Evidência B1–B7 da ficha 15 no recorte da fatia, matriz FF/ST com razão, P0 fechado, condições H05/H09 e acesso da fatia aprovados. Carta de início separada | Antes da primeira fatia |
| P01 · PARALLEL | Revisão independente mais ampla de arquitetura, dados, operação, privacidade e custo. Revisor humano, R01–R18 | Problemas da fundação aparecem tarde | Parecer por revisão, riscos e dependências. Revisar primeiro a parte a executar, depois completar parecer e acompanhar correções | Por PR e consolidada na saída do 0B |
| P02 · PARALLEL | Autoridade do CRM, direitos de uso das ferramentas e contratos externos. Técnico e responsáveis por fornecedor, H11-CRM/H04 | Dois escritores, dependência de credencial ou saída difícil | Ficha da seção 2, transição com um escritor e análise de exportação. Usar Claude Code aprovado se a identidade exata de OpenClaude estiver indefinida | Antes de ativar a dependência respectiva; CRM antes da stack definitiva |
| P03 · PARALLEL | Baseline de desempenho, recuperação e orçamento de continuidade. Operação técnica, A6/H12 | Metas adotadas sem evidência ou custo | Ensaio de carga/recuperação com conferência e custo registrado. Contenção antes de distribuição. Referências 08/09 | Metas candidatas na preparação do PR 03 e evidência na saída do 0B |
| P04 · PARALLEL | Cobertura dos AC originais e contratos C01–C17 por fatia. QA e donos do domínio | Teste arquitetural aceito como aceite comercial | Vincular os FF/ST que antecedem a fatia e definir AC funcional adicional onde houver lacuna | Antes de abrir a capacidade correspondente |
| P05 · PARALLEL | Δ10 e rotinas de autoria/conferência. Edu, FIN e privacidade | Balanço circula fora de alçada | Decisão A5 com ST-27, campos mínimos e evidência de bloqueio. Adiar a ativação se ainda aberta | Antes de alterar o envio do fechamento |
| D01 · DEFERRED | Integrações reais, disponibilidade contratada, ambientes permanentes e publicação. Técnico e donos de negócio | Comprometer custos, dados ou segurança cedo demais | Autorizações por etapa, termos técnicos, prova em ambiente controlado e planos de saída | Antes do piloto e ativação específica |
| D02 · DEFERRED | Escala nacional, franquias, canais futuros e infraestrutura distribuída. Edu/arquitetura | Complexidade e custo prematuros | Medir expansão e atender ao limite de isolamento antes de cada modalidade. Manter o produto de uso interno | P2/P3 e necessidade demonstrada |
| S01 · RESOLVED | Escopo proprietário, direção modular preliminar, V2.2 preservada, IDs e precedência. Produto e arquitetura | Reabrir discussão já registrada | Índice e §§35–40 do mestre, documentos 02/13/14. A1 ainda precisa de aceite formal para o recorte | Evidência documental disponível |
| S02 · RESOLVED | Especificações FF/ST, classificação de riscos e política de duas liberações. QA e técnico | Confundir preparação com prova | Documentos 09/10/15. Usar resultados vinculados a SHA futuro para mudar estado de execução | Evidência documental disponível |

### Decisões H01–H24 por atividade afetada

Para preservar as decisões originais, os IDs e fontes são os da matriz V2.3 §3. A solução abaixo fixa evidência mínima e destino. Partes já decididas continuam válidas, como entrada opcional sem piso fixo, consolidação dominical no QG, frete do cliente com postagem pelo QG e uso proprietário do software.

| ID / classe | Responsável e dependência | Risco localizado | Solução e evidência esperada | Resolver até |
|---|---|---|---|---|
| H01 · DEFERRED | Sócios/comercial · volume e custos medidos | Sizing ou meta sem base | Medir ticket, CMV, capacidade e janela de indicadores. Usar cenário rotulado no 0B | Piloto e aprovação da meta real |
| H02 · DEFERRED | Sócios, RH e FIN · A3 | Comissão, vínculo ou alçada ambígua | Tabela de faixas, base confirmada, ajuste por saldo/estorno, escala e dupla função aceitos | Antes de cálculo, pagamento ou escala real |
| H03 · DEFERRED | Jurídico/sanitário e profissional · modalidade/local | Atendimento ou campanha sem validação | Obter parecer por serviço, local e profissional. Assinar desenho de independência e condições | Antes de atendimento e campanha reais |
| H04 · PARALLEL | FIN e jurídico · contratos e origem de eventos | Confundir aprovação do crédito, saldo e repasse | Receber termos, conta, taxas, reversão, referência econômica e extrato sintético/autorizado. Implementar somente dublês no 0B | Antes de integrar o meio específico |
| H05 · PARALLEL | Comercial, FIN e operação · A3/A4 | Produzir ou entregar sem condição pactuada | Aprovar tabela de venda, pagamento, exceções de produção/entrega, cancelamento e estorno. Preservar entrada opcional | Recorte mínimo antes da fatia 1 |
| H06 · DEFERRED | Operação e laboratório · A2/H18 | SLA e refação sem dono | Homologar laboratório, prazo, controle de lote, qualidade e refação por classe de lente | Antes da custódia produtiva |
| H07 · DEFERRED | Operação/QG · H06 e identificação | Troca de peça ou aceite falso | Ensaio com pares idênticos, rota, embalagem/identificador, horário e aceite por trecho | Antes do despacho real |
| H08 · DEFERRED | Comercial/POS · H05/H07 | Perda na retirada ou promessa de frete/garantia indevida | Política de destino alternativo, cotação/cobrança, acesso do cliente e garantia | Antes de ativar retirada/postagem |
| H09 · PARALLEL | Comercial e profissional · A2 e catálogo | Venda incompatível, OS incompleta ou desconto sem alçada | Catálogo mínimo, unidades, campos de OS e valores de referência aprovados. Ficha clínica detalhada em H18 | Recorte de contrato antes da fatia 1 |
| H10 · DEFERRED | Contador, jurídico e FIN · entidade e circulação | Emissão ou DRE indevida | Matriz emitente × modalidade, regime, tributo e política de CMV/rateio. Manter fiscal real bloqueado | Antes de fiscal/DRE aplicáveis |
| H11 · BLOCKER para base + PARALLEL no restante | Técnico e CRM · B02/B04 | Congelar ferramenta ou propriedade de dados sem inventário | Fechar H11-repo via B02. Inventariar CRM, ElevenLabs, WhatsApp, Read AI, domínio e runtime/hospedagem quando aplicável. Porta desativada se ausente | Repo no PR 01, CRM antes da stack definitiva, demais antes de ativação |
| H12 · PARALLEL para prova + DEFERRED para dado real | Operação técnica, jurídico e privacidade · A6 | Recuperar sem arquivos ou operar sem retenção | Meta, restauração e reconciliação na prova. Política de acesso, base, gravações, rastreio e descarte em registro separado | A6 antes do ensaio no PR 03. Política antes de dado real |
| H13 · DEFERRED | Comercial · praça/calendário | Operação começa em contexto errado | Aprovar rota, repasses, parceria, espontâneo e canal remoto | Antes da primeira praça |
| H14 · DEFERRED | Edu e design · referência de produto e marca | Divergência de experiência e contraste | Validar UI, marca aplicável ao OS, tipografia, claro/escuro e contraste. Usar desktop aprovado como referência | Antes da UI final |
| H15 · BLOCKER no PR 02 + DEFERRED em expansão | Técnico/segurança e sócios · A1/B06 | Cruzar entidade jurídica ou antecipar franquia | Aprovar e provar recorte sintético entre duas entidades. Abrir volumes, contrato e ativação de franquia por necessidade | Isolamento antes do PR 02; rede em expansão |
| H16 · DEFERRED | Direção/comercial e dados · H17 | Ranking demonstra dados fora de escopo | Fixar denominadores, acesso e exemplos permitidos e vedados por equipe/entidade | Antes de liberar ranking |
| H17 · BLOCKER no PR 02 + DEFERRED para política real | Segurança, direção e jurídico · B06 | Permissão em excesso, revogação tardia | Aprovar matriz sintética por ação/campo/validade. Fixar acesso real e MFA do fluxo quando implementado | Matriz sintética antes do PR 02; política mínima da fatia antes de liberar a fatia |
| H18 · DEFERRED | Profissional e laboratório · H06/H09 | Ficha ou inspeção óptica incorreta | Aprovar medidas, instrumentos e checklist. Prova do 0B usa campo fictício e exige guarda humana simulada | Antes da fabricação/inspeção real |
| H19 · DEFERRED | Gestores/RH · regras da equipe | Prazos e tarefas sem dono | Decidir SLA, delegação, recorrência, horários e gamificação. Provar delegação no escopo relevante | Antes das tarefas ampliadas |
| H20 · DEFERRED | Comercial, FIN e jurídico · acordo por parceiro | Confundir propriedade, acerto e venda | Aceitar contrato, limite de exposição, preços, perdas, comissão e fiscal de cada modalidade | P2, antes da parceria |
| H21 · DEFERRED | Operação/jurídico · ponto, licença e conectividade | Ponto sem alçada ou contingência | Aceite local de operador, pagamento/caixa e conectividade | P2, antes do ponto |
| H22 · DEFERRED | Operação e dados · demanda medida | Estoque mínimo arbitrário | Aprovar política de reposição e frequência de inventário com amostra e histórico | P2, antes da reposição avançada |
| H23 · DEFERRED | Sócios, jurídico e contador · contrato e entidade | Direitos, dados e royalties sem contrato | Validar território, royalties, ficha de dados, titularidade e segregação | P3, antes da franquia |
| H24 · DEFERRED | Edu/design · H14 | Tokens e acessibilidade inadequados | Protótipos por cargo, foco, contraste, zoom e alternativa ao arraste | Antes de homologar tema/experiência |

### Riscos e ADRs que entram na revisão por marco

O quadro localiza os itens existentes. Severidade, formulação, responsáveis e provas de R01–R18 continuam no documento 02. As escolhas detalhadas e condições de revisão continuam no documento 12. Nenhum ADR ganha status de aceito com esta classificação.

| Limite de revisão | Riscos da V2.3 | ADRs a conferir | Evidência de avanço |
|---|---|---|---|
| B02–B05 e PR 01 | R10, R11-repositório e R17 | ADR-01, ADR-09 provisório, ADR-14 e ADR-17 | Inventário real, precedência, autorização, candidata reversível e ensaio do gate |
| B06 e PR 02 | R05 | ADR-02, ADR-10 e ADR-18 no esquema inicial | Autorização sintética, dono de escrita, migração inicial e prova de isolamento |
| B07 e PR 03 no mecanismo crítico | R01–R04, R07–R08, R13–R14 e R18. R09 somente guardas sintéticas | ADR-03–07, ADR-08 em dublês, ADR-11–13, ADR-15 e ADR-18 | Lotes de prova da ficha 15, critérios A2–A4/A6, resultado e evidência por revisão |
| Próximas capacidades e piloto | R06, R09 regulatório, R11-CRM/stack, R12 e R15 | ADR-08/09 definitivos no escopo, ADR-12 e ADR-16 | Decisão A5, contrato/autoridade e qualificações reais, mínimos P0 de piloto, UI e acessibilidade |
| Expansão | R16 | ADR-02, ADR-05 e ADR-15 por modalidade | Teste de fronteira e capacidade por canal autorizado |

## 5. Stack candidata e condições de homologação

| Camada | Candidata no cenário de base documental ou compatível | Alternativa e condição |
|---|---|---|
| Runtime e organização | Node.js 24 LTS, TypeScript estrito e um workspace simples. pnpm com runtime e gerenciador fixados, ou gerenciador existente quando houver uma base compatível. O núcleo da prova permanece sem dependência de UI ou rede | Manter stack existente saudável. Python suportado com tipagem/pytest, por exemplo, é opção se já for padrão da equipe e suportar as mesmas provas. Comparar custo de adoção, capacidade de suporte e compatibilidade |
| Banco para prova | PostgreSQL 17 em versão menor suportada, local/efêmero no PR 02+, driver parametrizado e migrações reproduzíveis. Papéis técnicos e de runtime distintos. Transações e isolamento testados no banco real da prova | Outra versão suportada e compatível com operação. PostgreSQL gerenciado ou Supabase somente após validar privilégios, cópia de banco/objetos, portabilidade e custo. SQLite ou memória só nos testes unitários de regras independentes |
| Interface, identidade e integrações | Contratos TypeScript/dados versionados na prova. Identidades e provedores sintéticos. UI, autenticação real e rede ficam fora do bootstrap | Framework web/API, provedor de identidade, ORM e API externa entram por necessidade aprovada, com reversibilidade e compatibilidade demonstradas |
| Ferramentas de gate | Build com TypeScript, ESLint, Vitest, verificação de grafo por ferramenta de dependência e CI GitHub Actions. Ferramentas de dependências/segredos com versões verificadas | Reusar equivalentes existentes. Se o GH privado limitar uma checagem nativa, usar scanner independente no runner autorizado. A regra de evidência permanece |

**Critérios para aceitar a candidata no PR 01.** Responsável técnico documenta comparação após B02, versões exatas disponíveis e suportadas, dependências/licenças e justificativas, capacidade da equipe e instalação reproduzível em ambiente limpo. Manter escolha reversível. Registrar num ADR-09 existente ou no registro da decisão autorizado, sem criar nova versão do mestre.

**Critérios para fechar a stack de operação.** Evidência de H11-CRM, FF-04/15/24 e riscos dos adaptadores, custo operacional total, saída e revisão da equipe. Escolher persistência, identidade e hospedagem por esses critérios, sem contratar ou integrar nesta fase. Capacidade contratual e disponibilidade real permanecem desconhecidas.

## 6. Próxima autorização e passagem

Após B01–B04, entregar ao implementador [OPENCLAUDE_BOOTSTRAP_PROMPT.md](../ai-agents/OPENCLAUDE_BOOTSTRAP_PROMPT.md) com os campos preenchidos no contexto privado autorizado. Execução começa pelo PR 01 no escopo registrado. Os demais PRs seguem [EXECUTION_BACKLOG.md](EXECUTION_BACKLOG.md). As revisões em paralelo, as condições de parada e a aprovação de evidências estão em [CONTINUOUS_ENGINEERING.md](CONTINUOUS_ENGINEERING.md) e [QUALITY_GATES.md](../quality/QUALITY_GATES.md).

**Primeira fatia funcional.** Exige B08. Usar o registro do Gate Zero §4–5, o quadro de evidência por lote do PR 03 e os AC originais da fatia. Liberar apenas o caminho demonstrado, com H05/H09 mínimos e permissões ativas aprovadas. Funções P0 de voz, canais e despesa assistida ainda devem ser verificadas nos marcos de primeiro evento. Integração real e operação piloto exigem autorizações correspondentes.

### Referências técnicas da revisão

- Ciclos de suporte e manutenção usados como critério da candidata. [Node.js Releases](https://nodejs.org/en/about/previous-releases) e [PostgreSQL Versioning Policy](https://www.postgresql.org/support/versioning/).
- Disponibilidade de controles e leitura dos estados efetivos. [GitHub · branches protegidas](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches) e [GitHub REST · regras de repositório](https://docs.github.com/en/rest/repos/rules).
