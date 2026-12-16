# Olhaí! OS · Continuidade, desempenho e capacidade

**08 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**O que se sabe.** B §§4,13 e anexo D admitem trabalho itinerante e até cinco eventos simultâneos como cenário. Todos os demais tamanhos, preços, tempos e limites numéricos deste documento são **hipóteses para dimensionamento e prova**, sem garantia contratual ou medição do sistema.

## 1. Capacidade em seis estágios

Uma frente equivale a um evento ou um ponto ativo por dia, com oito usuários simultâneos incluindo apoio, 40 pedidos/dia, 22 dias/mês e oito horas de operação. Para comparação mantém-se a mesma carga por frente, inclusive na franquia hipotética. Usar 35 gravações de negócio e 17,5 tarefas assíncronas em média por pedido equivalente, incluindo funil, operação e retornos de outras coortes. Logo, 1.400 comandos e 700 tarefas por dia por frente. Pico de 10 vezes a média horária em ambas as classes. Duas consultas de painel por minuto por frente em hora ocupada. Uma transação de negócio pode alterar várias linhas.

| Cenário | Frentes | Usuários simultâneos | Pedidos/dia | Pedidos/mês | Comandos/dia | Pico comandos/s | Pico tarefas/s | Painéis/s |
|---|---|---|---|---|---|---|---|---|
| Piloto | 1 | 8 | 40 | 880 | 1.400 | 0,49 | 0,24 | 0,03 |
| Eventos paralelos | 5 | 40 | 200 | 4.400 | 7.000 | 2,43 | 1,22 | 0,17 |
| Regional | 25 | 200 | 1.000 | 22.000 | 35.000 | 12,15 | 6,08 | 0,83 |
| Nacional | 100 | 800 | 4.000 | 88.000 | 140.000 | 48,61 | 24,31 | 3,33 |
| Centenas de pontos | 250 | 2.000 | 10.000 | 220.000 | 350.000 | 121,53 | 60,76 | 8,33 |
| 500 franquias hipotéticas | 500 | 4.000 | 20.000 | 440.000 | 700.000 | 243,06 | 121,53 | 16,67 |

Dimensionar inicialmente 100 kB de dados relacionais por pedido equivalente, incluindo índice e trilha, mais três documentos ou imagens de 1 MB. Unidades decimais. Em doze meses sem descarte, apenas dados primários. Esta janela serve para estimar volume e não estabelece política de retenção. As últimas colunas são mensais em reais, no mês 12.

| Frentes | Objetos/mês | Banco GB/mês | Arquivos GB/mês | Primário GB em 12 meses | Base assumida R$ | Modelo R$ | Sensibilidade R$ |
|---|---|---|---|---|---|---|---|
| 1 | 2.640 | 0,088 | 2,64 | 32,7 | 600 | 611 | 367 a 1.100 |
| 5 | 13.200 | 0,440 | 13,20 | 163,7 | 1.200 | 1.256 | 754 a 2.262 |
| 25 | 66.000 | 2,200 | 66,00 | 818,4 | 3.000 | 3.282 | 1.969 a 5.908 |
| 100 | 264.000 | 8,800 | 264,00 | 3.273,6 | 9.000 | 10.130 | 6.078 a 18.234 |
| 250 | 660.000 | 22,000 | 660,00 | 8.184,0 | 20.000 | 22.825 | 13.695 a 41.085 |
| 500 | 1.320.000 | 44,000 | 1.320,00 | 16.368,0 | 40.000 | 45.650 | 27.390 a 82.169 |

**Como reproduzir os custos.** Hipótese paramétrica interna, sem fornecedor selecionado. A base arbitrada por faixa é um parâmetro para computação, funcionamento do banco, ambientes e telemetria. Somar duas cópias dos GB de banco acumulados a R$ 1,50 por GB/mês, duas dos arquivos a R$ 0,12 e tráfego de saída de meio volume novo de arquivos a R$ 0,40/GB. Multiplicar o resultado por 0,6 e 1,8 para simular variação de preço e arquitetura. A faixa não é intervalo estatístico nem previsão de compra. Exemplo de cinco eventos, arredondado, R$ 1.200 + 5,28 × 2 × 1,50 + 158,4 × 2 × 0,12 + 6,6 × 0,40 = R$ 1.256/mês.

Esses valores **não são um orçamento aprovado nem um piso para a recuperação desejada**. Ficam fora pessoal, suporte, tributos, adquirência, voz, IA, mensagens, fiscal, links de campo, gravações, cópias adicionais, WAL, replicação inter-regional e restauração extraordinária. Para aprovar gasto, substituir parâmetros por duas propostas que cubram a mesma região, redundância, IOPS, retenção, tráfego, exportação e suporte. Somar minutos de voz × tarifa, mensagens por categoria × tarifa, páginas OCR × custo e tokens de entrada e saída × tarifas. Volume e tarifa reais seguem desconhecidos.

**Sensibilidade.** A 500 frentes, 44 GB/mês de dados relacionais e 1.320 GB/mês de arquivos explicam por que separar armazenamento. Triplicar o tamanho médio dos arquivos leva a 3.960 GB/mês de objetos. Um mês de áudio pode mudar a conta e exige decisão de privacidade. A 5 frentes, uma reconexão de 40 dispositivos com 20 pendências cada produz 800 itens. Drenar em dez minutos exige mais 1,34 item/s arredondado para cima além da chegada normal. A 500 frentes, a mesma hipótese gera 80 mil itens e exige 133,34 itens/s adicionais. Não tornar esse último cenário obrigação do piloto.

| Estágio | Primeira restrição a investigar | Evidência e resposta incremental |
|---|---|---|
| Piloto | Rede móvel, tamanho da foto e tempo em fila | Medir por dispositivo e etapa. Envio retomável em segundo plano e via manual |
| Cinco eventos | Pico ao abrir turno e no fechamento de domingo | Simular reconexão e último SKU. Limitar concorrência, priorizar registro crítico e verificar lotes |
| Regional | Processamento de arquivos e limite por conta do provedor | Medir atraso por fila, chamada e entidade. Isolar consumidores e distribuir reprocessamento |
| Nacional | Índices, fuso, janelas de fechamento e agregação | Medir p95 e custo de consulta. Materializar recortes quentes e preservar apuração por hora local |
| Centenas | Concentração de uma unidade e alcance do incidente | Cotas de conexões e trabalho por entidade, testar uma unidade com 50% do pico e medir as demais |
| 500 franquias | Privacidade contratual, tamanho de cópia e tempo de recuperação | Ensaio progressivo e cálculo de largura de banda. Avaliar separar grupos de entidades apenas se evidência exigir |

**Limites externos.** Em cenário de duas tentativas de pagamento por pedido e fator de pico 10, demanda teórica de 0,14 tentativa/s a cinco frentes e 13,89 a 500. Isso não inclui notificações, consultas ou tentativas repetidas. Para voz, medir simultaneidade por taxa de início × duração média em segundos. Para mensagens, medir o lote de véspera na janela real. Confrontar cada conta e ambiente com cotas, limites de concorrência, tamanho, tempo de retenção e política de retry documentados. Nenhum limite real foi presumido.

## 2. SLI, SLO e orçamento de desempenho

**Metas propostas.** Medir inicialmente piloto e cinco eventos. Nos demais cenários manter o mesmo alvo como teste de estresse e publicar a curva de degradação, sem prometer a mesma capacidade. Informar volume, janela, versão e percentis por evento, incluindo intervalos de baixa amostragem. A indisponibilidade de fornecedor aparece separada e também na experiência total.

| SLI e população | Meta candidata e janela | Resposta a desvio |
|---|---|---|
| Solicitações válidas de operação crítica com resultado durável e correto sobre total elegível | 99,9% em 30 dias nas janelas operacionais. Erros técnicos e timeout contam. Recusa de regra correta é resposta válida | Orçamento de 1 em 1.000. Ao consumir metade antes do meio da janela investigar. Ao esgotar, priorizar correção |
| Leitura simples e comando de fechamento no servidor | p95 até 400 ms e 900 ms respectivamente, p99 do comando até 2 s. Medir por cenário em janelas de 15 min | Separar espera de conexão, bloqueio, CPU, I/O e dependência. Limitar consultas amplas |
| Primeira tela útil no aparelho de referência e confirmação após toque | p75 até 3,5 s em acesso frio e p95 até 2,5 s ao salvar sem esperar fornecedor. Perfil sintético de 1,5 Mbps, 180 ms de ida e volta, 1% de perda | Publicar também abandono e falhas. Orçar 250 kB transferidos iniciais comprimidos e 50 kB por página de dados |
| Indicadores disponíveis com atraso máximo de cinco minutos | 99% dos cortes operacionais em 30 dias. Mostrar hora e dados pendentes sempre | Ocultar comparativo inválido, limitar exportação, reconstruir projeção |
| Itens aceitos para processamento com primeira tentativa em até 60 s | 99% em dia operacional, salvo agendamento futuro. Contar atrasos finais em série separada | Alerta por idade máxima e fila crescente. Priorizar pagamento e custódia sobre relatório |
| Reconexão de cinco eventos | 99% dos 800 itens com resposta ou conflito identificado em dez minutos de rede estável. Restante rastreável | Identificar fila por operador, controlar lote e garantir zero perda silenciosa |
| Venda de referência | Medir p50 e p90 do início ao registro. Proposta de p90 ≤ 5 min com espera externa identificada e duração total publicada | Repetir com iniciantes e experientes. Medir retrabalho, ajuda, cancelamentos e correções |
| Integridade | Nenhuma nova baixa indevida, dupla reserva ou divulgação indevida tolerada | Incidente imediato. Nenhum orçamento de erro autoriza perda ou vazamento |

Listas paginadas, carregamento por ação, miniaturas protegidas, arquivo original isolado e upload recuperável. Não comprimir prova clínica ou fiscal a ponto de comprometer leitura ou integridade. Paginação estável e exportações limitadas por trabalho. A interface distingue registrado, pendente, em conflito e aprovado. Fora de rede, medir tempo até o rascunho e até a confirmação real separadamente.

## 3. Contenção e funcionamento sem rede

- **Tempos iniciais de ensaio.** Limite de 2 s para consulta não crítica e 5 s para resposta inicial de integração assíncrona, ajustáveis por contrato e percentis medidos. Para falha transitória segura, no máximo três novas tentativas, com espera de 2, 8 e 30 segundos mais variação aleatória, respeitando prazo comunicado pelo provedor. Depois, fila de falhas. Não repetir recusa de negócio, violação de schema ou cobrança incerta. Um único nível controla a repetição.
- **Circuito de proteção candidato.** Após pelo menos 20 chamadas em 60 s com metade de falhas transitórias, suspender temporariamente a conta/capacidade afetada por 60 s. Fazer uma sondagem segura de leitura se permitida, retomar gradualmente. Com volume pequeno, alertar por idade e prazo. Evitar bloquear outras contas. Usar limites de conexões e filas de análise, voz, OCR e processamento crítico separados quando a disputa for demonstrada.
- **Sem rede.** Criar referência estável por origem e operador. Preservar em registro autorizado mínimo a data local, evento, valor, itens e referência à evidência. Evitar cópias clínicas, CPF, imagens de cartão e credenciais. A via manual aprovada continua. Fila local criptografada só após validação de aparelho, descarte e recuperação. Sem proteção verificada, usar o procedimento manual autorizado. Não prometer sobrevivência a perda do dispositivo.
- **Retomar.** Reautenticar, confirmar vínculo e verificar se a referência já existe. Reenviar na ordem de dependência com identidade original. Resolver primeiro pedido, depois evidência, pagamento e movimento. Mostrar pendências por operador até resposta durável. Conflito de versão, estoque esgotado, preço vencido, transferência de evento ou acesso revogado exigem revisão. Sem nova tentativa automática de pagamento. Lançamento tardio mantém tempo original, tempo de registro, conferente e lançador.
- **Reserva.** Sem confirmação central, a venda fica em rascunho e a peça não é prometida globalmente. Alternativa de estoque pré-segregado por dispositivo exigiria cota exclusiva, vencimento, devolução segura e prova de não sobreposição. Postergar. A aceitação da contingência manual não fecha AC09/29/67 na parte de sincronização automatizada.

| Falha | Pode continuar | Bloqueio e retomada |
|---|---|---|
| Voz, IA, mensagem ou painel | Registro manual autorizado, agenda, operação e consulta transacional disponível | Pausar automação e previsão. Revalidar destinatário, consentimento e vencimento antes de retomar |
| Adquirente ou provedor de crédito | Acordo e referência, fluxo sem sinal quando pactuado e permitido | Não confirmar ou cobrar novamente. Consultar contrato, prova e extrato antes de liquidar |
| Fiscal, arquivo ou laboratório | Rotinas alheias à falha, pendência com dono | Ato que exige protocolo, evidência ou qualidade permanece bloqueado até prova ou contingência formal |
| Identidade, trilha crítica ou banco | Procedimento manual mínimo se autorizado | Não gravar como confirmado ou conceder acesso por cache antigo. Reabrir só após verificação |
| Estoque ou custódia | Lead e agenda independentes | Sem promessa da última peça, aceite presumido ou entrega sem guarda |

## 4. Continuidade e recuperação

RPO é a janela de dados possivelmente perdidos. RTO é o tempo até serviço seguro desde a interrupção observada, incluindo verificação. Valores são metas de engenharia para decisão, condicionados a orçamento, região, retenção, plantão, capacidade de restauração e ensaios. A janela de um rascunho ainda não transmitido fica fora da cobertura do servidor.

| Classe | RPO proposto | RTO proposto | Razão e dependências |
|---|---|---|---|
| Núcleo de identidade, pedidos, pagamentos, estoque, OS, custódia, auditoria e chaves de idempotência | Até 5 min | Até 2 h para operação crítica reconciliada | Risco de dupla baixa e janela curta de evento. Banco recuperável a um instante, arquivos de transação contínuos, cópia isolada, chaves e equipe de plantão |
| Objetos críticos, receita, fotos e provas, configurações e identidade externa | Até 15 min | Até 4 h para fluxos dependentes | Cópia versionada independente, manifesto e chaves. Se autenticação for indispensável ao núcleo, seu caminho mínimo herda 5 min e 2 h. O mesmo vale para prova obrigatória do fluxo reaberto |
| CRM, agenda e tarefas não críticas de apoio | Até 30 min | Até 4 h | Via manual com referência e revisão. Agenda transacional usada na venda herda o objetivo do núcleo quando inseparável |
| BI, histórico derivado e relatórios | Até 24 h para corte reconstruível | Até 24 h | Reprocessar fatos duráveis, exibir indisponibilidade até cotejo |

Um único banco restaurado junto herda a meta mais exigente. A não aceitação de cinco minutos de exposição no financeiro exigiria proteção adicional e estudo de custo. Nenhuma janela permite aceitar uma diferença financeira sem investigação. O ponto de cinco minutos é mais exigente que os quinze minutos propostos na auditoria anterior, pela concentração de vendas e conferência em campo. Reabrir se tempo/custo forem incompatíveis.

**Procedimento de desastre e evidência esperada.**

1. Coordenação técnica declara incidente, congela escritas e emissões externas do recorte afetado, registra hora, último ID confirmado, versões, fila e limites do dano. Em suspeita de privacidade, acionar responsável em paralelo.
2. Escolher instante confiável anterior ao incidente e restaurar em ambiente isolado. Reunir banco, arquivos de transação, identidade, segredos recuperáveis sob controle dual, configuração, versões dos objetos e manifesto com hashes. Não habilitar envios.
3. Conferir permissões, sessões revogadas, supressões, integridade referencial, trilha, contagens, saldo inicial/final e arquivos por vínculo. Objeto faltante bloqueia somente seu ramo se houver isolamento comprovado. Restaurar backup de banco do Supabase, por si só, não recupera os objetos do Storage.
4. FIN reconcilia origem, efeito, alocação, liquidação e extrato. Operação compara peças, romaneios e aceites. Confrontar registros manuais, fatos externos e chaves de efeito no intervalo perdido. Processador permanece suspenso até conhecer o que já ocorreu fora do banco.
5. Reabrir por escopo com autorização técnica e do negócio, primeiro leitura, depois comandos limitados e por último filas. Se houver conflito, manter quarentena e referência única. Registrar RPO observado pelo último fato recuperável e RTO por capacidade. Publicar divergências residuais com dono.
6. Proposta de ensaio antes do piloto, mensal por amostra e trimestral completo, também após alteração relevante. Registrar manifesto, tempos, custos, falhas e decisões. Uma cópia sem ensaio não comprova recuperação.

A 500 frentes, recuperar 15.840 GB de objetos de doze meses em quatro horas exigiria cerca de 1,1 GB/s sustentado antes de verificação. Uma cópia fria integral pode ser incompatível. Medir recuperação prioritária dos objetos ativos e custo de réplica acessível. Separar o acervo inativo só se os fluxos críticos permanecerem verificáveis.

## 5. Observabilidade e governança

Separar logs técnicos minimizados, métricas, rastros com correlação e trilha de negócio protegida. Acompanhar p95/p99, erros por contrato, saturação, espera de bloqueios, idade das filas, tamanho de anexos, custo por pedido, prazo de cópias, conciliações em aberto, divergências de peça e frequência de recusas. Evitar dimensões de alta cardinalidade e dados pessoais nas métricas. Alertar imediatamente sobre indício de vazamento, dupla alocação, livro desequilibrado, falta de trilha ou atraso de cópia acima do RPO. Operação técnica coordena, com FIN ou operações conforme o objeto. Atraso de painel e relatório é secundário se o núcleo permanece saudável. Registrar reconhecimento, próxima atualização, correção, impacto e aprendizagem.

Para atualização malsucedida, congelar a versão, preservar comandos e filas, voltar à aplicação compatível com o esquema expandido e conferir integridade. Não desfazer dados confirmados para apenas desfazer a versão. Se houver perda semântica, restaurar em paralelo, reconciliar e corrigir para frente.

**Fontes consultadas em 15/12/2026.** [Google SRE, Implementing SLOs](https://sre.google/workbook/implementing-slos/), [Azure Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry), [Azure Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker), [PostgreSQL, recuperação temporal](https://www.postgresql.org/docs/current/continuous-archiving.html) e [Supabase, alcance dos backups](https://supabase.com/docs/guides/platform/backups). As metas e preços hipotéticos são próprios desta proposta.

Ver [Contratos e integrações](INTEGRATION_CONTRACTS.md), [Segurança, privacidade e inteligência](SECURITY_ARCHITECTURE.md), [Verificações de arquitetura](ARCHITECTURE_FITNESS_TESTS.md) e [Cenários de estresse](STRESS_TEST_MATRIX.md).
