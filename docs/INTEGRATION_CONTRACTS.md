# Olhaí! OS · Contratos e integrações

**06 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Contratos candidatos v1.** As assinaturas abaixo descrevem comportamentos internos para revisão. Não são rotas implantadas nem documentação de fornecedores. O domínio de origem define o significado de cada dado. Os identificadores C01–C17 são locais a este documento.

## 1. Regras comuns

- Entrada por canal autenticado com versão de contrato, operação, referência estável de origem, correlação e versão esperada em mudanças. O servidor resolve identidade, vínculo atual, organização, entidade, unidade, evento, ponto e conta. Os alvos pedidos pelo cliente são validados novamente. Para serviço, validar a identidade técnica e a delegação da tarefa.
- Tipos lógicos comuns incluem ID opaco, instante UTC com fuso de negócio, valor em centavos inteiros e moeda, quantidade positiva na unidade declarada, enumeração fechada de comando e referência privada de evidência. Validar obrigatoriedade, tamanho, formato e campos permitidos. Rejeitar campos extras de escrita. Não registrar telefone, CPF, token, QR ou segredo em URL, log ou métrica.
- Resultado mínimo com ID, versão, estado confirmado ou pendente, data do registro, próxima ação permitida e correlação. Consultas recebem recorte e cursor opaco vinculado a filtros e escopo. Ordenação estável, limite proposto de 50 itens por página e máximo de 100. Exportação grande em trabalho separado com expiração e nova autorização ao baixar.
- Em HTTP usar OpenAPI para fronteiras consumidas, JSON Schema para mensagens e exemplos sintéticos. Validar suporte das ferramentas antes de fixar a versão do padrão. Adiar AsyncAPI até existir consumidor assíncrono independente que justifique o custo. Chamadas internas usam contratos de módulo, sem rede obrigatória.
- Erros seguem o formato Problem Details em HTTP com código de negócio, resumo seguro, correlação, campos corrigíveis e indicação de repetição. 400 formato, 401 sessão inválida, 403 ação negada, 404 recurso não visível quando necessário, 409 conflito de versão ou identidade, 422 regra não satisfeita, 429 limite e 503 dependência indisponível. 202 significa aceito para processamento após persistência durável. Não significa pago, recebido ou entregue.
- Mudança aditiva opcional exige consumidor tolerante e fixture antiga. Mudança de significado, tipo, campo obrigatório ou enumeração incompatível exige versão paralela, migração e aviso. Drenar consumidores e filas antigas. Revalidar idempotência entre versões para não dobrar o mesmo efeito econômico.

## 2. Catálogo normativo candidato

**S** é compromisso local síncrono. **A** é trabalho posterior durável. **Q** é consulta sem efeito. Todos herdam os campos e as recusas comuns. A identidade de efeito abaixo complementa a chave da requisição.

| ID e dono | Entrada mínima e guarda específica | Sucesso e consistência | Identidade de efeito e falha |
|---|---|---|---|
| C01 · CLI/REL · CaptarLead | Origem, campanha, referência externa, evento e contato mínimo autorizado | S cliente associado ou em revisão, lead e histórico. A qualificação | Conta, origem e ID de captação. Ambiguidade de pessoa não autoriza fusão |
| C02 · AGD · ReservarOuConfirmarPresença | Ação explícita de reservar, confirmar, reagendar ou chegar, cliente, evento, turno e referência. Bloquear turmas afetadas em ordem | S vaga ou presença e fila. A aviso e projeção | Reserva/ação/ciclo, presença única por referência. Lotação ou evento trocado retorna conflito. Encaixe autorizado fica separado |
| C03 · VND · FecharVenda | Referência, canal, ponto/evento, ficha quando exigida, itens, ordinal de cada par, preço e política, condição, vendedor, evidências exigidas | S T1 retorna pedido, pares, OS, QR internos, reservas, título, intenção opcional e bloqueios. A cobrança somente se solicitada | S e referência comercial. Sem estoque ou alçada, reverter conjunto. Foto pendente bloqueia despacho |
| C04 · PGT · SolicitarCobrança | Pedido existente, intenção, valor, moeda, meio, conta e autorização. Verificar saldo e tentativas incertas | S gravar tentativa. A envio. Q situação e possibilidade de retomar | Intenção, tentativa e referência externa estável. Timeout deixa incerta. Não criar segunda tentativa sem resolver a primeira |
| C05 · PGT/FIN · ReconhecerEfeito | Fonte, conta, identidade de transação/efeito, valor, data, referência, prova e autenticidade. Separar manual de eletrônico | S entrada durável. T2 em processamento local, resposta confirmada ou pendente. A comissão | Conta, ambiente, modalidade e ID econômico qualificado. Ambiguidade segue para revisão. Não baixar por semelhança |
| C06 · FIN · Conciliar | Transações, parcelas de repasse, composição, linhas bancárias, moeda, taxa, vínculo e totais | S por grupo consistente, A importação em lotes. Resultado por nível e divergências abertas | Conta, documento, linha e alocação. Arquivo parcial mantém linhas aceitas, rejeitadas e pendentes |
| C07 · EST/CPR · ReceberOuTransferir | Tipo, documento, origem, destino, linha, lote ou peça, quantidades, conferentes | S aceite parcial, movimento e saldo pendente. A notificar divergência | Movimento por causa, trecho e linha. Reenvio não altera saldo. Bloquear excesso ou peça já comprometida |
| C08 · LOG/OS · RegistrarPassagem | QR opaco ou referência, OS, ciclo, trecho, volume, operação, local e responsável | S T3 despacho ou aceite individual com histórico. A painel | Trecho, ciclo, par e passagem. Extra, duplicado ou destino errado não implica aceite |
| C09 · FOP/OS · RevisarOuInspecionar | Ações distintas de revisar ficha, produzir e inspecionar, versão, habilitação, checklist e evidência | S decisão do dono. Reprovação bloqueia e abre ciclo ligado, A alerta | OS, ciclo, ação e versão. OCR e operador não habilitado não aprovam |
| C10 · LOG · EntregarPar | OS, ciclo, prova de identidade mínima, local, custódia, qualidade, termo financeiro e aprovação se aplicável | S T3 baixa individual e referência de prova. A pós-venda | Entrega única por ciclo elegível. Mudança concorrente, saldo sem permissão ou destino errado bloqueiam |
| C11 · CTL/VND/PGT · CorrigirOperação | Ação, objeto e versão, valor ou quantidade, motivo, evidência, solicitante e autorização independente cabível | S pedido e decisão distintos. Dono aplica compensação local. A estorno externo e reconciliação | Ação, alvo, parcela, ID de ajuste e aprovação consumida. Falha remota fica em aberto |
| C12 · BI · ConsultarMétrica | Métrica, recorte, período, coorte e versão permitidos | Q valor, unidade, denominador, corte, origem, pendências e detalhamento autorizado | Cache por política e escopo. Recusar corte inválido. Ausência de base mostra indisponível |
| C13 · IA/DOC · PrepararDespesa | Documento privado ou transcrição permitida, centro, finalidade e permissão | S protocolo. A extração, campos e confiança. Aceite humano gera rascunho vinculado no FIN | Documento, versão, finalidade e operação. Dúvida mantém revisão sem pagamento |
| C14 · REL · ExecutarContato | Conversa, versão, ação, canal, finalidade, janela e tentativa. Reler resposta e opt-out | S registrar decisão de envio ou supressão. A entrega por adaptador, retorno ou atribuição humana | Conversa, gatilho e ciclo. Se o canal falha, manter histórico e tarefa |
| C15 · IAM/RH · EncerrarVínculo | Identidade, vínculo, vigência, ator autorizado e motivo | S invalidar poder e sessões afetadas, A reatribuir tarefas e ativos | Vínculo e versão. Se revogação não verificável, negar operação protegida |
| C16 · CMS/FIN · ApurarComissão | Semana, corte, alocações elegíveis, vendedor de origem, regras e ajustes | S memória versionada. A obrigação no FIN após aprovação | Base original única mesmo na mudança de semana. Critério pendente suspende parcela |
| C17 · RED/CSG · AcertarPonto | Acordo, modalidade, ciclo, contagem, vendas finais, devoluções, repasses e evidência | S acerto justificado. A obrigação se aplicável | Ponto, acordo, ciclo e versão. Remessa não cria venda. Divergência permanece |

**Exemplos sintéticos de contrato.** C03 com origem EVT-A/038, item L1 de dois pares encomendados, ordinais 1 e 2, total 70000 BRL em centavos e entrada opcional pretendida de 20000 retorna P38, dois IDs de par, duas OS, duas reservas se houver duas armações e uma intenção pendente. Até confirmar, os 70000 continuam exigíveis conforme o acordo. C05 com efeito X confirmado de 20000 devolve saldo 50000. Outra notificação de X reapresenta o mesmo resultado autorizado. Nova C03 com a mesma chave e outro total devolve 409. Uma leitura por usuário revogado devolve recusa, mesmo que a resposta esteja armazenada.

## 3. Idempotência e conciliação entre canais

| Camada | Chave candidata | Garantia e limite |
|---|---|---|
| Transporte | Ambiente, S, integrador, conta e ID da notificação, ou identificador da requisição autenticada | Evitar repetir a entrega técnica. Notificações diferentes podem descrever o mesmo fato |
| Comando | S, tipo de operação, escopo da origem autorizada, chave estável e impressão canônica do conteúdo | Reservar chave e concluir resultado na mesma unidade de trabalho. Conteúdo diferente gera conflito. Em curso retorna pendente. Revalidar autorização no replay |
| Negócio | Referência comercial ou física estável. Para dinheiro, conta adquirente, ambiente, tipo, identidade externa e ocorrência efetiva do efeito | Uma operação pode ser trazida por canais distintos. Permitir tentativas e estornos parciais distintos. Valor, data, nome ou NSU isolado não são identidade universal |
| Consumo | Consumidor, evento, versão e causa de negócio | Registro de consumo e mudança local no mesmo commit. Uma nova versão de consumidor não ganha direito a repetir o efeito |

**Manual antes da API.** Gerar a referência de origem na praça e transportá-la pela ficha, rascunho, comprovante e digitação posterior. Se o lançamento manual tem prova aceita e referência forte, registrar o efeito. Ao chegar o webhook, anexar a nova evidência ao mesmo efeito. Na ordem inversa, localizar a transação antes de lançar. Se a identidade forte faltar e já houver duas possibilidades legítimas, guardar a evidência em revisão com responsável, sem ligar por aproximação, baixar de novo ou fundir transações distintas. Duas cobranças legítimas iguais devem sobreviver. Preservar temporalmente chaves além da maior janela de retry, reconciliação, contestação e fila offline aplicável. H04/H12 definem os prazos antes da ativação. Expirar uma resposta de cache não apaga a restrição de negócio.

**Estados incertos.** Falha antes do commit permite repetir com a mesma referência. Depois do commit e antes da resposta, consultar o resultado por origem. Depois do envio e antes da resposta externa, verificar situação na fonte autorizada ou em extrato e suspender a repetição cega. Se chegar confirmação após cancelamento ou expiração de reserva, segregar o efeito e avaliar reembolso ou nova alocação autorizada, sem reabrir pedido silenciosamente.

## 4. Eventos e falhas

Todo fato publicado tem ID, tipo no passado, versão de esquema, agregado e versão/ordinal, S, origem, instante do fato e registro, ator ou serviço delegado, correlação, causa e conteúdo mínimo. IDs de documentos substituem conteúdo sensível. O inventário de produtores e consumidores integra [Domínios e dependências](DOMAIN_MAP.md).

| Evento v1 | Conteúdo além do envelope | Consumidor e regra |
|---|---|---|
| VendaFechada | Pedido, canal, evento, quantidade de pares, valor e moeda conforme escopo | BI agrega uma vez. REL deriva conversão de pedido elegível. Não chama cobrança pelo evento |
| EfeitoConfirmado | Efeito, referência de pagamento, moeda, bruto e instante | FIN verifica T2 já aplicado ou resolve pendência. Não lança novamente |
| ValorAlocado | Alocação, parcela, venda, valor e natureza | CMS seleciona somente base elegível do cliente. BI atualiza recebimentos |
| QualidadeRegistrada | OS, ciclo e decisão mínima | LOG reconsulta decisão e destino antes de habilitar retirada |
| RetiradaElegivel | OS, ciclo e versão do destino | REL revalida autorização, data, qualidade e recebimento na véspera |
| EstoqueMovido | Movimento, proprietário, local, SKU, quantidade e causa | BI e CSG conciliam por causa sem repetir a baixa |
| AcessoRevogado | Vínculo e versão invalidada | TSK redistribui, DOC invalida acesso derivado. A negação online é síncrona |

A caixa de saída transacional guarda o fato no mesmo commit da mudança que exige comunicação. O processador reivindica com prazo, envia, registra tentativa e confirmação. Uma queda após envio pode levar à repetição. Garantir deduplicação no destino ou comprovar situação antes de reenviar. Não há promessa de entrega exatamente uma vez. A caixa de entrada valida autenticação, conta, ambiente, integridade, janela e repetição segundo o contrato no corpo original. Persistir recepção durável antes de confirmar ao remetente. Guardar material sensível apenas se necessário, protegido e com prazo. Evento antigo não regride estado. Lacuna de versão causa espera limitada, consulta à fonte ou revisão. Estorno válido é fato novo, não simples evento atrasado.

A fila de falha guarda tentativas, motivo, versão e dono, sem credenciais. Para reprocessar, resolver causa, revalidar permissões e vigência, simular impacto com dados sintéticos, limitar lote, reutilizar causa original e conciliar contagens. Ações externas irreversíveis exigem confirmação adequada. Tempos e contenção em [Continuidade, desempenho e capacidade](RESILIENCE_AND_SCALABILITY.md).

## 5. Adaptadores e custo de saída

Custos relativos classificam o volume de migração, dependências contratuais e reconciliação. Não são orçamentos. Nenhuma capacidade externa abaixo foi atestada. No ingresso, converter nomes e estados em termos internos e conservar a referência original. Validar contrato, método de autenticação, cotas, janela de repetição, arquivos de teste, erros, proteção e exportação antes de operar.

| Fronteira | Porta desejada e dependência | Contingência e saída proposta |
|---|---|---|
| Stone ou outra adquirente | PGT solicita, consulta e estorna se suportado. FIN importa repasse e extrato. Mapear estabelecimento, terminal, parcelas, taxas e eventos | Alto. Manter conta antiga para estornos e contestações, importar históricos e reconciliar por safra antes de redirecionar novas intenções |
| ResultPay, SouFácil, Luri e outras financeiras | Solicitar proposta, observar decisão e contrato, distinguir cessão e repasse conforme H04 | Alto. Manter contratos e carteira por originador. Alternativa autorizada ou pendência, sem aprovação fictícia |
| Banco e extrato | FIN recebe arquivo ou interface homologada, com conta e períodos | Médio. Conferência controlada de saldos, continuidade entre extratos e trilha de importação |
| WhatsApp Business oficial | REL decide finalidade e template. Provedor transporta e devolve evidências se disponíveis | Alto. Preservar opt-out, identidade, histórico permitido e portabilidade de número. Canal humano autorizado, sem conector não oficial |
| Meta Ads e formulários | Capturar origem, campanha, lead e gasto com chave da conta | Médio. Importação revisada e conciliação de totais. Histórico de atribuição permanece |
| ElevenLabs | Voz escolhida para primeiro evento. REL controla janela, roteiro, resultado e passagem a humano | Médio. Transferir fila e contexto mínimo para ligação autorizada. Trocar voz preserva agenda e consentimento |
| CRM Viver de IA, Chatwoot opcional | Inventariar IDs, responsáveis por cadastro, origem, conversa e capacidade de exportar. Definir escritor por campo antes de sincronizar | Alto. Mapa de equivalência, leitura em sombra, corte de um escritor, fila de divergências e retorno controlado |
| Fiscal | FIS decide emissor e operação com contador. Adaptador solicita e verifica protocolo e XML | Alto. Preservar séries, chaves, arquivos e consulta antiga. Sem contingência homologada, suspender operação dependente |
| Laboratório | Atribuição, lote, aceite, produção, retorno. Portal mínimo ou importação contratada | Médio. Transferir só ordens elegíveis depois de reconciliar peças em trânsito e revogar acesso anterior |
| Correios e transporte | LOG solicita cotação, postagem e situação somente quando contratadas | Médio. Operação manual documentada pelo QG. Manter rastreio anterior até entrega ou ocorrência |
| IA, OCR e atas | Extrair ou recomendar sob esquema e finalidade. Read AI continua referência aberta | Médio. Versões, comparação de qualidade e via humana. Não transferir arquivos sem base autorizada |
| n8n | Automação periférica consome capacidade mínima e devolve resultado | Baixo se respeitado o limite. Desligar fluxo e recompor por referência. Proibir escrita direta em saldo, custódia ou permissões |
| Objetos privados | Guardar, verificar e recuperar versão por identificador interno | Alto pelo volume. Exportar manifesto e hashes, copiar com controle de acesso, reler e comparar antes do corte |
| Infraestrutura, identidade e banco | Conexão relacional, identidade externa vinculada ao ID interno, cópias, chaves e observabilidade | Alto. Recriar permissões, recuperar backup independente, testar revogação e trocar credenciais. Reautenticação se necessário |

**Roteiro de troca.** Registrar recursos usados e lacunas, direitos e custo de saída. Abrir novo mapeamento com ambiente e vigência. Comparar leituras em sombra sobre dados permitidos. Nunca duplicar cobranças ou disparos para comparar fornecedores. Escolher um escritor por coorte, manter pendências e reversões no originador correto, reconciliar estoque de operações abertas, definir prazo de transição e restaurar roteamento anterior apenas para intenções ainda não enviadas. Entregar evidência de exportação, revogação e descarte quando aplicável.

**Referências consultadas em 15/12/2026.** [OpenAPI](https://spec.openapis.org/oas/latest.html), [JSON Schema 2020-12](https://json-schema.org/draft/2020-12), [AsyncAPI](https://www.asyncapi.com/docs/reference/specification/latest) e [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html). [AWS, Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) embasa o tratamento de mensagens duplicadas. [Azure Architecture Center, Anti-corruption Layer](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) embasa a tradução de modelos externos. Ver [Dados, integridade e indicadores](DATA_ARCHITECTURE.md), [Segurança, privacidade e inteligência](SECURITY_ARCHITECTURE.md) e [Cenários de estresse](STRESS_TEST_MATRIX.md).
