# Olhaí! OS · Domínios e dependências

**04 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Proposta de 28 contextos lógicos.** Cada linha delimita o vocabulário e o dono de uma decisão. Vários contextos podem compartilhar um pacote físico enquanto mantiverem seus contratos. Não há compromisso com 28 equipes, serviços ou menus. A interface pode reunir uma tarefa de cobrança e uma OS no mesmo cartão sem adquirir autoridade sobre nenhum dos dois registros.

## 1. Mapa de contextos

| Dono | Responsabilidade, entidades e dados oficiais | Regra que deve permanecer verdadeira | Operações públicas candidatas |
|---|---|---|---|
| ORG | Organização, entidade jurídica, unidade, praça, local e centro de resultado | Uma unidade pertence à entidade vigente. Mudança não reescreve o passado | Vincular unidade, resolver vínculo |
| IAM | Conta, vínculo, papel, permissão, atribuição, sessão e MFA | Negar sem vínculo atual ou escopo explícito | Autorizar, convidar, revogar |
| CFG | Versão de configuração, preferência, conector e ambiente | Vigências sem colisão, segredo só por referência | Publicar versão, consultar vigência |
| DOC | Objeto privado, versão, hash, tipo e vínculo de origem | Sem acesso pelo caminho do objeto. Preservar original | Receber, verificar, disponibilizar |
| RH | Funcionário, vínculo laboral, escala, equipe, treinamento, salário e histórico | Desligamento conserva autoria. Não sobrepor alocações incompatíveis | Escalar, iniciar desligamento |
| PAT | Ativo patrimonial, série, veículo, terminal físico, manutenção e cessão | Um responsável vigente por ativo. Separar mercadoria | Entregar, recolher, conferir |
| RED | Parceiro, ponto, canal, acordo, território, revendedor, implantação | Contrato vigente antes de exposição real | Qualificar, habilitar ponto, suspender |
| EVT | Evento, calendário, rota, equipe escalada por evento, capacidade planejada, orçamento e fechamento operacional | ID de evento independe da cidade. Fechar dia não quita pendência | Planejar, abrir, encerrar dia |
| CLI | Cadastro do cliente, contatos, preferências de contato e registros de finalidade | Um cadastro confirmado no universo permitido. Telefone compartilhado não funde pessoas | Localizar, associar, revisar duplicata, revogar contato |
| REL | Campanha, gasto de mídia atribuído, lead, origem, conversa, tentativa de voz, confirmação de contato e opt-out operacional | Um lead por origem externa inequívoca, preservar interações. Revalidar antes do envio | Captar, qualificar, transferir, programar contato |
| AGD | Turno, vaga, agendamento, confirmação da vaga, presença, fila e atendimento não clínico | Capacidade por evento e turno. Uma chegada por atendimento | Reservar, reagendar, marcar chegada |
| CAT | Produto, SKU, lente, tratamento, compatibilidade, preço, promoção e custo tabelado | Versão aplicável e combinação válida na data da oferta | Consultar combinação, publicar tabela |
| FOP | Receita, versão, medidas OD/OE, revisão e especificação de montagem | Distinguir zero de ausente. Só revisão humana libera especificação | Registrar, revisar, fornecer recorte técnico |
| CPR | Fornecedor, cotação, compra, item, recebimento e divergência | Só quantidade aceita uma vez. Preservar papéis de quem compra, recebe e confere | Pedir, receber parcialmente |
| EST | Saldo por SKU, proprietário, local, peça, reserva, transferência de mercadoria, inventário e reposição | Sem dupla alocação, movimento compensatório, trânsito não disponível | Reservar, consumir, transferir, aceitar, contar |
| VND | Orçamento, pedido, item, par individual, componentes, vendedor e condição pactuada | Não recalcular venda antiga pela tabela de hoje. Separar prontos e encomendas | Orçar, fechar, cancelar parcialmente |
| OS | Ordem de serviço, QR, vínculo de embalagem, laboratório, fila de produção, ciclo, inspeção e refação | Uma OS por par sob encomenda. Ciclo reprovado não libera | Emitir, atribuir, produzir, inspecionar, refazer |
| PGT | OlhaíPay, intenção, tentativa, transação, evidência, crédito de parceiro, efeito, estorno e disputa | Evidência repetida não cria outro efeito. Aprovação de crédito não confirma dinheiro | Iniciar, correlacionar, confirmar, propor estorno |
| FIN | Títulos, alocações, razão, caixa, conta de terminal, despesas, adiantamentos, rateio, liquidação, extrato, conciliação e DRE | Lançamentos equilibrados, sem dupla baixa ou segunda obrigação de despesa paga | Abrir título, alocar, conciliar, fechar caixa |
| FIS | Operação fiscal, emitente, XML, protocolo, contingência e cancelamento | Aplicar regra validada por operação. PDF não comprova emissão | Solicitar, consultar, registrar protocolo |
| LOG | Romaneio, volume, trecho, custódia de par em produção, expedição, ponto de retirada, entrega, frete e rastreio | Confirmar cada par no destino. Um ciclo de entrega elegível por vez | Despachar, conferir, habilitar retirada, entregar |
| POS | Chamado, ajuste, troca, devolução, garantia, satisfação e reativação | Chamado não altera por si pagamento ou qualidade | Abrir, solicitar refação, resolver, pesquisar satisfação |
| CMS | Metas, elegibilidade, apuração, extrato de comissão, ajuste e regra de desempenho | Uma base por parcela elegível do vendedor original, sem recalcular histórico | Definir meta, apurar, ajustar |
| CSG | Remessa consignada, sell-out informado, acerto, saldo de exposição e prestação de contas | Separar atacado, venda final e propriedade. Um acerto por acordo e ciclo | Registrar venda informada, conferir ciclo |
| CTL | Ocorrência, risco, perda confirmada, atribuição, aprovação e consulta da trilha protegida | Proibir autoaprovação indevida. Encerrar requer justificativa | Registrar, atribuir, decidir, auditar |
| TSK | Tarefa, dependência, checklist interno da tarefa, lembrete, notificação, prazo e histórico | Uma tarefa ativa por tipo, origem e ciclo. Conclusão não liquida ato | Atribuir, delegar, reabrir, escalonar |
| BI | Definição de métrica, coorte, corte, projeção, ranking, relatório e fila analítica | Somente leitura de fatos autorizados. Sem dado clínico identificável | Consultar indicador, explicar origem, exportar |
| IA | Sessão de assistente, intenção, execução de ferramenta, extração OCR, avaliação e custo | Contexto mínimo, validação e aprovação. Não possui estado de domínio | Consultar, sugerir, produzir rascunho, solicitar ação |

## 2. Integração, acesso e continuidade

A coluna de consumo lista os fatos mínimos de integração, inclusive os que apenas invalidam uma leitura local. Emissão de fato não transfere autorização. Permissões abaixo são **predicados a validar**, nunca concessões por cargo. As capacidades em expansão seguem a prioridade de B. Quando um módulo falha, operações independentes podem prosseguir desde que suas próprias guardas estejam disponíveis.

| Dono | Publica | Consome | Condição de acesso | Indisponibilidade | Expansão |
|---|---|---|---|---|---|
| ORG | UnidadeAlterada | — | Hierarquia delegada | Travar escopo incerto | Novas entidades por vigência |
| IAM | AcessoRevogado | VinculoEncerrado | Administração delegada, separada de conteúdo | Bloquear ações protegidas | Federação após validar revogação |
| CFG | RegraPublicada | — | Mudança autorizada por domínio | Manter versão válida ou travar | Ativação gradual por ponto |
| DOC | ArquivoValidado | AcessoRevogado | Titular da tarefa mais política do dono | Suspender uso da prova ausente | Arquivo por classe e retenção |
| RH | VinculoEncerrado | — | RH e escala atribuída separados | Congelar novas escalas, proteger desligamento | Integração de folha |
| PAT | AtivoTransferido | VinculoEncerrado | Responsável pelo ativo | Conferir manualmente, sem nova cessão incerta | Frota e manutenção |
| RED | PontoSuspenso | UnidadeAlterada | Gestor do acordo ou ponto próprio | Bloquear o ponto, preservar acerto assistido | B2B, quiosque e franquia |
| EVT | EventoAlterado | PontoSuspenso | Evento ou equipe delegada | Sem novas aberturas incertas, registrar referências | Várias bases regionais |
| CLI | ContatoRevogado | — | Finalidade e carteira | Não criar duplicata automática | Vínculos entre cadastros com revisão |
| REL | LeadCaptado, ContatoRealizado | ContatoRevogado, VagaConfirmada, PresencaRegistrada, VendaFechada, RetiradaElegivel | Carteira, campanha e permissão do canal | Atendimento manual autorizado, suspender automação | Trocar canal, CRM ou modelo de voz |
| AGD | VagaConfirmada, PresencaRegistrada | EventoAlterado | Agenda do evento, agente delegado | Lista manual mínima, revalidar capacidade | Outros canais de agenda |
| CAT | PrecoPublicado | RegraPublicada | Catálogo permitido, custos protegidos | Impedir preço sem vigência | Tabelas por canal |
| FOP | EspecificacaoRevisada | ArquivoValidado | Profissional habilitado ou mínimo atribuído | Travar fabricação dependente | Instrumentos validados por categoria |
| CPR | CompraRecebida | ArquivoValidado | Compra e recebimento separados por ação | Não liberar saldo novo | Cotações e ranking |
| EST | EstoqueMovido, DivergenciaFisica | CompraRecebida, PontoSuspenso | Local, equipe e operação | Bloquear compromisso ou baixa sem confirmação | Lotes fungíveis e abastecimento distribuído |
| VND | VendaFechada, VendaCorrigida | PrecoPublicado | Operador do canal e limite de desconto | Somente rascunho quando incerto | PDV reduzido e venda remota autorizada |
| OS | OrdemCriada, QualidadeRegistrada, PrazoAlterado | EspecificacaoRevisada, VendaCorrigida | Ordem atribuída, inspeção por habilitado | Impedir despacho ou entrega afetados | Mais laboratórios e SLAs |
| PGT | EfeitoConfirmado, EfeitoRevertido | VendaCorrigida, AtivoTransferido | Venda, conta e meio permitidos | Intenção pendente, meio alternativo só após avaliar duplicidade | Outros adquirentes por adaptador |
| FIN | ValorAlocado, DiferencaFinanceira, CaixaConferido | EfeitoConfirmado, EfeitoRevertido, CompraRecebida, ComissaoApurada, AcertoApurado | Entidade, centro, conta e alçada | Preservar evidências, travar baixa e fechamento final | Controladoria financeira e previsão |
| FIS | FiscalResolvido | VendaFechada, VendaCorrigida, EstoqueMovido | Emissor e operação autorizados | Travar ato sujeito à regra sem contingência | Novas jurisdições após validação |
| LOG | CustodiaAceita, RetiradaElegivel, EntregaComprovada | QualidadeRegistrada, PrazoAlterado, ValorAlocado, FiscalResolvido | Remessa, ponto ou OS atribuída | Sem aceite presumido ou retirada sem prova | Transportador e retorno direto |
| POS | ChamadoAberto | EntregaComprovada, PrazoAlterado | Carteira de atendimento e entrega atribuída | Protocolo manual, sem encerramento fictício | Certificado e portal mínimo |
| CMS | ComissaoApurada | ValorAlocado, EfeitoRevertido, VendaCorrigida | Extrato próprio ou alçada específica | Suspender fechamento de comissão | Incentivos independentes de comissão |
| CSG | AcertoApurado | EstoqueMovido, VendaFechada, PontoSuspenso | Acordo, ponto, operador | Bloquear nova exposição e reservar acerto | Franquia só com contrato distinto |
| CTL | OcorrenciaAberta, DecisaoEmitida | DivergenciaFisica, DiferencaFinanceira, ChamadoAberto | Investigação e aprovação segregadas | Bloquear exceções dependentes. Trilha crítica local continua necessária | Indicadores e auditoria externa restrita |
| TSK | TarefaVencida | OcorrenciaAberta, AcessoRevogado, PrazoAlterado | Destinatário ou gestor delegado | Usar pendência no domínio, recuperar fila | Recorrência e múltiplas visões |
| BI | ProjecaoAtualizada | VendaFechada, VendaCorrigida, ValorAlocado, PresencaRegistrada, QualidadeRegistrada, EntregaComprovada, AcertoApurado, EstoqueMovido | Métrica, campo e escopo com autorização própria | Marcar defasagem, manter transações | Materializar mediante carga medida |
| IA | SugestaoProduzida | ArquivoValidado, TarefaVencida | Interseção do usuário com a ferramenta | Continuar sem IA | Modelo substituível e novas avaliações |

**Regras de composição.** Um consumidor pode receber evento de integração de contexto posterior sem importar o seu código. O contrato de evento é versionado e de propriedade do publicador. Uma ocorrência é persistida pelo CTL, mesmo que a solicitação venha de EST ou FIN. Clientes e consentimentos pertencem a CLI. REL registra o contato e solicita a CLI a revogação em transação coordenada. AGD é a única fonte da vaga. O fechamento do evento em EVT referencia o parecer de caixa em FIN e o inventário em EST. Nenhum módulo precisa conhecer tabelas do outro.

**Fronteira física.** EST responde por quantitativos, transferência da mercadoria vendável e situação da peça no estoque. LOG responde pela custódia da encomenda e da remessa. Quando a mesma leitura exige os dois, T3 registra a mudança de custódia e o movimento necessário pela mesma referência física. Uma peça já comprometida não sofre outra baixa comercial ao viajar. Em caso de ambiguidade, separar e abrir divergência.

**Produtos de leitura.** BI pode receber fatos também por visões publicadas especificamente para métricas, descritas no documento de dados. Vagas, faturamento, ranking e saldos mostrados no Workspace são produtos de leitura distintos. As telas de retirada consultam a mesma entrega de LOG. Um chamado de POS solicita a intervenção de OS, que conserva o ciclo técnico.

## 3. Matriz de dependências síncronas

Linha chama coluna. **L** autoriza consultar a porta pública com o escopo da operação. **–** proíbe dependência síncrona direta. **·** é o próprio contexto. As duas metades formam uma única matriz. Proibido em todas as células externas gravar tabelas, importar repositório interno ou desviar a guarda do dono. A posição ordinal é topológica. Só há consulta de contexto anterior, portanto o grafo proposto de chamadas diretas entre domínios não tem ciclos. FF-01 deverá verificar o grafo implementado.

### Bloco A · de ORG a CPR

| Origem | ORG | IAM | CFG | DOC | RH | PAT | RED | EVT | CLI | REL | AGD | CAT | FOP | CPR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORG | · | – | – | – | – | – | – | – | – | – | – | – | – | – |
| IAM | L | · | – | – | – | – | – | – | – | – | – | – | – | – |
| CFG | L | – | · | – | – | – | – | – | – | – | – | – | – | – |
| DOC | L | – | – | · | – | – | – | – | – | – | – | – | – | – |
| RH | L | – | – | L | · | – | – | – | – | – | – | – | – | – |
| PAT | L | – | – | – | L | · | – | – | – | – | – | – | – | – |
| RED | L | – | – | L | – | – | · | – | – | – | – | – | – | – |
| EVT | L | – | – | – | L | L | L | · | – | – | – | – | – | – |
| CLI | L | – | – | – | – | – | – | – | · | – | – | – | – | – |
| REL | – | – | – | – | – | – | – | L | L | · | – | – | – | – |
| AGD | – | – | – | – | – | – | – | L | L | – | · | – | – | – |
| CAT | L | – | L | – | – | – | – | – | – | – | – | · | – | – |
| FOP | – | – | – | L | – | – | – | – | L | – | – | – | · | – |
| CPR | – | – | – | L | – | – | – | – | – | – | – | L | – | · |
| EST | L | – | – | – | – | – | L | – | – | – | – | L | – | – |
| VND | – | – | – | – | – | – | L | L | L | – | L | L | – | – |
| OS | – | – | – | L | – | – | – | – | – | – | – | – | L | – |
| PGT | – | – | – | L | – | L | – | – | – | – | – | – | – | – |
| FIN | L | – | – | – | – | – | – | – | – | – | – | – | – | L |
| FIS | L | – | – | L | – | – | – | – | – | – | – | – | – | – |
| LOG | – | – | – | – | – | – | – | L | – | – | – | – | – | – |
| POS | – | – | – | – | – | – | – | – | L | – | – | – | – | – |
| CMS | – | – | – | – | L | – | – | – | – | – | – | – | – | – |
| CSG | – | – | – | – | – | – | L | – | – | – | – | – | – | – |
| CTL | L | L | – | L | – | – | – | – | – | – | – | – | – | – |
| TSK | L | L | – | – | – | – | – | – | – | – | – | – | – | – |
| BI | L | L | – | – | – | – | – | – | – | – | – | – | – | – |
| IA | – | L | – | L | – | – | – | – | – | – | – | – | – | – |

### Bloco B · de EST a IA

| Origem | EST | VND | OS | PGT | FIN | FIS | LOG | POS | CMS | CSG | CTL | TSK | BI | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORG | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| IAM | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| CFG | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| DOC | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| RH | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| PAT | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| RED | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| EVT | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| CLI | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| REL | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| AGD | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| CAT | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| FOP | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| CPR | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| EST | · | – | – | – | – | – | – | – | – | – | – | – | – | – |
| VND | – | · | – | – | – | – | – | – | – | – | – | – | – | – |
| OS | – | L | · | – | – | – | – | – | – | – | – | – | – | – |
| PGT | – | L | – | · | – | – | – | – | – | – | – | – | – | – |
| FIN | – | L | – | L | · | – | – | – | – | – | – | – | – | – |
| FIS | – | L | – | – | – | · | – | – | – | – | – | – | – | – |
| LOG | – | – | L | – | L | L | · | – | – | – | – | – | – | – |
| POS | – | L | – | – | – | – | L | · | – | – | – | – | – | – |
| CMS | – | L | – | – | L | – | – | – | · | – | – | – | – | – |
| CSG | L | L | – | – | – | – | – | – | – | · | – | – | – | – |
| CTL | – | – | – | – | – | – | – | – | – | – | · | – | – | – |
| TSK | – | – | – | – | – | – | – | – | – | – | – | · | – | – |
| BI | – | – | – | – | – | – | – | – | – | – | – | – | · | – |
| IA | – | – | – | – | – | – | – | – | – | – | – | – | L | · |

A matriz governa **dependências de código entre módulos**. Aplicação, controle de identidade, trilha, persistência, relógio e transporte ficam fora desse grafo. Um coordenador de aplicação chama operações públicas de vários donos sem ser importado por eles. Contexto de autorização já verificado acompanha cada chamada e o dono revalida recurso e estado. Autorização no ingresso não dispensa validação por registro. Somente uma porta de consulta publicada e específica pode sustentar as projeções de BI. O acesso nunca equivale a consulta arbitrária ao banco.

| Caso de uso autorizado | Participantes coordenados | Escrita simultânea ou diferida |
|---|---|---|
| Cadastro, preferência e agenda | CLI, REL, AGD, EVT | Registrar origem e vínculo. Reagendamento altera as duas capacidades atomicamente. Contato é posterior |
| Fechar pedido | VND, CAT, EST, OS, FIN, PGT e referências de FOP | T1 local. Excluir entrega de mensagem e captura externa |
| Resolver pagamento | PGT e FIN | T2 local. CMS consome base elegível. FIN reconhece obrigação aprovada uma vez |
| Receber e entregar | OS, LOG, EST, FIN, VND, FIS conforme obrigação | T3 protege decisão e prova. POS acompanha posteriormente |
| Entrada de compra | CPR, EST e FIN | Aceite e quantidade localmente juntos. Título quando documento e regra o justificarem |
| Desligar | RH, IAM, PAT e TSK | RH e IAM em corte crítico conjunto. Recolhimento e redistribuição posteriores |
| Aprovar exceção | CTL e dono da operação | Decisão vinculada ao conteúdo. Consumo e ação crítica no mesmo compromisso |
| Consultar com IA | IAM, IA, DOC e porta específica do domínio | A aplicação invoca a ferramenta. O modelo não ganha dependências diretas |

**Ciclos de negócio sob controle.** FIN publica ValorAlocado para CMS. CMS publica ComissaoApurada para FIN reconhecer uma obrigação de comissão. Essa obrigação é de natureza distinta do recebimento do cliente, logo não volta a disparar elegibilidade. O mesmo filtro separa compra recebida de entrada já aplicada, opt-out de solicitação de contato e tarefa de ato crítico. Eventos originados na mesma transação podem chegar depois. Cada consumidor verifica tipo, ciclo, versão e identidade do efeito. Proibir reemissão do mesmo fato em resposta a si próprio. Detectar repetição por causalidade e encaminhar a CTL.

## 4. Cobertura de navegação e subdomínios de B §2

| Cluster | Submenus e donos funcionais | Módulo legado do anexo A §2 |
|---|---|---|
| WKS | MNA, TSK, lembretes e notificações em TSK. Agenda pessoal reúne AGD e RH | Transversal |
| DSH | PCG, PEV, PRD, KPI e detalhamento em BI | 01 |
| COM | MKT, CRM, CVS, BDR e contato de CNF em REL. AGD e vaga confirmada em AGD. CLI, VND, PRFMC em CLI, VND e BI com metas de CMS | 02, 04 e 05 |
| FIN | PGT em PGT. COB, CXR, CXP, CXA, DES, CON e DRE em FIN. FIS em FIS. MAQ separa ativo PAT de conta FIN e tentativa PGT | 06, 07 e 08 |
| OPE | OS, LAB, QLD e KPR em OS. EST, CPR e FOP em seus contextos. LOT, EXP e LOG em LOG | 05 e 09–12 |
| EVT | CAL, RTA e EVE em EVT. CID em ORG. PAR em RED. EQP em RH, alocação em EVT. ORC em EVT com realizado de FIN | 03 |
| POS | ENT e RAS em LOG. SAC, GAR e TRO em POS. REF técnico em OS a pedido de POS | 12 e 14 |
| RDE | PNT, B2B, REV e FRQ em RED. CSG em CSG. ABS em EST. Implantação em RED. Royalties ficam futuros | Extensão |
| RH | FUN e ESC em RH. MET e CMS em CMS. ADI e REE em FIN com vínculo RH | 13 |
| CTL | DVG, OCO, PER, AUD e APR em CTL. KCT em BI. PAT em PAT | 15 |
| IA | AST, REC, HIA e OCR em IA. AUT usa aplicação com autorização. ALR em CTL ou TSK. DOC em DOC. RPT em BI | Transversal |
| CFG | ORG em ORG, CAT em CAT, ACL e SEG em IAM, REG no dono com versão em CFG, API e PRF em CFG | 15 |

As denominações técnicas acima complementam siglas de produto sem reaproveitar IDs de requisito. O checklist externo de abertura continua fora do aplicativo. A referência à IA no menu não transforma a IA na proprietária de relatórios, arquivos ou permissões.

**Verificação futura.** Uma nova aresta exige caso de uso, dono, escopo, efeito se cair, decisão sobre consistência e revisão do grafo. Se a aresta fechar um ciclo, mover a coordenação para a aplicação, consumir um fato específico ou rever uma fronteira mal traçada antes de aceitar a mudança.

Ver [Arquitetura de referência V1](ARCHITECTURE_BLUEPRINT_V1.md), [Dados, integridade e indicadores](DATA_ARCHITECTURE.md), [Contratos e integrações](INTEGRATION_CONTRACTS.md) e [Segurança, privacidade e inteligência](SECURITY_ARCHITECTURE.md).
