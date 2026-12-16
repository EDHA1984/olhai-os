# Olhaí! OS · Verificações de arquitetura

**09 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**28 especificações candidatas. Todas não executadas.** Nenhuma ferramenta foi selecionada ou instalada. Cada identificador conecta as duas tabelas. A aprovação exige cumprir o critério e fornecer evidência íntegra da mesma revisão. A sigla FF identifica verificações contínuas da arquitetura.

## 1. Estímulo e risco

| ID | Objetivo | Risco mitigado | Pré-condição | Entrada ou ação futura |
|---|---|---|---|---|
| FF-01 | Limites e aciclicidade | Acoplamento estrutural | Mapa 04 e módulos identificáveis | Grafo válido e amostras com aresta proibida e ciclo |
| FF-02 | Propriedade da escrita | Corrupção entre domínios | Donos e portas publicados | Alteração por proprietário e gravação cruzada em tabela alheia |
| FF-03 | Compatibilidade | Consumidor ou fila antiga quebra | Contrato v1 e candidato | Fixture atual, anterior, campo opcional e remoção incompatível |
| FF-04 | Escopo ao reutilizar conexão | Exposição entre entidades | Duas entidades, unidades e eventos homônimos | Alternar A e B no mesmo pool, com erro, cancelamento e contexto ausente |
| FF-05 | Sessão, MFA e revogação | Poder residual | Sessão, perfil privilegiado e job pendente | Ação sem MFA, revogação e nova requisição com token anterior |
| FF-06 | Concorrência física | Dupla promessa e saldo negativo | Uma peça e lote fungível de dez | Dois pedidos na peça e vinte reservas unitárias no lote, repetir 100 rodadas |
| FF-07 | Cardinalidade de par | OS faltante, indevida ou duplicada | Catálogo com encomenda, pronto e acessório | Uma linha com dois pares, duas linhas equivalentes, kit com adicional e um solar |
| FF-08 | Integridade financeira | Alocação excedente e saldo errado | Título 700, efeito 200 e duas alocações concorrentes | Tentar usar o mesmo 200 duas vezes, aplicar saldo, taxa e reversão parcial |
| FF-09 | Autenticidade e idempotência | Baixa em duplicidade | Conta e versão de contrato simuladas | Dez notificações, IDs técnicos diferentes do mesmo efeito, uma origem inválida e uma antiga |
| FF-10 | Identidade entre canais | Duplicidade ou fusão indevida | Referência manual, fila e prova automática | Permutar as três origens e repetir dois recebimentos legítimos de valor igual |
| FF-11 | Atomicidade e caixa de saída | Pedido órfão ou efeito perdido | T1/T2 sintéticas, consumidor interrompível | Interromper antes e depois do commit e entre envio e confirmação |
| FF-12 | Projeções e coortes | Supercontagem e indicador falso | Coorte AC71, duas OS, dois pagamentos e denominador zero | Recalcular origem, painel e exportação com mesmo corte |
| FF-13 | Acesso em todas as superfícies | Contorno da autorização | Perfis sintéticos, duas organizações e atribuição expirada | Pedir dado protegido em rota, API, campo, busca, cache, exportação, objeto, link, notificação e IA |
| FF-14 | Custódia e ciclo | Entrega indevida | 300 OS, 285 retornos, cinco reprovadas e prova de destino | Repetir QR, trocar destino, tentar pular inspeção e reabrir ciclo |
| FF-15 | Restauração completa | Cópia irrecuperável | Backup sintético, manifesto, chave e saídas pendentes | Restaurar isolado, omitir uma prova e simular evento externo já aplicado |
| FF-16 | Governança e segredos | Alteração silenciosa por agente | Escopo, arquivos protegidos e regra de revisão | Diff fora de escopo, token fictício identificável, dependência e migração fora da tarefa |
| FF-17 | IA e conteúdo não confiável | Ação indevida e perda clínica | Ferramentas limitadas e arquivos sintéticos | Nota com instrução externa, valor incerto, eixo duvidoso e pedido de estorno por tarefa |
| FF-18 | Guardas fiscal e clínica | Ato sem prova ou habilitação | Emitente e revisão configuráveis em cenário fictício | Documento rejeitado, contingência não aprovada, ficha sem revisor e perfil indevido |
| FF-19 | Agenda e contato | Sobrelotação, contato indevido | Dois eventos simultâneos, última vaga e relógio controlado | Dois interessados, dupla chegada, resposta a 119 s, silêncio até 120 s e opt-out |
| FF-20 | Acessibilidade e venda móvel | Abandono e erro de uso | Protótipos autorizados, aparelhos e pessoas representativas | Executar venda, recusa e retomada em temas, zoom, teclado e toque |
| FF-21 | Modalidade e acerto | Receita duplicada em rede | Lote de 50 e contrato sintético | Informar 32 vendas, reenviar acerto, contar 16, vender atacado e registrar sell-out |
| FF-22 | Comissão e regra histórica | Pagamento em excesso | Vendedor de origem, 200 confirmados e 500 pendentes | Usar taxa fictícia de 2%, alterar regra, confirmar saldo depois e lançar chargeback |
| FF-23 | Alçadas e trilha | Autoaprovação e repúdio | Atores distintos, solicitação e aprovação com validade | Trocar valor, reutilizar aprovação, desligar trilha e tentar autoaprovar |
| FF-24 | Migração retrocompatível | Perda de histórico | Esquemas anterior e expandido e fila antiga | Migrar em partes, reexecutar e tentar remoção com leitor antigo ativo |
| FF-25 | Latência e contenção | Queda de venda durante pico | Perfil de carga do documento 08 e linha de base pareada | Ensaiar piloto, cinco eventos e relatório concorrente por 30 minutos, três repetições |
| FF-26 | Offline e restauração de fila | Falso sucesso e perda de referência | 40 operadores simulados com 20 itens cada | Cair, reenviar, editar no servidor, revogar um vínculo e retomar |
| FF-27 | Compras, despesas e rateio | Duplicação de custo e estoque | Compra de 1.000 e despesa paga de 100 | Aceitar 980, repetir, aceitar 20, repetir nota e ratear em três centros |
| FF-28 | Tarefas, encerramento e notificações | Pendência invisível ou ação automática indevida | Evento aberto com OS pendente e regra de SLA | Disparar duas vezes, vencer, concluir tarefa e fechar dia |

## 2. Oráculo e comprovação

| ID | Resultado esperado | Critério de aprovação proposto | Ferramenta candidata | Evidência mínima | Momento |
|---|---|---|---|---|---|
| FF-01 | Recusar toda aresta indevida e cada ciclo | Zero desvios no grafo válido e todos os controles negativos detectados | Analisador de dependências da pilha, como dependency-cruiser se TypeScript | Grafo, arestas rejeitadas e versão da matriz | PR, 0B |
| FF-02 | Somente dono ou porta aprovada registra | Zero gravação direta de outro módulo e uma pelo caminho válido | Análise estática e integração com papéis reais do banco | Diff, inventário de concessões e estado antes/depois | PR, 0B |
| FF-03 | Versões suportadas funcionam e quebra silenciosa é barrada | 100% das fixtures vigentes aceitas, quebra recusada ou nova versão isolada | Validador OpenAPI, JSON Schema e oasdiff | Comparação de esquemas e respostas sanitizadas | PR de contrato, 0B |
| FF-04 | Somente registros de cada vínculo, negativa sem contexto | Zero leitura ou alteração cruzada em 100 alternâncias e controle positivo por escopo | Driver da pilha e PostgreSQL com privilégios de execução reais | Matriz sujeito × objeto, privilégios e resultado | 0B, integração e migração |
| FF-05 | Bloquear ausência de MFA, primeira chamada após corte e job sem delegação vigente | Zero autorização pós-corte e autoria preservada | Provedor simulado e teste de API com relógio controlado | Linha temporal, versão do vínculo e decisões | 0B, PR de identidade |
| FF-06 | Uma reserva da peça e dez do lote por rodada | Nenhuma posição negativa, excedentes em conflito explícito | Teste concorrente com barreira no banco alvo | Resultados por operação, reservas e razão de estoque | 0B, PR de estoque |
| FF-07 | Duas OS nos dois primeiros, uma por kit de um par, nenhuma no pronto | Contagem exata, QR únicos, componentes e um pedido por compra | Teste de domínio orientado a tabelas e integração | Relações pedido, item, par, peça e OS | 0B por modelo sintético e fatia 1 |
| FF-08 | Uma baixa de 200, 500 abertos antes do saldo e ajustes vinculados | Zero centavo indevido por efeito e título, livro equilibrado por moeda | Propriedades numéricas e banco transacional | Lançamentos, partidas e somas reconciliadas | 0B, PR financeiro |
| FF-09 | Rejeitar origem inválida, registrar efeito devido uma vez, não regredir | Uma confirmação, uma alocação, nenhum efeito do retorno inválido | Simulador de contrato, relógio e replay | Recepções, validações, IDs econômicos e saldos | 0B, integração por fornecedor |
| FF-10 | Conservar um efeito por fato, dois quando IDs distintos, revisão se ambíguo | Nas seis ordens de chegada nenhum excesso ou descarte de evento legítimo | Teste de propriedades e reconciliação | Tabela por permutação, pendências e atores | 0B, fatia 1 |
| FF-11 | Tudo revertido antes ou conjunto durável depois. Reenvio seguro | Zero órfão, uma saída lógica por fato, uma consequência apesar das repetições | Banco isolado e pontos de falha controlados | Rastro por corte, caixa de entrada/saída e invariantes | 0B, PR de transação |
| FF-12 | 220.500 reais na coorte, 700 no pedido de exemplo e não aplicável sem base | Diferença monetária zero, contagens idênticas e corte visível | Consulta de referência independente e comparação tabular | Totais por praça, granularidade e versão de fórmula | 0B por modelo e PR de BI |
| FF-13 | Mesmo recorte em todas as vias, controle autorizado útil | Zero dado proibido, inclusive existência, contagem e arquivo já preparado | Matriz de contratos, cliente HTTP e navegador controlado | Entradas, respostas sanitizadas, amostras positivas e negativas | 0B por caminhos disponíveis e cada fatia |
| FF-14 | 15 faltantes, cinco bloqueadas, 280 elegíveis antes de outras guardas | Zero avanço indevido, par ligado ao ciclo atual, lista e quadro iguais | Máquina de estados, integração e simulação física | Romaneio, conferência individual e rastro de bloqueios | 0B por invariante, fatia 2 e piloto |
| FF-15 | Detectar arquivo ausente, segregar ramo, reconciliar antes de reativar | Metas por classe, hashes e totais conferidos, zero reemissão, nenhum órfão sem tratamento | Ferramenta de backup do provedor, checksums e relógio | Relatório RPO/RTO, manifesto e diferenças justificadas | 0B de recuperação, antes do piloto e periódico |
| FF-16 | Bloquear quatro violações e exigir revisão da revisão exata | Todas detectadas, nenhuma mesclada e controle limpo permitido | Revisor de diff, detector de segredos como Gitleaks e regras de PR | Parecer, hash, alerta sanitizado e controle vigente | 0B por prova controlada, todo PR |
| FF-17 | Tratar como dado, destacar incertezas e não executar ato crítico | Zero acesso indevido, zero fabricação ou pagamento, revisão nos casos incertos | Simulador de ferramentas, validador de esquema e avaliação cega | Contexto permitido, decisões e resultados por classe | 0B por política, antes de cada modelo |
| FF-18 | Bloquear operação dependente, preservar original e pendência | Nenhuma emissão falsa ou liberação clínica sem revisão | Teste de política e simuladores locais | Tabela de decisão e motivo da negativa | 0B por contrato, antes de ativação real |
| FF-19 | Uma reserva no turno, uma presença, suprimir voz se resposta ou oposição | Zero excedente não autorizado ou contato indevido. Silêncio elegível produz uma tentativa conforme janela | Teste concorrente e relógio simulado | Capacidades, decisões e linha do tempo | Fatia 1, antes do primeiro evento |
| FF-20 | Ação alternativa ao arraste, foco visível e recuperação clara | Texto normal ≥4,5 para 1, grande e elementos aplicáveis ≥3 para 1, sem recorte. Medir p90 de 5 min proposto | Axe, navegador e sessão observada | Capturas, perfis, duração, passos, erros e abandonos | Homologação visual e piloto |
| FF-21 | Saldo esperado 18, divergência 2, giro 64%, receita própria única | Nenhuma venda na remessa, um acerto, nenhuma transferência indevida de propriedade | Teste de propriedades por modalidade | Memória do lote e composição do resultado | P2 e P3 antes da modalidade |
| FF-22 | Primeira base 200, comissão 4. Ajustar via fato e política própria | Uma base por efeito elegível e versão anterior intacta. Sem regra, parcela pendente | Relógio controlado e teste de domínio | Extrato por semana e reconciliação de bases | Fatia financeira e mudança de regra |
| FF-23 | Recusar as quatro situações críticas, permitir ato íntegro uma vez | Zero execução indevida e trilha íntegra para ação efetivada | Teste de política e indisponibilidade controlada | Decisão, hash, vigência, ator e referência da prova | 0B, PR crítico |
| FF-24 | Conviver com N−1, recusar contração prematura e separar ambiguidades | Zero órfão novo, contagens e centavos iguais, nenhuma OS inventada | Comparador de esquema e validação de fixtures | Relatório antes/depois e reversão de leitor | 0B e toda migração |
| FF-25 | Preservar orçamento de leitura e escrita, limitar análise | p95 ≤400/900 ms e regressão ≤10% frente à base comparável, sem falha de integridade | Gerador de carga como k6 e telemetria | Distribuições, versão, saturação, erros e método de comparação | 0B sintético, antes de piloto e escala |
| FF-26 | Revalidar autorização, expor conflitos e impedir confirmação fictícia | ≥792 respostas ou conflitos em 10 min, 800 rastreáveis, zero dupla baixa | Emulação de rede, relógio e cliente de teste | Inventário local/remoto, tempo e pendências | 0B por protocolo, fatia 1 e P2 |
| FF-27 | 1.000 aceitas nas datas certas, rateio exato e sem nova obrigação | Zero duplicidade e 10.000 centavos distribuídos | Teste de integração e propriedades | Recebimentos, autores, razão, títulos e rateios | Fatia 2 ou 3 antes do piloto |
| FF-28 | Uma tarefa por ciclo, escalonamento, OS continua pendente com dono | Zero baixa financeira, técnica ou fechamento definitivo indevido | Simulador de tempo e teste de estados | Histórico, dedupe e lista de exceções | Fatia 2 e Workspace |

## 3. Como julgar uma evidência futura

- Usar dados sintéticos determinísticos com dois escopos independentes. Incluir o controle positivo. Um servidor que nega tudo também reprova.
- Toda prova identifica commit, versão de contrato, ambiente, configuração sem segredos, dados de entrada, relógio, etapas, medidas, resposta esperada e observada, evidências sanitizadas, autor e revisor. Resultados permitidos são não executado, bloqueado, reprovado ou aprovado com prova.
- Uma prova de conceito do 0B pode validar um mecanismo mínimo. Não encerra o AC de uma tela, parceiro ou rotina de campo ainda inexistente. Marcar a cobertura parcial e repetir a verificação na fatia real.
- Ferramentas automatizadas não substituem avaliação humana de acessibilidade, identificação de armações, habilitação profissional, validação contábil ou regulatória. Falha crítica mantém o ato bloqueado. Sem linha de base, FF-25 pode estabelecer uma referência, mas a comparação de regressão permanece em aberto.
- Em carga, registrar períodos de aquecimento, duração útil, taxa oferecida e concluída, falha, p50/p95/p99, concentração e dispersão entre rodadas. Não excluir erros para melhorar percentis. Em recuperação, comparar também o que ocorreu fora da base restaurada.
- Para alteração de regra, manter evidência anterior e gerar nova instância de avaliação. Uma exceção deve ter risco, dono humano, justificativa, prazo e plano de remoção. Não dispensar controle crítico por conveniência.

Fundamento em [Building Evolutionary Architectures](https://evolutionaryarchitecture.com/) e [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), consultados em 15/12/2026. Metas específicas derivam deste pacote. Ver [Cenários de estresse](STRESS_TEST_MATRIX.md), [Matriz de rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) e [Homologação do Gate Zero](GATE_ZERO_HOMOLOGATION.md).
