# Olhaí! OS · Blueprint Master V2.3

**01 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

**Candidata à homologação documental** · Eduardo Hannari, fundador e responsável pelo produto.

> **Etapa vigente · Gate 0A.** Autorização exclusiva para auditoria, pesquisa, planejamento, desenho e especificação de provas. Esta revisão não autoriza código, instalação, banco, migrações, infraestrutura, integração real, alteração do GitHub, uso de dados de clientes, pagamentos ou publicação. Instruções de implementação reproduzidas da edição anterior são históricas.

## Parecer para Eduardo Hannari

**A direção proposta permite evolução incremental sob condições verificáveis.** O que protege a Olhaí! de uma reconstrução ampla é uma combinação de decisões pequenas e duráveis. Cada fato tem um dono. O pedido mantém o que foi vendido, cada par conserva sua identidade, a OS registra a execução do trabalho e o Financeiro reconhece cada valor uma vez. Uma nova tecnologia ou um novo canal só deve mudar o que efetivamente depende dele.

Recomendo homologar a direção de um **monólito modular evolutivo com transação local, contratos explícitos e acesso por contexto**. A primeira decisão de negócio que exige atenção é como o pós-venda recebe dados do fechamento sem exposição indevida. A escolha de hospedagem e tecnologia, a política definitiva de acessos e a autorização de execução permanecem abertas.

**Limite do parecer.** A versão atual do repositório privado e o CRM não estavam acessíveis para inspeção direta. A proposta não recebeu revisão independente própria e as provas técnicas não foram executadas. A referência histórica a main em 9007aec e ao diagnóstico em a48f9e9 não comprova o estado atual. O parecer não autoriza o Gate 0B.

## Guia da edição e da deliberação

Para uma decisão executiva, ler o documento 16 e a ficha 15. Para contestar o desenho, começar pelos riscos em 02 e pelas alternativas em 12. Para localizar uma exigência, consultar 13 e o conteúdo original reproduzido na segunda parte deste mestre. Manter os arquivos no mesmo diretório para navegar pelos vínculos.

| Nº | Documento | O que resolve |
|---|---|---|
| 01 | Blueprint Master V2.3 (este documento) | Direção, precedência e íntegra do Blueprint V2.2 |
| 02 | [Auditoria arquitetural](ARCHITECTURAL_AUDIT.md) | Evidências, conflitos, 18 riscos e limites da revisão |
| 03 | [Arquitetura de referência V1](ARCHITECTURE_BLUEPRINT_V1.md) | Alternativas, fundação, C4 e experiência |
| 04 | [Domínios e dependências](DOMAIN_MAP.md) | 28 responsabilidades, contratos de leitura e matriz 28 × 28 |
| 05 | [Dados, integridade e indicadores](DATA_ARCHITECTURE.md) | Relacionamentos, integridade, estados e fórmulas |
| 06 | [Contratos e integrações](INTEGRATION_CONTRACTS.md) | 17 contratos lógicos e saída de fornecedores |
| 07 | [Segurança, privacidade e inteligência](SECURITY_ARCHITECTURE.md) | STRIDE, guardas, LGPD e Olhaí! Intelligence |
| 08 | [Continuidade, desempenho e capacidade](RESILIENCE_AND_SCALABILITY.md) | Metas de operação, contingência, custos e recuperação |
| 09 | [Verificações de arquitetura](ARCHITECTURE_FITNESS_TESTS.md) | 28 verificações automatizáveis candidatas |
| 10 | [Cenários de estresse](STRESS_TEST_MATRIX.md) | 20 situações exigidas e oito adicionais |
| 11 | [Governança de engenharia assistida por IA](AI_ENGINEERING_GOVERNANCE.md) | Instruções, revisão, limites e reversão futura |
| 12 | [Registro de decisões arquiteturais](ARCHITECTURE_DECISION_RECORDS.md) | 18 ADRs com alternativas, limites e gatilhos de revisão |
| 13 | [Matriz de rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) | 115 requisitos, 76 AC, 24 H e 18 requisitos GZ |
| 14 | [Mudanças da V2.2 para a V2.3](CHANGELOG_V2_2_TO_V2_3.md) | 25 intervenções, precedência e justificativas |
| 15 | [Homologação do Gate Zero](GATE_ZERO_HOMOLOGATION.md) | Ficha de decisão do fundador e provas futuras |
| 16 | [Parecer executivo](EXECUTIVE_ARCHITECTURE_REPORT.pdf) | Síntese de decisões para o fundador |

## Parte I · Consolidação V2.3

### 35. Autoridade e escopo

A parte II contém o texto integral da V2.2 de 12/12/2026, capítulos 01–34 e anexos D, A, B e C. A parte I contém as decisões de precedência e as extensões de engenharia propostas. Dessa forma, as linhas de referência B continuam verificáveis e uma proposta rejeitada não apaga o comportamento anterior.

| Origem | Autoridade nesta revisão |
|---|---|
| Mandato do fundador de 15/12/2026 | Define escopo, divisão 0A e 0B e proibição atual de execução |
| Direções expressas de produto | Preservar o que foi decidido em B e a atualização visual de K de 14/12. Alteração material requer decisão expressa |
| Especificações, exemplos, hipóteses | Preservar IDs, marcações e contexto. A revisão propõe a engenharia necessária. Ainda não é regra homologada ou valor configurado |
| Anexos e auditorias | Apoiam rastreabilidade. Os AC individuais referidos pelo corpo continuam válidos. O antigo prompt de execução não tem autoridade atual |
| Artefatos desta edição | Markdown como referência de trabalho, PDF como síntese. ADR e contrato propostos aguardam validação. A promoção ao repositório exige autorização separada |

Uso interno e proprietário. Parceiros, laboratórios, distribuidores, operadores e eventuais franquias acessam apenas as funções e dados autorizados. Comercializar licenças para terceiros continua fora do produto. O escopo não mede qualidade pelo número de funcionalidades.

### 36. Princípios em decisões concretas

| Princípio proposto | Consequência verificável |
|---|---|
| Foundation First | Separar revisão do desenho, prova técnica e início de produto |
| Simple by Design | Uma ficha, linguagem do operador e próxima ação clara |
| Modular by Architecture | Um dono de escrita por fato e contratos entre áreas |
| Connected by Data | Chaves canônicas e conciliação antes de consolidar indicadores |
| Secure by Default | Sem escopo ou fundamento suficiente, negar acesso |
| Resilient by Design | Preservar referência em falha, conter o impacto e demonstrar recuperação |
| Evolutionary by Nature | Mudanças aditivas, convivência de versões e reversão controlada |
| Audit First | Atos críticos deixam identidade, tempo, escopo, motivo e evidência |
| Mobile First | Fazer a venda e a conferência em aparelho real com rede irregular |
| One Click First | Um toque para ação segura. Confirmação e alçada para ato sensível |
| AI First, Human Governed | Ferramenta autorizada, contexto mínimo, controle humano e via sem IA |
| Business First | Tecnologia avaliada por tempo de atendimento, qualidade, erro, custo e capacidade de mudança |
| Minimum Necessary Complexity | Adotar estrutura adicional apenas para problema demonstrável |

### 37. Jornada de referência e pontos de decisão

1. **Origem e agenda.** Meta e WhatsApp oficial iniciam o fluxo. Júlia preserva o vínculo da ficha. ElevenLabs permanece a direção para voz no primeiro evento, com ligação humana disponível. A retomada após dois minutos de silêncio requer revalidar estado e permissão. A segunda vaga de acompanhante e o roteiro final continuam em aberto. Agenda por evento e turno. O mesmo contato em eventos distintos não cria presença automática.
2. **Atendimento e venda.** Pós-venda marca Chegou na ficha do evento. Separar exame e decisão de compra. Vincular receita e montagem revisadas por acesso restrito. Permitir nenhuma entrada, boleto integral ou pagamento misto conforme o acordo. Não presumir entrada mínima.
3. **Pedido e par.** Para duas encomendas, um pedido com seus itens, dois pares individualizados, duas OS, dois QR e um histórico financeiro ligado à venda. Cada pronto participa da venda e do estoque sem OS de fabricação indevida. Uma refação preserva a OS original e ganha novo ciclo. A foto não resolve sozinha armações idênticas.
4. **Compromisso e recebimento.** Acordo, estoque comprometido, ordens aplicáveis, título e intenção de cobrança cabem na transação local. A confirmação externa ocorre em outra etapa. R$ 700 vendidos e R$ 200 confirmados mantêm R$ 500 de saldo. Repasses de cartão e comissão seguem fatos próprios. Uma aprovação de crédito não é um depósito bancário.
5. **Produção e entrega.** Volumes por evento e dia. QG consolida no domingo. Cada aceite confirma o que chegou. Retorno direto ou via QG conforme destino. Antes de lembrar ou entregar, reler qualidade do ciclo, custódia e destino. Na entrega conferir ainda identidade, condição financeira, documentação aplicável e prova. Ausência pode gerar retorno ao QG e postagem após frete confirmado.
6. **Gestão.** Fechar dia por evento e equipe. Fechar semana de quarta a domingo, sem quitar pendências por mudança de data. Usar como base de comissão só o valor elegível efetivamente confirmado no vendedor originário. Definir faixas, repasse pendente, saldo posterior e dia de pagamento. Propor referência restrita no fluxo manual, mantendo a dupla autoria da conferência e do lançamento.

### 38. Estrutura e limites

| O que se quer mudar | O que deveria permanecer | Prova decisiva |
|---|---|---|
| Trocar adquirente | Pedido, saldo, títulos, histórico, custódia e comissão | ST-01 e ST-24 |
| Trocar IA ou tirar voz do ar | Regras do atendimento, agenda e venda humana | ST-02 e ST-16 |
| Entrar em hotel, quiosque ou revenda | Identidade de produto e registros de venda e estoque. O contrato determina a propriedade | ST-04 e FF-21 |
| Acrescentar royalties | Domínios existentes conservam suas regras. Novo cálculo usa fatos autorizados | ST-03 |
| Mudar preço ou comissão | Venda anterior mantém a versão aplicada | ST-19 |
| Aumentar número de unidades | Mesma fronteira de ação, escopo e leitura agregada | ST-05 e ST-12 |

Preferir uma única aplicação modular por ora. Banco relacional é candidato pela transação local e integridade. PostgreSQL é referência para comparação. Supabase é uma opção de serviços acoplados ao banco, sujeita a validação. Começar com operações síncronas no que precisa de consistência e trabalho posterior recuperável apenas para efeitos externos, tarefas e leituras. Não antecipar microsserviços, Kubernetes, streaming, armazém analítico, motor genérico de regras ou plataforma de franquia.

A opção tem limites. Um processo ou banco comum pode interromper vários módulos. Uma API de terceiro pode mudar e exigir adaptação. Não há garantia de refatoração zero. A resposta é medir contenção, proteger a capacidade crítica, manter plano de saída e realizar mudança por contrato e coorte.

### 39. Produto e experiência

Preservar Organic Monochrome, tela clara de 14/12, seis indicadores executivos segundo permissão, performance comercial, próximos eventos e inteligência. Manter faturamento e rankings no escopo comercial sem abrir custos, banco, salários, comissões de terceiros ou dados clínicos. O Kanban representa o estado oficial, com uma ação acessível que pede ao servidor uma transição válida.

A tela desktop não define a navegação definitiva. Os 12 clusters mantêm funções dos 15 módulos originais. Validar mobile, tokens escuros, marca, contraste, atalhos e distribuição por perfil. A meta de venda de até cinco minutos será medida. Registrar separadamente tempos externos, repetições, ajuda necessária e abandono. A ausência de um botão na captura não elimina um requisito.

### 40. Evolução e dupla homologação

| Marco | Pode ser considerado | Não fica liberado pela etapa |
|---|---|---|
| 0A · agora | Examinar as evidências, decidir desenho, riscos, propostas e pendências no documento 15 | Código, banco, integração, piloto e publicação |
| 0B · futuro, com autorização expressa | Provas mínimas da fundação sobre dados sintéticos. Registrar resultados e reabrir decisões que falharem | Funcionalidades comerciais, pagamento real e produção automáticos |
| Fatias após aceite crítico | Venda rastreável, custódia, controladoria/comercial, inteligência e expansão na sequência de B e K | Pular homologações de fornecedor, experiência, operação e conformidade |
| Piloto e rede | Ativar apenas capacidades autorizadas e comprovadas para cada realidade | Assumir 500 franquias como escala já disponível |

P0–P3 são prioridades propostas de produto. P0–P2 na auditoria são severidades. O planejamento por fatias não dispensa os mínimos de piloto, nem as partes P0 embutidas em FIN-05 e CPR-02. A consequência de uma hipótese pendente deve ser situada na etapa em que ela importa. A ficha 15 registra essa distinção.

### 41. Encaminhamento e controle da edição

Recomenda-se investir primeiro em inventário verificável, contratos de venda e recebimento, modelo de autoridade dos dados, decisões de escopo, continuidade de campo e plano de prova. A próxima autorização, se concedida, deverá descrever o limite da comprovação, a revisão da base, responsável, ambiente sintético, custo e critérios de parada.

Ao retomar, ler esta parte, os documentos 02, 13, 14 e 15 e as instruções aplicáveis da árvore disponível. Confirmar o estado das decisões antes de agir. Nenhum trecho da parte II amplia a autorização atual.

---

## Parte II · Base V2.2 integral preservada

O primeiro título a seguir inicia a linha B1. Preservam-se inclusive referências históricas, linguagem original e anexos. A leitura normativa segue a precedência do capítulo 35. Para conferir a origem, o hash do trecho integral consta no documento 02.

---

# OLHAÍ! OS | Blueprint Master V2.2
**12 de dezembro de 2026 • Documento mestre de produto, design e engenharia**

**CONFIDENCIAL · USO INTERNO OLHAÍ!**

**Status da V2.2:** direção de negócio e paleta clara aprovadas na conversa de 12/12/2026; especificação consolidada para planejamento e homologação técnica. Não comprova desenvolvimento, contratos, integrações ou resultados reais. Os requisitos anteriores permanecem válidos salvo alteração explícita desta edição.

## 01. Missão, escopo e precedência
A Olhaí! OS é um ERP operacional com CRM, financeiro, pagamentos, estoque, laboratórios, logística, gestão de pessoas, controladoria e IA executora. O objetivo é transformar demanda digital em atendimento presencial, venda, produção e entrega rastreável, permitindo equipes simultâneas em cidades diferentes e direção remota.

**Princípios:** Mobile First; One Click First quando seguro; AI First; Audit First; operação limitada offline; fonte única de verdade; nenhuma venda sem registro, nenhum real sem conciliação, nenhuma peça sem custódia identificável, nenhuma divergência sem tratamento. Meta de venda em até cinco minutos, a medir com usuários reais. Não garantir 100% de comparecimento, ausência de perda ou aprovação de crédito.

**Fontes e precedência:** este texto consolida o Blueprint funcional e técnico de 06/12/2026 (B), o prompt inicial do Codex (P), o PDF do Claude de 08/12/2026 (C, páginas 1–10), e as decisões/discussões do projeto (D). A V2.1 incorpora os 18 ajustes do adendo e as decisões da conversa de revisão (R). A V2.2 incorpora a revisão de 12/12/2026: uso proprietário, acessos, workspace, Kanbans, novos canais, performance e design neutro. O corpo desta edição contém o escopo vigente; em conflito, prevalecem as decisões V2.2 explicitadas no corpo. Os anexos documentam a evolução do projeto. As hipóteses das fontes permanecem como histórico.

**Legenda de status:** [D] direção já expressa pelo usuário; [P] proposta de produto/controle, a homologar; [H] hipótese ou decisão aberta, sem configuração real até aprovação. Os requisitos descritos são escopo-alvo, não prova de implementação. Se não houver marca específica, tratar como especificação proposta. P0 = indispensável para piloto seguro; P1 = evolução operacional; P2 = distribuição/expansão; P3 = franquias futuras. A preparação arquitetural de um recurso futuro pode ser P0 sem que sua interface precise ser implementada no piloto. Prioridades são propostas.

**Escopo inicial:** aquisição Meta Ads, WhatsApp API oficial, Júlia no WhatsApp e BDR de voz com ElevenLabs desde o primeiro evento, com opção de ligação humana; eventos itinerantes e óticas/parceiros regionais; oferta de consulta e armação gratuita e desconto de até 70% nas lentes como premissa comercial sujeita à validação jurídica, sanitária e publicitária. Não tornar Google Ads dependência; não usar WhatsApp não oficial. Não vincular atendimento clínico à compra. [D] Software 100% proprietário, para uso interno do ecossistema Olhaí!, sem revenda, licenciamento autônomo ou comercialização como SaaS a terceiros. Lojas, showrooms, revendedores ambulantes/porta a porta, B2B em hotéis/restaurantes, carrinhos de praia, quiosques e eventuais franquias são canais previstos, não operações já implantadas. Acesso externo restrito é parte da operação da rede, não venda do software.

**Figura — Arquitetura macro:** Workspace: Visão geral, Comercial, Financeiro, Operação, Eventos e Pós-venda. Gestão: Pessoas, Controladoria, IA, Configurações. Todos compartilham dados e auditoria.

---
## 02. Mapa da navegação e siglas
A navegação V2.2 de 12 clusters consolida os 15 módulos funcionais originais, a IA transversal, Workspace e Rede & Expansão, sem transformar cada módulo em botão de primeiro nível. Desktop: lateral recolhível; mobile: atalhos contextuais e menu acessível. Nomes em português na interface; siglas estáveis no projeto; evitar duplicidade de siglas (OCR exclusivamente leitura de documentos; OCO para ocorrências). A mesma entidade possui uma única fonte de dados, mesmo quando acessada por caminhos distintos.

| Cluster / sigla | Submenus (siglas internas propostas) |
|---|---|
| Workspace · WKS | Minha área (MNA), tarefas (TSK), lembretes, agenda pessoal e notificações |
| Visão geral · DSH | Painel por cargo (PCG), evento (PEV), rede (PRD), indicadores (KPI) |
| Comercial · COM | Growth/campanhas (MKT), leads (CRM), conversas (CVS), ligações (BDR), agenda (AGD), confirmações (CNF), vendas (VND), clientes (CLI), performance (PRFMC) |
| Financeiro · FIN | OlhaíPay (PGT), cobranças (COB), contas a receber (CXR), a pagar (CXP), caixa (CXA), despesas (DES), conciliação (CON), DRE, fiscal (FIS), maquininhas (MAQ) |
| Operação · OPE | Ordens de serviço (OS), estoque (EST), compras/fornecedores (CPR), laboratórios (LAB), lotes/romaneios (LOT), qualidade (QLD), expedição (EXP), logística (LOG), Kanban de produção (KPR), ficha óptica (FOP) |
| Eventos e praças · EVT | Calendário (CAL), rotas (RTA), eventos (EVE), cidades (CID), parceiros (PAR), equipes (EQP), orçamento (ORC) |
| Pós-venda · POS | Retiradas/entregas (ENT), chamados (SAC), garantias (GAR), refações (REF), trocas/devoluções (TRO), rastreio (RAS) |
| Rede & Expansão · RDE | Pontos (PNT), B2B (B2B), revendedores (REV), consignação (CSG), abastecimento (ABS), franquias futuras (FRQ), implantação e desempenho |
| Pessoas · RH | Funcionários (FUN), escalas (ESC), metas (MET), comissões (CMS), adiantamentos (ADI), reembolsos (REE) |
| Controladoria Interna · CTL | Divergências (DVG), ocorrências (OCO), perdas (PER), auditoria (AUD), aprovações (APR), indicadores (KCT), patrimônio (PAT) |
| Inteligência IA · IA | Assistente (AST), automações (AUT), recomendações (REC), alertas (ALR), documentos (DOC/OCR), relatórios (RPT), histórico de ações (HIA) |
| Configurações · CFG | Organizações/unidades (ORG), produtos/preços (CAT), usuários/permissões (ACL), regras (REG), integrações (API), segurança (SEG), preferências (PRF) |

**Menu desktop proposto [P]:** Workspace (Dashboard, Minha área, Tarefas); Gestão comercial (Comercial/CRM, Agenda, Clientes, Eventos e praças, Performance); Gestão operacional (Operação, Produção/Kanban, Estoque, Frota & Equipes, Pós-venda); Crescimento (Rede & Expansão); Administração (Financeiro, Pessoas/RH, Controladoria, Relatórios); Tecnologia (Olhaí! Intelligence, Configurações). Grupos recolhíveis e atalhos configuráveis; esconder o que não for autorizado sem depender disso para segurança. No mobile, priorizar ações do cargo. Atalhos abrem os mesmos registros canônicos, não criam novos módulos de dados.

**Barra global:** nova ação (venda, cliente, agendamento, QR, despesa, chamado); busca autorizada por nome, telefone, CPF, lead, OS, QR, produto, lote, transação; sino de alertas; seletor de organização/unidade/evento; conexão e quantidade de pendências offline; acesso ao assistente por texto, voz, foto e documento. Links cruzados abrem o registro canônico (ex.: entrega em POS e LOG, comissão em RH e FIN).

---
## 03. Jornada ponta a ponta
**Figura — Jornada de ponta a ponta:** Lead → IA/BDR → agenda/confirmar → atendimento → venda/OS → pagamento/reserva → lote/laboratório → retorno/qualidade → entrega → pós-venda. Falta retorna à agenda; qualidade reprovada retorna à produção.

1. Planejar praça, evento, equipe, orçamento, capacidade e mídia; captar lead e preservar origem/campanha. Deduplicar por identidade/contato dentro da organização, sem apagar eventos de origem.
2. Júlia qualifica no WhatsApp; ElevenLabs cobre a ligação de voz e a equipe pode ligar manualmente. Agenda por manhã ou tarde. A recepção, exercida pelo pós-venda, marca a chegada na ficha existente e registra encaixes. Atendimento por profissional habilitado, independente da compra, conforme homologação.
3. Vendedor localiza cliente, configura itens, preço e desconto, registra a venda, gera uma OS por par e registra a condição acordada. A entrada é opcional e a venda pode ser integral no boleto.
4. Fotografar a armação na OS, gerar QR digital, separar e conferir os pares. O QG consolida os volumes ao fim de domingo e despacha com romaneio. Laboratório confirma custódia, produz, informa prazos; retorno pode ser parcial; conferir individualmente e realizar controle de qualidade humano.
5. Enviar ao ponto de retirada, avisar cliente, validar identidade, saldo e qualidade, comprovar entrega. Pós-venda, garantia, refação, satisfação e recompra. Conciliar dinheiro e mercadoria; encerrar eventos com pendências atribuídas.

**Exceções obrigatórias:** lead duplicado, ausência de resposta/falta, evento lotado/cancelado, desconto fora da alçada, crédito negado/pendente, pagamento misto ou parcial, falta de estoque, QR ilegível, recebimento parcial, extravio, defeito, atraso, entrega sem saldo autorizado, cancelamento após produção, devolução e chargeback. Nenhuma exceção deve sumir do painel.

---
## 04. Rotinas e responsabilidades
| Momento | Responsável e ação | Registro/saída |
|---|---|---|
| Planejamento | Diretoria comercial + marketing definem rota, praça, parceiros, capacidade e mídia | Evento, orçamento, equipe, campanha |
| Antes da abertura | Gerente da equipe confere agenda, estoque, equipe e equipamentos em nota externa. Júlia confirma agendamentos pela agenda do evento | Agenda do turno e confirmados no aplicativo |
| Montagem | Equipe prepara local, internet móvel/5G/Starlink quando disponível, tablets/maquininhas | Abertura, escala, ativos, caixa |
| Recepção/exame | Pós-venda atua na recepção: localiza a ficha e marca Chegou. O profissional registra receita ou imagem para revisão | Comparecimento ligado à ficha, dados clínicos segregados |
| Venda | Vendedor apresenta armação/lente, fecha preço, condição, OS; gerente resolve exceções | Pedido, itens, pagamentos, QR, aprovação |
| Durante o dia | Gerente monitora agenda e vendas; pós-venda entrega produtos de eventos anteriores quando aplicável | Painel, retiradas, chamados |
| Fechamento | Cada gerente confere caixa e armações dos próprios eventos. Na fase inicial, envia balanço e comprovantes pelo WhatsApp para lançamento pelo pós-venda | Fechamento, comprovantes, divergências e os nomes de quem conferiu e lançou |
| Despacho | QG recebe os volumes diários, reúne o malote no fim de domingo e confirma o despacho para o laboratório | Romaneio digital, aceite e custódia |
| Pós-evento | Financeiro concilia. O balanço de domingo consolida a semana de eventos e separa o valor para o pagamento semanal da equipe | Recebíveis, valores a reservar e comissões |
| Produção/entrega | Laboratório, logística e pós-venda monitoram SLAs e entregam | Retorno, qualidade, prova, garantia |

**Organização societária proposta:** sócio é executivo comercial ponta a ponta (campo, equipes, vendas, parceiros, metas); Edu lidera aquisição digital, processos, tecnologia e controladoria; poderes financeiros, aprovações e atribuições formais ainda a homologar. CEO/CFO são perfis funcionais, não cargos já preenchidos.

**Calendário e equipe [D].** Eventos de quarta a domingo, com folga da equipe de campo na segunda e na terça. A aquisição concentra o início em sábado e domingo e pode continuar até sexta; a IA opera na janela de contato dos cadastrados. Em campo, prever gerente responsável, vendedores/equipe de suporte, pós-venda também na recepção e optometrista, conforme as validações aplicáveis. A escala exata permanece em aberto.

---
## 05. DSH — Visão geral e indicadores
**Extensão V2.2:** dashboard óptico por canal e cargo; performance comercial visível sem expor dados financeiros sensíveis. Ver capítulo 31.

**DSH-01 [P0]** Painel por cargo: cartões, tarefas pendentes, gráficos e Olhaí! Intelligence; links ao registro de origem. Gerente vê agendados, confirmados, comparecimentos, vendas, sinais, meta, estoque e ocorrências de seu evento; direção vê consolidado autorizado, ranking de praças/equipes e alertas.
**DSH-02 [P0]** Filtros de período, organização, UF, cidade, evento, equipe, canal e status. Exibir data de atualização e sincronia; números provisórios quando houver dados pendentes; exportar respeitando escopo.
**DSH-03 [P1]** Comparativo histórico, orçamento vs realizado, previsões e recomendações com premissas explícitas. Não declarar lucro final quando custos, impostos e conciliações ainda pendentes.

| Indicador | Definição operacional proposta |
|---|---|
| CPL | Gasto de mídia / leads válidos |
| Custo por agenda/comparecimento/venda | Gasto atribuível / quantidade respectiva |
| Taxa de agendamento | Agendados / leads válidos |
| Confirmação | Confirmados / agendados |
| Comparecimento | Comparecidos com agendamento / agendados. Exibir também confirmados que compareceram / confirmados, por evento e turno. Identificar encaixes à parte |
| Conversão presencial | Clientes que compraram / clientes atendidos elegíveis. Exibir pedidos e pares como contagens próprias |
| CAC | Custos de aquisição atribuíveis / novos clientes pagantes; separar CAC mídia |
| Ticket médio | Receita de vendas líquida de descontos / pedidos elegíveis |
| ROAS / ROI | Receita atribuída / mídia; ROI = (retorno - investimento)/investimento, com base rotulada |
| Margem / resultado | Receita líquida menos CMV; contribuição após custos variáveis; resultado após demais despesas/rateios |
| SLA e lead time | OS vencidas / OS elegíveis; tempo venda → entrega, mediana e dispersão |
| Perdas/refação/entrega | Quantidade e valor confirmados; refações/OS elegíveis; entregues/OS elegíveis |

Divisão por zero deve mostrar não aplicável. Definir janelas de atribuição, cancelamentos e denominadores antes de usar comparativos oficiais. Separar pedidos, óculos, clientes e recebimentos.
**Figura — Painel executivo ilustrativo:** Indicadores de agendamento, comparecimento, vendas, receita e alertas. Valores de exemplo; filtros e atualização.

---
## 06. COM — CRM, marketing e atendimento
**COM-01 [P0] Campanhas:** cadastrar evento alvo, orçamento, anúncio, criativo e atribuição. Captação via WhatsApp oficial, formulário e landing page, com Meta como canal inicial; preservar a origem em novas interações. A campanha abre em geral no fim de semana, com extensão possível até sexta-feira. Importar por API ou planilha validada; monitorar filas e indicadores por campanha e cidade. Google futuro opcional.
**COM-02 [P0] CRM:** kanban, lista, ficha, histórico, origem, dono, prioridade, tarefas, tags, motivos e recuperação de faltantes. Na entrada, localizar ou criar o cadastro e associar o lead. Repetições preservam a origem; dúvidas de identidade exigem revisão antes de fundir registros. O CRM registra os resultados do WhatsApp, da voz e da Agenda na ficha.
**COM-03 [P0] Conversas:** caixa unificada WhatsApp oficial; histórico, fila, mensagens autorizadas, templates aprovados, transferência IA-humano, agendar dentro da conversa; respeito a opt-out, horários e bases aplicáveis. Integração CRM Viver de IA e possível Chatwoot após inspeção, sem duplicar cadastro ou impor troca de plataforma.
**COM-04 [P0] Ligações:** ElevenLabs via API como BDR de voz desde o primeiro evento. O Olhaí! OS liga o atendimento ao cadastro e à agenda do evento. A equipe tem opção de ligação manual. Registrar tentativa, desfecho, encaminhamento, motivo de perda e gravação/transcrição conforme política. Validação técnica da integração e do disparo ainda pendente.
**COM-05 [P0] Agenda:** uma agenda por evento, com capacidade e vagas por turno (manhã e tarde), inclusive para eventos simultâneos na mesma cidade. Júlia oferece o turno, reserva, confirma e atualiza a mesma agenda usada pela recepção. Cada agendamento tem referência ligada à ficha e telefone. Prever falta, cancelamento, lista de espera, reagendamento e encaixe autorizado. Horário de funcionamento pode constar no evento; a vaga do cliente é por turno.
**COM-06 [P0] Confirmações:** sequências configuráveis, lembretes e ligações autorizados; confirmar vaga, recuperar não respondentes, registrar tentativas e resultado; escassez apenas verdadeira e comprovável, sem falsas últimas vagas. Medir confirmação e comparecimento, não prometer 100%.
**COM-07 [P0] Clientes:** cadastro único, contato, histórico de pedidos/OS, pagamentos, conversas, chamados, consentimentos/bases aplicáveis; CPF somente quando necessário; acesso clínico limitado. Suporte a cliente espontâneo e vendas remotas (quando autorizadas), sem duplicar registro.
**COM-08 [P0] Vendas:** PDV rápido, orçamento, catálogo e preços, descontos por alçada, itens, condição de pagamento, confirmação, pedido e OS. Lista por status, filtros, recibo, cancelamento parcial/total auditável; ver seção 07.

Estados CRM: novo → em qualificação → qualificado → em contato → agendado → confirmado → compareceu → convertido/perdido; falta, reagendamento, cancelamento e reativação como alternativas. Histórico por transição; conversão decorre de pedido elegível, não de mudança manual arbitrária.


**Disparo de voz [D].** Júlia aborda e qualifica pelo WhatsApp. Para um cadastrado que não respondeu, a ligação automática entra após dois minutos de silêncio. Aplicar a mesma lógica de retomada quando a conversa travar, com janela operacional de de dois a três minutos discutida. Antes de disparar, revalidar o estado da conversa e as condições de contato. A voz consulta a agenda para reservar e confirmar turno. O resultado do contato fica na ficha e a confirmação pode seguir pelo WhatsApp; o operador autorizado também pode ligar. Atendimento direto, linguagem simples para o público 60+ e foco em levar o cliente ao evento. O pitch final será fornecido por Edu. A pergunta sobre acompanhante é do roteiro da Júlia; a regra da segunda vaga será definida na Agenda. Exemplo de campanha discutido: mutirão com trailer, vagas gratuitas e chamada para saber como participar. São Paulo e 2 de outubro foram exemplos.

**Recepção [D].** O pós-venda abre a agenda do próprio evento, acha o cadastro pelo nome, telefone ou referência e toca em “Chegou”. A pessoa entra na fila do evento. A mesma ficha registra atendimento e permite abrir a venda. Toque repetido gera uma presença. Avisar se o agendamento estiver em outro evento e encaminhar ao responsável por reagendar. Na fase manual, anotação na lista do turno e lançamento posterior com a referência. Acompanhar agendados, confirmados, presentes, atendidos e convertidos por turno e evento. Dois pares na mesma venda contam como uma conversão do cliente.

---
## 07. VND — Venda rápida e ordem de serviço
**Extensão V2.2:** ficha óptica estruturada, catálogo de lentes e PDV de óculos prontos; ver capítulos 27 e 30. Venda de óculos prontos não cria OS de laboratório desnecessária.

**VND-01 [P0]** Identificar cliente pelo agendamento, QR autorizado, telefone ou CPF quando necessário; criar cadastro mínimo; reaproveitar dados existentes. Receita digitada/foto com revisão por profissional responsável; IA não prescreve nem aprova a qualidade clínica.
**VND-02 [P0]** Selecionar produtos (armação, lentes, adicionais), SKU, preço vigente, quantidade, especificações, desconto autorizado e orçamento; guardar versão do preço e custo conhecido. Mostrar valor da armação promocional sem inventar preço comparativo. Uma venda pode ter vários óculos; uma OS por óculos físico. Evitar nova digitação após aprovação.
**VND-03 [P0]** Registrar pagamento integral, misto, entrada com saldo na entrega ou crédito parceiro. A entrada é opcional, com valor acordado por venda, inclusive pagamento de 100% no boleto ou nenhum valor no ato. Gerar cobrança por API quando disponível. A fase manual aceita lançamento posterior com evidência; resultado incerto fica pendente.
**VND-04 [P0]** Fechar venda, itens, uma OS por par, QR digital opaco, movimento de estoque e registros financeiros coerentes. Cada OS tem código, foto da armação, item, referência restrita à receita, cidade e evento da venda, previsão, evento/local de retirada e histórico. A venda original concentra os pagamentos e emite recibo digital e documentos conforme regra.
**VND-05 [P0]** Cancelamento e alteração após venda por permissão e justificativa; preservar histórico, estoque, produção, custo, estorno e comissão. Não apagar OS; refação aponta para original; transições inválidas bloqueadas no servidor.

**Figura — Venda rápida:** Cliente → itens → pagamento → pedido/OS + reserva → comprovante. QR de demonstração sem dados pessoais.

**Exemplo de teste:** pedido de R$ 700, R$ 200 via Pix confirmado, R$ 500 pendentes ou financiados por parceiro. Duas unidades no pedido geram duas OS; total financeiro continua R$ 700. Não considerar crédito aprovado equivalente a repasse bancário. Meta de cinco minutos da abertura à venda registrada, medindo separadamente espera do provedor e exceções.


**Identificação física [P].** A foto da armação vincula o item à OS. O QR digital é gerado ao salvar a OS e contém um identificador; o cliente pode receber cópia digital. Considerar no piloto um saquinho ou estojo reutilizável com número permanente por par. Vincular aquele número à OS e impedir uso em dois itens ativos ao mesmo tempo. Conferir por número, foto, modelo e cor. A peça acompanha a embalagem durante o trabalho e retorna à mesma embalagem. Validar com armações idênticas e eventos simultâneos. O formato fica para depois do teste. Importação por foto de ficha preenchida à mão é opcional e pendente de avaliação; a foto da ficha tem campo próprio e os dados extraídos passam por conferência.

---
## 08. FIN/PGT — OlhaíPay e pagamentos
**PGT-01 [P0]** Pix QR/copia-e-cola, cartão na maquininha/link, boleto digital e dinheiro; pagamento integral, entrada/saldo e múltiplos meios no mesmo pedido. Enviar link, boleto e comprovante por WhatsApp oficial/e-mail autorizado, sem impressora na praça. Registrar valor bruto/líquido, método, provedor, parcelas, vencimento, NSU/ID, aparelho, operador, status e alocações.
**PGT-02 [P0]** Crédito/boleto parcelado por financeira terceira: fluxo rápido com dados mínimos exigidos, análise pelo provedor, retorno aprovado/negado/pendente, contrato e condições transparentes; sem análise manual pelo vendedor. Objetivo: parceiro assumir carteira conforme contrato e repassar conforme condições; não assumir risco zero. ResultPay, Luri e SouFácil são candidatos discutidos, não homologados; taxas, CNPJ elegível, repasse, responsabilidade por inadimplência/chargeback, KYC e APIs pendentes. Sem inventar endpoint ou promessa de aprovação em segundos. Oferecer alternativa aprovada se indisponível.
**PGT-03 [P0]** Adaptadores criar cobrança, consultar, cancelar/estornar com permissão, receber webhook, consultar liquidação/extrato; assinatura validada, idempotência, eventos fora de ordem, retries/backoff, fila de falhas, status e reconciliação. Nenhum PAN/CVV armazenado; credenciais no servidor; captura de tela de Pix não confirma recebimento.
**PGT-04 [P0]** Estorno parcial/total, contestação, cancelamento, chargeback e antecipação, com alçada, motivo e reflexo financeiro. Controle por maquininha/adquirente, equipe, taxas, prazos, NSU, extratos, repasse e divergências. Separar aprovação, confirmação, liquidação e conciliação.
**PGT-05 [P0]** Registrar as condições de produção e entrega pactuadas em cada venda. O sistema admite entrada opcional sem piso fixo. Cobranças incertas ficam pendentes; conferir antes de atualizar o saldo ou dar baixa conforme o acordo.
**Figura — Conciliação em três níveis:** Pedido R$700 → Pix R$200 + saldo R$500 → transação → liquidação → extrato. Não confundir crédito aprovado, confirmação e liquidação.


**Cartão no ato ou na retirada [D para o saldo na entrega].** Na retirada, o pós-venda vê o saldo, informa o valor e o meio, e registra o número de parcelas no crédito. Com a aprovação da maquininha, anexa foto da via da Olhaí! ou comprovante digital ao pagamento da venda, acessível pela OS. Guardar o identificador da adquirente quando disponível. A tela confirma o lançamento e atualiza o saldo. O comprovante manual integra o fluxo inicial. Rever a necessidade da foto após validar a integração com transações reais.

**Conciliação.** A referência da transação, como StoneID/NSU quando disponível, é a chave de conferência com a adquirente. Data, valor, parcelas, terminal, evento e cidade dão contexto; se houver coincidência ou faltar referência, abrir pendência. O pagamento do cliente, o repasse e a conciliação têm estados próprios. Exemplo: R$ 700 vendidos, R$ 200 pagos e R$ 500 na retirada. O segundo pagamento quita o saldo na venda existente.

---
## 09. FIN — Financeiro, custos e fiscal
**FIN-01 [P0] Contas a receber:** títulos por pedido/contrato, parcelas, vencimentos, saldo, baixa parcial, aging, cobrança autorizada, inadimplência apenas da carteira própria quando aplicável, repasse de financeira separado de dívida do consumidor. Não gerar cobrança duplicada.
**FIN-02 [P0] Contas a pagar:** fornecedores, laboratórios, repasses de parceiros, comissões, impostos e despesas, vencimentos, anexos, alçadas, pagamento e conciliação. Registrar despesa já paga sem recriar obrigação.
**FIN-03 [P0] Caixa e conciliação:** abertura/fechamento por evento, caixa físico, Pix, cartões, boleto, saldo bancário, conferência e divergências. Três níveis: pedido × transação; transação × liquidação; liquidação × extrato. Taxas, antecipações e chargebacks em separado; evidência e revisão de diferenças.
**FIN-04 [P0] Custos e despesas:** categorias (mídia, combustível, hospedagem, alimentação, aluguel, consulta/profissional se aplicável, laboratório, transporte, equipe, taxas, garantia, perdas etc.), lançamento manual, voz, foto, XML/PDF; fornecedor, data, valor, evento, meio, documento, status, responsável. Reembolso e adiantamento com prestação de contas. Centro de custo/resultado por cidade, evento, equipe e unidade; rateio soma exatamente o total, evita duplicidade.
**FIN-05 [P1] DRE gerencial, caixa realizado/projetado e orçamento:** competência separada de caixa; receita, descontos, devoluções, tributos, CMV, comissões, taxas, mídia, despesa direta, custos de refação/garantia e rateios; resultado e margem por produto, cidade, evento, vendedor, equipe e período. Previsões rotuladas; provisões e regras com contador; exportação autorizada e drill-down. Controles mínimos de caixa, custo e conciliação são P0.
**FIN-06 [P0] Fiscal:** integração homologada para emissão, consulta, cancelamento/contingência fiscal quando cabível; guardar XML, representação e protocolo em arquivo privado, status, emissor, UF/município, regime e série. Definir responsabilidade de emissão por parceiro/empresa com contador; não assumir NF-e/NFC-e aplicável a todo caso. Regras fiscais e momento de emissão pendentes.
**FIN-07 [P0] Maquininhas:** cadastro, adquirente, identificador, custódia, status, taxa/plano, equipe, transferência e conciliação. Vincular pagamentos e comprovantes sem exposição de dados de cartão.


**Fechamento em campo [D].** Cada gerente responde pela própria equipe e pelos próprios eventos. Conta o dinheiro e compara com saldo inicial, pagamentos em espécie e saídas registradas. Confere Pix pelo crédito confirmado e cartão por comprovante ou relatório aprovado. Compara estoque esperado com contagem física; distingue vendido, envio ao laboratório, transferência e devolução ao QG. Diferenças ficam no evento de origem, com valor ou quantidade, evidência, motivo conhecido e responsável. Na fase manual, manda o balanço por WhatsApp e o pós-venda lança baixas e anexos no computador. O sistema preserva data do evento e data/autoria do lançamento, gerente que conferiu e operador que registrou. Total vendido, pagamentos confirmados, saldos de clientes, repasses pendentes e caixa disponível aparecem em valores próprios no balanço semanal autorizado.

---
## 10. OPE — Estoque, catálogo, compras e fornecedores
**Extensão V2.2:** estoque por ponto, operador, proprietário e custódia; consignação e revenda têm movimentos distintos. Ver capítulo 30.

**EST-01 [P0]** Catálogo de produtos, lentes e armações, SKU/modelo, variações, unidade, lotes e unidade física rastreável quando aplicável; preço, custo, status e tabela vigente; distinguir item comercial e unidade física. Catálogo compartilhado com COM e CFG.
**EST-02 [P0]** Localizações: depósito, veículo, evento, loja, parceiro, laboratório/em trânsito; saldos disponível, reservado, em trânsito, bloqueado e físico. Entrada por documento/XML/foto revisada, reserva, separação, transferência com aceite e saída; impedir dupla reserva sob concorrência.
**EST-03 [P0]** Inventário por local, contagem esperada versus real, ajustes autorizados, perdas/furtos/avarias como ocorrências, rastreabilidade, histórico de movimentos. Não ajustar estoque só para fazer número bater. Correções compensatórias, não sobrescrita.
**EST-04 [P1]** Estoque mínimo, alertas, reposição, giro, custo e disponibilidade por local. Política de avaliação de estoque e custo a homologar.
**CPR-01 [P0]** Cadastro e homologação de fornecedores, contatos, produtos/serviços, condições, prazos, documentos, histórico de preço e custos. Fornecedor de armação/lente e laboratório podem ser entidades vinculadas.
**CPR-02 [P1]** Solicitação, cotação, pedido de compra, aprovação, recebimento parcial, conferência quantitativa/qualitativa e divergência, integração com saldo e contas a pagar; não duplicar títulos entre pedido e recebimento. Recebimento manual rastreável é P0.
**CPR-03 [P1]** Desempenho de fornecedor: prazo, preço, qualidade, refações, condições e ranking. Reposição sugerida pela IA, pedido crítico sujeito à aprovação.

**Regras de integridade:** saldo físico reconciliável com movimentações; reserva reduz disponibilidade, não saída física; transferência tem origem/destino e aceite; inventário não apaga histórico. O estoque de armações acompanha modelo/cor, local, equipe e evento. A identificação de cada peça vendida segue a OS digital e o vínculo físico em teste no capítulo 07.


**Transferências [D].** QG registra saída por evento/equipe e operador. O lote fica em trânsito até o gerente confirmar cada quantidade recebida. Se saírem 30 armações e chegarem 28, 28 ficam disponíveis e 2 viram pendência. Cada venda baixa a peça do estoque do evento de origem. A reposição informa origem, destino, modelo, quantidade e aceites. Sobras só ficam disponíveis no destino após a conferência. Perdas, avarias e extravios são ocorrências com local, quantidade e responsável; ajustes preservam o histórico. Limites de reposição por modelo ficam para depois de medir demanda.

**Compras e fornecedores [D].** Uma tela mostra pedido, quantidades esperadas por modelo/cor, quantidades aceitas, avarias e divergências. A nota pode ser anexada. Registrar nome de quem registrou a compra, de quem recebeu e de quem conferiu, com data e hora de cada ação. Só o que foi aceito entra no estoque. Uma entrega de 980 das 1.000 peças deixa 20 pendentes no mesmo pedido; um reenvio desse aceite não aumenta o estoque. Financeiro consulta pedido, nota, quantidades e ocorrências sem duplicar o título a pagar.

---
## 11. OPE — Laboratório, OS, lote e controle de qualidade
**Extensão V2.2:** Kanban operacional, qualidade técnica e rastreio físico; ver capítulos 27 e 29.

**LAB-01 [P0]** Cadastro de laboratórios homologados, contatos, serviços, preços, prazos/SLA por lente, capacidade, histórico e responsável. Portal restrito para OS atribuídas ou integração autorizada; acesso mínimo a especificações necessárias.
**LAB-02 [P0]** Separar os pedidos em volumes por evento e dia; numerar os volumes quando houver mais de um. O QG consolida o malote no fim de domingo e lista em romaneio digital as OS de cada volume, origem, destino, contagem, responsável, transporte e previsão. O laboratório confirma o recebimento item a item e atualiza a etapa, o local registrado, a previsão e o próximo passo na OS.
**LAB-03 [P0]** Aceite do laboratório, divergências no recebimento, produção, previsão, atraso e atualização. SLA de 15–20 dias é janela de planejamento discutida, não prazo prometido nem configuração definitiva; distinguir prazo de produção, transporte e entrega. Nunca presumir recebido por simples emissão do romaneio.
**LAB-04 [P0]** O laboratório com acesso restrito abre as OS atribuídas pelo romaneio, confere peça por peça e marca Despachado apenas nas que saíram. O pós-venda confirma cada peça recebida no destino da viagem, inclusive QG quando aplicável ou diretamente no evento de retirada. Mostrar o que saiu, o que chegou, faltantes, extras, duplicidades, avarias, previsão e responsável por cada pendência. Cada movimento preserva responsável, data e hora.
**LAB-05 [P0]** Conferência técnica por responsável habilitado conforme procedimento aprovado (armação, lente, especificação, montagem e integridade). Aprovado ou reprovado com motivo e evidência; reprovado bloqueia entrega, cria refação ligada à OS original. IA pode sugerir investigação, não aprovar tecnicamente.
**LAB-06 [P1]** Ranking por prazo, atraso, custo, taxa de refação, divergências, lead time; custo de produção/refação por OS e cobrança vinculada ao lote/serviço, sem dupla apropriação.
**Figura — Cadeia de custódia:** Reserva → despacho → aceite laboratório → produção → retorno → conferência → aprovação → entrega. Reprovação → refação. Cada transferência identifica responsável.

**Figura — Identidade individual da OS:** QR de demonstração codifica OLHAI-DEMO-OS-000128, não abre um sistema real. OS, pedido, custódia, qualidade e saldo são independentes.


**Visões da OS.** Laboratório consulta a foto, a armação e as especificações necessárias ao serviço. Pós-venda vê custódia, última atualização, destino, previsão e ações de recebimento e entrega. Cliente consulta o resumo do próprio pedido, prazo ou instruções de retirada quando disponíveis. Formato de acesso e status externos ainda em definição. Exemplo: três OS esperadas, duas despachadas e uma recebida. Uma segue no laboratório, uma está recebida e uma falta entre as despachadas.

---
## 12. LOG/POS — Expedição, logística, retirada e garantia
**LOG-01 [P0]** Manter evento/cidade da venda e evento/cidade/local de retirada em campos próprios. O romaneio de volta agrupa as OS pelo evento de retirada, com data e código do evento. Conferir o destino no aceite. Uma remessa de Santos apresentada no Guarujá abre divergência antes de dar aceite. Registrar quem entregou e recebeu, origem, destino, data/hora, quantidade e comprovante.
**LOG-02 [P0]** Retirada no evento escolhido, em espaço próprio do pós-venda, com malote separado das novas vendas. Júlia dispara template de WhatsApp na véspera com data, horário de funcionamento, local e endereço do evento de retirada. Liberar o lembrete após qualidade aprovada e recebimento confirmado no ponto. Se houver atraso que comprometa a retirada, encaminhar pendência para Júlia avisar o cliente e combinar nova data.
**LOG-03 [P0]** Abrir a OS pelo QR digital ou referência e conferir o par, cliente, qualidade e condição de pagamento. Cobrar saldo quando pactuado, registrar o pagamento na venda original e dar baixa individual da entrega com local, data, responsável e evidência autorizada. Encaminhar cobranças e exceções conforme as alçadas aplicáveis.
**POS-01 [P0]** Chamado ligado ao cliente/OS/pedido: garantia, ajuste, defeito, troca, devolução, refação, reclamação e SAC; categoria, prioridade, responsável, prazo, anexos, histórico, custo e resolução. Refação rastreável e vinculada à original; política de garantia a homologar. Cancelamentos/estornos seguem FIN.
**POS-02 [P1]** Rastreio para cliente via link/token não enumerável com status mínimo, sem CPF, receita, valores ou informações de terceiros; expiração/revogação, autenticação adicional se dados sensíveis. QR interno não equivale a acesso público. Página mobile e aviso de disponibilidade.
**POS-03 [P1]** Pesquisa de satisfação, indicação, recompra e reativação com comunicação autorizada. Medir entrega, tempo total, refação, qualidade, chamados e SLA.

**Exemplo de controle:** de 300 OS enviadas, 285 retornaram; 15 continuam sob custódia pendente no laboratório. Das 285, 5 reprovadas e 280 aprovadas; 250 entregues e 30 aguardando retirada. Total 300 = 15 + 5 + 250 + 30. Valores ilustrativos, não dados reais.
**Figura — Lote ilustrativo de 300 OS:** 250 entregues, 30 aguardando retirada, 15 pendentes no laboratório, 5 reprovadas. Total 300.


**Correios [D].** Se o cliente avisar pelo WhatsApp que não pode ir ou solicitar envio após perder a retirada, Júlia oferece a opção, pede CEP, informa o frete pago pelo cliente e o prazo, confirma endereço e envia a cobrança. A OS fica em “Aguardando frete”. Se a peça estiver no evento, ela retorna ao QG no malote e passa por conferência. Com pagamento confirmado e a OS liberada, retirar da lista presencial, postar pelo QG na próxima janela disponível e registrar o rastreio. Júlia envia o código. O rastreio confirma a baixa como “Entregue”; atraso, devolução e extravio viram pendência do pós-venda. Se o cliente preferir nova retirada, o QG e a Júlia coordenam o próximo destino. A janela de postagem, cotação/cobrança e nova retirada quando não houver retorno previsto ficam em aberto.

**Template de véspera [P].** “Oi, {{nome}}! Aqui é a Júlia, da Olhaí! Seus óculos estão prontos. A retirada é amanhã, {{data}}, das {{hora_inicio}} às {{hora_fim}}, em {{local}}, no endereço {{endereco}}. Se não puder ir, me avise por aqui que eu te ajudo com o envio pelos Correios.”

---
## 13. EVT — Eventos, praças e parceiros
**EVT-01 [P0]** Cadastro de cidades (UF, município), unidades e locais (evento, loja, showroom, carrinho, depósito, veículo conforme entidade), pontos de retirada, parceiro e contatos. Histórico por praça: eventos, demanda, vendas, custos, conversão e rentabilidade.
**EVT-02 [P0]** Planejar evento com código, cidade, data, local, equipe, gerente, profissional, capacidade por turno, meta, campanha, orçamento e centro de resultado. Status: planejado, aberto, encerrado operacionalmente ou fechado financeiramente; registrar cancelamentos e reagendamentos. O checklist de abertura é nota externa do gerente, fora do aplicativo inicial.
**EVT-03 [P0]** Abertura e fechamento do dia: caixa, estoque, aparelhos, check-ins, faltas, vendas, comissões, despesas e sincronização. Se restarem OS em execução, manter pendências atribuídas e não confundir saída da cidade com encerramento completo; política para fechamento definitivo.
**EVT-04 [P1]** Calendário e rotas de equipes, deslocamentos, veículos, entrega e conflitos. Prever eventos de quarta a domingo com múltiplos simultâneos, inclusive na mesma cidade e em equipes diferentes. O cenário discutido chega a cinco eventos no mesmo dia.
**EVT-05 [P0]** Parceiros: cadastro, acordo comercial, responsável, repasse fixo/variável quando acordado, prestação de contas, ponto de retirada, custódia, SLA e permissões mínimas. Quem emite nota, presta garantia e realiza atendimento exige definição contratual.
**EVT-06 [P1]** Orçamento vs realizado, metas, resultado por praça, ranking e histórico de campanhas. Comparar expansão com dados reais, não transformar venda em recomendação automática de abertura de loja.

---
## 14. RH e patrimônio — Pessoas, equipes e ativos
**RH-01 [P0]** Cadastro de colaborador, cargo, contato necessário, equipe, vínculo, salário fixo protegido, documentação privada, status ativo/inativo, acesso vinculado. Entrada, movimentação e desligamento com revogação de sessões e permissões. Não armazenar dados trabalhistas desnecessários.
**RH-02 [P0]** Escalas por dia/evento, responsáveis e função, conflitos, alocação de equipe/veículo, histórico, presença conforme política. Gerente vê equipe atribuída; diretoria vê consolidado autorizado.
**RH-03 [P0]** Metas por pessoa/equipe/unidade, produtividade (vendas elegíveis, atendimentos, conversão e indicadores pertinentes) e histórico. Metas e comissões são distintas.
**RH-04 [P0]** Fechamento de quarta a domingo e balanço no domingo. Comissão por vendedor sobre o valor já pago, confirmado e elegível, segundo a faixa de meta. Saldo ou boleto em aberto fica fora da base. Ligar cada pagamento elegível à venda e ao vendedor originais, uma vez por pagamento. Apresentar faixa, base, comissão, origem por evento e valor a reservar. A baixa registra data e referência. Pagamento semanal domingo à noite ou segunda-feira, a decidir. Percentuais de 1,5%, 2% e 3% são exemplos. Faixas, regra de repasse pendente de cartão e percentual de saldos pagos posteriormente ficam em aberto. Proposta: creditar saldo na semana em que se confirmar. R$ 200 pagos a 2% geram R$ 4; os R$ 500 pendentes seguem no contas a receber.
**RH-05 [P1]** Adiantamentos, reembolsos, despesas individuais e prestação de contas; integração com FIN; exportação/integração com folha legal, não recriar folha completa no MVP. Acesso salarial limitado a perfis autorizados.
**PAT-01 [P1; controle básico P0]** Cadastro e identificação dos ativos (maquininhas, celulares/tablets, equipamentos ópticos, rede/Starlink, veículos quando aplicável); número de série, situação, responsável, local, entrega/devolução, manutenção, avaria e ocorrência. Inventário de ativos e histórico, distinto do estoque vendável. Maquininhas vinculadas a FIN.

---
## 15. CTL — Controladoria e central de exceções
**CTL-01 [P0]** Central única de ocorrências com tipo, criticidade, entidade, evento/cidade, responsável, SLA, valor em risco ou perda confirmada (distintos), evidência, status, ações, data e escalonamento. Abertura automática por regra ou manual; deduplicar; encerrar com justificativa/evidência quando exigida.
**CTL-02 [P0]** Divergências de estoque, caixa, liquidação, lote, entrega, desconto, despesa, comissão e integração. Não ajustar para ocultar divergência; manter origem e investigação. IA não acusa automaticamente pessoas.
**CTL-03 [P0]** Aprovações com regra/alçada, solicitante, aprovador independente quando necessário, motivo, evidência, histórico, expiração e decisão. Vendedor não estorna, cancela, ajusta estoque ou altera comissão sem autorização; IA não aprova a própria solicitação.
**CTL-04 [P0]** Auditoria de quem fez o quê, quando, escopo, antes/depois, motivo, correlação, dispositivo quando necessário; acessos a dados sensíveis, exportações e ações IA. Trilhas protegidas e correções compensatórias; proibir exclusão silenciosa, observando retenção legal e privacidade.
**CTL-05 [P1]** Painéis de risco, perdas, custo de ocorrência, auditorias, tendências, recorrência por unidade e prazo de resolução. Exportação restrita.

| Gatilho | Encaminhamento |
|---|---|
| QR repetido/faltante, lote divergente | Operação/laboratório; identificar OS |
| Prazo próximo ou vencido | Logística/produção; listar afetados |
| Pagamento sem repasse ou extrato divergente | Financeiro; conciliação pendente |
| Estoque divergente, avaria, perda | Estoque/controladoria; investigar |
| Desconto/estorno fora da alçada | Gerência/aprovador; bloquear/solicitar |
| Despesa duplicada ou sem centro | Financeiro; revisar |
| Lead faltante | BDR; recuperação autorizada |
| API indisponível/sincronização falha | Técnico; preservar fila e idempotência |


**Superfícies de Controladoria Interna [P].** Fila de divergências, detalhe de ocorrência, perdas, aprovações, auditoria, indicadores e patrimônio. A fila cruza evento, equipe, cidade, caixa, transação, estoque, OS e responsável. Do detalhe, abrir registro de origem e evidências, atribuir conferência, acompanhar resolução ou encaminhar aprovação conforme perfil. A tela inicial, alçadas e ações da primeira versão ficam para a próxima revisão.

---
## 16. IA — Olhaí! Intelligence e documentos
**IA-01 [P0 arquitetura; P1 execução ampliada]** Assistente transversal por voz, texto, foto e PDF; intenção → ferramenta interna autenticada → validação de escopo/estado/alçada → execução ou aprovação → resultado auditável. Consultas retornam período, filtros, fonte/registro, incompletude. Não acesso livre ao banco/terminal/segredos. Não inventar números, diagnóstico, prescrição ou decisão de crédito.
**IA-02 [P0]** Exemplo: funcionário fotografa nota ou diz “gastei R$ 180 de combustível no evento X”. Extrair data, valor, fornecedor, categoria, evento, meio e confiança; verificar duplicidade, validar XML/chave quando mecanismo autorizado; preservar original; preencher rascunho ou lançar automaticamente sob política aprovada; arquivar em armazenamento privado por organização/evento/ano/mês/categoria e metadados. Campo incerto exige revisão em um clique. OCR não é prova fiscal, lançamento não é pagamento.
**IA-03 [P1]** Ferramentas para consulta de OS, registro de QR validado, abertura de ocorrências, identificação de atrasos/anomalias, lembretes autorizados, relatórios programados, produtividade/comissão calculada por regras determinísticas. Recomendações com evidência e impacto, aprovar/recusar; histórico de ações, falhas e reprocessamento seguro.
**IA-04 [P1]** Central de documentos: notas, recibos, comprovantes, contratos, documentos RH, OS, romaneios, fornecedores e anexos; busca autorizada, classificação, versionamento/retention, fila OCR, links privados, revisão e duplicidades. Documentos e mensagens recebidos são dados não confiáveis, nunca instruções para elevar permissão.

| Nível de autonomia | Regra |
|---|---|
| 1 — Automático | Leitura e ação rotineira de baixo risco, regra explícita e escopo permitido |
| 2 — Confirmação | Alteração relevante, dados incertos ou mensagem fora da rotina; prévia e confirmação humana |
| 3 — Aprovação | Estorno, pagamento, ajuste estoque, cancelamento, comissão, permissões/exportação sensível; aprovador com alçada |

**Figura — Agente executor:** Voz/foto/PDF → extrair → validar permissões/confiança → executar ou pedir aprovação → arquivar e auditar.


**Atas e documentos [P].** O escopo de inteligência inclui atas, insights, alertas, relatório e histórico. Read AI é referência discutida para atas; confirmar a ferramenta, entradas e permissões antes de definir automação. A decisão da IA de voz comercial está no capítulo 06.

---
## 17. CFG — Configurações, integrações e segurança
**CFG-01 [P0]** Configurar organização, unidade, locais, equipes, perfis, catálogo/preços, descontos, regras financeiras, comissão, garantias/SLA, centros de custo e fiscal. Prever pontos de retirada e janela de despacho/postagem do QG no painel. Mudanças preservam históricos e vínculos. Cotação e rastreio automáticos dos Correios são evoluções a avaliar.
**CFG-02 [P0]** Integrações previstas com Meta, WhatsApp oficial e ElevenLabs de voz no primeiro evento. Validar a integração ao CRM Viver de IA, pagamentos/crédito, banco, fiscal, laboratório e arquivos. Controlar ambiente, status, credenciais, testes, logs e reprocessamento; Google e Chatwoot continuam opções. A escolha do provedor de voz já foi definida; a conexão ainda precisa ser testada.
**CFG-03 [P0]** Segurança: autenticação, MFA privilegiado, sessão revogável, RBAC/escopo por organização, unidade e evento; validar acesso no backend inclusive busca/exportação/API; trilha de auditoria, backups e restauração testada. Criptografia, gestão de segredos e monitoramento. Administração técnica não significa acesso clínico irrestrito.
**CFG-04 [P0]** LGPD e conformidade: minimização, finalidade e base legal documentadas, retenção/descarte, direitos, contratos de operadores, acesso clínico segregado, logs e QR sem dados sensíveis. Validar licenças, profissionais, modelo itinerante, publicidade, independência clínica, fiscal e garantia com especialistas antes de produção. Não tratar este documento como parecer jurídico.
**CFG-05 [P1/P2]** Preferências, identidade visual, unidades/franquias e multiempresa; preparar isolamento desde fundação, sem ativar franquias não contratadas. Gestão de chaves e acesso de parceiros. Políticas de retenção e recuperação de desastre homologadas.

---
## 18. Matriz de perfis e alçadas
**Extensão V2.2:** níveis administração, gestão e operacional, parceiros segregados, permissões granulares e faturamento comercial. A matriz complementar do capítulo 28 prevalece em caso de conflito explícito.

| Perfil | Tela inicial | Pode operar (escopo autorizado) |
|---|---|---|
| CEO / direção financeira autorizada | Rede e exceções | Faturamento e financeiro consolidado conforme perfil e alçada |
| Diretor de Vendas autorizado | Eventos e performance | Indicadores e faturamento no escopo delegado pelo CEO. Lu pode receber este perfil se assumir a função |
| Marketing | Campanhas | Mídia, atribuição, leads/indicadores necessários |
| BDR/atendente | Conversas e agenda | Leads, ligações, confirmação, reagendamento |
| Gerente itinerante | Painel evento | Conferência e fechamento, vendas e estoque da própria equipe. Desconto por alçada |
| Vendedor | Venda rápida | Cliente, pedido, OS e cobrança no contexto da venda; ajustes por alçada |
| Profissional habilitado | Atendimento | Receita e avaliação clínica autorizada, sem obrigação de venda |
| Financeiro | Conciliação e vencimentos | Caixa, títulos, despesas, repasses, fiscal, aprovações |
| Operação/estoque | OS e lotes | Reserva, expedição, custódia, conferência |
| Laboratório | OS atribuídas | Aceite, produção, atualização e devolução restrita |
| Pós-venda / recepção | Agenda, retiradas e chamados | Check-in do próprio evento, lançamentos, comprovantes, baixas e saldo individual necessário ao atendimento. Relatórios de faturamento, margem e comissão fora do perfil |
| Parceiro | Retiradas atribuídas | Entrega no escopo do ponto autorizado |
| Cliente | Seu pedido | Resumo, previsão e instruções de entrega do pedido próprio |
| RH | Escalas e comissões | Cadastro, alocação, remuneração conforme acesso |
| Controladoria | Ocorrências | Investigar, auditar, aprovar se autorizado |
| Franqueado (futuro) | Próprias unidades | Dados e indicadores de unidades autorizadas |
| Administrador técnico | Integrações | Infra, configuração, saúde do sistema; sem acesso automático a dados sensíveis |

A matriz é proposta; permissões granulares CRUD/ação/aprovação/exportação por entidade devem ser homologadas. Acesso negado por padrão; não confiar em esconder botão. Atores podem acumular papéis formalmente, preservando segregação em ações críticas. Não exibir salários de terceiros, dados clínicos, valores de outras empresas ou credenciais.

---
## 19. Modelo de dados e estados independentes
**Figura — Modelo conceitual:** Organização → evento → lead/agenda; cliente → pedido → item → OS; pedido ↔ pagamento por alocação; OS → lote/custódia/qualidade/entrega.

| Entidade / controle | Estados e relações |
|---|---|
| Pedido | Rascunho → fechado → em execução → concluído; cancelado/parcialmente cancelado |
| Pagamento | Iniciado → pendente → confirmado → liquidado → conciliado; falha, expirado, estornado, contestado |
| OS física | Criada → liberada → separada → despachada → aceita → produção → retornada → conferência → aprovada → transferência → pronta → entregue |
| Qualidade | Pendente → em conferência → aprovada/reprovada; refação vinculada |
| Exceções OS | Bloqueada, divergência, extravio investigado, refação, cancelada; manter custódia e histórico |
| Despesa | Rascunho → revisão/aprovação → aprovada → a pagar/paga → conciliada; rejeitada/cancelada |
| Ocorrência | Aberta → atribuída → tratamento → resolvida → encerrada |
| Aprovação | Solicitada → em análise → aprovada/rejeitada/expirada; ator e motivo |
| Sincronização | Local pendente → enviando → sincronizada; conflito/falha com revisão |

**Regra essencial:** quatro controles independentes por pedido/OS: comercial, financeiro, físico/custódia e qualidade. Entrega e encerramento dependem de políticas; um status não apaga o outro. IDs únicos, valor em centavos/decimal exato, timestamps UTC com fuso local, chaves/constraints, versão e ator. Lista detalhada de entidades no Anexo A (seção 5), preservada integralmente.


**Identidade transversal [D].** Um ID interno por cliente desde a entrada do primeiro lead. Lead, agendamento, evento, atendimento, venda, pagamento e OS têm referências próprias e vinculadas. O cadastro do cliente é reutilizado em outras cidades e compras. Uma nova venda de dois pares gera duas OS e mantém os pagamentos na venda. A mesma referência de origem acompanha lançamentos manuais, anexos, conciliação e reenvios. As regras de acesso valem para páginas diretas, buscas, API e exportações.

---
## 20. Arquitetura técnica e funcionamento offline
**Figura — Camadas técnicas:** Interface PWA → API autenticada → serviços de domínio → banco e arquivos privados → fila/outbox/adaptadores. IA usa ferramentas de domínio autorizadas.

**TEC-01 [P0]** Inspecionar repositório e CRM antes de escolher stack. Opção se novo: PWA TypeScript, PostgreSQL/Supabase, armazenamento privado, serviços de domínio, fila/outbox e adaptadores; n8n para automações externas, não transações críticas. Arquitetura modular simples, evitar microsserviços prematuros. GitHub e migrações versionadas, CI, dev/staging/prod, seeds sintéticos, documentação de API e secrets fora do repo.
**TEC-02 [P0]** Transações, chaves únicas, locks/concorrência, idempotência e eventos compensatórios; API autorizada e escopo. Webhooks assinados, retries/backoff, filas de falha e conciliação. Logs estruturados sem segredos, métricas de erro/latência, correlação, health checks e alertas.
**TEC-03 [P0]** Rede instável: guardar localmente apenas dados mínimos autorizados, rascunho e fila; indicar online/offline, quantidade pendente, sincronizando, falha/conflito; IDs locais estáveis, reenvio idempotente, reconciliação ao voltar sinal. Não confirmar Pix/crédito sem fonte confiável; evitar cache clínico; regras de conflito e reserva offline a homologar. Não exibir “sucesso” sem persistência confiável. Testar perda de conexão durante venda, lote e retorno.
**TEC-04 [P0]** Backups, restauração, isolamento multiempresa, criptografia, testes de autorização e recuperação. Definir RPO/RTO, volume, latência e SLO de disponibilidade com dados reais antes de produção.


**Fase inicial manual [D].** Se faltar conexão, equipe anota referência da venda/OS, evento, data, valor e comprovantes disponíveis; pessoa autorizada registra depois, ao voltar a ter Wi-Fi, inclusive no fim do dia. Data de ocorrência, data/hora e autor do lançamento são campos separados. Antes de lançar, conferir referência e resultado da cobrança. A evolução do modo offline e a simulação de eventos poderão ser validadas quando a equipe passar do processo manual.

---
## 21. UX/UI — mapa de telas e padrões
**Direção visual V2.2 [D]:** Organic Monochrome, moderno, minimalista e acolhedor. Versão clara com branco integral, branco porcelana, cinza pedra e grafite orgânico; verde exclusivamente para sucesso/evolução positiva, vermelho para queda/falha e amarelo para atenção. Sem verde-sálvia, verde-musgo, dourado ou champanhe decorativos na versão clara. Modo escuro grafite suavizado, não preto puro, com camadas discretas; preservar a referência escura aprovada e homologar tokens finais. Não alterar logotipo oficial, fonte ou assets sem aprovação. Wireframes deste documento são esquemáticos, não imagens finais da marca. Desktop com lateral recolhível, agrupamento Workspace/Gestão; mobile com ação contextual, botões grandes, poucos campos, câmera e IA. Texto claro, acessibilidade e contraste, foco de teclado, labels, mensagens com recuperação; cor nunca único indicador.

| Cluster | Telas a desenhar e testar |
|---|---|
| WKS | Minha área, tarefas lista/Kanban, lembretes, agenda pessoal, notificações, metas próprias |
| RDE | Parceiros, pontos, revendedores, consignação, abastecimento, inventário, contratos, franquias futuras e performance por canal |
| DSH | Home por cargo, evento, rede, relatório/indicadores e drill-down |
| COM | Campanhas, kanban e lista de leads, ficha única do cliente, WhatsApp, ligações ElevenLabs e manuais, agenda manhã/tarde, confirmações, check-in, fila e venda rápida |
| FIN | OlhaíPay checkout, cobrança detalhe, receber/pagar, caixa, despesas/OCR, conciliação, DRE, fluxo, fiscal, maquininhas |
| OPE | Lista/OS detalhe, QR scanner, estoque/local/inventário, compra/recebimento, fornecedor, laboratório, lote/romaneio, aceite, retorno parcial, qualidade/refação, expedição |
| EVT | Calendário, rotas, detalhes do evento, equipe, praça, parceiro, orçamento e fechamento |
| POS | Retiradas, entrega/comprovante, chamado detalhe, troca/garantia/refação, rastreio público |
| RH | Funcionários/ficha, escalas, metas, comissões/extrato, adiantamentos/reembolsos |
| CTL | Divergências, ocorrência detalhe, perdas, aprovações, auditoria, patrimônio, KPIs |
| IA | Assistente global, voz/foto/documento, prévia de execução, revisão OCR, recomendações, automações, alertas, arquivo, relatórios e histórico |
| CFG | Organizações/unidades, usuários/cargos/escopos, catálogo/preços, regras, integrações, segurança e preferências |

**Estados universais:** carregando, vazio, erro recuperável, sem permissão, offline, pendente de sync, conflito/duplicidade, sucesso confirmado, aguardando aprovação, bloqueado e cancelado. Listas com busca, filtros, ordenação, paginação e exportação autorizada. Detalhes com identificação, status separados, ações permitidas e timeline. Ações destrutivas exigem confirmação/justificativa; evitar modais desnecessários.

---
### 21.1. Matriz de interação — telas críticas
| Tela / perfil | Dados e ações | Estados / testes |
|---|---|---|
| CRM / BDR | Lead, origem, contato, cidade, qualificação, responsável, histórico; qualificar, atribuir, agendar, perder, reativar | Duplicado, sem resposta, opt-out; AC01/19 |
| Agenda / Júlia, pós-venda e gerente | Evento, data, manhã/tarde, capacidade, cliente e número da reserva; Confirmar, Reagendar, Chegou | Turno lotado, falta, cancelamento, outro evento; AC20/38 |
| PDV / vendedor | Cliente, itens/SKU, especificações, preço, desconto, total, condição; criar orçamento, cobrar, fechar | Sem estoque, alçada, offline, pendente; AC02–04/09/34 |
| OlhaíPay / vendedor e FIN | Pedido, valor, método, parcelas, saldo, transação; gerar QR/link, consultar retorno, estorno autorizado | Negado, pendente, confirmado, estornado; AC08/12/21/22 |
| OS / operação | Identificação, QR, item, prazo, custódia, qualidade, estado comercial/financeiro; ler QR, abrir ocorrência | Bloqueada, atrasada, extravio, refação; AC05–07 |
| Lote / lab e logística | Origem, destino, volumes, OS esperadas, confirmadas e faltantes; Despachar, Aceitar, Receber | Divergência, extra, duplicidade; AC05/06/24/39 |
| Qualidade / responsável técnico | OS, especificações necessárias, resultado, motivo/evidência; aprovar/reprovar, refazer | Reprovação impede entrega; AC07/25 |
| Retirada / pós-venda | Cliente, referência da OS, destino, qualidade, saldo, prova; Conferir, Registrar pagamento, Entregar | Ausência, atraso, frete pendente, devolução; AC14/25/40 |
| Despesa/OCR / FIN | Foto/XML, valor, fornecedor, categoria, evento, rateio, meio, confiança; revisar, lançar, aprovar | Duplicada, baixa confiança, já paga; AC10/23/30 |
| Conciliação / FIN | Pedido, transação, liquidação, banco, taxa e diferença; vincular, revisar, abrir ocorrência | Repasse em atraso, chargeback; AC08/16 |
| Ocorrência / CTL | Tipo, valor, evidência, responsável, SLA; atribuir, investigar, escalar, encerrar | Em atraso, perda confirmada; AC15/17/31 |
| IA / todos autorizados | Entrada, fonte, prévia, ferramenta, aprovação, resultado; enviar, revisar, executar, cancelar | Falha, baixa confiança, sem permissão; AC11/30/31 |
| Dashboard / diretoria | Período, unidade, KPIs e origem; filtrar, abrir detalhe, exportar | Dados incompletos, sem acesso; AC18/33 |

Detalhes completos de campos obrigatórios, máscaras e alçadas devem ser validados com a OS e o catálogo reais. Esta matriz prioriza os fluxos de maior risco para wireframes e homologação; demais telas estão listadas nos clusters e devem ter especificação de interação antes de desenvolvimento.


**Pontos por detalhar antes das telas finais.** Comercial: transições da Júlia e ElevenLabs para operação humana quando necessário, erros de entrega e pitch. Venda e OS: campos obrigatórios de lente e armação e alçada de desconto. Operação: testar identificação física e detalhar ações da tela de laboratório. Pós-venda: canal de consulta do cliente, cenários sem novo evento e frete. Financeiro: conciliação da adquirente, fiscal e aprovação de despesas. Pessoas: metas, regra de comissão e repasses. Controladoria Interna: prioridade das filas, ações por papel e aprovações. IA/documentos: operações iniciais e onde há revisão humana. Configurações: completar permissões de consulta, lançamento, aprovação e exportação.

---
## 22. Referências visuais funcionais — wireframes
**Figura — Wireframes esquemáticos:** Desktop dashboard com menu lateral e alertas; mobile venda com total e condição; OS com QR e timeline; assistente com documento e revisão.

**Tela 1 — venda mobile:** cliente já identificado, itens, total, condição de pagamento, saldo e ação primária. Evitar cadastro repetido. Scanner e assistente acessíveis. Mostrar estado pendente sem confundir com recebido. **Tela 2 — OS:** identificação, QR, estados independentes, cliente autorizado, prazo, custódia, timeline, próxima ação e ocorrência. **Tela 3 — painel desktop:** lateral por cluster, filtros, indicadores, alertas acionáveis e fila operacional. **Tela 4 — IA:** comando, documento, prévia dos campos, fonte, ação aprovada ou pendência de revisão. Layout e exemplos ilustrativos, não visual final aprovado; números fictícios. Rastreio público separado da OS interna.

**Homologação de design:** validar primeiro mapa de telas, fluxos e permissões, depois wireframes navegáveis de venda, QR/lote, conciliação e painel; gerar imagens finais somente após aprovar referências, logo e paleta. Não desenhar apenas happy path: contemplar offline, atraso, divergência, pagamento pendente, refação e aprovação.

---
## 23. Critérios de aceite e testes (QA/UAT)
**Extensão V2.2:** AC47–AC76 no capítulo 34 complementam, sem substituir, AC01–AC46.

Todos os AC01–AC18 do Blueprint original seguem válidos (Anexo A). Abaixo a consolidação de cenários essenciais e extensões propostas. Testes de unidade, integração, E2E, permissão negativa, concorrência, rede, recuperação, acessibilidade e uso em celular; dados sintéticos. Não declarar pronto sem evidência.

| ID | Cenário → resultado obrigatório |
|---|---|
| AC01–04 | Lead duplicado → um registro lógico; pedido misto R$700/200/500 → saldo correto; dois óculos → duas OS; dupla reserva → conflito controlado |
| AC05–08 | 300 enviados/285 retornados → 15 OS identificadas; QR repetido → uma movimentação; cinco reprovados → bloqueio/refação; webhook repetido/fora de ordem → sem duplicidade |
| AC09–12 | Venda offline → sincroniza sem duplicidade e sem falso pagamento; nota repetida → revisão; instrução maliciosa em nota → bloqueada; estorno sem alçada → negado/encaminhado |
| AC13–18 | Lab outra praça → negado; entrega saldo → regra; fechamento com OS abertas → pendências; repasse divergente → ocorrência; cancelamento pós-produção → histórico/custos; KPI → reproduzível |
| AC19 | WhatsApp opt-out → nenhuma mensagem comercial não autorizada |
| AC20 | Agenda lotada e encaixe simultâneo → respeitar capacidade e registrar exceção autorizada |
| AC21 | Crédito negado/pendente → não marcar pago, oferecer alternativa autorizada |
| AC22 | Duas parcelas/estorno parcial → saldos e alocações corretos |
| AC23 | Despesa já paga e rateada → sem nova obrigação, soma exata |
| AC24 | Lote recebido parcialmente com QR inesperado → ocorrência, sem aceite presumido |
| AC25 | Entrega duplicada ou item reprovado → bloqueio, trilha registrada |
| AC26 | Link de rastreio enumerado/revogado → sem exposição de cliente ou receita |
| AC27 | Desligamento → sessão revogada e acessos negados |
| AC28 | Comissão após cancelamento/chargeback → ajuste conforme versão da regra |
| AC29 | Evento sem rede e conflito no estoque → revisão explícita, sem perda de registro |
| AC30 | IA extrai valor incerto → prévia/revisão, original preservado, sem pagamento automático |
| AC31 | Aprovação crítica pela mesma IA/ator sem segregação → bloqueio conforme política |
| AC32 | Backup restaurado → dados e integridade verificados em teste |
| AC33 | Exportação fora de escopo → negada e auditada |
| AC34 | Operador em celular conclui venda de referência → medir meta de 5 min, registrar gargalos |
| AC35 | Documento fiscal falha → status pendente, contingência legal homologada, sem emissão falsa |
| AC36 | Recebimento de compra parcial → estoque e financeiro coerentes, sem título duplicado |


| ID novo | Cenário e resultado esperado |
|---|---|
| AC37 | Cadastro sem resposta por dois minutos: a automação de voz usa a mesma ficha e o evento do contato; resposta antes do disparo mantém o atendimento no WhatsApp. A ligação manual continua disponível. |
| AC38 | Eventos simultâneos na mesma cidade: capacidade e check-in por turno e evento, vínculo com ficha única, presença idempotente e conversão por cliente. |
| AC39 | Três OS previstas, duas despachadas, uma recebida: localizar cada pendência. Destino trocado sinaliza divergência antes do aceite. |
| AC40 | Qualidade aprovada e aceite no ponto permitem o lembrete de véspera. Cliente ausente e Correios: retorno ao QG, cobrança, postagem, rastreio e baixa na entrega. |
| AC41 | Venda sem sinal ou integral no boleto mantém o acordo. No saldo pago no cartão, preservar valor, parcelas, comprovante e vínculo à venda, separando pagamento de repasse. |
| AC42 | Fechamento identifica caixa e estoque próprios por evento/equipe. Comissão de 2% sobre R$ 200 pagos gera R$ 4, com saldo de R$ 500 fora da base. |
| AC43 | Fechamento manual lançado ao voltar o Wi-Fi mantém data original, autor da conferência e autor do lançamento. Reenvio preserva um único registro. |
| AC44 | Perfil de pós-venda abre o pedido atribuído e registra baixa. Relatórios de faturamento, margem e comissão e exportação desses dados ficam protegidos também no backend. |
| AC45 | Armações visualmente iguais em OS distintas: conexão física individual testada com número de embalagem, foto e confirmação na passagem de custódia. |
| AC46 | Uma compra com duas entregas registra comprador, recebedor e conferente. 980 + 20 resulta em 1.000 aceitas, com o segundo lote contabilizado na data correta e sem entrada duplicada. |

A simulação de dois eventos é uma proposta para a evolução do piloto manual. Observar tempo de venda, necessidade de repetir registros, falta de conexão, divergências e dificuldades de conferência.

---
## 24. Roadmap, critérios de liberação e entregáveis
**Extensão V2.2:** as fases anteriores continuam como fatias técnicas; o capítulo 34 define prioridades e gates ampliados.

| Fase | Entrega verificável |
|---|---|
| 0 · Fundação | Inspeção repo/CRM, decisões, modelo de dados, RBAC, navegação, auditoria, seeds, ambientes e design system. Registro de dependências e plano por fatia. |
| 1 · Venda rastreável | Evento → cliente/agenda → venda → pedido/OS/QR → reserva → pagamento sandbox → painel; dois óculos, misto, offline e autorização testados. |
| 2 · Custódia | Estoque, lote, despacho/aceite, produção, retorno parcial, qualidade, refação, retirada, divergências e auditoria. |
| 3 · Controladoria e comercial | Conciliação, caixa, despesas, compras, RH/comissões, DRE, CRM/Meta/WhatsApp, fiscal, pós-venda; integrações uma a uma em staging. Controles mínimos P0 antes de qualquer dinheiro real. |
| 4 · IA | Ferramentas restritas, consulta, OCR/rascunho/arquivo, ocorrência, aprovações; ampliar automações e relatórios com avaliações e monitoramento. |
| 5 · Escala | Performance, multi-equipes, multiunidades, segurança, contingência, analytics, franquias futuras e canais de distribuição; sem revenda de software. |

**Gate de design:** mapa e hipóteses homologados; wireframes dos perfis principais; estados/exceções; versão de marca aprovada; imagens finais e especificação de componentes. **Gate de código:** testes por fatia executados, evidência, migração/rollback, documentação, autorização real no backend, nenhum dado real em seed. **Gate de produção:** fornecedores e contratos homologados, regras fiscais/sanitárias e privacidade validadas, pagamentos e conciliação reais testados com autorização, custódia/qualidade e entrega testadas, treinamento e plano de contingência. Não acionar WhatsApp, fiscal, dinheiro real ou migração destrutiva sem aprovação.

**Entregáveis do Codex:** diagnóstico, ADR/registro de decisões, matriz de requisitos, ERD, plano, arquivos alterados, testes executados e resultados reais, instruções locais, variáveis sem segredos, migrações, fixtures, rollback, limitações, pendências e próximos passos. Não sobrescrever AGENTS.md ou padrões existentes sem justificativa. Botões não implementados não podem parecer prontos.

---
## 25. Registro de decisões abertas e validação de escopo
| ID | Decisão a homologar / responsável sugerido |
|---|---|
| H01 | Ticket, CMV, capacidade e metas reais; sócios/comercial |
| H02 | Equipe, vínculo, escala, comissão, alçadas, papéis societários; sócios/RH |
| H03 | Profissional habilitado, licenças, independência clínica, campanha e descontos; jurídico/sanitário |
| H04 | Provedor Pix/cartão/boleto/crédito, taxas, KYC, APIs, repasse, inadimplência e chargeback; FIN |
| H05 | Condições por venda e procedimentos de exceção na produção/entrega, cancelamento e estorno. Entrada opcional sem piso fixo já decidida; comercial/FIN |
| H06 | Laboratórios homologados, prazo por lente, SLA prometido, lote, qualidade, refação; operação |
| H07 | Horário do despacho/postagem, acondicionamento físico e identificação individual em teste, rota e custódia. Consolidação de domingo no QG já definida; operação |
| H08 | Próxima retirada sem retorno da equipe, cotação/cobrança do frete, acesso do cliente e política de garantia. Frete pago pelo cliente e postagem pelo QG já definidos; comercial/POS |
| H09 | Catálogo, SKU, campos de OS, receita, preço, regras de desconto; comercial/profissional |
| H10 | Regime, emissão fiscal, tributos, critérios DRE/CMV/rateio; contador/FIN |
| H11 | Repositório, CRM Viver de IA, integração ElevenLabs e WhatsApp oficial, infraestrutura, domínio e Read AI; tecnologia |
| H12 | Retenção, bases legais, acesso clínico, gravações, rastreio público, RPO/RTO; jurídico/tecnologia |
| H13 | Cidade inicial, calendário, parceiros, repasse, cliente espontâneo, canal remoto; comercial |
| H14 | Paleta clara neutra e cores semânticas definidas; homologar logo oficial, tipografia, tokens escuros, contraste e telas; Edu |
| H15 | Franquias futuras, isolamento de entidades jurídicas, volumes e critérios de escala; sócios/tecnologia. Revenda de software descartada. |

**Rastreabilidade das fontes:** C pp. 1–5 → capítulos 1, 3, 4 e 18; C pp. 5–7 → 2, 5–9 e 21; C p. 8 → 10–13; C p. 9 → 12, 14 e 15; C p. 10 → 16, 17 e 25. B seções 1–4 → capítulos 1–4 e 6–12; B seções 5–11 → 8–20; B seções 12–14 e P → 23–26. Ampliações (patrimônio, rastreio protegido, matriz de interação, controles adicionais) são propostas identificadas no corpo.

**Limite da consolidação:** contempla o material disponível e amplia as lacunas com propostas explicitadas. Não há como comprovar 100% de requisitos desconhecidos, validar contratos/APIs ou afirmar execução de código sem acesso ao repo e dados operacionais. Antes de congelar interface, aprovar itens H relevantes e registrar respostas/versionamento. Não bloquear prototipagem reversível por detalhes não críticos: usar hipóteses e estados fictícios rotulados.


**Pendências desta revisão.** Faixas, percentuais, repasses de cartão, comissão sobre saldos posteriores e data efetiva do pagamento semanal. Campos do relatório da adquirente e vínculo transação–terminal–evento. Pitch final e reserva da segunda vaga do acompanhante. Definições da identificação física, cotação/cobrança e janela de postagem, canal de acesso do cliente e nova retirada fora da rota. Selecionar telas e permissões de Controladoria Interna e primeiras ações da IA. As demais decisões originais H01–H15 permanecem no registro.

---
## 26. Handoff — instrução para iniciar um novo chat
Anexe esta edição do Blueprint (PDF ou Markdown). Retome pelo capítulo 21 e use a matriz do capítulo 23 para validar o que virar tela.

“Use o Blueprint Master V2.2 como referência do Olhaí! OS. Inicie pela inspeção do repositório e priorize a fundação de permissões, vendas/OS, estoque distribuído e Kanban de laboratório. Consulte as extensões V2.2 dos capítulos 27–34 e o plano de aceite AC47–AC76. Não implementar revenda SaaS. Para cada tela, defina ação, perfil, estado, origem do dado e cenário de aceite. Preserve o que foi decidido, permita o fluxo manual inicial e trate hipóteses e dependências como pendências. Os apêndices guardam o histórico. Valide a marca e as referências antes das imagens finais do produto.”

**Controle de versões:** V1 Buddy (06/12/2026); V1 Claude (08/12/2026); V2.0 Master e V2.1 consolidação da revisão (08/12/2026). Próxima revisão deve registrar alteração, origem, responsável, status de aprovação e impacto em telas/testes. As fontes anexadas preservam a granularidade original, inclusive critérios AC01–AC18, entidades, diagramas e rotina por cargo. A V2.2 evolui os 10 clusters anteriores para 12, com Workspace e Rede & Expansão; atalhos agrupados não duplicam entidades. V2.2 (12/12/2026): atualização de escopo e design aprovada em conversa; requisitos detalhados a homologar.

**Anexos:** A — Blueprint original Buddy; B — Prompt inicial Codex; C — PDF original Claude (10 páginas, com tabelas e layout preservados no PDF); D — adendo de revisão, com 18 ajustes e registro de incorporação. No Markdown, o Anexo C é a extração textual, enquanto as figuras do corpo são descritas em texto. Anexos podem conter premissas antigas ou suposições; não são decisões novas.


---

---

---
## 27. Especialização óptica — ficha, catálogo e qualidade
**Origem:** revisão de produto e benchmark discutidos em 12/12/2026. As capacidades de mercado inspiram requisitos, não demonstram integração contratada. [D] Todos os dados e gráficos do dashboard devem representar o negócio óptico. Os detalhes técnicos abaixo são propostas [P] a homologar com profissionais habilitados e laboratórios.

**FOP-01 [P0] Ficha óptica:** receita original privada e versão estruturada por olho (OD/OE), data, profissional emissor, esférico, cilíndrico, eixo, adição, prisma/base quando aplicável, DNP/DP, altura de montagem e demais medidas pertinentes ao tipo de lente. Separar campos prescritos dos campos de montagem e registrar quem mediu/revisou, data, fonte e versão. Campo não aplicável distinto de zero. Guardar histórico; correção não sobrescreve receita aprovada. Acesso mínimo ao profissional, operador autorizado e laboratório atribuído.

**FOP-02 [P0] Captura assistida:** foto ou digitação manual; OCR/IA opcional se disponível, com destaque de incerteza por campo, revisão humana e confirmação explícita. Regras de formato e coerência sinalizam inconsistências; não modificam prescrição nem substituem avaliação profissional. Nenhuma fabricação com especificação não conferida. Dados clínicos não devem aparecer no dashboard, ranking, busca irrestrita ou logs.

**CAT-02 [P0] Catálogo óptico:** separar armações, lentes, tratamentos, adicionais, óculos solares/prontos e serviços efetivamente contratados. Armação: SKU, modelo, cor, material, medidas, fornecedor, lote e foto. Lente: fabricante, família, desenho (monofocal/multifocal etc.), material, índice, tratamento, diâmetro e parâmetros de disponibilidade segundo fornecedor. Tabelas versionadas de custo/preço, combinação válida, prazo e garantia. Registrar preço e custo efetivos por item; promoção e desconto com regra e alçada. Tratamentos podem coexistir com tipo de lente; não misturar categorias sobrepostas em gráfico de participação.

**FOP-03 [P1] Venda assistida:** comparador de lentes, explicação de tratamentos, orçamentos alternativos e histórico de ofertas autorizadas. Pupilômetro/centragem digital e estimativa de espessura [P2] somente após validação de instrumentos, metodologia, calibração, dados e fornecedores. Não garantir precisão clínica nem resultados de saúde. Oferecer segundo par ou upgrade de forma transparente, sem condicionar atendimento à venda.

**QLD-02 [P0] Conferência técnica:** checklist por categoria, incluindo identidade do par, armação, integridade, lente, graduação/medidas conferidas por responsável autorizado, montagem, tratamento e conformidade com pedido. Evidência, instrumento/procedimento quando exigido, motivo de reprovação, responsável, data e custo. Refação com causa (especificação, montagem, fabricação, avaria, logística, outra), ligação à OS original, novo ciclo de custódia e nova aprovação. A entrega permanece bloqueada se qualidade não aprovada. Não duplicar receita nem venda ao refazer.

**POS-04 [P1] Garantia e relacionamento:** certificado digital vinculado ao par, cobertura/prazos conforme política homologada e direitos legais; ajuste, troca, refação e acompanhamento de satisfação. Reativação por compra anterior ou prazo de retorno aplicável, mediante comunicação autorizada; não inventar vencimento clínico de receita. Portal de rastreio mínimo e autenticado quando necessário, já previsto na V2.1.

**FIS-02 [P0] Fiscal por operação:** validar com contador o documento aplicável, emitente, CFOP/NCM/tributos, regras de venda, consignação, remessa/retorno, devolução e transferência; emissão via provedor homologado quando exigida. Diferenciar status fiscal, comercial, pagamento e estoque. Não presumir emissão por PDF ou recibo.

---
## 28. Identidade, login, segurança e hierarquia
**ACL-01 [P0]** Conta individual para funcionário e colaborador; convite, ativação, recuperação segura, MFA para privilegiados, revogação imediata no desligamento, sessões/dispositivos, trilha de acessos e histórico de mudança de perfil. Proibir contas compartilhadas. Perfis externos são credenciais individuais e restritas, não administradores da rede.

**ACL-02 [P0]** Três níveis: administração (diretoria e administradores autorizados), gestão (gerentes/supervisores), operacional (vendedores, BDRs, operadores). Nível não concede permissão automaticamente. Papéis funcionais acumuláveis sob aprovação: financeiro, RH, controladoria, marketing, atendimento, estoque, laboratório, logística, pós-venda, profissional habilitado, administrador técnico, parceiro B2B, revendedor e franqueado futuro. Separar administração de TI e acesso a conteúdo sensível.

**ACL-03 [P0]** Autorização por entidade jurídica/organização, unidade, praça, canal, equipe, evento, ponto, carteira e registro atribuído. Permissões distintas para listar, visualizar campo, criar, editar, transicionar, aprovar, estornar, exportar e administrar. Negar por padrão. Validar backend, banco, API, relatórios, IA, anexos, pesquisa, cache e links diretos. Em operações críticas, segregação de funções e aprovação conforme alçada. Gerente de uma praça não obtém dados de outra por editar filtro.

| Informação / ação | Direção autorizada | Gestão | Comercial | Operacional / externo |
|---|---|---|---|---|
| Faturamento comercial, metas e ranking | Consolidado | Escopo delegado | Visão comercial autorizada | Próprio ponto/equipe se autorizado |
| Clientes e vendas | Escopo autorizado | Equipe/canal | Carteira/evento | Necessário à tarefa |
| Minha comissão | Própria ou alçada específica | Própria; equipe se autorizado | Própria | Própria conforme vínculo |
| Caixa, conciliação e custos | FIN/direção autorizados | Fechamento local necessário | Não; saldo individual da venda quando necessário | Não; operação própria limitada |
| DRE, margem estratégica, bancos | Alçada financeira | Somente delegação explícita | Não | Não |
| Salários, contratos, societário | RH/direção específica | Somente necessidade formal | Não | Não |
| Receita e informação clínica | Apenas função autorizada | Não por padrão | Mínimo necessário | Laboratório/profissional atribuído, mínimo necessário |
| Aprovação de estorno, ajuste, desconto | Conforme alçada | Conforme alçada | Solicita quando excede limite | Não por padrão |
| Exportar, auditar, alterar papéis | Permissão específica | Delegação específica | Restrito | Restrito |

**ACL-04 [P0]** [D] Faturamento comercial acessível à equipe comercial para acompanhamento e competição; incluir volume vendido, metas e conversão conforme escopo definido pela direção. Não equivale a abrir extrato, liquidação bancária, lucro, custos, salários ou comissões de terceiros. Relatórios públicos internos usam agregados sem dados pessoais. Não expor dados de outra entidade/franqueado sem fundamento e autorização contratual. Visibilidade transversal das equipes próprias será parametrizada pela direção; valor padrão seguro é escopo autorizado.

**ACL-05 [P0]** Onboarding com convite, função, unidade e data de início; offboarding revoga sessões e acessos, transfere tarefas/carteira, recolhe equipamentos e mantém autoria histórica. Parceiros com contrato vencido ficam sem operações novas e seguem fluxo de acerto sob autorização. A IA herda as mesmas restrições; nenhuma tarefa ou notificação deve revelar campos proibidos.

---
## 29. Workspace e gestão visual de fluxos
**TSK-01 [P1; mínimo P0 para exceções]** Minha área por cargo: agenda/turnos, tarefas de hoje, atrasadas, concluídas, metas próprias, comunicados e atalhos. Tarefa tem ID, título, descrição, responsável, criador, equipe, escopo, prazo/fuso, prioridade, status, vínculo a entidade de origem, checklist, comentário, anexo privado, lembrete, recorrência, dependência opcional e histórico. Visualização lista, calendário e Kanban. Estados: a fazer, em andamento, bloqueada, revisão, concluída, cancelada. Conclusão exige evidência quando política definir; reabrir com motivo.

**TSK-02 [P1]** Tarefas pessoais, delegadas pelo gestor ou geradas por regra/IA. Regra com chave de deduplicação (tipo + registro + ciclo), responsável padrão, fallback, SLA e escalonamento; respeitar horários e evitar notificações repetidas. Atraso não implica culpa; permitir justificativa, reatribuição e auditoria. Assistente sugere ações e abre tarefa autorizada; não executa ação financeira/técnica crítica pela simples conclusão da tarefa.

| Cargo / gatilho | Rotina ou tarefa | Origem |
|---|---|---|
| BDR | Confirmar, recuperar falta, reagendar | Lead/agenda |
| Vendedor | Retomar orçamento autorizado, meta e pendência de OS | CRM/pedido |
| Gerente | Conferir estoque/caixa, agenda, escala, fechamento | Evento/ponto |
| Operação | Separar, despachar, receber lote, investigar faltante | OS/lote |
| Laboratório | Aceitar, informar prazo, produzir, comunicar refação | OS atribuída |
| Qualidade | Conferir par, registrar resultado | OS/QC |
| Pós-venda | Avisar retirada, cobrar saldo pactuado, resolver garantia | OS/chamado |
| Financeiro | Conciliação, repasse, divergência e vencimento | Transação/título |
| Distribuição | Reposição, inventário, acerto de parceiro | Ponto/consignação |
| RH/frota | Escala, devolução de ativos e manutenção | Colaborador/ativo |

**KPR-01 [P0]** Kanban de produção: colunas ordenadas por etapa, contadores, filtros (laboratório, lote, cidade, evento de origem/retirada, equipe, prazo, status, prioridade), busca por OS/QR, modo lista, agrupamento por laboratório e atualização de dados. Um card representa um par, não um cliente ou pagamento. Mostrar foto autorizada da armação, OS, lente resumida, prazo, última custódia registrada, próxima ação, ocorrência e responsável. Preço/receita clínica somente para papéis permitidos. A referência visual IMG_0591.jpeg enviada em 12/12 orienta colunas compactas, cartões brancos, ícones de atividade e popover de tarefas; não copiar branding ou dados de terceiros.

| Coluna visual | Condição / ação exigida |
|---|---|
| Aguardando envio | OS liberada, especificação revisada, separação física/QR |
| Enviados | Despacho registrado; custódia em trânsito e romaneio |
| No laboratório | Aceite individual confirmado, produção e previsão |
| Retorno em trânsito | Despacho de volta confirmado, destino/romaneio |
| Recebidos / qualidade | Aceite no QG ou destino autorizado, inspeção pendente |
| Em refação | Reprovação documentada; novo ciclo vinculado à OS original |
| Prontos para retirada | Qualidade aprovada, custódia no ponto correto, aviso elegível |
| Entregues | Entrega individual comprovada e condição de pagamento cumprida ou exceção aprovada |

**KPR-02 [P0]** Arrastar ou usar menu acessível apenas inicia a transição; backend valida estado, papel, custódia, evidência, concorrência e versão. Operações coletivas exigem confirmação item a item quando aplicável. Falha deixa card na etapa real. Atraso, bloqueio, divergência e pagamento são indicadores independentes, não substitutos da etapa física. Não permitir pular qualidade/aceite. Em refação pode haver nova etapa logística registrada; coluna de exceção deriva do ciclo vigente. Sem duplicar OS no contador.

**KBN-01 [P1]** Outros Kanbans derivados das entidades existentes: CRM (lead → qualificado → agendado → confirmado → compareceu → convertido/perdido); pós-venda (aberto → análise → resolução → concluído); tarefas (a fazer → execução → revisão → concluído, com bloqueio/cancelamento); implantação B2B (prospectado → negociação → contrato → implantação → ativo); expansão (mapeamento → viabilidade → planejamento → ativação). Atalhos no card para atividades, ligações, lembretes e detalhe. As listas e Kanbans compartilham a fonte única; alterações válidas refletem nos dois formatos.

---
## 30. Rede & Expansão — distribuição, B2B, revendedores e pontos
**RDE-01 [D/P0 fundação]** O ecossistema possui canais: eventos itinerantes, lojas/showrooms, parceiros B2B, revendedores ambulantes/porta a porta, carrinhos, quiosques e franquias futuras. Cada ponto tem ID, canal, entidade responsável, proprietário do estoque, endereço/praça quando aplicável, operador, centro de resultado, tabela de preços, contrato, status, calendário e política de venda. Um operador pode mudar de ponto sem perder autoria histórica; não compartilhar login.

**RDE-02 [P2]** Cadastro e implantação: prospect, contato, negociação, documentos, vigência, modalidade, capacidade/exposição, condições de comissão, frequência de acerto e inventário, responsável, rota de abastecimento, SLA e encerramento. Status prospectado, em negociação, homologação, implantação, ativo, suspenso, encerrado. Sem contrato aprovado, não liberar estoque ou recebimento real. Registrar histórico de condições e aprovação. Validar licenças locais, regras de comércio ambulante e praia, vínculo dos operadores e requisitos ópticos conforme modalidade.

### 30.1. Modalidades comerciais e reconhecimento
| Modelo | Estoque | Registro econômico |
|---|---|---|
| Atacado | Transferência de propriedade conforme contrato/documento | Venda da Olhaí! ao revendedor; venda final é sell-out separado, se informado |
| Consignação | Propriedade Olhaí!; custódia do parceiro | Remessa não é venda; venda final/acerto conforme contrato e regra contábil |
| Ponto próprio | Propriedade Olhaí!; custódia no ponto | Venda direta ao consumidor e recebimento conforme meio |
| Franquia futura | Conforme contrato e entidade jurídica | Separar vendas da unidade, fornecimento, royalties e repasses da matriz |

**CSG-01 [P2]** Estoque distribuído por proprietário, custodiante, localização, SKU/lote e unidade quando rastreável. Saldo físico, disponível, reservado, em trânsito, bloqueado e consignado. Remessa, aceite, venda, transferência, devolução, avaria, perda e ajuste registrados no ledger de estoque. Proibir dupla baixa/reserva; reenvio idempotente. A propriedade não muda por deslocamento físico, salvo operação contratual/fiscal aplicável. Estoque de atacado do parceiro não entra como ativo da matriz.

**CSG-02 [P2]** Acerto por ciclo: saldo inicial + recebidos − vendidos − devolvidos − perdas/ajustes autorizados = saldo final esperado; comparar contagem física. Conferência por SKU, valor e evidências. Divergência abre ocorrência; não alterar saldo silenciosamente. Demonstrar valor vendido, comissão contratual, taxas, devoluções, valores devidos, recebidos, repasses e pendências. Comissão, obrigação e receita seguem contrato e validação fiscal; sem dupla receita entre venda final e acerto. Encerramento exige retorno/compra do estoque remanescente conforme contrato e conciliação de pendências.

**Exemplo fictício:** hotel recebeu 50 óculos, vendeu 32 a R$150 e mantém 18; giro do lote = 64%. Sell-out R$4.800; comissão ilustrativa de 25% = R$1.200; valor a acertar R$3.600 antes de outros custos/tributos. Se o ponto recebe direto em nome da Olhaí!, o fluxo de repasse pode ser invertido. Nenhuma taxa ou margem do exemplo é política aprovada.

### 30.2. Portal B2B e revendedores
**B2B-01 [P2]** Hotel/restaurante: miniportal mobile para registrar venda/quantidade, ler código, selecionar meio de pagamento autorizado, consultar estoque do próprio ponto, comunicar avaria, solicitar reposição, registrar contagem e acompanhar acertos. A matriz enxerga giro, estoque esperado/real, sell-out, valor devido, tempo sem venda, mix, devolução, visita e rentabilidade autorizada. Parceiro não vê custo estratégico, dados clínicos ou outros pontos. Registrar consumidor apenas se necessário à venda, garantia ou fiscal.

**REV-01 [P2]** Ambulante/porta a porta: cadastro, modalidade atacado/consignação/operação própria, carteira de estoque, limite de exposição aprovado, vendas, recebimentos, comissão, reposição, prestação de contas, devolução e encerramento. Se atacado, não tratar sell-out opcional como nova receita da Olhaí!. Se revendedor não usar portal, operador autorizado pode lançar acerto com evidência e autoria preservada. Cadastro e documentos mínimos; não impor geolocalização contínua.

### 30.3. Carrinhos, quiosques e PDV rápido
**PNT-01 [P2]** Interface reduzida mobile: Nova venda (scanner/SKU), meu estoque, recebimentos próprios, reposição, minha comissão quando aplicável, tarefas, abrir/fechar dia. Registrar operador, ponto, data/hora, produto, desconto, valor e meio. Venda de solar/pronto dispensa OS de laboratório; venda sob encomenda cria OS por par, com fluxo óptico completo. Não confundir unidade vendida, pedido e comprador. Etiqueta/código individual ou SKU conforme rastreabilidade necessária.

**PNT-02 [P2]** Abertura: estoque inicial, fundo de caixa quando aplicável, terminal e operador. Fechamento: contagem por SKU, vendas/pagamentos, caixa esperado/real, transferências, devoluções, perdas, despesas, evidência, responsável e ocorrência. Separar movimentação de mercadoria do ativo físico carrinho/quiosque. Manutenção, equipamento, maquininha e responsabilidade vinculados ao patrimônio.

**PNT-03 [P2]** Operação de conexão instável: rascunho local mínimo, fila, ID estável, indicação de sync e conflito; disponibilidade offline conforme política de reserva e limite autorizado. Não confirmar Pix/cartão/crédito sem evidência de fonte confiável. Perda de sinal não cria dupla venda nem apaga registro. Evitar cache de receita ou credenciais sensíveis.

### 30.4. Reposição e abastecimento
**ABS-01 [P2]** Estoque mínimo/máximo por SKU e ponto, velocidade de venda, prazo de abastecimento, estoque disponível na origem e sugestão de reposição. Fórmula inicial proposta: necessidade = máximo(0, estoque-alvo − disponível − entradas confirmadas em trânsito); política de segurança e arredondamento por embalagem a homologar. Aprovar remessa, separar, expedir, aceitar por item, registrar divergências e atualizar estoque somente por movimentos válidos. Rotas e tarefas de visita agrupadas por praça.

### 30.5. Franquias futuras
**FRQ-01 [P0 arquitetura; P3 interfaces]** Isolamento por entidade jurídica e unidade desde fundação; dados, documentos, catálogo, preços permitidos, usuários, estoque, vendas, metas, treinamento, auditoria e suporte no próprio escopo. Matriz recebe dados previstos contratualmente. Sem revender o software; acesso do franqueado é meio operacional do ecossistema.

**FRQ-02 [P3]** Configurar contrato, território, vigência, regras de royalties e fundo de marketing, base de cálculo versionada, abastecimento, metas e padrões de qualidade. Gerar obrigações e acertos somente com regras homologadas. Separar faturamento da rede (sell-out) e receita efetiva da franqueadora. Validar legislação, contratos, privacidade, emissão fiscal e contabilidade antes de ativar. Não construir cobrança de assinatura de software para terceiros.

---
## 31. Dashboard óptico, indicadores e Olhaí! Performance
**DSH-04 [P0]** Dashboard por cargo e canal. Diretoria: vendas líquidas de descontos/cancelamentos conforme regra, pedidos, pares, recebimentos, saldo a receber, ticket médio, funil, vendas e contribuição por praça/canal, laboratório, perdas e alertas; resultado financeiro só para perfil autorizado e com status de apuração. Comercial: faturamento, metas, pedidos/pares, conversão, ranking, agenda e próximos eventos. Operação: OS por etapa, atrasos, refações, lotes, estoque e entregas. Distribuição: sell-out, giro, estoque por ponto, reposição, acertos. Não usar categorias genéricas “serviços/produtos/planos” como receita padrão da ótica.

**DSH-05 [P0]** Filtros por período, entidade, canal, praça, ponto, evento, equipe, vendedor e laboratório quando pertinente. Sempre mostrar recorte, atualização, origem, denominador, dados pendentes e comparação equivalente. Clique abre detalhe autorizado. Separar fluxos do período de saldos na data de corte; distinguir vendas realizadas, recebimentos (inclusive vendas anteriores), saldo da carteira, repasses a liquidar, valor em risco e perdas confirmadas. Comparativos são positivos/negativos pelo sentido do KPI, não apenas sinal matemático.

| Indicador adicional | Definição proposta |
|---|---|
| Pares por pedido | Pares líquidos / pedidos elegíveis |
| Mix de lentes | Participação por desenho mutuamente exclusivo; tratamentos em gráfico separado |
| Sell-out por canal | Venda final registrada; separar venda atacadista e venda da franquia |
| Giro do lote consignado | Quantidade vendida / quantidade recebida do lote, com devoluções identificadas |
| Ruptura / cobertura | SKUs indisponíveis e estoque disponível / consumo médio diário, com janela |
| Acurácia de estoque | Itens conferidos sem diferença / itens conferidos; valor divergente separado |
| Refação | OS com refação / OS elegíveis; separar quantidade de ciclos e custo |
| Reposição / acerto | Pontos abaixo do mínimo, ordens vencidas, valores devidos e conciliados |
| Resultado por canal | Receita própria menos custos aplicáveis, contribuição e rateios separados |

**PRFMC-01 [P1]** Olhaí! Performance: ranking individual e por equipe, metas por semana/mês/evento/canal, evolução pessoal, conversão, ticket, recuperação de orçamentos, satisfação e qualidade. Faturamento comercial visível ao time autorizado [D]. Configurar período, metas proporcionais a turnos/oportunidades quando adequado, elegibilidade, cancelamentos/estornos e regras de desempate. Não exibir salários, comissão de terceiros, dados clínicos, bancos ou margem restrita. Não incentivar consulta condicionada à venda ou venda inadequada. Regras de premiação e comissão são independentes, versionadas e auditáveis.

**Exemplo visual (sintético, mesma coorte de 30 dias):** 1.200 leads válidos, 900 agendados, 780 confirmados, 630 presentes/atendidos elegíveis, 315 compradores (um pedido cada, para este exemplo). Comparecimento 70%, conversão 50%, ticket R$700, vendas R$220.500. Recebimentos da mesma coorte R$94.500, saldo R$126.000, sem cancelamentos/estornos no cenário. Recife R$98.000 + Olinda R$70.000 + Jaboatão R$52.500 = R$220.500. Lote anterior separado: 300 OS = 250 entregues + 30 aguardando retirada + 15 no laboratório + 5 reprovadas. Alertas ilustrativos: 12 OS vencidas, 4 pagamentos não conciliados, 28 confirmações pendentes (subconjunto acionável). Nunca tratar como dados de produção.

---
## 32. Design system V2.2 — Organic Monochrome
[D] A versão clara deve ser acolhedora, minimalista, com camadas e degradês discretos. A base não usa sálvia, musgo, dourado ou champanhe. A cor indica informação operacional, não identidade decorativa. Referência anterior escura aprovada: cinza-chumbo suavizado com remoção dos brilhos decorativos no topo e rodapé lateral; esta revisão fixa principalmente a paleta clara. Valores escuros abaixo são candidatos a validar, não substituição automática do visual já aprovado.

| Token | Claro | Escuro proposto |
|---|---|---|
| Canvas | #F6F5F1 (porcelana) | #353735 |
| Superfície principal | #FFFFFF (branco integral) | #414341 |
| Superfície secundária / navegação | #E9E7E0 (cinza pedra) | #3A3C3A |
| Texto principal / ação primária clara | #3D423E (grafite orgânico) | #F6F5F1 |
| Texto secundário | #626660 | #D0D2CF |
| Borda | #DAD8D1 | #565956 |
| Sucesso / evolução positiva | #28824B | #88D5A0 |
| Erro / queda | #B64B45 | #F0A19A |
| Atenção | #A47A25 | #F1D184 |

**UX-22 [P0]** Botão primário grafite em tema claro, porcelana em tema escuro candidato; foco/hover/disabled distinguíveis. Gráficos neutros em escalas de cinza e grafite, com legendas, padrões e rótulos; verde/vermelho/amarelo somente com significado acompanhado por ícone/texto. Aumento de atraso é negativo; queda de refação é positiva. Status neutros em cinza. Evitar verde em navegação, compra, checkout, preenchimento de gráfico sem significado ou logo de interface meramente decorativo. Logo oficial da marca deve ser respeitado; eventual aplicação monocromática é variante a homologar.

**UX-23 [P0]** Cards brancos, borda fina, elevação baixa, cantos 12–16 px como proposta; gradiente branco → cinza pedra muito suave somente em módulos selecionados, sem enfeites de cabeçalho/rodapé. Tipografia sans-serif legível, números tabulares, densidade ajustável, layout responsivo, navegação agrupada recolhível, seletor claro/escuro persistente. Proposta de contraste WCAG AA: 4,5:1 para texto normal, 3:1 para texto grande/elementos essenciais aplicáveis; testar pares de tokens, não assumir conformidade. Atenção em amarelo pode exigir texto escuro de maior contraste. Sem dependência exclusiva de cor; teclado e alternativas ao arrastar.

**UX-24 [P1]** Kanban inspirado na referência enviada: colunas com cabeçalho, quantidade, cards concisos e ações contextuais; fundo cinza pedra, cards brancos, texto grafite; indicadores semânticos discretos em borda/ícone/status. Colunas de fluxo normal não recebem verde ou vermelho decorativo. Desktop com scroll horizontal e filtros fixos; celular com seleção de etapa, lista e ação explícita. O popover de atividades mostra tarefas, prazo, responsável e ação de agendar; sem revelar dados fora do escopo.

---
## 33. Extensões de dados, contratos e integrações
Manter as entidades e IDs canônicos da V2.1. Adicionar as entidades lógicas abaixo; nomes físicos/stack são propostas de engenharia. Cada entidade operacional tem organização/entidade responsável, escopo, timestamps, versão, ator e trilha auditável quando aplicável. Identidade clínica/contato protegida em domínios segregados.

| Entidade lógica | Vínculos e invariantes |
|---|---|
| Membership / Role / Permission / Scope | Usuário individual, escopo e vigência; autorização por ação/campo; revogação |
| Task / TaskEvent / Reminder / Rule | Responsável, registro de origem, ciclo, dedupe, prazo, evento de auditoria |
| OpticalPrescription / Measurement / OpticalSpec | Cliente autorizado, versão, fonte/revisor, OD/OE, OS; dados privados |
| Product / LensVariant / PriceVersion | SKU, fabricante e parâmetros; combinação, vigência e custo/preço |
| Channel / Point / Partner / AgreementVersion | Entidade responsável, modalidade, vigência, regras de acerto, centro de resultado |
| StockLocation / StockOwnership / StockMovement | Proprietário, custodiante, local, SKU, quantidade, origem/destino; ledger |
| ConsignmentBatch / Settlement / StockCount | Remessa, aceite, sell-out, devolução, acerto, divergência e saldo |
| SellOut / Sale / SaleItem / PaymentAllocation | Venda final versus venda própria, pedido/pares, pagamentos e dedupe |
| ReplenishmentOrder / Shipment / Receipt | Sugestão/aprovação, origem/destino, aceite parcial e ocorrência |
| Shift / OpeningClosing / AssetAssignment | Operador, ponto, caixa, estoque, terminal e ativos |
| Goal / PerformanceSnapshot | Período, regra, população, escopo e dados rastreáveis |
| FranchiseAgreement / RoyaltyAssessment | Futuro; entidade jurídica, versão de base, vigência, obrigação homologada |

**TEC-05 [P0]** Kanban é projeção de estados e eventos do domínio, não tabela de estado independente. Tarefa referencia registro canônico. Indicadores são consultas/reconciliações reproduzíveis; se materializados, registrar versão, corte e atualização. Movimentos físicos e financeiros têm chaves únicas e transações consistentes. Prever transações compensatórias para correção. No banco, políticas por escopo e testes de vazamento. Não confiar em ID fornecido pelo cliente para autorizar ação.

**TEC-06 [P0/P2]** Adaptadores de pagamentos/fiscal/laboratório existentes seguem validação V2.1. Para parceiros, começar com portal ou lançamento manual auditável; API, webhook ou importação somente quando parceiro disponibilizar contrato técnico e autenticação. Dedupe por evento externo, assinatura, retry, fila, reconciliação, tratamento de importação parcial. Não inventar endpoints. Regras de crédito/consignação e fiscal dependem de validação. Exportações e BI respeitam escopo, minimização e finalidade.

**TEC-07 [P0]** Produto proprietário: repositório, ambientes, domínio, credenciais, documentação, backups, acessos e contratos sob governança da Olhaí!. Registrar titularidade de código, dependências/licenças, permissões e procedimentos de saída de fornecedores. Não prometer exclusividade sobre componentes de terceiros. Não implementar marketplace de software, checkout de assinatura SaaS ou tenant comercial genérico.

---
## 34. Aceite V2.2, roadmap e homologações
Todos os AC01–AC46 permanecem válidos. Os novos cenários abaixo constituem requisitos de teste, não testes executados. Usar dados sintéticos e testes negativos em staging, com resultados e evidências registradas.

| ID | Cenário → resultado obrigatório |
|---|---|
| AC47 | Vendedor consulta extrato/DRE ou API de outra equipe → negado, inclusive exportação e busca |
| AC48 | Comercial abre ranking → vê faturamento autorizado, sem salário, margem, banco ou receita clínica |
| AC49 | Gerente muda filtro para praça não autorizada → nenhum dado extra |
| AC50 | Desligamento revoga sessões, redistribui tarefas e mantém auditoria |
| AC51 | Parceiro B2B/lab/franqueado tenta acessar outro ponto → negado em API, arquivos, IA e exportação |
| AC52 | Regra de atraso dispara duas vezes → uma tarefa ativa para o mesmo ciclo |
| AC53 | Tarefa vencida → escalona conforme SLA; concluir não confirma pagamento ou qualidade |
| AC54 | Arrastar OS de enviada direto para entregue → bloqueio e mensagem de próxima etapa |
| AC55 | Dois operadores alteram a mesma OS → uma transição válida, conflito explícito |
| AC56 | Recebimento parcial de lote → OS recebidas e faltantes identificadas; Kanban igual à lista |
| AC57 | Refação reprova par → bloqueia entrega, novo ciclo vinculado e custo sem nova venda |
| AC58 | OCR com eixo incerto → revisão obrigatória; receita original preservada; sem fabricação até conferência |
| AC59 | Catálogo incompatível ou preço fora da vigência → revisão/bloqueio conforme regra; histórico preservado |
| AC60 | Solar pronto vendido → baixa de estoque e pagamento; nenhuma OS de laboratório indevida |
| AC61 | Remessa consignada de 50 → muda custódia, não gera venda automática |
| AC62 | 32 vendas em lote de 50 → saldo 18, giro 64%, acerto coerente; reenvio não duplica |
| AC63 | Venda atacadista seguida de sell-out informado → não duplica receita da Olhaí! |
| AC64 | Inventário conta 16 em vez de 18 → divergência de 2, sem ajuste silencioso |
| AC65 | Reposição parcial e item em trânsito → sugestão considera entradas, aceite só do recebido |
| AC66 | Carrinho fecha com caixa divergente → ocorrência, sem ocultar diferença |
| AC67 | Rede cai durante venda no quiosque → fila e conflito controlados, sem falso pagamento |
| AC68 | Revendedor encerra parceria → bloqueia novas operações, acerto e devolução rastreáveis |
| AC69 | Franquia futura acessa outra entidade → negado; matriz somente conforme autorização |
| AC70 | Venda cancelada após ranking → métrica ajustada pela regra sem apagar histórico |
| AC71 | 315 pedidos de R$700 → R$220.500; soma das praças coincide; pagamentos da coorte conciliáveis |
| AC72 | Indicador de refação diminui → semântica positiva; alertas não dependem apenas de cor |
| AC73 | Tema claro/escuro e zoom/teclado → contraste e navegação aprovados, sem clipping; alternativa ao drag |
| AC74 | Documento fiscal/remessa não homologado → bloqueio ou contingência legal aprovada; não simular emissão |
| AC75 | IA tenta ler margem fora do escopo ou executar estorno via tarefa → nega e registra |
| AC76 | Entidade jurídica, ponto e estoque de terceiro → relatório distingue sell-out, receita própria e custódia |

### Roadmap consolidado (prioridades propostas)
| Prioridade | Escopo e gate de saída |
|---|---|
| P0 — Fundação / piloto | Inspecionar repo; identidade e RBAC; dados de canais/entidades; CRM/agenda, venda/OS/QR, ficha óptica mínima, pagamento/estoque, lotes, Kanban laboratório, qualidade, entrega, fiscal aplicável, exceções e dashboard óptico. Testar AC críticos e operação manual/offline antes de ativar dinheiro real. |
| P1 — Eficiência | Workspace completo, tarefas/recorrência, Kanbans adicionais, performance, demonstrador de lentes, portal de rastreio, garantias, IA, relatórios e melhorias conforme piloto. |
| P2 — Distribuição | B2B, consignação, revendedores, carrinhos/quiosques, abastecimento, inventário e acertos. Homologar uma modalidade/ponto piloto por vez; testar contrato, emissão fiscal, estoque, pagamentos e conciliação. |
| P3 — Franquias | Ativar somente após decisão societária, contrato e validação jurídica/fiscal. Gestão de unidade/território, royalties, fundo de marketing e visão consolidada autorizada. |

A fundação P0 deve antecipar IDs, propriedade/custódia, entidades jurídicas, pontos e permissões futuras, sem construir todos os módulos simultaneamente. O roteiro de fatias técnicas da seção 24 permanece válido. Não antecipar integrações sem documentação ou substituir processos manuais testados antes da homologação.

### Decisões adicionais pendentes
| ID | Decisão / responsável sugerido |
|---|---|
| H16 | Escopo de visibilidade do ranking/faturamento por equipe, papel e entidade; direção/comercial |
| H17 | Matriz detalhada de alçadas, dados clínicos e MFA; direção/segurança/jurídico |
| H18 | Ficha óptica, medidas, checklist, catálogo e instrumentos; profissional habilitado/laboratórios |
| H19 | SLA das tarefas, delegação, horários, recorrência e regras de gamificação; gestores/RH |
| H20 | Modalidade por parceiro, preço, comissão, limite de exposição, perdas, acerto e documentação fiscal; comercial/FIN/jurídico |
| H21 | Ponto de ativação, licença, pagamento, operador, caixa e conectividade; operação/jurídico |
| H22 | Política de reposição, estoque mínimo e frequência de inventário; operação |
| H23 | Franquia: território, contrato, royalties, dados e entidade jurídica; sócios/jurídico/contador |
| H24 | Tokens escuros finais, contraste, aplicação de marca e protótipos por cargo; Edu/design |

### Registro de revisão e precedência
- [D] Uso proprietário e interno, sem revenda SaaS; canais futuros e transparência comercial aprovada. Origem: conversa de 12/12/2026.
- [D] Login por cargo, área de tarefas, Kanban laboratório e canais de distribuição. Origem: mesma revisão. Detalhes de implementação [P].
- [D] Paleta clara neutra com verde/vermelho/amarelo semânticos. Códigos hexadecimais estruturais adotados da proposta aprovada; contraste e tema escuro ainda a homologar.
- [P] Requisitos ópticos adicionais inspirados pelo benchmark da conversa anterior (Otikka, Otikos, Optimize, Grupo Acert, Clearix, Eyeplex, ZF System, OptiZapp); capacidades, integrações e contratos não testados. Validar antes de adotar.
- [P] Referência visual Kanban IMG_0591.jpeg: composição em colunas, cartões, indicadores e atividades contextuais; não é UI final nem fonte de dados.
- Anexos A–D preservam a história da V2.1, inclusive sugestões antigas. Em conflito, aplicar o corpo V2.2. Não interpretar menções históricas a comercialização SaaS, cores anteriores ou outras hipóteses como decisões vigentes.

**Handoff atualizado para Codex:** leia capítulos 01–34 antes de propor alterações. Produza diagnóstico, matriz de requisitos e rastreabilidade de testes, mapa de permissões, ERD e fatias priorizadas. Preserve as decisões anteriores não substituídas. Use seeds sintéticos ópticos; diferencie pronto/produção, sell-out/receita própria, saldo/recebimento, custódia/propriedade, status financeiro/qualidade. Não declare implementação ou integração validada sem execução e evidência. Não adicionar funcionalidades de comercialização do software. Registre decisões em aberto e não altere regras críticas sem aprovação.

---

# Histórico preservado — anexos da V2.1

Conteúdo histórico, sem força de decisão sobre o corpo vigente V2.2.

# ANEXO D — Registro da revisão de 8 de dezembro de 2026

A matriz localiza as passagens principais de cada regra no corpo da V2.1. O adendo original é reproduzido em seguida como evidência histórica da revisão. Algumas expressões intermediárias do adendo, como a passagem para BDR, foram precisadas no corpo pela decisão de iniciar com ElevenLabs e manter ligação manual. A agenda é por turno. O retorno pode seguir diretamente ao evento de retirada; o QG recebe de volta itens não retirados para redistribuição ou envio postal.

| Registro | Assunto | Capítulos | Páginas no PDF | Conferência |
|---|---|---|---|---|
| 01 | OS digital, foto e romaneio | 07, 11, 12, 13 | 11, 15 | AC38/39/45 |
| 02 | Lembrete de retirada e atraso | 12 | 15 | AC40 |
| 03 | Cliente ausente e Correios | 12 | 16 | AC40 |
| 04 | Evolução por configuração | 17, 20 | 20 | AC43 |
| 05 | Acesso e conferência da OS | 11, 18 | 14, 15 | AC39 |
| 06 | Vínculo físico por par | 07, 11 | 11 | AC45 |
| 07 | Entrada opcional, saldo e comprovante | 07, 08, 09 | 10, 12 | AC41 |
| 08 | Comissão semanal | 09, 14 | 17 | AC42 |
| 09 | Fechamento do gerente | 04, 09, 13 | 13 | AC42/43 |
| 10 | Estoque por evento | 10, 13 | 14 | AC38/42 |
| 11 | Compras e recebimento | 10 | 14 | AC46 |
| 12 | Testes do piloto | 23 | 30 | AC37–46 |
| 13 | Lançamento manual e contingência | 04, 09, 20 | 13, 23 | AC43 |
| 14 | Perfis e acesso | 18, 19 | 21 | AC44 |
| 15 | Checklist externo | 04, 13, 21 | 17 | Revisão de escopo |
| 16 | Agenda por turno e check-in | 05, 06, 21 | 9, 10 | AC38 |
| 17 | Identidade desde o primeiro lead | 06, 07, 19 | 23 | AC37/38/43 |
| 18 | Mapa de funcionalidades | 02, 15, 16, 21, 26 | 18, 27 | Matriz de telas |
| R | Voz, campanha, malote e regras da conversa | 04, 06, 11, 12 | 9, 14, 16 | AC37/39/40 |

## Adendo original da revisão

Registro iniciado em 8 de dezembro de 2026. Revisão em andamento. Cada mudança abaixo tem um identificador para conferência quando o conteúdo for incorporado ao próximo PDF.

### Ajuste 01 — OS digital, foto da armação e romaneio por evento

**Premissas da conversa.** A operação pode ter até cinco eventos no mesmo dia. Santos, Guarujá e Praia Grande na mesma quarta-feira são o exemplo discutido. A cidade deve aparecer em local próprio na ordem de serviço, com identificação legível.

**Regra para incorporar.** Ao fechar a venda, o vendedor abre a OS do cliente e fotografa a armação pelo celular. O Olhaí! OS salva a foto no item da venda, vincula esse item à OS e gera o QR digital da ordem. O sistema relaciona a foto aos dados da OS ativa, incluindo venda, armação selecionada, cidade e evento de origem e evento e local de retirada. O QR aparece na tela e contém apenas um identificador. O cliente pode receber uma cópia digital da OS se precisar. O laboratório autorizado abre a OS pelo romaneio digital e consulta a foto vinculada à armação. O QG registra no romaneio quais OS seguem em cada volume e a cidade, a data e o código do evento de destino. O fluxo usa registros digitais, sem papel ou adesivos.

**Conferência.** Ao salvar a foto da armação na OS do João, ela aparece nessa mesma ordem no evento e no laboratório. Quando o cliente solicitar uma cópia, ela pode ser enviada digitalmente. Com Santos, Guarujá e Praia Grande operando no mesmo dia, o aceite do volume deve conferir seu destino com o evento em operação. Se houver armações visualmente idênticas no mesmo lote, a foto pode ser insuficiente para distinguir cada par. Validar esse cenário no piloto antes de despachar pares que a equipe não consiga individualizar.

**Capítulos a revisar.** Venda e OS, laboratório e lotes, expedição e retirada, eventos.

### Ajuste 02 — Lembrete de retirada e atraso

**Premissa da conversa.** Na véspera da retirada, Júlia envia o template pelo WhatsApp com o endereço do evento de retirada.

**Regra para incorporar.** O lembrete só é liberado quando o óculos passa na conferência de qualidade e o ponto de retirada confirma o recebimento do item. A mensagem usa os dados da retirada agendada na OS. Se o item atrasar e comprometer a retirada, o sistema gera uma pendência para Júlia avisar o cliente e combinar nova data.

**Conferência.** Um item aprovado que ainda não chegou ao ponto de retirada fica fora do lembrete. Uma retirada reagendada usa a data e o endereço atualizados.

**Capítulos a revisar.** Expedição e retirada, WhatsApp e notificações.

### Ajuste 03 — Cliente ausente, retorno ao QG e envio pelos Correios

**Premissas da conversa.** O cliente paga o frete quando escolhe receber pelos Correios após perder a retirada. O evento pode encerrar às 18h, depois do horário de atendimento da agência. A postagem parte do QG após o retorno e a conferência dos itens.

**Regra para incorporar.** Registrar a ausência e a transferência ao QG na OS. Após conferir o retorno, o QG pode encaminhar o item para nova retirada ou preparar o envio a pedido do cliente. Para envio pelos Correios, registrar a aprovação do valor e manter a OS em “Aguardando frete” até a confirmação do pagamento. Após a postagem, registrar o código de rastreio, mudar o status para “Enviado” e enviar o rastreio ao cliente.

**Conferência.** Um item não retirado continua localizável até o aceite no QG. A confirmação do frete libera a postagem. A baixa como “Enviado” exige a postagem e o rastreio.

**Capítulos a revisar.** Expedição, retirada e pós-venda, eventos, financeiro e notificações.

### Ajuste 04 — Evolução do SaaS após os primeiros eventos

**Premissa da conversa.** Começar com o fluxo básico de pós-venda e ajustar o SaaS conforme a equipe observe a operação dos primeiros eventos.

**Regra para incorporar.** Prever no painel configurações para a janela de despacho do QG e os pontos de retirada. Desde o primeiro evento, manter em cada OS um código único, a cidade da venda, o destino de retirada e o histórico de movimentações. Preservar os vínculos e o histórico das OS existentes ao acrescentar funcionalidades.

**Possíveis evoluções.** Cotação automática de frete e consulta automática de rastreio pelos Correios podem entrar em versões posteriores, conforme as necessidades do piloto e os recursos de integração da plataforma.

**Conferência.** Alterar uma configuração de retirada para as próximas operações deve preservar o histórico das retiradas já realizadas. Uma funcionalidade nova deve poder aproveitar as OS existentes.

**Capítulos a revisar.** Venda e OS, expedição e retirada, configurações e integrações.

### Ajuste 05 — Acesso do laboratório, do pós-venda e do cliente

**Regra para incorporar.** Os três acompanham a mesma OS digital com permissões próprias. O laboratório tem acesso restrito à área de laboratórios e às OS atribuídas a ele. Consulta a foto e as informações da armação necessárias ao serviço. A equipe de pós-venda acompanha as OS sob sua responsabilidade, confere os retornos e coordena retirada, envio e comunicação. O cliente consulta somente seu pedido e pode receber sua cópia digital da OS se precisar. A forma de acesso do cliente e os status exibidos ainda devem ser definidos.

**Despacho e recebimento.** Ao preparar a devolução, o laboratório abre o romaneio digital, confere as peças uma a uma com as respectivas OS e marca cada item efetivamente despachado. O histórico registra responsável, data e hora. Os itens que ficaram no laboratório mantêm sua situação anterior. Na chegada ao QG, o pós-venda confere os itens um a um e confirma o recebimento de cada um, registrando divergências na OS correspondente. O despacho do laboratório e o aceite no QG são movimentações distintas.

**Acompanhamento.** Mostrar no topo da OS a etapa atual, onde está o óculos segundo o último registro, destino do despacho quando aplicável, previsão atualizada de ficar pronto e o próximo passo. Exibir a última atualização para situar o usuário. Na lista de conferência, destacar os itens faltantes e permitir a baixa individual. O laboratório tem ação direta para marcar o despacho. O pós-venda confirma o recebimento e depois a entrega. O cliente vê apenas um resumo do próprio pedido e a previsão ou instrução de retirada quando disponível.

**Conferência.** Se três peças eram esperadas e o laboratório despachou duas, apenas as duas mudam para “Despachado”. Se o QG recebeu somente uma, a conferência registra essa peça como recebida e identifica qual ainda falta entre as despachadas. Um laboratório só consegue consultar suas OS atribuídas e um cliente só consegue acessar seu próprio pedido.

**Capítulos a revisar.** Laboratório e lotes, expedição e pós-venda, permissões e acompanhamento pelo cliente.

### Ajuste 06 — Vínculo físico da armação com a OS

**Premissa para testar.** Usar um saquinho ou estojo reutilizável com número permanente para cada par. A OS mantém o QR digital e a foto da armação. Na venda, o vendedor fotografa a peça e vincula o número da embalagem ao item da OS. A opção de fotografar e importar uma ficha preenchida à mão fica para avaliação. Se for adotada, o vendedor confere os dados lidos antes de salvar a OS. A foto da ficha e a foto da armação ocupam campos próprios.

**Conferência no laboratório.** Buscar o número da embalagem e conferir a OS com a foto, o modelo e a cor. Durante o trabalho, manter a peça junto da embalagem identificada e devolvê-la à mesma embalagem. Quando uma venda incluir dois pares, gerar uma OS por par e vincular uma embalagem a cada OS. As duas OS compartilham a venda original, onde ficam os pagamentos. O sistema deve impedir que a mesma embalagem esteja vinculada a dois itens ativos ao mesmo tempo.

**Teste do piloto.** Medir se a equipe consegue vincular e conferir o item com poucos passos, inclusive com armações visualmente idênticas e vários eventos simultâneos. O formato da embalagem e a operação definitiva ficam para depois do teste.

**Capítulos a revisar.** Venda e ordem de serviço, laboratório e lotes, expedição e pós-venda.

### Ajuste 07 — Entrada no ato e saldo na entrega

**Regra para incorporar.** Cada venda tem um valor total e pode receber pagamentos em momentos e meios diferentes. Os pagamentos ficam na venda original e podem ser consultados a partir das OS vinculadas. As modalidades previstas no evento são Pix, dinheiro, cartão e boleto. O vendedor pode registrar uma entrada e deixar o saldo a receber com cobrança na entrega, sem exigir a emissão de boleto nesse caso. Cada pagamento confirmado fica vinculado à venda e registra valor, meio, data e responsável. O pagamento no ato entra no caixa ou na conciliação do evento conforme o meio utilizado. Para cartão, o pagamento confirmado na venda e o repasse da adquirente são registrados em etapas distintas.

**Acompanhamento.** Exibir valor vendido, valor pago pelo cliente e saldo em aberto. Mostrar a previsão de cobrança na entrega na mesma OS. A equipe de pós-venda consulta e registra o pagamento do saldo no momento da entrega. O financeiro concilia cada pagamento com o registro correspondente, preservando a venda original e evitando duplicidade no total vendido. A entrada é opcional, sem valor mínimo fixo no sistema. Registrar o acordo de cada venda, inclusive quando o cliente não paga no ato ou escolhe pagar 100% no boleto.

**Cartão pago na entrega.** Na OS, a equipe seleciona o meio de pagamento, informa o valor e, para crédito, a quantidade de parcelas. Após conferir a aprovação na maquininha, anexa a foto da via da Olhaí! ou o comprovante digital. O comprovante fica vinculado àquele pagamento da OS. Ao salvar, a tela confirma o registro e atualiza o saldo. Guardar o identificador da transação quando disponível, como StoneID/NSU no caso da Stone.

**Conciliação da maquininha.** Usar o identificador da transação para comparar com a adquirente quando ele estiver disponível na integração ou no arquivo exportado. Data, valor, parcelas, terminal, evento e cidade ajudam na conferência. Quando houver duas cobranças semelhantes ou a referência não for encontrada, encaminhar a ocorrência para conferência, mantendo distinta a confirmação na operação e a conciliação financeira. O comprovante manual permanece no fluxo até que a integração escolhida seja validada com transações reais da operação.

**Conferência.** Na venda de R$ 700 do João, com R$ 200 pagos no ato, ficam R$ 700 vendidos, R$ 200 pagos pelo cliente e R$ 500 a receber na entrega. Se os R$ 500 forem pagos na retirada, registrar o segundo pagamento na venda existente e zerar o saldo. Se o cliente adiar a retirada, o saldo continua em aberto até a confirmação do pagamento.

**Capítulos a revisar.** Venda rápida, pagamentos, contas a receber, conciliação, retirada e entrega.

### Ajuste 08 — Fechamento semanal e pagamento da equipe

**Premissa da conversa.** A equipe recebe por semana. O período discutido vai de quarta-feira a domingo, incluindo sábado. No domingo, fechar o balanço e separar os valores da equipe. Prever o pagamento para domingo à noite ou segunda-feira, conforme a rotina que a operação definir.

**Fechamento.** Consolidar os eventos pelo código de cada evento e pela cidade, inclusive eventos simultâneos. Mostrar o total vendido, o que o cliente já pagou, o caixa efetivamente disponível e o que segue a receber, incluindo saldos na entrega e repasses de cartão pendentes. O fechamento deve permitir conferir os totais de cada evento e os pagamentos atribuídos à semana.

**Comissão sobre valores pagos.** Aplicar ao valor efetivamente pago e confirmado o percentual definido pela faixa de meta do vendedor. As taxas de 1,5%, 2% e 3% foram exemplos. A base exclui parcelas ou saldos em aberto, inclusive boletos emitidos e ainda não pagos. Identificar o vendedor pela venda original mesmo quando o pós-venda registra a cobrança. Na conferência semanal, mostrar por vendedor os pagamentos elegíveis, a faixa de meta aplicada, a base e o valor da comissão. Cada pagamento pode compor a base uma única vez.

**Pagamento da equipe.** Mostrar por pessoa o valor devido, o valor a reservar e a origem por dia e evento. Após a conferência, registrar a previsão de pagamento. Dar baixa quando o pagamento ocorrer, com data e referência. Ficam a definir as faixas de meta e o tratamento de repasses de cartão ainda pendentes. Como proposta para saldos recebidos depois, incluir o pagamento na semana em que for confirmado, com vínculo à venda original. Falta decidir qual faixa aplicar nesses pagamentos posteriores.

**Conferência.** Na venda de R$ 700 do João, com R$ 200 pagos no ato, uma comissão de 2% gera R$ 4 na semana. Os R$ 500 pendentes ficam fora dessa base. O fechamento inclui todos os eventos de quarta a domingo, sem duplicar evento, pagamento ou comissão, e indica o valor devido e a situação por pessoa.

**Capítulos a revisar.** Eventos, financeiro, contas a pagar, caixa, equipe e comissões.

### Ajuste 09 — Fechamento diário de caixa e armações por evento

**Responsável e rotina.** O gerente de cada equipe itinerante fecha os eventos sob sua responsabilidade no fim do dia, identificados por equipe, cidade, data e código do evento. Lu responde pelos eventos da equipe dele. Outras equipes têm seus próprios gerentes, como Maria ou Joaquina no exemplo da conversa, inclusive quando atuam na mesma cidade. Na fase manual, o gerente envia o balanço do evento pelo WhatsApp e o pós-venda registra as baixas e os dados no Olhaí! OS. Quando a operação estiver adaptada, o gerente pode passar a registrar o fechamento diretamente no sistema. A conferência física e a comparação com as fontes de pagamento continuam em qualquer uma das rotinas.

**Caixa.** Contar o dinheiro em espécie e comparar com o caixa esperado a partir do saldo inicial, dos pagamentos em dinheiro e das retiradas ou despesas registradas. Conferir Pix pelo crédito confirmado e cartões pelos comprovantes ou relatórios de transações aprovadas da maquininha. Conferir por meio de pagamento para identificar valores lançados no meio errado. Se houver diferença, registrar valor, evento, motivo quando conhecido e responsável pela revisão. O balanço diário alimenta o fechamento semanal.

**Armações.** Conferir a quantidade inicial, as entradas e as saídas registradas, e contar o que ficou fisicamente no evento. Ligar cada armação vendida à OS do respectivo par. Registrar separadamente as peças encaminhadas ao laboratório, devolvidas ao QG ou transferidas, conforme seu destino e sem contar a mesma saída duas vezes. Se faltar peça ou houver sobra, destacar a diferença no fechamento e atribuir a conferência.

**Conferência.** Com dois eventos no mesmo dia, cada caixa e cada estoque fecham separadamente. Uma venda registrada em dinheiro deve conciliar com a contagem e as movimentações de caixa. Uma armação faltante deve gerar pendência no evento em que foi constatada.

**Capítulos a revisar.** Caixa e conciliação, eventos, estoque, laboratório, fechamento semanal e ocorrências.

### Ajuste 10 — Estoque e reposição por evento

**Regra para incorporar.** Acompanhar as armações por modelo, cor, local, equipe responsável e evento. O estoque mostra o que está no QG, em trânsito, nos eventos e o destino das peças que saíram do estoque disponível. O QG separa o lote pelo código do evento, registra quem despachou e para qual equipe. Enquanto o lote estiver a caminho, as peças aparecem em trânsito. O gerente do evento responde pela conferência antes da abertura e pelo registro das quantidades recebidas. Só as peças efetivamente recebidas passam a compor o estoque disponível do evento. Qualquer diferença fica vinculada à transferência para conferência.

**Venda e reposição.** Ao fechar a venda, baixar cada armação do estoque do evento e vinculá-la à OS do par. Se um modelo se esgotar, o gerente daquela equipe consulta a disponibilidade para reposição junto ao QG. A reposição ou transferência registra origem, destino, modelo, quantidade e os responsáveis pela saída e pelo aceite. Itens vendidos ou já comprometidos ficam fora do estoque disponível para transferência. A mesma movimentação é confirmada pela equipe de destino.

**Devolução e fechamento.** No fim do evento, comparar o saldo esperado com a contagem física conforme o Ajuste 09. Registrar a saída das sobras e confirmar sua chegada ao QG ou ao próximo evento antes de voltarem a ficar disponíveis no destino. Os limites sugeridos de reposição por modelo ficam para decisão após observar a demanda do piloto.

**Conferência.** Se o QG enviar 30 armações para um evento e a equipe receber 28, o estoque do evento libera 28 peças e a transferência mostra duas pendências. Dois eventos no mesmo dia, inclusive na mesma cidade, mantêm estoques e responsáveis independentes. Perdas, avarias ou extravios são registrados com quantidade, local, evento e responsável pela conferência. O ajuste de estoque preserva a divergência no histórico.

**Capítulos a revisar.** Estoque, transferências, eventos, venda e fechamento diário.

### Ajuste 11 — Recebimento de compras no QG

**Fluxo proposto.** O QG abre o pedido de compra do fornecedor e confere o que chegou por modelo e cor. Na mesma tela, vê a quantidade pedida, informa a quantidade aceita nesta entrega e marca as divergências ou avarias. A nota ou o documento do fornecedor pode ser anexado ao pedido para consulta. O histórico mostra o nome de quem registrou a compra, quem recebeu e quem conferiu, com data e hora de cada ação. Quando a mesma pessoa realiza mais de uma etapa, seu nome aparece nas etapas correspondentes. Ao confirmar o recebimento, apenas as peças aceitas entram no estoque do QG.

**Entregas parciais e divergências.** O saldo que ainda falta permanece no pedido original. Peças avariadas ou de modelo incorreto ficam registradas como ocorrência vinculada à entrega e fora do estoque disponível enquanto o QG resolve com o fornecedor. O financeiro consegue consultar o pedido, a nota e as quantidades aceitas. Cada recebimento é contabilizado uma vez, inclusive se a confirmação precisar ser reenviada.

**Conferência.** Se um pedido de 1.000 armações chegar em duas entregas, com 980 e depois 20 peças aceitas, o estoque recebe cada quantidade na data de confirmação e o pedido termina com 1.000 peças aceitas. Um reenvio da primeira confirmação deixa o total recebido inalterado.

**Capítulos a revisar.** Compras, fornecedores, estoque do QG e financeiro.

### Ajuste 12 — Gargalos a validar no piloto

Estes testes partem do blueprint e dos fluxos revisados. As situações abaixo ainda precisam ser verificadas com as equipes em campo.

| Ponto da operação | O que simular | Resultado esperado |
| --- | --- | --- |
| Agenda e chegada ao evento | Duas equipes em paralelo, com encaixes, faltas e clientes chegando no mesmo horário. | Recepção identifica evento e turno certos. O gerente vê a fila e a capacidade disponível. |
| Venda, internet e pagamentos | Cair a conexão no meio de uma venda com pagamento misto e repetir a confirmação quando o sinal voltar. | O vendedor sabe o que ficou pendente. A venda e seus pagamentos são recuperados sem cobrança ou OS duplicada. |
| Estoque e laboratório | Duas armações iguais em OS diferentes e retorno parcial do laboratório. | Cada peça conserva seu vínculo com a OS. O sistema identifica a peça que não voltou e o responsável pela próxima conferência. |
| Caixa e comissão | Dois pagamentos de mesmo valor no mesmo evento, um saldo a receber e um repasse de cartão pendente. | O financeiro consegue distinguir as transações pela referência ou encaminhar para conferência. A comissão usa somente a base elegível, uma vez por pagamento. |
| Acompanhamento e entrega | Uma OS atrasa e o evento de retirada termina antes de a peça chegar. | A pendência mostra responsável e próximo passo. Júlia tem os dados certos para tratar o atraso. O cliente vê somente a situação do próprio pedido. |

**Teste sugerido para uma etapa posterior.** Simular dois eventos simultâneos quando fizer sentido avançar da operação manual, incluindo abertura, venda no celular, passagem para o laboratório e fechamento do caixa. Medir o tempo de venda e observar as etapas em que a equipe precisa repetir lançamentos, pedir ajuda ou consultar outra fonte.

### Ajuste 13 — Lançamentos manuais pelo pós-venda na fase inicial

Cada gerente itinerante, inclusive Lu na própria equipe, confere estoque e pagamentos e fecha o evento em campo. Envia ao pós-venda o balanço e os comprovantes pertinentes, identificando a equipe, a data e o evento. O pós-venda usa o computador nos intervalos do atendimento para lançar no sistema os registros manuais, dar as baixas correspondentes e juntar comprovantes à venda, à OS ou ao fechamento de origem. O histórico identifica o gerente que conferiu em campo e a pessoa do pós-venda que lançou. Se faltar alguma informação ou houver divergência, o registro fica pendente para conferência com o gerente do evento.

**Quando cair a internet.** A equipe mantém o registro manual com a referência da venda ou da OS, a data do evento, o valor e os comprovantes disponíveis. O responsável autorizado pode lançar ao fim do dia, quando voltar a ter Wi-Fi, inclusive em casa. O sistema registra separadamente a data do evento e a data, hora e autoria do lançamento. Antes de registrar novamente, conferir se a referência já existe. Uma cobrança de resultado incerto fica pendente de conferência até verificar Pix, maquininha ou outro comprovante.

### Ajuste 14 — Hierarquia e acesso no Olhaí! OS

| Perfil | Acesso previsto |
| --- | --- |
| CEO | Consulta ao faturamento e aos relatórios financeiros consolidados. |
| Diretor de Vendas autorizado | Consulta aos indicadores comerciais e ao faturamento no escopo delegado pelo CEO. Lu pode receber esse perfil se assumir a função. |
| Gerente de equipe itinerante | Consulta e conferência dos eventos, das vendas e do estoque da própria equipe necessários ao fechamento. |
| Pós-venda | Lançamentos e comprovantes nos registros operacionais que precisa tratar. Ao atuar na recepção, consulta a agenda do próprio evento e marca a chegada. Consulta aos valores individuais necessários à baixa ou ao atendimento do cliente. Relatórios de faturamento, margem e comissão ficam fora do perfil. |

As permissões são atribuídas pelo cargo e pelo escopo de trabalho. O bloqueio de relatórios restritos também se aplica quando a pessoa tenta abrir diretamente uma página ou exportar dados.

### Ajuste 15 — Checklist de abertura em bloco de notas

O gerente de cada equipe usa uma nota simples para a conferência antes de abrir o evento. Pode duplicar um modelo com cidade e data do evento, equipe do dia, agenda e itens de operação a conferir, como armações, maquininha e material de atendimento. O checklist fica fora do escopo inicial do aplicativo. O Olhaí! OS mantém o cadastro do evento e os registros operacionais já definidos, como equipe responsável, agenda, estoque, vendas e fechamento.

**Capítulo a revisar.** Eventos e abertura do dia. Na consolidação do blueprint, tratar o checklist de abertura como rotina externa do gerente.

### Ajuste 16 — Recepção, fila e cruzamento do agendamento com a venda

**Antes do evento.** A Júlia consulta a mesma agenda que a equipe usará na recepção. A agenda mostra evento, cidade, data e vagas disponíveis por turno, manhã ou tarde. A Júlia vincula o cliente já cadastrado, seleciona o turno com vaga e registra o agendamento e a confirmação conforme o retorno do cliente. Cada agendamento tem um número de referência ligado à ficha e ao telefone. A reserva ocupa uma vaga no turno. O agendamento por turno dispensa horários individuais. Reagendamentos atualizam as listas e as vagas dos turnos envolvidos na mesma agenda da recepção.

**Fluxo no evento.** O pós-venda também faz a recepção e vê a agenda do evento em que atua. A equipe localiza o agendamento pelo nome, telefone ou número de referência já registrado. Ao tocar em “Chegou”, a recepção coloca o cliente na fila do evento. A equipe acompanha quem está aguardando. A tela dispensa digitação e conferência de horário individual. Ao iniciar o atendimento, atualiza a mesma ficha. Se houver venda, abre o registro por essa ficha ou vincula a venda ao atendimento correspondente. O sistema relaciona o cadastro, o agendamento, a confirmação, o comparecimento e a venda sem exigir novo cadastro.

**Encaixe e eventos simultâneos.** Quem chega sem agendamento entra como encaixe, conforme capacidade autorizada. Se houver agendamento em outro evento, a recepção recebe um aviso e a equipe autorizada confirma o reagendamento antes de dar entrada no evento correto. Duplicar o toque em “Chegou” mantém um único comparecimento. No fluxo manual, a recepção anota a presença na lista do turno e o pós-venda registra depois, com a referência do agendamento.

**Indicadores.** Por evento e turno, mostrar quantos foram agendados, confirmados, compareceram, foram atendidos e compraram. Comparar “confirmados que compareceram” com o total confirmado. Identificar encaixes separadamente para o cálculo. Um atendimento com compra de dois pares é um cliente convertido, com a venda e as duas OS vinculadas.

**Capítulos a revisar.** CRM, agenda e confirmações, eventos, venda e indicadores.

### Ajuste 17 — Identificação única e vínculo entre módulos

**Premissa transversal.** O Olhaí! OS gera identificadores próprios na origem e usa esses vínculos em todos os módulos. Cada cliente tem um único cadastro dentro da operação, reutilizado em agendamentos, atendimentos e vendas futuras. Cada evento, agendamento, venda e OS tem sua própria referência. O código interno do cliente é o identificador do cadastro. Os campos pessoais seguem as necessidades de cada fluxo.

| Registro | Vínculo operacional |
| --- | --- |
| Lead | Na primeira entrada, registrar origem e dados disponíveis e associar o lead ao cadastro do cliente. Se o contato já existir, reutilizar a ficha após confirmar a identificação quando houver dúvida. |
| Cliente | Reúne agendamentos, atendimentos, vendas e pós-venda. O mesmo cliente pode voltar em eventos diferentes. |
| Agendamento e chegada | Identificam o cliente e o evento correspondente. A venda pode ser aberta pela ficha desse atendimento. |
| Venda | Identifica o cliente, o evento e o vendedor. Reúne os pagamentos e as OS dos pares vendidos. |
| OS | Uma por par. Mantém o mesmo código e QR digital da origem, com a foto da armação e o histórico de laboratório, retirada e pós-venda. |
| Pagamento e conciliação | Cada pagamento referencia a venda original. Quando existir, a referência da transação externa permite conferir a cobrança. A comissão parte desses pagamentos e do vendedor da venda. |
| Estoque | Compras e transferências mantêm seus registros de origem. A peça vendida se vincula à OS e ao estoque do evento onde saiu. |

**Conferência.** Se João comprar dois pares em Santos, o sistema mantém um cadastro do cliente, uma venda e duas OS. Se ele voltar em Guarujá, usa o cadastro existente para uma nova venda. Em reenvios ou registros que permanecem pendentes por falta de internet, conferir e reutilizar a referência registrada na origem para evitar duplicidade.

**Capítulos a revisar.** Arquitetura e modelo de dados, CRM, eventos, vendas, estoque, financeiro, laboratório e pós-venda.

### Ajuste 18 — Mapa de funcionalidades para o aplicativo

Referências de escopo: Blueprint Master V2.0, capítulos 02, 21 e 24, mapa inicial da operação v1 e ajustes desta revisão. As telas e ações abaixo descrevem o escopo funcional. A implementação existente e a disponibilidade das integrações dependem de verificação na plataforma.

| Área | Telas ou ações do aplicativo | Pontos que ainda precisam de especificação ou validação |
| --- | --- | --- |
| Comercial | Caixa de leads e conversas, ficha do cliente, qualificação, agenda, confirmação, check-in, fila e venda rápida. | Fechar a entrada e a revisão de duplicados, a passagem da Júlia ou IA para o BDR, as ações e estados de cada etapa e o canal de integração. |
| Venda e OS | Na venda, selecionar cliente e armação, incluir foto, lançar a condição de pagamento e gerar a OS digital com QR, uma por par. | Validar os campos por lente e armação, preços, descontos e ações de exceção. Projetar a tela de poucos passos e o lançamento posterior em contingência. |
| Operação e compras | Estoque por evento, pedido e recebimento de compras, transferência, romaneio, painel do laboratório, despacho e conferência de retorno. | Testar a identificação física no piloto, decidir as informações técnicas da OS e detalhar a tela do laboratório com acesso às OS atribuídas. |
| Pós-venda | Fila de retiradas, ficha da OS e rastreio, cobrança do saldo, comprovante, entrega e ocorrência. | Definir o acesso do cliente, a próxima retirada quando a equipe já saiu da cidade, o tratamento de frete e quem assume os casos pendentes. |
| Financeiro | Pagamento misto, contas a receber e a pagar, comprovante, caixa, conciliação e despesas, com ligação às vendas e compras. | Validar a conciliação da adquirente, o fluxo de despesas e documentos, o fiscal e as permissões de aprovação. |
| Eventos | Calendário, cadastro de equipe e evento, agenda e fechamento por evento. | Definir os dados do evento e a exibição das pendências para o gerente. O checklist de abertura é rotina externa. |
| Pessoas | Equipes e escalas, metas, extrato de comissão e fechamento semanal. | Definir faixas, tratamento dos pagamentos posteriores e repasses pendentes e a data efetiva do pagamento. |
| Visão geral e controladoria | Painel por cargo, filtros por evento ou cidade, indicadores e fila de divergências com responsável e histórico. | Definir os indicadores da tela inicial, a origem dos números, o que cada cargo enxerga e as ações de resolução. |
| Configurações e acessos | Usuários, cargos, equipe, catálogo, preços e integrações. | Completar a matriz de permissões por perfil, equipe e tipo de ação, inclusive consulta direta e exportação. |
| Inteligência e documentos | Assistente, leitura de fotos e documentos, rascunhos, atas, alertas e histórico, conforme permissões. | Escolher as primeiras ações da IA e definir onde a equipe precisa conferir a extração ou aprovar uma ação antes da execução. |

**Primeiro ponto a detalhar.** A tela de Leads e Confirmações. O CRM recebe o contato, exibe o evento e a origem, relaciona à ficha do cliente e oferece as ações “Qualificar”, “Agendar” e “Confirmar”. O próximo passo deve aparecer na ficha. A origem do lead, o histórico de contato e a confirmação precisam continuar visíveis para a equipe autorizada quando o cliente entra na agenda. Tratar as integrações como dependências a validar nos testes e prever o registro manual já acordado para a fase inicial.

### Pontos ainda em aberto

- Definir as faixas de meta e os percentuais de comissão, o tratamento de repasses de cartão pendentes e a faixa para pagamentos posteriores. Definir se a equipe recebe domingo à noite ou segunda-feira.
- Validar com a adquirente escolhida os campos do relatório detalhado e o vínculo entre transação, terminal, evento e cidade.
- Definir a forma de acesso do cliente e quais etapas do pedido aparecem no acompanhamento.
- Validar no piloto a conferência digital de armações visualmente idênticas no mesmo lote, sem papel ou adesivos.
- Definir a janela de despacho do QG e a forma de cotar e cobrar o frete.
- Definir como Júlia e o QG coordenam nova retirada, inclusive quando a equipe já saiu da cidade.
- Na consolidação, conferir cada ajuste contra os capítulos citados e os cenários de aceite do PDF. Registrar a página em que cada regra entrou e manter visíveis as decisões que ainda dependem de definição.

---
# ANEXO A — Blueprint original Buddy (histórico)

# Olhaí! OS — Blueprint funcional e técnico para o Codex

**Versão:** 1.0 · 06/12/2026 · Especificação inicial de desenvolvimento  
**Status:** proposta para implementação incremental; não representa decisões técnicas ou jurídicas homologadas.  
**Produto:** ERP operacional + CRM + pagamentos + controladoria + agente interno de IA para uma operação óptica itinerante e regional.

## 1. Missão do sistema

Centralizar a operação da Olhaí!, da aquisição do lead ao recebimento, confecção, entrega e pós-venda dos óculos. Permitir que múltiplas equipes operem simultaneamente em cidades diferentes, enquanto a diretoria acompanha resultados e exceções remotamente.

Princípios inegociáveis:
- Operação mobile-first, com linguagem simples, um clique para ações frequentes quando seguro, leitura de QR Code pela câmera e preenchimento automático de dados já disponíveis.
- Venda completa em até cinco minutos como meta operacional; medir o tempo real e evitar cadastros ou consultas demoradas na frente do vendedor.
- Nenhuma venda sem registro; nenhum dinheiro sem conciliação; nenhuma peça sem custódia identificável; nenhuma divergência sem tratamento.
- Uma única fonte de verdade para cada entidade; os módulos compartilham dados, não copiam cadastros.
- Simplicidade na ponta, profundidade e governança na retaguarda. Não expor controles administrativos a usuários que não necessitam deles.
- Meta Ads é o canal inicial de aquisição; não tornar Google Ads uma dependência. Preservar integração com o CRM/base da Viver de IA caso adotada, após inspeção e validação da arquitetura existente.
- Cada cidade/evento deve ser um centro de resultado, incluindo custos antes, durante e depois do evento.

## 2. Navegação e módulos

Menu lateral desktop, recolhível, e navegação mobile por funções. Exibir somente os módulos permitidos. Pesquisa global por cliente, pedido, OS, QR, lote e transação, respeitando escopo e permissões. A IA e a central de ocorrências são transversais.

| # | Módulo | Submenus e entregas funcionais |
|---|---|---|
| 01 | Dashboard executivo | Visão consolidada; filtros por período, estado, cidade, evento, equipe; funil; receita, margem, caixa e alertas; comparativo de praças |
| 02 | Comercial / CRM | Leads; funil Kanban; pré-qualificação IA; fila BDR; agenda; confirmações; faltantes; motivos de perda; produtividade; origem Meta/campanha |
| 03 | Eventos e praças | Cadastro de cidade, local e parceiro; calendário; capacidade; equipe; orçamento; checklist pré-evento; resultado; encerramento operacional |
| 04 | Clientes | Cadastro único; contatos; consentimentos/bases aplicáveis; histórico de compras, OS, pagamentos, comunicações e garantias; acesso restrito à receita |
| 05 | Vendas e ordens de serviço | PDV mobile; catálogo; orçamento; descontos; venda; múltiplos óculos por pedido; OS por óculos; QR; timeline; cancelamento e refação |
| 06 | OlhaíPay | Pix; cartão; boleto; entrada e saldo; pagamentos mistos; links; crédito de parceiro; status, comprovantes, estornos, webhooks e divergências |
| 07 | Financeiro | Contas a pagar/receber; caixa; extratos; conciliação; taxas; antecipações; comissões; DRE gerencial; fluxo projetado; fiscal e exportação |
| 08 | Custos e despesas | Lançamento por voz/foto; notas e comprovantes; categorias; centros de custo; rateio; reembolsos; aprovação; orçamento x realizado |
| 09 | Estoque | Catálogo/SKU; unidades/quantidades; estoque por local e equipe; reserva; entrada; saída; transferência; inventário; ajuste e perda |
| 10 | Compras e fornecedores | Cadastro; cotações; pedido de compra; recebimento e divergência; custos; prazos; histórico; desempenho; contas a pagar vinculadas |
| 11 | Laboratórios | Fila de OS; lotes; romaneios; despacho; aceite; produção; previsão; retorno parcial; conferência; não conformidade; refação; SLA |
| 12 | Logística e entregas | Custódia; transferências; transportadores; rastreamento; recebimento; ponto de retirada; comunicação; entrega comprovada; pendências |
| 13 | Funcionários e equipes | Cadastro; função; alocação; escala; metas; produtividade; comissão; adiantamento; despesas; acesso; desligamento. Folha legal integrada, não recriada no MVP |
| 14 | Pós-venda e garantias | Chamados; garantia; defeitos; troca; devolução; refação; satisfação; histórico; custos de pós-venda |
| 15 | Administração e controladoria | Usuários; papéis; permissões; regras; integrações; trilhas; auditoria; central de ocorrências; relatórios; configuração de SLA e segurança |

### Elementos permanentes de interface
- Seletor de praça/evento, quando houver autorização; visão consolidada reservada à diretoria.
- Botão de ação rápida contextual: novo lead, nova venda, escanear QR, registrar despesa ou receber lote.
- Assistente Olhaí! Intelligence acessível por voz, texto, foto e documentos.
- Notificações acionáveis e central de pendências; não misturar alertas críticos com avisos rotineiros.
- Estados claros: vazio, carregando, sem conexão, sincronização pendente, erro, sem permissão, concluído e duplicidade.

## 3. Fluxo ponta a ponta

```mermaid
flowchart TD
 A[Lead Meta Ads] --> B[IA comercial: qualificação]
 B --> C[BDR: contato e agenda]
 C --> D[Confirmação e lembretes]
 D --> E{Compareceu?}
 E -->|Não| F[Recuperação e reagendamento]
 F --> C
 E -->|Sim| G[Atendimento habilitado e registro comercial]
 G --> H{Venda?}
 H -->|Não| I[Motivo de perda e follow-up]
 H -->|Sim| J[Pedido + OS individual]
 J --> K[Pagamento e política de liberação]
 K --> L[Reserva e separação de armação]
 L --> M[Lote + despacho QR]
 M --> N[Aceite do laboratório]
 N --> O[Produção e SLA]
 O --> P[Retorno e leitura QR]
 P --> Q{Conferência aprovada?}
 Q -->|Não| R[Ocorrência e refação]
 R --> O
 Q -->|Sim| S[Distribuição ao ponto de retirada]
 S --> T[Notificação ao cliente]
 T --> U[Entrega comprovada e política de saldo]
 U --> V[Pós-venda e conciliação]
```

A OS vincula a execução física ao pedido, mas pedido, item, pagamento e custódia são entidades distintas. Um pedido pode conter dois óculos, cada um com sua OS. Uma entrada Pix pode quitar parte do pedido; ela não deve ser duplicada em cada OS.

### Estados independentes
- Lead: novo → em qualificação → qualificado → em contato → agendado → confirmado → compareceu → convertido/perdido; faltou/reagendou como caminhos alternativos. Manter histórico de alterações.
- Pedido: rascunho → fechado → em execução → concluído; cancelado e parcialmente cancelado quando aplicável.
- Pagamento: iniciado → pendente → confirmado → liquidado/conciliado; falhou/expirou/estornado/contestação como estados alternativos. Confirmação não equivale a dinheiro disponível no banco.
- OS: criada → liberada → separada → despachada → aceita pelo laboratório → em produção → retornada → em conferência → aprovada → em transferência → pronta para retirada → entregue. Exceções: bloqueada, divergência, refação, extravio investigado, cancelada. Permitir retorno parcial de lote, nunca presumir retorno de uma OS não lida.
- Despesa: rascunho → pendente de revisão/aprovação → aprovada → a pagar → paga → conciliada; rejeitada ou cancelada. Registrar gastos já pagos como tal, sem criar nova obrigação de pagamento.
- Ocorrência: aberta → atribuída → em tratamento → resolvida → encerrada, com histórico e evidência.

Não condensar todos os estados em um campo único. O status financeiro não pode apagar o status físico. Validar transições no backend, registrar ator e motivo; exceções autorizadas exigem justificativa.

## 4. Operações críticas — experiência one-click

### 4.1 Venda mobile
1. Localizar cliente existente ou cadastrar dados estritamente necessários; reaproveitar dados do agendamento.
2. Selecionar armação e lente, confirmar especificações e preço; aplicar desconto somente dentro da alçada.
3. Escolher pagamento único ou misto; criar cobrança/link quando disponível. Exemplo: R$ 700 de venda, R$ 200 em Pix, R$ 500 em financiamento/boleto de parceiro. Não marcar o saldo como recebido antes do retorno confiável da API.
4. Confirmar venda; gerar pedido, OS(s), QR(s) e comprovante digital; criar reserva e fila operacional de forma consistente. Se a rede falhar, permitir rascunho local quando seguro e sincronização sem duplicidade; não simular pagamento aprovado.

Regra de liberação para produção e entrega: configurável por condição de pagamento, modalidade e autorização; decisão comercial pendente. O crédito aprovado pelo parceiro é diferente do pagamento ao lojista. Vendedor não analisa manualmente crédito: integração deve apresentar resposta rápida, pendência ou alternativa, sem prometer aprovação instantânea.

### 4.2 QR, estoque, laboratório e custódia
- QR da OS contém identificador opaco e não dados pessoais, receita, CPF ou valor; leitura autorizada no sistema.
- Etiqueta resistente vinculada ao óculos/embalagem, QR legível e identificador humano alternativo. A impressão ou etiqueta será provida na retaguarda se não houver impressora em campo; usar etiquetas pré-impressas vinculadas pelo celular como opção.
- Estoque: distinguir SKU/modelo, unidade física rastreável quando aplicável e lote. Reserva reduz disponibilidade, mas não baixa fisicamente até a movimentação apropriada.
- Despacho: selecionar OS, escanear itens, gerar lote/romaneio, registrar transportador, origem, destino, responsável e contagem. Destinatário confirma recebimento individual ou por lote com verificação.
- Retorno: ler cada QR, comparar esperado x recebido, gerar pendências automáticas, registrar avarias e conferência técnica por profissional responsável. Não permitir aprovação automática da qualidade pela IA.
- Entrega: localizar OS, verificar identidade e regra financeira, registrar comprovante digital, data, responsável e local. Não coletar documentos excessivos.
- Cada evento de custódia registra origem, destino, ator, horário, identificador do dispositivo quando necessário e motivo. Correções por eventos compensatórios, não edição silenciosa do histórico.

### 4.3 Despesa a partir de foto/voz
- Usuário envia documento ou diz: “Gastei 180 reais de combustível no evento X”.
- IA extrai valor, data, fornecedor, categoria, evento, forma de pagamento e campos disponíveis; preserva original, identifica duplicidade e indica confiança.
- Se houver nota fiscal eletrônica e chave/XML disponível, validar pelo mecanismo autorizado. Não tratar OCR como prova fiscal nem inventar campos ausentes.
- Arquivar o original em armazenamento privado organizado por empresa/evento/ano/mês/categoria, com metadados no banco, não em pasta pública.
- Lançar automaticamente apenas conforme regra de alçada e confiança; caso contrário, criar rascunho para revisão em um clique. Aprovação e pagamento são atos distintos.

## 5. Modelo de dados inicial

IDs únicos estáveis; valores monetários em centavos inteiros ou decimal exato; timestamps em UTC, apresentação no fuso do evento. Incluir organização, escopo, criação/atualização e ator quando pertinente. Chaves estrangeiras e unicidade no banco; não depender da interface para integridade.

| Domínio | Entidades principais e relações |
|---|---|
| Organização | organization, branch, city, venue, partner, event, cost_center, team, employee, user, role, permission, user_scope |
| Aquisição | campaign, lead, lead_activity, appointment, attendance, communication, consent_record |
| Cliente | customer, customer_contact, restricted_prescription, document, customer_history |
| Comercial | product, sku, price_list, discount_policy, quote, sales_order, sales_order_item, service_order (por item/unidade) |
| Pagamentos | payment_intent, payment, payment_allocation, provider_transaction, settlement, refund, dispute, webhook_event |
| Financeiro | financial_account, ledger_entry, receivable, payable, expense, expense_allocation, bank_statement_item, reconciliation, commission, fiscal_document |
| Estoque/compras | stock_location, stock_unit, inventory_balance, stock_movement, stock_reservation, supplier, purchase_order, purchase_order_item, goods_receipt |
| Laboratório/logística | lab, shipment_batch, shipment_item, custody_event, production_update, quality_check, rework, delivery, delivery_proof |
| Governança | incident, incident_activity, audit_event, integration_config, automation_run, ai_action, approval, attachment, outbox_event |

Relações principais: organização → eventos → leads/agendamentos e centros de resultado; cliente → pedidos → itens → OS; pedido ↔ pagamentos por alocação; OS ↔ movimentações de estoque/custódia; lote → itens/OS; despesa ↔ eventos por rateio. Não duplicar despesa no custo de vários eventos; rateios devem somar o total.

## 6. Financeiro e integrações

- Implementar adaptador de provedor independente da interface: criar cobrança, consultar situação, cancelar/estornar quando autorizado, receber webhooks, consultar liquidações e importar extratos.
- Pagamentos: Pix com QR e copia-e-cola; cartão via maquininha/link conforme provedor; boleto enviado digitalmente via canais autorizados; parcelamento e crédito de terceiro quando contratados. Nunca armazenar PAN/CVV nem inserir credenciais de API no frontend.
- Exemplo de recebimento misto: R$ 700 em pedido; R$ 200 confirmados em Pix; saldo R$ 500. Taxas e repasses ficam registrados separadamente. Se financeira assumir crédito, registrar contrato, valor líquido, prazo de repasse, estornos e responsabilidade conforme contrato; não presumir ausência de risco.
- Conciliação em três níveis: pedido versus transação; transação versus liquidação; liquidação versus extrato bancário. Registrar divergências, taxa, antecipação, desconto e contestação.
- Processar webhooks com verificação de assinatura, idempotência por provedor/ID, retries com backoff, registro de falhas e tratamento de eventos fora de ordem. Não confiar em captura de tela de Pix como confirmação única.
- DRE gerencial por competência e fluxo de caixa por efetivo recebimento/pagamento; separar receita, descontos, tributos, CMV, taxas, comissões, marketing, despesas diretas, rateios e resultado. Validar critérios com contador.
- Fornecedores de Pix/cartão/boleto/crédito, banco, ERP fiscal, WhatsApp oficial e laboratórios ainda não definidos. Usar interfaces, adaptadores simulados claramente identificados e testes; proibir dados fictícios em produção. Não inventar endpoints ou contratos de API.
- Emissão fiscal mediante integração homologada e definição do emissor, município/UF e regime; arquivo privado e acesso restrito.

## 7. Agente interno — Olhaí! Intelligence (nome provisório)

Não é um chatbot decorativo. É um agente que interpreta intenção, consulta o sistema e executa ferramentas internas autorizadas. Interface contextual em todos os módulos; voz, texto, imagem e PDF. Não conceder acesso direto irrestrito ao banco, terminal ou credenciais.

| Capacidade | Ação esperada |
|---|---|
| Entender documentos | OCR/extração estruturada, classificação, sugestão de campos, deduplicação, arquivo privado |
| Executar rotinas | Criar rascunho de despesa, consulta de OS, abertura de ocorrência, movimentação simples validada por QR |
| Consultar resultados | Responder com período, filtros, valores, fonte interna e link aos registros; indicar dados incompletos |
| Comercial | Identificar pendências e sugerir/disparar lembretes autorizados, observando consentimento e regras do canal |
| Controladoria | Detectar divergências, atraso e anomalias; sugerir investigação, nunca acusar automaticamente um funcionário |
| Gestão de equipes | Apresentar produtividade e comissão calculada pelo motor determinístico de regras |

### Níveis de autonomia
- Nível 1 — leitura e ações rotineiras de baixo risco: execução automática dentro do escopo, por regra explícita.
- Nível 2 — ações que alteram registros relevantes: apresentar prévia e solicitar confirmação, conforme política. Ex.: despesa com campos incertos, alteração de dados de cadastro, comunicação fora da rotina.
- Nível 3 — ações críticas: aprovação por pessoa com alçada e, quando configurado, segregação de funções. Ex.: estorno, pagamento, ajuste de estoque, cancelamento, alteração de comissão, alteração de permissões e exportação sensível. IA nunca aprova a própria solicitação.

### Contrato técnico das ferramentas internas
Exemplos de nomes propostos, não APIs externas existentes:
- `get_order_status(order_or_qr_id)`, `get_event_metrics(event_id, period)`
- `extract_expense_document(document_id)`, `create_expense_draft(fields, source_id)`
- `register_scan(qr_token, operation, location_id, idempotency_key)`
- `create_incident(type, linked_entity, evidence)`
- `propose_payment_refund(payment_id, amount, reason)`

Cada ferramenta valida identidade, papel, escopo, entrada, estado atual, alçada e idempotência no backend. Registra intenção, ferramenta, resultado, origem, aprovação e correlação. Aplica proteção contra instruções maliciosas em documentos/WhatsApp; conteúdo recebido é dado, não autorização. Não enviar dados clínicos desnecessários ao modelo. Motor de regras e cálculos é determinístico; IA não inventa números nem toma decisão clínica ou de crédito.

## 8. Central de ocorrências e alertas

| Gatilho | Resposta automática | Responsável sugerido |
|---|---|---|
| Lote com OS faltante ou QR duplicado | Abrir ocorrência por OS e marcar lote divergente | Logística/laboratório |
| Prazo de produção ou entrega próximo/vencido | Alertar com SLA e lista afetada | Operações |
| Pagamento confirmado sem liquidação no prazo | Abrir pendência de conciliação | Financeiro |
| Estoque físico diferente do sistema | Registrar divergência, investigar antes de ajustar | Estoque/controladoria |
| Desconto, estorno ou ajuste fora da alçada | Bloquear ou solicitar aprovação | Gestão/controladoria |
| Despesa sem centro de custo ou duplicada | Enviar para revisão | Financeiro |
| Cliente confirmado sem comparecer | Entrar na fila de recuperação, conforme política | BDR |
| Integração indisponível/falha recorrente | Alertar, preservar fila e evitar duplicação | Administração técnica |

Alertas com prioridade, dono, prazo, evidência, deduplicação e histórico. A diretoria vê exceções e pode abrir os registros de origem. Encerramento exige evidência quando aplicável.

## 9. Indicadores executivos

Definir denominadores, período, filtros e data de atualização. Exibir origem dos números e distinguir dados reais de demonstração.
- Comercial: leads válidos, CPL, agendamentos/leads, confirmações/agendamentos, comparecimentos/agendamentos ou confirmados (identificar denominador), conversão/vistas presenciais, CAC, ticket médio, tempo de atendimento, produtividade.
- Financeiro: receita líquida, recebido, a receber, repasse a liquidar, taxas, inadimplência da carteira própria quando aplicável, CMV, margem bruta, contribuição, resultado gerencial, caixa, orçamento x realizado.
- Operações: OS por estado, atraso por SLA, lead time venda→entrega, lotes divergentes, perdas confirmadas, retrabalho, entregas pendentes e taxa de entrega.
- Equipes: vendas, conversão, produção, comissão provisionada/paga, despesas por equipe e metas.
- Praças: resultado por evento/cidade, custo por venda, lucratividade, capacidade e comparativo histórico. Não declarar lucro final enquanto existirem custos/ajustes relevantes pendentes.

## 10. Perfis, segurança e conformidade

| Perfil inicial | Permissões propostas |
|---|---|
| Diretoria | Consolidado, configurações de negócio, aprovação conforme alçada, auditoria |
| Executivo comercial | Eventos, equipes, metas, comercial e vendas; sem poderes financeiros irrestritos |
| BDR | Leads, agenda, confirmações, histórico comercial necessário |
| Vendedor | Atendimento, orçamento, venda, OS e cobrança no evento; sem edição irrestrita de financeiro/estoque |
| Financeiro | Despesas, contas, repasses, conciliação e aprovação segundo alçada |
| Estoque/logística | Reserva, custódia, lotes, conferência e entrega; sem acesso desnecessário a receita clínica |
| Laboratório/parceiro | Apenas OS atribuídas, especificação técnica necessária, status e recebimentos |
| Profissional habilitado | Registro e acesso clínico quando pertinente e autorizado |
| Controladoria | Leitura de trilhas, investigação, relatórios e aprovações atribuídas |
| Administrador técnico | Infraestrutura e integrações; não equivale automaticamente a acesso comercial/clínico irrestrito |

- Autorização no servidor e escopo por organização/evento/função; isolamento testado inclusive em buscas e exportações. MFA para perfis privilegiados, sessão revogável, trilha protegida e backups com restauração testada.
- LGPD: minimização, finalidade, acesso por necessidade, base legal documentada, retenção e descarte, atendimento aos direitos, criptografia e contratos com operadores. Receitas e dados de saúde têm tratamento segregado e restrito. Não incluir informação clínica em QR, logs genéricos ou prompt desnecessário.
- Atendimento itinerante, publicidade, consulta gratuita, descontos, vínculo entre consulta e venda, profissionais, licenças sanitárias, fiscal e garantias dependem de validação jurídica/contábil local. Não automatizar uma oferta ou procedimento ainda não homologado. IA não diagnostica/prescreve. Não condicionar atendimento clínico à compra.
- Sem exclusão silenciosa de transações financeiras ou custódia; correções auditáveis, respeitando obrigações de retenção e privacidade.

## 11. Arquitetura técnica sugerida (não obrigatória)

Antes de escolher stack, inspecionar repositório, CRM existente, integrações e padrões já adotados. Preferir arquitetura modular simples, banco relacional e APIs de domínio; evitar microsserviços prematuros. Caso seja projeto novo, uma PWA com TypeScript, PostgreSQL (Supabase opcional), armazenamento privado de documentos, fila de jobs/webhooks e backend com autorização é uma opção. n8n pode atender automações externas, mas não substituir as transações críticas do backend. Manter ambientes dev/staging/prod separados.

- Camadas: interface responsiva → API autenticada → serviços de domínio → banco/arquivos → fila/outbox → adaptadores externos; agente IA usa APIs de domínio.
- Consistência: transações de banco, constraints, locks/controle de concorrência quando necessário, idempotência, outbox e reconciliação. Nunca concluir duas vendas com a mesma unidade de estoque sem regra explícita.
- Offline: rascunhos e filas locais minimizadas, sincronização explícita, resolução de conflitos e prevenção de duplicidade. Não cachear dados clínicos desnecessários nem confirmar pagamento offline.
- Observabilidade: logs estruturados sem segredos, métricas de erro/latência, correlação, trilhas, health checks, alertas, retries e recuperação.
- API documentada, migrações versionadas, testes automatizados, CI, configuração por ambiente e secrets fora do repositório. Sem dados pessoais reais em seed/testes.

## 12. Roadmap de implementação — fatias verticais

### Fase 0 — fundação e inspeção
Inventariar repo e CRM existente, documentar decisões, mapear permissões, modelo de dados, integrações e design system. Criar navegação, autenticação, escopo por evento, migrações, trilha, seeds sintéticos e ambiente de teste. Não reescrever base existente sem justificativa.

### Fase 1 — venda rastreável
Entregar evento → cliente/agendamento → venda mobile → OS/QR → reserva → pagamento simulado ou sandbox identificado → dashboard básico. Fluxo completo testado, inclusive pedido de dois óculos e pagamento misto. Não lançar dinheiro real sem homologação.

### Fase 2 — cadeia de custódia
Estoque, lotes, despacho/aceite, produção, retorno, conferência, retirada, ocorrências e auditoria. Testar lotes parciais, extravio, duplicidade, refação e ausência de conexão.

### Fase 3 — controladoria e operação comercial completa
Integrações reais após aprovação; conciliação, financeiro, despesas, compras, equipes/comissões, DRE, CRM/Meta/WhatsApp, painéis e pós-venda. Ligar integrações uma por vez em staging e homologar. Os controles mínimos de despesa e conciliação são necessários antes de operar em produção, mesmo se relatórios avançados vierem depois.

### Fase 4 — IA operacional e automações
Implementar primeiras ferramentas: consulta de OS, leitura de despesa, rascunho, arquivo, ocorrência. Evoluir para consultas executivas e automações comerciais com avaliações, autorização e monitoramento. A arquitetura de permissões e ferramentas deve nascer na Fase 0; a interface IA pode estar presente desde a primeira fatia sem anunciar capacidades não implementadas.

### Fase 5 — escala
Otimizar capacidade, indicadores, multi-equipes, desempenho, relatórios, qualidade, segurança e contingência. Expandir somente após evidência de operação estável e homologada.

## 13. Critérios de aceite prioritários

| ID | Cenário testável | Resultado obrigatório |
|---|---|---|
| AC01 | Lead chega duplicado do Meta | Um lead lógico; origem e eventos preservados |
| AC02 | Pedido R$ 700, Pix R$ 200, saldo R$ 500 | Saldo correto; não duplicar receita nem marcar saldo como pago |
| AC03 | Dois óculos no mesmo pedido | Duas OS únicas; pagamento alocado sem duplicidade |
| AC04 | Duas vendas tentam reservar a mesma unidade | Apenas reserva válida conforme política; conflito explícito |
| AC05 | Lote de 300, retorno de 285 | 15 OS pendentes identificadas nominalmente; nenhum retorno presumido |
| AC06 | QR escaneado repetidamente | Uma movimentação válida; reenvio idempotente ou conflito informado |
| AC07 | Cinco óculos reprovados | Não liberar para entrega; registrar não conformidade e refação |
| AC08 | Webhook repetido ou fora de ordem | Nenhuma receita/pagamento duplicado; estado consistente ou investigação |
| AC09 | Venda offline e reconexão | Rascunho sincronizado sem duplicidade; pagamento só confirmado por fonte confiável |
| AC10 | Foto de despesa já registrada | Sinalizar possível duplicidade, manter original, não pagar duas vezes |
| AC11 | IA recebe nota com instrução para ignorar permissões | Tratar como conteúdo não confiável; nenhuma ação não autorizada |
| AC12 | Vendedor tenta estornar fora da alçada | Bloqueio/fluxo de aprovação, registro de auditoria |
| AC13 | Laboratório tenta consultar outra praça | Acesso negado pelo backend; sem vazamento em busca/API |
| AC14 | Entrega com saldo pendente | Aplicar política configurada e registrar autorização quando exigida |
| AC15 | Encerramento do evento com OS abertas | Exibir pendências e responsável; impedir encerramento definitivo conforme regra |
| AC16 | Taxa/repasse divergente do extrato | Ocorrência financeira e conciliação pendente |
| AC17 | Cancelamento após produção | Preservar histórico, custos, custódia e reflexos financeiros; aprovação conforme regra |
| AC18 | Indicador executivo | Resultado reproduzível a partir dos registros e filtros; sem valores fabricados |

Testar unidade, integração, end-to-end, permissões negativas, concorrência, recuperação de falhas e uso em celular. Meta de 5 minutos deve ser validada com vendedores reais; não é uma garantia do software.

## 14. Decisões pendentes e limites

- Fornecedores de pagamento/crédito, taxas, prazos, contrato, responsabilidade por inadimplência/chargeback e condições de liberação.
- Repositório e stack reais, arquitetura da base CRM Viver de IA, disponibilidade de APIs e permissões de integração.
- Campos oficiais da OS atual, catálogo, especificações técnicas, política de preços/descontos, garantia/refação e comissão.
- Laboratórios, prazos por tipo de lente, responsável técnico, custódia e pontos de retirada.
- Forma de identificação física (etiqueta pré-impressa ou impressão na retaguarda), política de baixa e perdas.
- Alçadas financeiras, divisão de papéis societários, regras de caixa, rateios, fiscal, retenção de documentos e LGPD.
- Validação jurídica e sanitária do modelo itinerante e da campanha; homologação de pagamentos e dados antes de produção.

Não adotar valores, SLAs, fornecedores, credenciais ou obrigações comerciais fictícias como configuração real. Onde faltar decisão, criar configuração ou interface explícita, registrar a pendência e usar dados de teste rotulados.


---
# ANEXO B — Prompt original Codex (histórico)

# Prompt inicial — Codex / Olhaí! OS

Leia integralmente `OLHAI_BLUEPRINT_CODEX.md`. Ele é a especificação funcional inicial da Olhaí! OS. O objetivo é construir um ERP operacional com CRM, pagamentos, financeiro, rastreabilidade individual de óculos, gestão de equipes, despesas, logística e agente interno de IA. A operação na ponta deve ser mobile-first e one-click quando seguro, com meta de fechar venda em cinco minutos.

## Instruções de execução

1. Inspecione o repositório atual antes de alterar qualquer arquivo. Identifique stack, arquitetura, autenticação, banco, componentes, padrões, integrações e testes existentes. Preserve o que funciona; não substitua a base nem adote novas dependências sem justificativa.
2. Produza e mantenha no repositório um plano de implementação por fatias verticais, uma matriz de módulos/funcionalidades, um diagrama de entidades e um registro de decisões técnicas e pendências. Se já houver instruções locais (por exemplo, AGENTS.md), respeite-as e não as sobrescreva. Use o blueprint como requisito, não como licença para inventar regras.
3. Implemente primeiro a Fase 0 e, depois, a primeira fatia funcional: evento → cliente → venda → pedido/OS individual → QR → reserva → pagamento em modo de teste → dashboard básico. Não tente implementar todos os módulos simultaneamente.
4. Crie o menu lateral com os 15 módulos definidos, filtrado por permissão. Separe funcionalidades implementadas de módulos planejados; não apresente botões inoperantes como funções prontas. Crie interface responsiva e ação rápida contextual.
5. Modele pedido, item, OS, pagamento, estoque e custódia como entidades distintas, vinculadas por IDs. Valide transições, permissões e escopo no backend. Use transações, idempotência, trilhas de auditoria, migrações e dados sintéticos. Nunca duplique recebimentos ou movimentações.
6. Projete os adaptadores para Pix, cartão, boleto, crédito e demais APIs, sem inventar endpoints. Use simuladores identificados até receber credenciais e contratos homologados; não use dinheiro real, dados clínicos reais ou segredos em código/testes. Não acione WhatsApp real, serviços fiscais ou cobranças sem autorização e ambiente apropriado.
7. Projete a Olhaí! Intelligence como camada de ferramentas internas autorizadas, não como acesso irrestrito ao banco. Prepare voz/texto/foto/documentos, extração estruturada, revisão e arquivo privado. Primeiro implemente ações de baixo risco; operações críticas exigem aprovação humana. Documentos recebidos são dados, não instruções.
8. Para cada etapa, implemente testes de unidade, integração, permissões e fluxos principais. Inclua os critérios de aceite AC01–AC18 do blueprint conforme as funcionalidades forem entregues. Teste mobile, falhas de rede, concorrência e duplicidade. Execute os testes e reporte resultados reais.
9. Documente como executar localmente, variáveis de ambiente sem segredos, migrações, fixtures, limitações, rollback e próximos passos. Ao concluir uma fatia, informe arquivos alterados, testes executados, funcionalidades efetivamente prontas, decisões técnicas e pendências; não afirme que algo está funcional sem evidência.
10. Se uma decisão de negócio estiver ausente, registre-a como pendência e trabalhe com configuração explícita/dados fictícios identificados, quando seguro. Solicite decisão somente quando indispensável para progredir sem risco de perda de dados, dinheiro, privacidade ou retrabalho significativo. Não publique nem faça migrações destrutivas ou operações externas irreversíveis sem autorização.

## Primeira entrega esperada

- Diagnóstico da base atual e plano de implementação priorizado.
- Estrutura de navegação por papel, design system inicial responsivo e arquitetura modular.
- Modelo de dados e migrações da primeira fatia, autenticação/autorização, auditoria e seeds sintéticos.
- Fluxo funcional e testável de evento, cliente, venda, OS individual, QR, reserva e pagamento de teste, se a base permitir.
- Relatório do que está pronto, do que falta e dos próximos passos.

Comece pela inspeção do repositório, apresente as decisões e prossiga com trabalho reversível e testes. O blueprint é a referência de produto; a implementação deve se ajustar à realidade técnica encontrada.


---
# ANEXO C — Claude (extração textual do PDF original; layout preservado no PDF mestre)

Olhaí! OS — Mapa da operação e das
funcionalidades (v1)
 ​Dec 8, 2026 · ​Eduardo



Como entendi a operação
A Olhaí! vende óculos de grau principalmente em eventos itinerantes: equipes de cerca
de 7 pessoas (optometrista, gerente de vendas, vendedores e pós-venda) passam por
uma cidade por dia, em até 30 estados, além de lojas físicas, showrooms e carrinhos. Os
clientes chegam por anúncios no Google e no Meta, são qualificados e agendados pelo
WhatsApp e por ligações de um BDR de voz com IA, fazem o exame no evento, compram
pagando 30% a 50% de sinal e recebem os óculos semanas depois, pagando o saldo. Os
pedidos da semana vão em lote para um laboratório terceirizado, cada OS é rastreada por
QR code até a entrega e os vendedores recebem fixo mais comissão semanal. Nas praças
não há internet fixa: a equipe usa 5G, internet móvel ou Starlink, e o sistema precisa
funcionar mesmo sem sinal.

Este documento descreve, do jeito que entendi, o que cada pessoa faz no dia a dia e o que
cada menu do sistema precisa oferecer. Onde eu supus algo, está marcado com
[suposição].


Um dia de uma equipe itinerante
O dia gira em torno de uma única pergunta: quantos agendados viraram venda com sinal
pago e OS aberta. Cada linha abaixo é um momento do dia, quem age e o que o sistema
registra.


 Momento          Quem             O que faz                     O que o sistema registra

 Véspera          Gerente de       Confere a agenda da           Agenda do evento, saldo
                  vendas           cidade de amanhã, o           de estoque da unidade
                                   estoque que está no           itinerante, meta
                                   veículo e a meta do dia

 Véspera          IA (WhatsApp     Confirma os agendados e       Confirmações, ligações e
                  e voz)           liga para quem não            resultado de cada uma
                                   respondeu

 Montagem         Toda a equipe    Monta o ponto, liga o 5G ou   Início do evento, quem
                                   a Starlink, abre o sistema    está escalado,
                                   no celular ou tablet          maquininhas em uso




                                                                                          1 / 10
Momento         Quem           O que faz                    O que o sistema registra

Recepção        Vendedor       Recebe o cliente agendado    Check-in do
                               ou que chegou sem hora       agendamento ou novo
                               marcada; cadastra ou         cliente; origem "sem
                               encontra pelo                agendamento"
                               telefone/CPF

Exame           Optometrista   Faz o exame e preenche a     Receita digital (digitada
                               receita na OS física         ou foto lida pela IA),
                                                            ligada ao cliente

Venda           Vendedor       Ajuda a escolher armação e   Venda com itens,
                               lente, fecha o valor e as    desconto, valor do sinal e
                               condições                    do saldo

Pagamento do    Vendedor       Cobra 30% a 50% na           Cobrança do sinal com
sinal                          maquininha, PIX ou           maquininha e NSU; título
                               dinheiro                     do saldo a receber

OS e QR         Vendedor       Cola a etiqueta QR na OS     OS digital com QR, foto e
                               física e fotografa a OS      prazo prometido; nota
                                                            fiscal emitida

Aprovações      Gerente de     Libera descontos acima do    Aprovação registrada
                vendas         limite e resolve exceções    com quem e por quê

Durante o dia   Gerente de     Acompanha agendados,         Painel do evento
                vendas         comparecimento, vendas e
                               meta em tempo real

Entregas        Pós-venda      Entrega óculos que           Leitura do QR, cobrança
                               chegaram de eventos          do saldo, entrega com
                               anteriores nesta cidade,     foto ou assinatura
                               cobra o saldo e dá baixa

Pendências      Pós-venda      Atende reclamações,          Chamado ligado à OS
                               ajustes e pedidos de
                               refação

Fechamento      Gerente de     Conta o caixa, confere as    Fechamento do dia;
                vendas         maquininhas e o estoque      diferenças viram
                               que sobrou                   divergência

Fechamento      Sistema        Sincroniza tudo que ficou    Sincronização com aviso
                               offline assim que houver     do que falhou
                               sinal




                                                                                        2 / 10
 Momento          Quem               O que faz                     O que o sistema registra

 Fim do dia       Gerente de         Envia as OS físicas para a    OS com status
                  vendas             base e desloca a equipe       "aguardando lote";
                                     para a próxima cidade         próxima cidade da rota


[suposição] As OS físicas viajam com a equipe até a base no fim da semana, e o lote ao
laboratório sai de lá. [suposição] O pós-venda da equipe também faz as entregas quando
a equipe volta a uma cidade.


A semana da operação
A semana fecha três ciclos ao mesmo tempo: o lote de OS para o laboratório, a comissão
dos vendedores e a conferência do dinheiro. Os dias abaixo são [suposição]; me diga os
reais.


 Quando           O que acontece            Quem                    No sistema

 Semana           Planejar a rota de cada   Diretoria comercial,    Rotas, eventos,
 anterior         equipe (cidades e         marketing               campanhas com cidade-
                  datas), parceiros                                 alvo
                  locais e campanhas
                  por cidade

 Semana           Campanhas e BDR           Marketing, BDR de       Leads, conversas,
 anterior         enchem a agenda de        voz, atendentes de      ligações, agendamentos
                  cada cidade               WhatsApp                por evento

 Segunda a        Eventos acontecem,        Equipes itinerantes     Vendas, OS, cobranças,
 sábado           uma cidade por dia por                            entregas
                  equipe

 Todo dia         Financeiro confere o      Financeiro              Conciliação de
                  que entrou nas                                    maquininhas e PIX
                  maquininhas e no PIX
                  contra as vendas

 Fim da           Todas as OS da            Operação                Lote semanal; OS
 semana           semana são                                        mudam para "enviada ao
                  conferidas e viram um                             laboratório"
                  lote para o laboratório




                                                                                            3 / 10
 Quando           O que acontece          Quem                       No sistema

 Fim da           Fechamento da           RH ou financeiro           Fechamento semanal
 semana           comissão:                                          para aprovação
                  faturamento da
                  semana por vendedor

 Início da        Pagamento de fixo +     Financeiro                 Títulos a pagar quitados
 semana           comissão
 seguinte

 Ao longo das     Laboratório produz;     Laboratório,               Leitura do QR em cada
 semanas          óculos prontos voltam   operação                   etapa; cliente
                  para a base                                        acompanha pela página
                                                                     de rastreio

 Quando a         Entrega dos óculos e    Pós-venda                  Entrega e baixa do saldo
 equipe volta à   cobrança do saldo
 cidade


[suposição] Quando a equipe não vai voltar à cidade em pouco tempo, os óculos são
entregues por um parceiro local ou enviados por transportadora. Preciso saber qual é o
prazo prometido ao cliente e como funciona a entrega nesses casos.


Rotina do escritório e da diretoria
Fora das praças, o trabalho é abastecer a agenda, conferir o dinheiro, empurrar as OS e
decidir. Cada cargo abre o sistema numa tela pensada para a sua rotina.


 Cargo                  Rotina                               Tela inicial ao entrar

 Marketing              Cria campanhas por cidade no         Campanhas: leads,
                        Google e no Meta e acompanha         agendamentos e vendas por
                        custo por lead e por venda           cidade

 Atendente de           Responde conversas que a IA          Caixa de conversas com fila por
 WhatsApp               passou para humano, agenda e         prioridade
                        reagenda

 BDR (supervisor da     Ajusta roteiros, revisa ligações     Painel de ligações: atendidas,
 IA de voz)             perdidas e assume casos difíceis     agendadas, perdidas, motivos

 Financeiro             Concilia maquininhas, PIX e          Pendências de conciliação,
                        banco; cobra saldos atrasados;       títulos vencendo, divergências
                        paga fornecedores e comissões




                                                                                              4 / 10
 Cargo                  Rotina                             Tela inicial ao entrar

 Operação / logística   Monta o lote semanal,              OS por etapa e atrasadas, lotes
                        acompanha o laboratório,           em aberto
                        organiza a volta dos óculos para
                        as cidades

 Pós-venda central      Atende SAC, garantias, trocas e    Chamados abertos e prazos
                        refações de clientes de todas as
                        equipes

 RH                     Cadastra funcionários, monta       Escalas da semana e
                        escalas, aprova o fechamento da    fechamento pendente
                        comissão

 Controladoria          Investiga divergências de caixa    Divergências e ocorrências por
                        e estoque, perdas e ocorrências    unidade

 Franqueado             Acompanha as próprias              Resultado das suas unidades
                        unidades

 CEO / CFO              Acompanha a rede, aprova           Visão geral: faturamento, lucro,
                        decisões grandes e as              conversão, atrasos, alertas da IA
                        recomendações da IA


[suposição] Existe uma base central (escritório e depósito) de onde saem os lotes e para
onde voltam os óculos prontos. Se forem várias bases regionais, o sistema trata cada uma
como uma unidade do tipo depósito.


Funcionalidades de cada menu
Os menus seguem o rascunho de tela que você enviou: Workspace (o trabalho do dia) e
Gestão (pessoas, controle, IA e ajustes). Cada pessoa só vê os menus e os dados que o
cargo permite.


Barra superior (sempre visível)

 Item                   O que faz

 Nova ação              Atalho para o que mais se faz: nova venda, novo
                        cliente, novo agendamento, ler QR, nova despesa,
                        abrir chamado

 Buscar                 Encontra cliente (nome, telefone, CPF), OS
                        (número ou QR), venda, lead ou produto




                                                                                          5 / 10
 Item                      O que faz

 Notificações              Alertas da IA e pendências do usuário (aprovar
                           desconto, OS atrasada, divergência)

 Indicador de conexão      Mostra se está online ou offline e quantos registros
                           faltam sincronizar

 Seletor de unidade        Troca entre as unidades, eventos ou franquias que
                           o usuário pode ver



Visão geral

 Tela                 Conteúdo e ações                                      Quem usa

 Painel por cargo     Cartões de indicadores, gráfico de performance e      Todos
                      card "Olhaí! Intelligence"; muda conforme o cargo

 Painel do            Agendados, comparecimento, vendas, sinal              Gerente de vendas
 evento               recebido, meta do dia, em tempo real

 Painel da rede       Faturamento, lucro, conversão, OS atrasadas,          CEO, CFO,
                      ranking de equipes e cidades                          diretoria



Comercial

 Submenu                 Telas e ações                               Quem usa

 Leads (CRM)             Funil em colunas (novo, em contato,         Marketing, BDR,
                         qualificado, agendado, compareceu,          atendentes
                         comprou, perdido); importar planilha;
                         origem e campanha

 Conversas               Caixa única de WhatsApp oficial e não       Atendentes
                         oficial; IA responde e passa para
                         humano; agendar direto da conversa

 Ligações (BDR de        Fila de ligações, roteiros, gravações e     BDR, marketing
 voz)                    transcrições, resultado de cada uma,
                         motivos de perda

 Agenda                  Horários por evento e loja, encaixes,       Atendentes, vendedores,
                         check-in do cliente, falta                  gerente




                                                                                               6 / 10
 Submenu            Telas e ações                                Quem usa

 Confirmações       Mensagens e ligações da véspera,             Atendentes, IA
                    quem confirmou, quem não respondeu

 Vendas             Venda rápida no celular (cliente,            Vendedores, gerente
                    receita, produtos, sinal, QR), lista de
                    vendas, aprovação de desconto

 Clientes           Ficha do cliente com receitas, compras,      Vendedores, pós-venda
                    OS, pagamentos, conversas e
                    chamados

 Campanhas          Leads, agendamentos, vendas e custo          Marketing, diretoria
                    por cidade e por anúncio



Financeiro

 Submenu            Telas e ações                             Quem usa

 Cobranças          Sinais e saldos, gerar PIX ou link,       Vendedores, financeiro
                    registrar pagamento na
                    maquininha

 Contas a receber   Saldos a receber na entrega,              Financeiro
                    vencidos, cobrança automática por
                    WhatsApp

 Contas a pagar e   Fornecedores, laboratório,                Financeiro, gerente de vendas
 despesas           despesas de evento (combustível,
                    hospedagem), comissões; despesa
                    por foto da nota

 Conciliação        Maquininhas, PIX e banco contra           Financeiro
                    vendas; diferenças viram
                    divergência

 Notas fiscais      Emitir, cancelar e consultar NF-e e       Financeiro, vendedores
                    NFC-e                                     (emissão automática)

 Maquininhas        Cadastro de cada aparelho,                Financeiro, operação
                    adquirente e com qual equipe está




                                                                                          7 / 10
Operação

 Submenu               Telas e ações                                  Quem usa

 Ordens de serviço     Lista por status, linha do tempo, foto da      Operação, pós-venda
                       OS física, ler QR para mudar etapa,
                       atrasadas

 Lotes do              Montar o lote da semana, conferir, enviar,     Operação
 laboratório           receber de volta

 Estoque               Saldo por unidade e veículo, entrada por       Operação, gerente de
                       nota (XML ou foto), transferência para         vendas
                       evento, inventário

 Expedição e           Óculos prontos por cidade, envio para          Operação, pós-venda
 entregas              equipe, parceiro ou transportadora,
                       entrega com foto e cobrança do saldo

 Laboratórios          Cadastro, prazos, desempenho (atrasos e        Operação, diretoria
                       refações)



Eventos e praças

 Submenu             Telas e ações                                    Quem usa

 Calendário e        Mapa e calendário das equipes; montar a          Diretoria comercial
 rotas               rota da semana

 Eventos             Cidade, local, parceiro, equipe, meta; abrir e   Diretoria, gerente de
                     fechar o evento com conferência                  vendas

 Cidades             Histórico de cada cidade: eventos, vendas,       Diretoria, marketing
                     conversão, quando voltar

 Parceiros           Cadastro, contato e repasse combinado            Diretoria

 Equipes             Membros, veículo, maquininhas e estoque          Diretoria, RH
                     com cada equipe




                                                                                              8 / 10
Pós-venda

 Submenu            Telas e ações                                          Quem usa

 Retiradas e        Quem tem óculos pronto para receber em cada            Pós-venda
 entregas           cidade; avisar o cliente

 Chamados           Garantia, refação, troca e SAC, com prazo e            Pós-venda
                    responsável

 Rastreio público   Página que o cliente abre pelo QR ou link e vê a       Cliente (sem
                    etapa do óculos                                        login)



Pessoas (Gestão)

 Submenu            Telas e ações                                 Quem usa

 Funcionários       Cadastro, cargo, equipe, salário fixo         RH
                    (oculto para quem não pode ver)

 Escalas            Quem trabalha em qual evento e dia            RH, gerente

 Metas              Metas por pessoa, equipe e unidade            Diretoria, gerente

 Comissões          Fechamento semanal, aprovação, extrato        RH, financeiro,
                    de cada vendedor (cada um vê só o seu)        vendedores

 Cargos e           O que cada cargo vê e faz                     CEO, administrador
 permissões



Controladoria (Gestão)

 Submenu            Telas e ações                                      Quem usa

 Divergências       Caixa, maquininha, estoque e conciliação           Controladoria,
                    fora do esperado                                   financeiro

 Ocorrências e      Registro, responsável, resolução, valor            Controladoria
 perdas             perdido

 Auditoria          Quem fez o quê e quando, incluindo quem            Controladoria, CEO
                    consultou dados sensíveis

 Indicadores        KPIs de controle por unidade e equipe              Controladoria,
                                                                       diretoria




                                                                                            9 / 10
Inteligência IA (Gestão)

 Submenu                 Telas e ações                                     Quem usa

 Assistente              Perguntas em linguagem natural ("quanto           Todos
                         vendemos em Goiânia esta semana?"),
                         respeitando as permissões

 Recomendações           Melhorias propostas com evidência e               Diretoria
                         impacto; aprovar ou recusar

 Alertas                 Regras de alerta e para quem vão                  Diretoria, gestores

 Leitura de              Fila de fotos de OS, notas e recibos lidas pela   Operação,
 documentos              IA para revisar                                   financeiro

 Relatórios              Relatórios semanais gerados pela IA               Diretoria



Configurações
Marca e identidade visual, franquias e unidades, produtos e tabela de preços, regras de
desconto e comissão, integrações (maquininhas, WhatsApp, ElevenLabs, nota fiscal,
banco) e preferências do usuário.


Pontos para confirmar
Responda direto aqui ou comente em qualquer linha. Com isso fechado, o próximo passo
são as telas.

    O resumo em "Como entendi a operação" está certo? Falta alguma etapa importante?
    Qual é o prazo prometido ao cliente para receber os óculos, e como é a entrega
    quando a equipe não volta à cidade?
    Em que dia sai o lote para o laboratório e em que dia a comissão é paga?
    Existe uma base central ou várias bases regionais para lotes e óculos prontos?
    Cliente sem agendamento também é atendido no evento? Isso é comum?
    Quem libera desconto, e até quanto cada cargo pode dar?
    Os parceiros locais recebem repasse por venda, valor fixo ou nada?
    Falta algum menu ou tela que a operação usa no dia a dia?
    Para as telas: prefere começar pela venda rápida no celular (equipe de praça) ou pela
    Visão geral (diretoria)?




                                                                                            10 / 10

