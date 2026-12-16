# Olhaí! OS · Dados, integridade e indicadores

**05 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Escopo.** Modelo conceitual e lógico candidato, sem DDL ou migração. Cada relação tem um único escritor. Uma leitura combinada pode ser recalculada a partir dos fatos. Os códigos são os de [Domínios e dependências](DOMAIN_MAP.md).

## 1. Relações conceituais

### Pedido, produto e realização

```mermaid
erDiagram
  ENTIDADE ||--o{ UNIDADE : opera
  UNIDADE ||--o{ EVENTO : organiza
  EVENTO ||--|{ TURNO : oferece
  TURNO ||--o{ AGENDA : recebe
  CLIENTE ||--o{ AGENDA : reserva
  AGENDA o|--o| PRESENCA : origina
  CLIENTE o|--o{ PEDIDO : realiza
  PEDIDO ||--|{ ITEM : detalha
  ITEM ||--o{ PAR : individualiza
  PAR ||--|{ COMPONENTE : utiliza
  COMPONENTE ||--o{ RESERVA : compromete
  PAR ||--o| OS : encomenda
  OS ||--|{ CICLO : preserva
  CICLO ||--o{ INSPECAO : registra
  CICLO ||--o{ CUSTODIA : percorre
  CICLO ||--o| ENTREGA : encerra
```

Um encaixe pode ter presença sem agendamento anterior. Venda óptica nominal exige cliente. Venda de pronto em canal futuro só dispensa cadastro se a política aplicável permitir. O gráfico mostra o pedido efetivado. Rascunho vazio pode existir fora dessa cardinalidade. Itens de serviço ou acessório isolado não viram par.

### Dinheiro e evidência

```mermaid
erDiagram
  PEDIDO ||--o{ TITULO : pactua
  PEDIDO ||--o{ INTENCAO : inicia
  INTENCAO ||--o{ TENTATIVA : tenta
  TENTATIVA ||--o{ TRANSACAO : referencia
  TRANSACAO ||--o{ EFEITO : produz
  EFEITO ||--o{ ALOCACAO : distribui
  TITULO ||--|{ PARCELA : desdobra
  PARCELA ||--o{ ALOCACAO : recebe
  EFEITO ||--o{ PARCELA_REPASSE : preve
  PARCELA_REPASSE ||--o{ COMPOSICAO : participa
  LIQUIDACAO ||--|{ COMPOSICAO : agrega
  LIQUIDACAO ||--o{ COTEJO : possui
  LINHA_EXTRATO ||--o{ COTEJO : comprova
  EFEITO ||--o{ LANCAMENTO : fundamenta
  LANCAMENTO ||--|{ PARTIDA : equilibra
```

Cada título exigível tem pelo menos uma parcela, inclusive à vista. A parcela devida pelo cliente e a parcela de repasse esperada da adquirente têm calendários próprios. Dinheiro em espécie segue origem interna de caixa identificada, sem inventar adquirente. Títulos podem ter origem em compras, despesas ou comissões fora do recorte. Uma intenção pode ficar sem tentativa. Um evento recebido antes da identificação fica em área de correlação, sem lançamento definitivo.

## 2. Chaves e fronteira organizacional

- **PK** interna imutável e opaca por registro, preferencialmente UUID. Código legível e referência externa são alternativos e não autorizam acesso. Cliente, lead, ocorrência de captura, atendimento, pedido, item, par, OS, ciclo, pagamento, tarefa e tentativa nunca compartilham a mesma identidade por conveniência.
- **Escopo S** corresponde a organização e entidade jurídica responsável. Para fatos de uma entidade, chave candidata única (S, id). FK composta (S, referência) impede cruzar entidades mesmo com IDs válidos. Unidade, ponto, conta e evento usam referências compostas que preservam a relação pai e filho. Tabelas organizacionais, identidades de login e cadastros compartilhados expressamente autorizados têm escopo próprio documentado. Nunca aceitar escopo vazio como “tudo”.
- **Cliente** nasce no primeiro lead dentro de uma organização e perímetro de tratamento autorizado. Uma relação ClienteEntidade qualifica o uso por entidade, finalidade e vigência. A venda verifica essa relação por FK de escopo. Mesmo cliente pode voltar em outra praça da mesma operação. Outra pessoa jurídica não recebe o cadastro por hierarquia. Se for controladora independente, manter cadastro isolado até justificação e compartilhamento formal. Busca não revela a existência de outra base.
- **Contraparte externa** só entra por atribuição explícita com identificador de vínculo, lados, escopo de campos e validade. Mudar de operador, parceiro ou custodiante não altera fatos antigos. O consolidado autorizado usa contratos de leitura por entidade.
- **Unicidade U** e FKs são garantias candidatas do banco. A seta → abaixo significa referência lógica à PK ou chave composta. Dentro do mesmo banco, materializar FKs de identidade estável, sem cascata destrutiva. Entre domínios, publicar só a chave estável, registrar dependência de migração e impedir que consultas contornem o contrato. Nas fronteiras externas, usar mapeamento e reconciliação, sem prometer FK distribuída.
- **Histórico** com instante de ocorrência UTC, fuso do local, data de negócio, instante de registro no servidor, operador originário, conferente, lançador, dispositivo quando necessário, versão, motivo, correlação e origem. Mudança concorrente usa versão esperada. Regras têm intervalo de vigência sem sobreposição no mesmo escopo, aprovador e versão aplicada no fato.

## 3. Dicionário lógico essencial

Toda relação abaixo herda PK, escopo pertinente e trilha definidos acima. Nomes agrupados representam relações distintas. Restrições de somas e contagens entre linhas exigem transação, bloqueio ou mecanismo equivalente e verificação posterior.

| Dono e relações | Chaves, atributos e integridade |
|---|---|
| ORG · Organização, Entidade, Unidade, Local, Praça, Centro | Entidade → organização. Unidade → entidade. Local → praça. Centro → entidade. U por código e pai. Guardar local do fato, inclusive veículo e depósito |
| IAM · Identidade, Sessão, Vínculo, Papel, Permissão, Concessão | Sessão → identidade e versão de acesso. Vínculo → identidade, S e vigência. Concessão → vínculo, papel, ação, restrição de campo e alvo tipado. U por concessão ativa. Sair de uma equipe invalida o escopo anterior |
| CFG · RegraVersão, Conector, ReferênciaExterna | U por domínio, regra, escopo e início. Referência com ambiente, fornecedor, conta, tipo, ID e versão do mapeamento. Segredo guardado fora da configuração |
| DOC · Documento, VersãoObjeto, VínculoDocumento | Versão → documento, hash, tamanho, tipo, localização privada, classe, chave referenciada, estado de verificação e retenção. U por documento e versão. Relações de acesso tipadas por dono |
| RH e PAT · Pessoa, ContratoLaboral, Equipe, Escala, Ativo, Cessão | Contrato → pessoa e S. Escala → equipe, função, intervalo e evento. Ativo → proprietário. Cessão → ativo, responsável, período e aceite. U por ativo enquanto aberto. Salário segregado |
| RED e EVT · Parceiro, Canal, Ponto, AcordoVersão, Evento, Rota, Orçamento, FechamentoDia | Ponto → S, operador, canal e centro. Acordo → contraparte, ponto e modalidade. Evento → unidade, local, ponto, data, equipe e centro. U por código em S. Fechamento → evento, equipe, turno/dia e revisões. Vários eventos por cidade |
| CLI · Cliente, Contato, ClienteEntidade, Finalidade, RevisãoIdentidade | Identidade de origem → cliente. Contatos múltiplos e compartilháveis. Índice de busca protegido. Correção/fusão revisada conserva mapa de IDs, autoria e opção de desfazer a associação |
| REL · Campanha, Lead, EntradaLead, Conversa, TentativaContato | Lead → cliente, campanha e evento. U por fonte, conta e ID do lead quando inequívoco. Entrada mantém mensagens e origens repetidas. Tentativa → conversa, versão do roteiro, janela e resultado. U por ação e ciclo |
| AGD · Turno, Agendamento, Presença, Atendimento | U por evento e turno. Agendamento → cliente e turno. U por reserva ativa segundo regra. Presença → evento, pessoa, referência de chegada e agendamento opcional. U por agendamento ou referência de encaixe. Atendimento → presença |
| CAT · Produto, SKU, VarianteLente, Tratamento, Compatibilidade, PreçoVersão | U por S e SKU. Combinação de desenho, material, índice e opções por versão do fornecedor. Preço/custo por tabela e vigência. Desenho é exclusivo, tratamento admite vários vínculos |
| FOP · ReceitaVersão, Olho, Medida, EspecificaçãoVersão | Receita → cliente, original privado, emissor, data, revisor. U por versão e OD/OE. Esférico, cilindro, eixo, adição, prisma/base conforme aplicabilidade. Medidas de montagem, DNP/DP e altura em relação separada, unidade explícita. Sem inferir valor ausente |
| VND · Orçamento, Pedido, Item, Par, Componente, AcordoVenda | Pedido → referência de origem, atendimento opcional, evento de venda ou ponto, vendedor original, cliente quando requerido, regra comercial. U por S e referência de origem. Item → pedido e versão de preço. Par → item base e ordinal único. Componente → par, SKU, quantidade, item de origem e custo efetivo. Total não soma componentes já incluídos |
| OS · Ordem, Laboratório, Ciclo, Atribuição, EmbalagemVínculo, Inspeção | U por par encomendado e por código opaco de OS. Ciclo → OS, número, origem de refação, laboratório e versão FOP. U por OS e número, no máximo um ciclo produtivo ativo. Inspeção → ciclo, checklist, parecer, profissional, motivo e prova. Embalagem única enquanto ativa, se adotada |
| CPR · Fornecedor, Cotação, Compra, ItemCompra, Recebimento, Aceite | Aceite → item e entrega, quantidade, estado e conferente. U por entrega, linha e referência de aceite. Soma aceita não excede pedido sem aditamento. Nota e parcela guardam identidade própria |
| EST · LocalEstoque, Peça, Lote, Posição, Reserva, Movimento, Inventário, Reposição | Posição por S, proprietário, custodiante, local, SKU, lote e condição. Peça serializada tem apenas uma reserva ativa. Reserva → componente ou item avulso. Movimento → causa única, tipo, trecho, quantidade e posições. Inventário conserva esperado, contado e diferença |
| LOG · Romaneio, Volume, Trecho, ItemTrecho, Custódia, Retirada, Postagem, Entrega | Volume por evento, dia e ordinal. Trecho → origem e destino. U por trecho, ciclo e tipo de passagem. Retirada versionada distingue destino do evento de venda. U por ciclo e entrega efetivada. Postagem → frete, aceite QG e rastreio. Prova privada |
| PGT · Intenção, Tentativa, Transação, Efeito, Evidência, ContratoCrédito, Contestação | Intenção → pedido, meio e valor. Tentativa → intenção, conta de comerciante e terminal. Transação → tentativa e identificador externo qualificado. Efeito → ocorrência econômica e original quando reversão. U por referência forte e tipo de efeito, incluindo sequência de estorno parcial |
| FIN · Título, Parcela, Alocação, Conta, Lançamento, Partida | Título → origem tipada, credor/devedor, moeda e competência. Parcela → título e vencimento. Alocação → parcela e efeito. U por causa e parcela. Lançamento → fato e livro. Pelo menos duas partidas, débitos iguais aos créditos na mesma moeda e S |
| FIN · RepassePrevisto, Liquidação, Composição, ExtratoLinha, Cotejo | Relações muitos para muitos registram valor aplicado, bruto, taxa, antecipação, ajuste e líquido. U por conta, arquivo/extrato e identificador de linha. Importação sobreposta exige referência de negócio ou revisão |
| FIN · Caixa, SessãoTerminal, Despesa, Rateio, Adiantamento, Reembolso | Caixa por evento/ponto e sessão. Terminal → ativo, conta e vigência. Despesa → fornecedor, evidência, valor, competência e estado pago. Rateio → despesa e centros. Soma exata. Reembolso não duplica obrigação |
| FIS · OperaçãoFiscal, DocumentoFiscal, EventoFiscal | Origem tipada → emitente, regra, natureza e jurisdição. Protocolo e XML privados, chave oficial única quando existir. Cancelamento preserva original. Uma tentativa não equivale a emissão |
| CMS · Meta, FaixaVersão, BaseComissão, Apuração, Ajuste | Base → alocação elegível, pagamento, venda, vendedor e versão gravada. U por parcela econômica elegível e beneficiário admitido. Restringir total elegível ao confirmado. Reprocessar outra semana não cria nova base |
| POS · Chamado, Garantia, Troca, Devolução, Pesquisa | Vínculo a pedido, par e ciclo quando aplicável. Estado, causa, SLA, custo, solução e vínculo à refação ou ao estorno. Troca preserva identificação anterior |
| CSG · LoteConsignado, VendaFinal, Acerto, Contagem | Venda informada → acordo e referência única. Acerto → acordo, ciclo e versão. Separar valor vendido por terceiro e receita própria. Franquia e royalties ficam como fronteiras futuras |
| CTL e TSK · Ocorrência, Ação, Aprovação, Tarefa, Lembrete | Ocorrência → origem tipada, ciclo, risco, perda, dono e prazo. Aprovação → pedido de ação, valor, versão, hash e validade, consumo único. Tarefa ativa única por tipo, origem e ciclo |
| BI e IA · MétricaVersão, Corte, Projeção, SolicitaçãoIA, UsoFerramenta | Projeção identificada por versão, escopo, coorte, filtros e corte. IA guarda finalidade, fonte, versão, aprovação, custo e resultado mínimo. Sem duplicar conteúdo clínico |
| Infraestrutura · ComandoRecebido, Saída, Entrada, Consumo, Trilha | U por chave qualificada de comando, evento por agregado e versão/ordinal, consumo por evento e consumidor. Trilha protegida com ação, sujeito, escopo, horário, motivo e diferenças permitidas |

## 4. Regras locais e estados independentes

**T1 · fechar venda.** Validar versão do orçamento, vendedor, canal e referência. Ordenar posições de estoque por chave. Reservar ou consumir uma vez, individualizar os pares, emitir OS somente se encomenda, registrar acordo, título, eventual intenção, trilha e saída. Qualquer recusa antes do commit invalida o conjunto. Falta de confirmação externa mantém a intenção em aberto. A regra de produção permanece separada.

**T2 · reconhecer efeito.** Bloquear efeito e parcelas em ordem estável. Verificar unicidade da evidência técnica e da operação econômica. Manter confirmação em PGT e alocar no FIN de forma atômica quando identificada. Valor confirmado sem destino inequívoco entra em pendência de identificação, contabilizado em suspense conforme regra aprovada, sem reduzir um saldo arbitrário. Se a atualização falhar, reprocessar a entrada durável. Nunca emitir nova cobrança pela falha de gravação.

**T3 · transferir ou entregar.** Conferir versão de ciclo, custódia anterior, destino, recebimento, inspeção vigente, autorização, instrumento fiscal quando exigido e condição financeira aplicável sob controle de concorrência. Persistir transição, prova e eventual movimento físico. Nenhuma consulta externa ocorre sob bloqueio. Nova revogação, saldo alterado ou reprovação antes da confirmação local invalida a decisão.

| Eixo | Caminho normal e desvios | Guarda decisiva |
|---|---|---|
| Comercial | Rascunho → fechado → em execução → concluído. Cancelamento parcial/total versionado | Itens e termo vigente, histórico de custos |
| Cobrança | Criada → solicitada → incerta ou confirmada, recusada ou expirada | Evidência confiável, consulta antes de repetir |
| Título | Aberto → parcial → quitado. Reversões por lançamento, crédito ou disputa em eixo distinto | Alocações líquidas e política de reversão |
| Repasse e conciliação | Previsto → parcial → liquidado. Conciliação independente, pendente, divergente ou conciliada | Composição e cotejo pelo valor |
| OS e custódia | Criada → liberada → em produção → retornada. Local atual deriva do último aceite e trânsito | Um trecho aberto por peça no ciclo, sem salto de aceite |
| Qualidade e entrega | Pendente → aprovada ou reprovada. Retirada preparada → comprovada ou redirecionada | Refação abre outro ciclo e invalida liberação anterior. Entrega original permanece se a refação for pós-garantia |
| Fiscal | A apurar → pendente → autorizada, rejeitada, contingenciada ou cancelada | Protocolo ou procedimento homologado |
| Controle | Ocorrência aberta → atribuída → resolvida → encerrada. Aprovação solicitada → decidida ou expirada | Prova e responsável, aprovação não consome a ação duas vezes |

**Concorrência.** Para peça identificada, exclusividade da reserva ativa e transição condicional sobre a posição vigente. Para SKU fungível, decrementar somente se houver quantidade livre suficiente no mesmo recorte. Movimentos de duas posições seguem ordem canônica. O saldo disponível é o físico vendável no local menos reservas ativas ainda não consumidas e bloqueios disjuntos. Em trânsito não compõe o físico disponível do destino. Na venda, a peça sai da oferta uma única vez. Na expedição, mudar a custódia sem reduzir a oferta de novo. U por causa de movimento, inclusive em reenvio manual. Prazo de reserva e tratamento de sinal após expiração exigem H05. Em conflito de versão, reler e revisar. Repetir a transação completa apenas para erro transitório seguro. Não usar última escrita vence.

**Precisão.** BRL em centavos inteiros com faixa verificada, ou decimal exato compatível. Taxas e custos unitários em decimal com precisão explicitada. Proibir ponto flutuante para dinheiro. Guardar moeda, taxa contratada, bruto, líquido e versão de arredondamento. Proposta para rateio de centavos residuais por maiores frações e desempate pelo ID fixo do centro. R$ 100 divididos igualmente por três resultam em R$ 33,34, R$ 33,33 e R$ 33,33. Validar a regra de arredondamento com FIN. Nunca compensar moedas ou entidades diferentes.

**Limites cruzados.** Soma líquida alocada por efeito entre zero e o confirmado alocável. Soma por parcela entre zero e o exigível ajustado. Reversão referencia a alocação original e não a supera. Excesso fica em crédito ou suspense sob regra aprovada. Um estorno parcial não reabre dívida automaticamente. Validar efeito na obrigação e na comissão. Fechamento de venda, comissão operacional e reconhecimento contábil são decisões diferentes. Modelo proposto de partidas equilibradas é auxiliar de gestão, sujeito a H10.

## 5. Exemplo verificável sem execução

Pedido P de R$ 700, dois pares sob encomenda, uma linha de quantidade dois ou duas linhas. Cada par identifica sua armação e respectivos componentes. Duas ordens e dois QR. Um pagamento confirmado de R$ 200 deixa R$ 500 em aberto. Um segundo pagamento confirmado de R$ 500 na retirada zera o saldo comercial. Se a adquirente descontar R$ 15 sobre o segundo recebimento, o líquido esperado é R$ 485, sem reabrir R$ 15 ao cliente. O valor da taxa aqui é fictício. Um crédito apenas aprovado manteria o estado correspondente sem marcar repasse.

Cruzar diretamente dois pares com dois pagamentos produz quatro linhas. Somar o total do pedido nessas linhas daria R$ 2.800 e somar os pagamentos daria R$ 1.400. A leitura correta agrega os pares por pedido e os efeitos por pedido **antes** de combinar com P. O resultado é uma venda de R$ 700, dois pares, R$ 700 pagos e uma conversão de cliente elegível. Dois pagamentos legítimos de R$ 350 também totalizam R$ 700. Eliminar valores monetários repetidos por igualdade seria incorreto.

## 6. Contrato das leituras

Fuso do evento, corte explícito, versão da métrica, entidades e filtros autorizados, fontes, última atualização e pendências acompanham toda resposta. Intervalos fechados no início e abertos no fim. Denominador zero retorna “não aplicável”. R é recorte autorizado por entidade, canal, ponto, evento e equipe, refinado na tabela. **O** indica consulta operacional corrente. **P** é projeção proposta em até 5 minutos durante operação saudável. **F** é fechamento com versão e reapuração explícita. Se atrasar, rotular a defasagem. Nenhum desses prazos foi medido.

| Indicador | Fonte e cálculo | Recorte, período e atualização |
|---|---|---|
| CPL, agenda, confirmação | REL e AGD. Gasto único atribuído ÷ leads válidos. Reservas elegíveis ÷ leads elegíveis. Confirmados ÷ agendados | R e campanha, coorte de entrada, P. Janela de atribuição pendente |
| Comparecimento e conversão | AGD, CLI e VND. Presentes agendados ÷ agendados. Exibir presentes confirmados ÷ confirmados. Compradores únicos atendidos ÷ clientes atendidos elegíveis | R, turno e evento, P. Separar encaixes. Vincular venda ao atendimento |
| Pedidos, pares e faturamento comercial | VND. Contar pedidos elegíveis, somar pares líquidos, somar valores após desconto e cancelamentos aplicáveis uma vez por pedido | R e vendedor, período de venda, P. Correções versionadas |
| Ticket, pares por pedido e mix | VND e CAT. Valor comercial ÷ pedidos, pares ÷ pedidos e pares por desenho ÷ pares com desenho conhecido | R, coorte de venda, P. Tratamentos em série própria |
| CAC, ROAS e ROI | REL, FIN e VND. Custo atribuível ÷ novos clientes pagantes. Vendas atribuídas ÷ mídia. Retorno líquido do investimento ÷ investimento | R e campanha, coorte e janela comuns, F. Pesos por venda somam um ou saldo sem atribuição explícito |
| Recebido, carteira e repasse | PGT e FIN. Efeitos confirmados líquidos no período, exigível em aberto no corte, repasses previstos menos liquidados | R por conta, período de efeito ou posição na data, O para saldo, F para reconciliação |
| Caixa e resultado | FIN, VND, FIS, CMS e EST. Fundo mais entradas em dinheiro menos saídas. Receita própria líquida por competência menos CMV, despesas e rateios cabíveis sem duplicar deduções | R e centro de resultado, dia/competência, F. Lucro final só com apuração completa |
| Comissão e performance | CMS, FIN e VND. Base confirmada elegível por alocação × faixa versionada, mais ajustes. Ranking por regra própria | Vendedor e evento de origem, quarta a domingo, F para comissão e P para ranking. H02 e H16 |
| Estoque vendido, cobertura e acurácia | EST, VND e OS. Conciliar componentes comprometidos por par. Disponível ÷ consumo médio diário. Posições sem diferença ÷ posições contadas | R por proprietário/local/SKU, corte e janela definidos, O e inventário F |
| Produção, atraso e refação | OS e LOG. OS vencidas abertas no corte, taxa por elegíveis, OS distintas com refação ÷ OS elegíveis, ciclos e custos à parte | Laboratório e lote, coorte de envio e prazo versionado, P |
| Entrega e pós-venda | LOG e POS. Pares entregues por ciclo elegível, mediana e p90 entre venda e entrega inicial, chamados por par entregue | R por destino e por origem separados, coorte de venda com pendentes, P |
| Consignado e reposição | CSG e EST. Venda final ÷ recebido em unidades. Necessidade = maior entre zero e alvo menos livre menos trânsito confirmado de entrada | Ponto, lote e acordo por ciclo, P. Acerto em F |
| Receita de rede | RED, CSG, VND e FIN. Agregar separadamente venda final da rede, fornecimento e receita própria. Eliminar operações internas identificadas quando aplicável | Entidade autorizada e canal por competência, F. Exige H20/H23 |
| Risco e perda | CTL e FIN. Somar exposição em aberto por incidente distinto e perdas confirmadas em série separada | R e natureza, saldo no corte e perda por data, P/F |

**Controle de totais.** AC71 prevê 315 × R$ 700 = R$ 220.500. Na coorte sintética, R$ 94.500 recebidos mais R$ 126.000 em aberto. Recife, Olinda e Jaboatão somam o mesmo total. A coorte de 300 OS é outra população. Não somar custos de mídia tanto por origem de campanha quanto por despesa no FIN.

## 7. Evolução e ciclo de vida

1. Começar com consultas paginadas e visões autorizadas de granularidade explícita. Indexar FKs e acessos medidos, em especial S + evento + turno + estado, S + ponto + SKU, S + laboratório + etapa + prazo, referência econômica qualificada e tarefas por responsável e vencimento. Índice parcial de pendências somente com distribuição que o justifique. Evitar índice clínico global. Medir custo das escritas.
2. Orçar tempo e conexões de leitura, impor paginação estável por data e ID e separar exportações. Materializar por corte e versão quando o p95 justificar. Comparar somas e contagens por S com a fonte. Reprocessar a partir de marcador durável. Réplica ou armazém analítico requer demanda demonstrada.
3. Migrar expandindo primeiro, com contrato antigo e novo, opcionalidade transitória e um escritor lógico. Preencher em lotes idempotentes com marca de progresso. Conferir órfãos, hashes, somas e amostras por escopo. Mudar leitores gradualmente, aguardar clientes antigos e filas offline. Contrair só após ausência de tráfego legado na janela aprovada, restauração ensaiada e autorização. Se a mudança for aditiva, reverter primeiro a aplicação. Depois de perda semântica, corrigir em frente ou restaurar em paralelo com reconciliação.
4. Exemplo de migração para par individual. Uma linha histórica com quantidade dois e uma única OS não prova quais peças existiam. Criar associação pendente, preservar código original e impedir inferência automática. Migrar apenas vínculos comprovados. A transformação não fabrica OS retroativas.
5. Aplicar matriz de retenção em [Segurança, privacidade e inteligência](SECURITY_ARCHITECTURE.md). Vencimento inicia revisão de guarda, anonimização efetiva ou descarte com registro. Excluir cópias de busca, cache, exportação e objetos conforme finalidade. Reaplicar supressões em restaurações. Limitar JSON ao conteúdo externo versionado e minimizado ou metadados não críticos, com esquema e limite. Não modelar preço, alçada, saldo ou custódia em EAV.

**Referências técnicas consultadas em 15/12/2026.** PostgreSQL sobre [restrições e limites de CHECK](https://www.postgresql.org/docs/current/ddl-constraints.html), [isolamento de transações](https://www.postgresql.org/docs/current/transaction-iso.html) e [precisão numérica](https://www.postgresql.org/docs/current/datatype-numeric.html). [Parallel Change, de Martin Fowler](https://martinfowler.com/bliki/ParallelChange.html) fundamenta a compatibilidade na transição. Ver [Contratos e integrações](INTEGRATION_CONTRACTS.md), [Continuidade, desempenho e capacidade](RESILIENCE_AND_SCALABILITY.md) e [Verificações de arquitetura](ARCHITECTURE_FITNESS_TESTS.md).
