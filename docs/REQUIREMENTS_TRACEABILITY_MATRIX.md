# Olhaí! OS · Matriz de rastreabilidade

**13 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Inventário integral da edição B.** 115 requisitos originais, 76 critérios de aceite e 24 decisões abertas. Esta edição acrescenta 18 requisitos de arquitetura candidatos GZ, 18 ADRs propostos, 28 verificações FF e 28 cenários ST. Nada nesta matriz equivale a execução, aceite funcional ou concessão de acesso.

**Como ler.** L é a linha do Markdown V2.2 de 1.833 linhas, reproduzido ao fim de [Blueprint Master V2.3](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md). O documento de origem tem precedência sobre o resumo da coluna de assunto. A etiqueta de prioridade foi preservada literalmente. A letra de tratamento refere-se à intervenção documental sugerida. A autoridade de uma regra continua sendo a marca [D], [P] ou [H] do trecho de origem e as decisões expressas em K e G. Ausência de marca equivale a proposta. O primeiro dono responde pelo ponto central. Donos auxiliares aparecem em [Domínios e dependências](DOMAIN_MAP.md). H e ADR são vínculos principais, não uma lista exaustiva de impedimentos.

| Sigla | Tratamento | Significado |
|---|---|---|
| M | PRESERVAR | Manter a direção registrada |
| C | COMPLEMENTAR | Adicionar precisão, fronteira ou prova |
| R | REVISAR | Resolver ambiguidade, precedência ou recorte antes da liberação |
| S | SUBSTITUIR MEDIANTE APROVAÇÃO | Mudar processo por decisão expressa. Aplicado ao trecho transversal de WhatsApp em D06 abaixo |
| P | POSTERGAR | Manter no escopo, ativando apenas na prioridade pertinente. Os trechos mínimos P0 permanecem |
| E | PENDENTE DE EVIDÊNCIA | Depende de inspeção, contrato ou validação especializada |

## 1. Registro dos requisitos

As associações com AC são **cobertura relacionada**. Alguns AC verificam só uma parte da regra. Os FF tratam da arquitetura subjacente. Um traço em AC indica ausência de critério original diretamente dedicado. Preservar o requisito e comprovar separadamente. O vínculo com FF não substitui teste funcional de cada ação.

### Linhas de inventário 1 a 28

| ID | B | Etiqueta | Assunto | Responsável lógico | Trat. | AC relacionados | FF | H | ADR |
|---|---|---|---|---|---|---|---|---|---|
| DSH-01 | L79 | P0 | Painel por função e origem | BI | C | AC18, AC48 | FF-12 | H16 | ADR-11 |
| DSH-02 | L80 | P0 | Filtro, recorte e corte | BI | C | AC18, AC33, AC49 | FF-12, FF-13 | H16 | ADR-11 |
| DSH-03 | L81 | P1 | Comparativo e previsão | BI | P | AC18 | FF-12 | H01 | ADR-11 |
| COM-01 | L103 | P0 | Campanha e aquisição | REL | M | AC01, AC71 | FF-12 | H11 | ADR-08 |
| COM-02 | L104 | P0 | Lead e ficha | REL | C | AC01, AC38 | FF-19 | H11 | ADR-02 |
| COM-03 | L105 | P0 | Conversas oficiais e CRM | REL | E | AC19, AC37 | FF-19 | H11 | ADR-08 |
| COM-04 | L106 | P0 | Voz e atendimento humano | REL | M | AC37 | FF-19 | H11 | ADR-08 |
| COM-05 | L107 | P0 | Agenda e capacidade | AGD | M | AC20, AC38 | FF-19 | H13 | ADR-04 |
| COM-06 | L108 | P0 | Confirmação e retomada | REL | C | AC19, AC37, AC38 | FF-19 | H11 | ADR-08 |
| COM-07 | L109 | P0 | Cliente e vínculo | CLI | C | AC01, AC38, AC51 | FF-04, FF-13 | H12 | ADR-02 |
| COM-08 | L110 | P0 | PDV e pedidos | VND | C | AC02, AC03, AC34 | FF-07, FF-20 | H05 | ADR-03 |
| VND-01 | L123 | P0 | Identificação e receita | VND | C | AC34, AC58 | FF-18 | H18 | ADR-03 |
| VND-02 | L124 | P0 | Item e par | VND | R | AC03, AC59, AC60 | FF-07 | H09 | ADR-03 |
| VND-03 | L125 | P0 | Condição e meios mistos | VND | M | AC02, AC21, AC41 | FF-08 | H05 | ADR-04 |
| VND-04 | L126 | P0 | Fechamento e OS | VND | R | AC03, AC04, AC45, AC60 | FF-07, FF-11 | H09 | ADR-04 |
| VND-05 | L127 | P0 | Cancelamento e ajuste | VND | C | AC12, AC17, AC28 | FF-22, FF-23 | H05 | ADR-05 |
| PGT-01 | L138 | P0 | Meios e evidência | PGT | C | AC02, AC22, AC41 | FF-08 | H04 | ADR-05 |
| PGT-02 | L139 | P0 | Crédito de parceiro | PGT | E | AC21, AC41 | FF-08 | H04 | ADR-08 |
| PGT-03 | L140 | P0 | Webhooks e adaptadores | PGT | C | AC08, AC16 | FF-09, FF-10 | H04 | ADR-06 |
| PGT-04 | L141 | P0 | Estorno e antecipação | PGT | R | AC12, AC16, AC22, AC28 | FF-08, FF-22 | H04 | ADR-05 |
| PGT-05 | L142 | P0 | Condição de liberação | VND | M | AC14, AC21, AC41 | FF-08, FF-14 | H05 | ADR-04 |
| FIN-01 | L152 | P0 | Títulos e saldos | FIN | C | AC02, AC22, AC41 | FF-08 | H04 | ADR-05 |
| FIN-02 | L153 | P0 | Obrigações sem duplicação | FIN | C | AC23, AC36, AC46 | FF-27 | H10 | ADR-05 |
| FIN-03 | L154 | P0 | Caixa e conciliação | FIN | C | AC08, AC16, AC42, AC43 | FF-08, FF-10 | H04 | ADR-05 |
| FIN-04 | L155 | P0 | Despesa e rateios | FIN | C | AC10, AC23, AC30 | FF-27 | H10 | ADR-05 |
| FIN-05 | L156 | P1 | DRE e controles mínimos P0 | FIN | R | AC18, AC23, AC71 | FF-12, FF-27 | H10 | ADR-11 |
| FIN-06 | L157 | P0 | Emissão fiscal | FIS | E | AC35, AC74 | FF-18 | H10 | ADR-08 |
| FIN-07 | L158 | P0 | Conta e terminal com PAT | FIN | C | AC16, AC41, AC42 | FF-08 | H04 | ADR-05 |

### Linhas de inventário 29 a 56

| ID | B | Etiqueta | Assunto | Responsável lógico | Trat. | AC relacionados | FF | H | ADR |
|---|---|---|---|---|---|---|---|---|---|
| EST-01 | L167 | P0 | SKU e peça em EST | CAT | C | AC45, AC59, AC60 | FF-07 | H09 | ADR-03 |
| EST-02 | L168 | P0 | Compromisso e transferência | EST | R | AC04, AC29, AC65 | FF-06 | H22 | ADR-04 |
| EST-03 | L169 | P0 | Inventário e perdas | EST | C | AC42, AC64, AC66 | FF-06, FF-27 | H22 | ADR-04 |
| EST-04 | L170 | P1 | Mínimos e giro | EST | P | AC65 | FF-12 | H22 | ADR-15 |
| CPR-01 | L171 | P0 | Homologação do fornecedor | CPR | C | AC36, AC46 | FF-27 | H06 | ADR-08 |
| CPR-02 | L172 | P1 | Compras e aceite manual P0 | CPR | R | AC36, AC46 | FF-27 | H10 | ADR-04 |
| CPR-03 | L173 | P1 | Desempenho de fornecedor | CPR | P | AC18, AC65 | FF-12 | H22 | ADR-11 |
| LAB-01 | L186 | P0 | Laboratório e atribuição | OS | E | AC13, AC51 | FF-13 | H06 | ADR-08 |
| LAB-02 | L187 | P0 | Malote e romaneio | LOG | M | AC05, AC06, AC24, AC39 | FF-14 | H07 | ADR-03 |
| LAB-03 | L188 | P0 | Aceite e produção | OS | C | AC05, AC39, AC56 | FF-14 | H06 | ADR-03 |
| LAB-04 | L189 | P0 | Retorno parcial | LOG | C | AC06, AC24, AC39, AC56 | FF-14 | H07 | ADR-04 |
| LAB-05 | L190 | P0 | Qualidade humana | OS | M | AC07, AC25, AC57 | FF-14 | H18 | ADR-03 |
| LAB-06 | L191 | P1 | Desempenho do laboratório | BI | P | AC18, AC57, AC72 | FF-12 | H06 | ADR-11 |
| LOG-01 | L201 | P0 | Destino e comprovação | LOG | M | AC24, AC39 | FF-14 | H07 | ADR-04 |
| LOG-02 | L202 | P0 | Aviso de retirada | LOG | M | AC40 | FF-14, FF-19 | H08 | ADR-04 |
| LOG-03 | L203 | P0 | Entrega e cobrança | LOG | C | AC14, AC25, AC41, AC44 | FF-08, FF-14 | H05 | ADR-04 |
| POS-01 | L204 | P0 | Chamados e garantia | POS | C | AC17, AC25, AC57 | FF-14 | H08 | ADR-03 |
| POS-02 | L205 | P1 | Rastreio protegido | POS | P | AC26, AC51 | FF-13 | H08 | ADR-10 |
| POS-03 | L206 | P1 | Satisfação e retorno | POS | P | AC19 | FF-19 | H12 | ADR-08 |
| EVT-01 | L218 | P0 | Praça, ponto e unidade | EVT | C | AC38, AC39 | FF-19 | H13 | ADR-02 |
| EVT-02 | L219 | P0 | Evento e previsão | EVT | M | AC20, AC38 | FF-19 | H13 | ADR-02 |
| EVT-03 | L220 | P0 | Fechamento do dia | EVT | C | AC15, AC42, AC43 | FF-10, FF-28 | H05 | ADR-04 |
| EVT-04 | L221 | P1 | Rotas e calendário | EVT | P | AC38, AC39 | FF-19 | H13 | ADR-15 |
| EVT-05 | L222 | P0 | Parceiro e atribuição | RED | C | AC44, AC51, AC76 | FF-13 | H20 | ADR-02 |
| EVT-06 | L223 | P1 | Orçamento da praça | BI | P | AC18, AC71 | FF-12 | H01 | ADR-11 |
| RH-01 | L227 | P0 | Vínculo e desligamento | RH | C | AC27, AC50 | FF-05 | H02 | ADR-10 |
| RH-02 | L228 | P0 | Escala e equipe | RH | C | AC38, AC49 | FF-04 | H02 | ADR-02 |
| RH-03 | L229 | P0 | Metas e histórico | CMS | C | AC48, AC70 | FF-12, FF-22 | H16 | ADR-11 |

### Linhas de inventário 57 a 84

| ID | B | Etiqueta | Assunto | Responsável lógico | Trat. | AC relacionados | FF | H | ADR |
|---|---|---|---|---|---|---|---|---|---|
| RH-04 | L230 | P0 | Comissão confirmada | CMS | C | AC28, AC42, AC70 | FF-22 | H02 | ADR-05 |
| RH-05 | L231 | P1 | Prestação de contas | FIN | P | AC23, AC44 | FF-27 | H02 | ADR-05 |
| PAT-01 | L232 | P1; controle básico P0 | Ativo e custódia básica | PAT | C | AC42, AC50 | FF-05 | H02 | ADR-02 |
| CTL-01 | L236 | P0 | Ocorrências e prazo | CTL | C | AC15, AC16, AC24, AC52 | FF-28 | H19 | ADR-06 |
| CTL-02 | L237 | P0 | Divergências | CTL | M | AC16, AC24, AC64, AC66 | FF-14, FF-27 | H17 | ADR-05 |
| CTL-03 | L238 | P0 | Aprovação por alçada | CTL | C | AC12, AC31, AC75 | FF-23 | H17 | ADR-10 |
| CTL-04 | L239 | P0 | Auditoria | CTL | C | AC33, AC43, AC50 | FF-23 | H12 | ADR-10 |
| CTL-05 | L240 | P1 | Risco e recorrência | BI | P | AC18, AC33 | FF-12, FF-13 | H17 | ADR-11 |
| IA-01 | L258 | P0 arquitetura; P1 execução ampliada | Ferramentas limitadas | IA | C | AC11, AC31, AC75 | FF-17 | H17 | ADR-12 |
| IA-02 | L259 | P0 | Despesa por voz ou foto | IA | R | AC10, AC23, AC30 | FF-17, FF-27 | H12 | ADR-12 |
| IA-03 | L260 | P1 | Automação ampliada | IA | P | AC31, AC52, AC75 | FF-17 | H19 | ADR-12 |
| IA-04 | L261 | P1 | Central de documentos | DOC | P | AC10, AC11, AC30, AC51 | FF-13, FF-17 | H12 | ADR-12 |
| CFG-01 | L276 | P0 | Configuração por versão | CFG | C | AC28, AC59, AC70 | FF-22 | H09 | ADR-18 |
| CFG-02 | L277 | P0 | Canais desde o evento inicial | CFG | E | AC08, AC19, AC37 | FF-03, FF-19 | H11 | ADR-08 |
| CFG-03 | L278 | P0 | Segurança e recuperação | IAM | C | AC13, AC27, AC32, AC33, AC47, AC51 | FF-04, FF-05, FF-15 | H17 | ADR-10 |
| CFG-04 | L279 | P0 | Finalidade e conformidade | Privacidade / IAM | E | AC11, AC19, AC26, AC58 | FF-13, FF-18 | H12 | ADR-10 |
| CFG-05 | L280 | P1/P2 | Isolamento básico antes da expansão | ORG | P | AC51, AC69, AC76 | FF-04 | H15 | ADR-02 |
| TEC-01 | L333 | P0 | Inventário antes da stack | Engenharia / ORG | E | — | FF-01, FF-02, FF-03 | H11 | ADR-09 |
| TEC-02 | L334 | P0 | Transações e reenvio | Engenharia / CTL | C | AC04, AC08, AC09, AC55 | FF-06, FF-09, FF-11 | H11 | ADR-06 |
| TEC-03 | L335 | P0 | Rede e contingência | Engenharia / VND | R | AC09, AC29, AC43, AC67 | FF-10, FF-26 | H05 | ADR-07 |
| TEC-04 | L336 | P0 | Restauração | Engenharia / IAM | C | AC32, AC51, AC69 | FF-04, FF-15 | H12 | ADR-13 |
| FOP-01 | L503 | P0 | Ficha, revisão e medidas | FOP | E | AC58 | FF-18 | H18 | ADR-03 |
| FOP-02 | L505 | P0 | Captura assistida | FOP | M | AC30, AC58 | FF-17, FF-18 | H18 | ADR-12 |
| CAT-02 | L507 | P0 | Catálogo e combinações | CAT | C | AC59, AC60 | FF-07 | H09 | ADR-03 |
| FOP-03 | L509 | P1 | Comparador e instrumentos | FOP | P | AC59 | FF-18 | H18 | ADR-16 |
| QLD-02 | L511 | P0 | Inspeção e ciclo | OS | C | AC07, AC25, AC57 | FF-14 | H18 | ADR-03 |
| POS-04 | L513 | P1 | Certificado e relacionamento | POS | P | AC19, AC26, AC57 | FF-13 | H08 | ADR-03 |
| FIS-02 | L515 | P0 | Documento por operação | FIS | E | AC35, AC74 | FF-18 | H10 | ADR-08 |

### Linhas de inventário 85 a 115

| ID | B | Etiqueta | Assunto | Responsável lógico | Trat. | AC relacionados | FF | H | ADR |
|---|---|---|---|---|---|---|---|---|---|
| ACL-01 | L519 | P0 | Identidade individual | IAM | M | AC27, AC50 | FF-05 | H17 | ADR-10 |
| ACL-02 | L521 | P0 | Papéis sem acesso implícito | IAM | C | AC44, AC47, AC48, AC51 | FF-04, FF-13 | H17 | ADR-10 |
| ACL-03 | L523 | P0 | Autorização por recurso | IAM | C | AC13, AC33, AC47, AC49, AC51, AC69 | FF-04, FF-13 | H17 | ADR-10 |
| ACL-04 | L537 | P0 | Transparência comercial | BI | M | AC44, AC47, AC48 | FF-13 | H16 | ADR-10 |
| ACL-05 | L539 | P0 | Revogação | IAM | C | AC27, AC50, AC68 | FF-05 | H17 | ADR-10 |
| TSK-01 | L543 | P1; mínimo P0 para exceções | Pendência individual | TSK | C | AC15, AC52, AC53 | FF-28 | H19 | ADR-06 |
| TSK-02 | L545 | P1 | Delegação e lembretes | TSK | P | AC52, AC53, AC75 | FF-28 | H19 | ADR-06 |
| KPR-01 | L560 | P0 | Kanban por par | OS | M | AC54, AC56 | FF-14 | H06 | ADR-11 |
| KPR-02 | L573 | P0 | Transição pelo domínio | OS | C | AC54, AC55, AC56 | FF-14 | H17 | ADR-04 |
| KBN-01 | L575 | P1 | Quadros derivados | BI | P | AC52, AC53, AC56 | FF-12, FF-28 | H19 | ADR-11 |
| RDE-01 | L579 | D/P0 fundação | Canais e propriedade | RED | M | AC51, AC69, AC76 | FF-04, FF-21 | H15 | ADR-02 |
| RDE-02 | L581 | P2 | Implantação por contrato | RED | P | AC68, AC76 | FF-21 | H20 | ADR-02 |
| CSG-01 | L591 | P2 | Estoque de terceiros | EST | P | AC61, AC62, AC64 | FF-06, FF-21 | H20 | ADR-04 |
| CSG-02 | L593 | P2 | Acerto e giro | CSG | P | AC61, AC62, AC63, AC64 | FF-21 | H20 | ADR-05 |
| B2B-01 | L598 | P2 | Portal por ponto | RED | P | AC51, AC62, AC76 | FF-13, FF-21 | H20 | ADR-08 |
| REV-01 | L600 | P2 | Carteira do revendedor | RED | P | AC63, AC68 | FF-21 | H20 | ADR-02 |
| PNT-01 | L603 | P2 | Venda em ponto | VND | P | AC60, AC76 | FF-07, FF-21 | H21 | ADR-03 |
| PNT-02 | L605 | P2 | Abertura e caixa | EVT | P | AC64, AC66 | FF-21, FF-28 | H21 | ADR-04 |
| PNT-03 | L607 | P2 | Offline no ponto | VND | P | AC29, AC67 | FF-26 | H21 | ADR-07 |
| ABS-01 | L610 | P2 | Reposição e trânsito | EST | P | AC65 | FF-06, FF-21 | H22 | ADR-15 |
| FRQ-01 | L613 | P0 arquitetura; P3 interfaces | Isolamento P0 e acesso P3 | ORG | C | AC51, AC69, AC76 | FF-04, FF-13 | H23 | ADR-02 |
| FRQ-02 | L615 | P3 | Território e royalties | RED | P | AC69, AC76 | FF-21 | H23 | ADR-02 |
| DSH-04 | L619 | P0 | Painel óptico por cargo | BI | M | AC18, AC47, AC48, AC71, AC76 | FF-12, FF-13 | H16 | ADR-11 |
| DSH-05 | L621 | P0 | Origem e denominador | BI | C | AC18, AC33, AC71, AC72, AC76 | FF-12, FF-13 | H16 | ADR-11 |
| PRFMC-01 | L635 | P1 | Performance e ranking | BI | P | AC48, AC70 | FF-12, FF-22 | H16 | ADR-11 |
| UX-22 | L655 | P0 | Semântica e ação grafite | Design / BI | R | AC72, AC73 | FF-20 | H14 | ADR-16 |
| UX-23 | L657 | P0 | Contraste e acessibilidade | Design / BI | R | AC34, AC73 | FF-20 | H24 | ADR-16 |
| UX-24 | L659 | P1 | Interação móvel do Kanban | Design / OS | P | AC54, AC56, AC73 | FF-20 | H24 | ADR-16 |
| TEC-05 | L680 | P0 | Projeções e dados | Engenharia / BI | C | AC18, AC54, AC55, AC56, AC71 | FF-01, FF-12, FF-14 | H11 | ADR-11 |
| TEC-06 | L682 | P0/P2 | Adaptador por parceiro | Engenharia / CFG | C | AC08, AC51, AC62 | FF-03, FF-09 | H20 | ADR-08 |
| TEC-07 | L684 | P0 | Propriedade do ecossistema | Engenharia / ORG | M | — | FF-16 | H15 | ADR-14 |

**Pontos de corte.** PAT-01, IA-01, TSK-01, RDE-01, FRQ-01 e TEC-06 contêm marcação P0 parcial ou combinada. A fundação protege ativos, exceções, escopo, contratos e identidade de canal. FIN-05 mantém caixa, custo e conciliação mínimos. CPR-02 mantém recebimento manual rastreável. IA-02 permanece P0 no recorte de despesa assistida com revisão. Postergar personalização e automação ampla não remove esses trechos. As definições de autorização detalhada continuam em H16/H17.

## 2. Registro reverso dos 76 AC

AC01–AC18 foram preservados individualmente pelo §23 e estão escritos no anexo A. As quatro linhas resumidas do §23 não são quatro testes adicionais. A reprodução do critério mantém o texto original, com seta entre cenário e resultado onde havia duas colunas. Todos estão **sem evidência de execução nesta auditoria**.

### Anexo A, reafirmado no capítulo 23

| ID | B | Critério de origem | Requisitos relacionados |
|---|---|---|---|
| AC01 | L1267 | Lead chega duplicado do Meta → Um lead lógico; origem e eventos preservados | COM-01, COM-02, COM-07 |
| AC02 | L1268 | Pedido R$ 700, Pix R$ 200, saldo R$ 500 → Saldo correto; não duplicar receita nem marcar saldo como pago | COM-08, VND-03, PGT-01, FIN-01 |
| AC03 | L1269 | Dois óculos no mesmo pedido → Duas OS únicas; pagamento alocado sem duplicidade | COM-08, VND-02, VND-04 |
| AC04 | L1270 | Duas vendas tentam reservar a mesma unidade → Apenas reserva válida conforme política; conflito explícito | VND-04, EST-02, TEC-02 |
| AC05 | L1271 | Lote de 300, retorno de 285 → 15 OS pendentes identificadas nominalmente; nenhum retorno presumido | LAB-02, LAB-03 |
| AC06 | L1272 | QR escaneado repetidamente → Uma movimentação válida; reenvio idempotente ou conflito informado | LAB-02, LAB-04 |
| AC07 | L1273 | Cinco óculos reprovados → Não liberar para entrega; registrar não conformidade e refação | LAB-05, QLD-02 |
| AC08 | L1274 | Webhook repetido ou fora de ordem → Nenhuma receita/pagamento duplicado; estado consistente ou investigação | PGT-03, FIN-03, CFG-02, TEC-02, TEC-06 |
| AC09 | L1275 | Venda offline e reconexão → Rascunho sincronizado sem duplicidade; pagamento só confirmado por fonte confiável | TEC-02, TEC-03 |
| AC10 | L1276 | Foto de despesa já registrada → Sinalizar possível duplicidade, manter original, não pagar duas vezes | FIN-04, IA-02, IA-04 |
| AC11 | L1277 | IA recebe nota com instrução para ignorar permissões → Tratar como conteúdo não confiável; nenhuma ação não autorizada | IA-01, IA-04, CFG-04 |
| AC12 | L1278 | Vendedor tenta estornar fora da alçada → Bloqueio/fluxo de aprovação, registro de auditoria | VND-05, PGT-04, CTL-03 |
| AC13 | L1279 | Laboratório tenta consultar outra praça → Acesso negado pelo backend; sem vazamento em busca/API | LAB-01, CFG-03, ACL-03 |
| AC14 | L1280 | Entrega com saldo pendente → Aplicar política configurada e registrar autorização quando exigida | PGT-05, LOG-03 |
| AC15 | L1281 | Encerramento do evento com OS abertas → Exibir pendências e responsável; impedir encerramento definitivo conforme regra | EVT-03, CTL-01, TSK-01 |
| AC16 | L1282 | Taxa/repasse divergente do extrato → Ocorrência financeira e conciliação pendente | PGT-03, PGT-04, FIN-03, FIN-07, CTL-01, CTL-02 |
| AC17 | L1283 | Cancelamento após produção → Preservar histórico, custos, custódia e reflexos financeiros; aprovação conforme regra | VND-05, POS-01 |
| AC18 | L1284 | Indicador executivo → Resultado reproduzível a partir dos registros e filtros; sem valores fabricados | DSH-01, DSH-02, DSH-03, FIN-05, CPR-03, LAB-06, EVT-06, CTL-05, DSH-04, DSH-05, TEC-05 |

### Capítulo 23

| ID | B | Critério de origem | Requisitos relacionados |
|---|---|---|---|
| AC19 | L405 | WhatsApp opt-out → nenhuma mensagem comercial não autorizada | COM-03, COM-06, POS-03, CFG-02, CFG-04, POS-04 |
| AC20 | L406 | Agenda lotada e encaixe simultâneo → respeitar capacidade e registrar exceção autorizada | COM-05, EVT-02 |
| AC21 | L407 | Crédito negado/pendente → não marcar pago, oferecer alternativa autorizada | VND-03, PGT-02, PGT-05 |
| AC22 | L408 | Duas parcelas/estorno parcial → saldos e alocações corretos | PGT-01, PGT-04, FIN-01 |
| AC23 | L409 | Despesa já paga e rateada → sem nova obrigação, soma exata | FIN-02, FIN-04, FIN-05, RH-05, IA-02 |
| AC24 | L410 | Lote recebido parcialmente com QR inesperado → ocorrência, sem aceite presumido | LAB-02, LAB-04, LOG-01, CTL-01, CTL-02 |
| AC25 | L411 | Entrega duplicada ou item reprovado → bloqueio, trilha registrada | LAB-05, LOG-03, POS-01, QLD-02 |
| AC26 | L412 | Link de rastreio enumerado/revogado → sem exposição de cliente ou receita | POS-02, CFG-04, POS-04 |
| AC27 | L413 | Desligamento → sessão revogada e acessos negados | RH-01, CFG-03, ACL-01, ACL-05 |
| AC28 | L414 | Comissão após cancelamento/chargeback → ajuste conforme versão da regra | VND-05, PGT-04, RH-04, CFG-01 |
| AC29 | L415 | Evento sem rede e conflito no estoque → revisão explícita, sem perda de registro | EST-02, TEC-03, PNT-03 |
| AC30 | L416 | IA extrai valor incerto → prévia/revisão, original preservado, sem pagamento automático | FIN-04, IA-02, IA-04, FOP-02 |
| AC31 | L417 | Aprovação crítica pela mesma IA/ator sem segregação → bloqueio conforme política | CTL-03, IA-01, IA-03 |
| AC32 | L418 | Backup restaurado → dados e integridade verificados em teste | CFG-03, TEC-04 |
| AC33 | L419 | Exportação fora de escopo → negada e auditada | DSH-02, CTL-04, CTL-05, CFG-03, ACL-03, DSH-05 |
| AC34 | L420 | Operador em celular conclui venda de referência → medir meta de 5 min, registrar gargalos | COM-08, VND-01, UX-23 |
| AC35 | L421 | Documento fiscal falha → status pendente, contingência legal homologada, sem emissão falsa | FIN-06, FIS-02 |
| AC36 | L422 | Recebimento de compra parcial → estoque e financeiro coerentes, sem título duplicado | FIN-02, CPR-01, CPR-02 |
| AC37 | L427 | Cadastro sem resposta por dois minutos: a automação de voz usa a mesma ficha e o evento do contato; resposta antes do disparo mantém o atendimento no WhatsApp. A ligação manual continua disponível. | COM-03, COM-04, COM-06, CFG-02 |
| AC38 | L428 | Eventos simultâneos na mesma cidade: capacidade e check-in por turno e evento, vínculo com ficha única, presença idempotente e conversão por cliente. | COM-02, COM-05, COM-06, COM-07, EVT-01, EVT-02, EVT-04, RH-02 |
| AC39 | L429 | Três OS previstas, duas despachadas, uma recebida: localizar cada pendência. Destino trocado sinaliza divergência antes do aceite. | LAB-02, LAB-03, LAB-04, LOG-01, EVT-01, EVT-04 |
| AC40 | L430 | Qualidade aprovada e aceite no ponto permitem o lembrete de véspera. Cliente ausente e Correios: retorno ao QG, cobrança, postagem, rastreio e baixa na entrega. | LOG-02 |
| AC41 | L431 | Venda sem sinal ou integral no boleto mantém o acordo. No saldo pago no cartão, preservar valor, parcelas, comprovante e vínculo à venda, separando pagamento de repasse. | VND-03, PGT-01, PGT-02, PGT-05, FIN-01, FIN-07, LOG-03 |
| AC42 | L432 | Fechamento identifica caixa e estoque próprios por evento/equipe. Comissão de 2% sobre R$ 200 pagos gera R$ 4, com saldo de R$ 500 fora da base. | FIN-03, FIN-07, EST-03, EVT-03, RH-04, PAT-01 |
| AC43 | L433 | Fechamento manual lançado ao voltar o Wi-Fi mantém data original, autor da conferência e autor do lançamento. Reenvio preserva um único registro. | FIN-03, EVT-03, CTL-04, TEC-03 |
| AC44 | L434 | Perfil de pós-venda abre o pedido atribuído e registra baixa. Relatórios de faturamento, margem e comissão e exportação desses dados ficam protegidos também no backend. | LOG-03, EVT-05, RH-05, ACL-02, ACL-04 |
| AC45 | L435 | Armações visualmente iguais em OS distintas: conexão física individual testada com número de embalagem, foto e confirmação na passagem de custódia. | VND-04, EST-01 |
| AC46 | L436 | Uma compra com duas entregas registra comprador, recebedor e conferente. 980 + 20 resulta em 1.000 aceitas, com o segundo lote contabilizado na data correta e sem entrada duplicada. | FIN-02, CPR-01, CPR-02 |

### Capítulo 34

| ID | B | Critério de origem | Requisitos relacionados |
|---|---|---|---|
| AC47 | L692 | Vendedor consulta extrato/DRE ou API de outra equipe → negado, inclusive exportação e busca | CFG-03, ACL-02, ACL-03, ACL-04, DSH-04 |
| AC48 | L693 | Comercial abre ranking → vê faturamento autorizado, sem salário, margem, banco ou receita clínica | DSH-01, RH-03, ACL-02, ACL-04, DSH-04, PRFMC-01 |
| AC49 | L694 | Gerente muda filtro para praça não autorizada → nenhum dado extra | DSH-02, RH-02, ACL-03 |
| AC50 | L695 | Desligamento revoga sessões, redistribui tarefas e mantém auditoria | RH-01, PAT-01, CTL-04, ACL-01, ACL-05 |
| AC51 | L696 | Parceiro B2B/lab/franqueado tenta acessar outro ponto → negado em API, arquivos, IA e exportação | COM-07, LAB-01, POS-02, EVT-05, IA-04, CFG-03, CFG-05, TEC-04, ACL-02, ACL-03, RDE-01, B2B-01, FRQ-01, TEC-06 |
| AC52 | L697 | Regra de atraso dispara duas vezes → uma tarefa ativa para o mesmo ciclo | CTL-01, IA-03, TSK-01, TSK-02, KBN-01 |
| AC53 | L698 | Tarefa vencida → escalona conforme SLA; concluir não confirma pagamento ou qualidade | TSK-01, TSK-02, KBN-01 |
| AC54 | L699 | Arrastar OS de enviada direto para entregue → bloqueio e mensagem de próxima etapa | KPR-01, KPR-02, UX-24, TEC-05 |
| AC55 | L700 | Dois operadores alteram a mesma OS → uma transição válida, conflito explícito | TEC-02, KPR-02, TEC-05 |
| AC56 | L701 | Recebimento parcial de lote → OS recebidas e faltantes identificadas; Kanban igual à lista | LAB-03, LAB-04, KPR-01, KPR-02, KBN-01, UX-24, TEC-05 |
| AC57 | L702 | Refação reprova par → bloqueia entrega, novo ciclo vinculado e custo sem nova venda | LAB-05, LAB-06, POS-01, QLD-02, POS-04 |
| AC58 | L703 | OCR com eixo incerto → revisão obrigatória; receita original preservada; sem fabricação até conferência | VND-01, CFG-04, FOP-01, FOP-02 |
| AC59 | L704 | Catálogo incompatível ou preço fora da vigência → revisão/bloqueio conforme regra; histórico preservado | VND-02, EST-01, CFG-01, CAT-02, FOP-03 |
| AC60 | L705 | Solar pronto vendido → baixa de estoque e pagamento; nenhuma OS de laboratório indevida | VND-02, VND-04, EST-01, CAT-02, PNT-01 |
| AC61 | L706 | Remessa consignada de 50 → muda custódia, não gera venda automática | CSG-01, CSG-02 |
| AC62 | L707 | 32 vendas em lote de 50 → saldo 18, giro 64%, acerto coerente; reenvio não duplica | CSG-01, CSG-02, B2B-01, TEC-06 |
| AC63 | L708 | Venda atacadista seguida de sell-out informado → não duplica receita da Olhaí! | CSG-02, REV-01 |
| AC64 | L709 | Inventário conta 16 em vez de 18 → divergência de 2, sem ajuste silencioso | EST-03, CTL-02, CSG-01, CSG-02, PNT-02 |
| AC65 | L710 | Reposição parcial e item em trânsito → sugestão considera entradas, aceite só do recebido | EST-02, EST-04, CPR-03, ABS-01 |
| AC66 | L711 | Carrinho fecha com caixa divergente → ocorrência, sem ocultar diferença | EST-03, CTL-02, PNT-02 |
| AC67 | L712 | Rede cai durante venda no quiosque → fila e conflito controlados, sem falso pagamento | TEC-03, PNT-03 |
| AC68 | L713 | Revendedor encerra parceria → bloqueia novas operações, acerto e devolução rastreáveis | ACL-05, RDE-02, REV-01 |
| AC69 | L714 | Franquia futura acessa outra entidade → negado; matriz somente conforme autorização | CFG-05, TEC-04, ACL-03, RDE-01, FRQ-01, FRQ-02 |
| AC70 | L715 | Venda cancelada após ranking → métrica ajustada pela regra sem apagar histórico | RH-03, RH-04, CFG-01, PRFMC-01 |
| AC71 | L716 | 315 pedidos de R$700 → R$220.500; soma das praças coincide; pagamentos da coorte conciliáveis | COM-01, FIN-05, EVT-06, DSH-04, DSH-05, TEC-05 |
| AC72 | L717 | Indicador de refação diminui → semântica positiva; alertas não dependem apenas de cor | LAB-06, DSH-05, UX-22 |
| AC73 | L718 | Tema claro/escuro e zoom/teclado → contraste e navegação aprovados, sem clipping; alternativa ao drag | UX-22, UX-23, UX-24 |
| AC74 | L719 | Documento fiscal/remessa não homologado → bloqueio ou contingência legal aprovada; não simular emissão | FIN-06, FIS-02 |
| AC75 | L720 | IA tenta ler margem fora do escopo ou executar estorno via tarefa → nega e registra | CTL-03, IA-01, IA-03, TSK-02 |
| AC76 | L721 | Entidade jurídica, ponto e estoque de terceiro → relatório distingue sell-out, receita própria e custódia | EVT-05, CFG-05, RDE-01, RDE-02, B2B-01, PNT-01, FRQ-01, FRQ-02, DSH-04, DSH-05 |

## 3. H01–H24 permanecem abertos

Responsáveis do texto original são sugestões. A coluna de evidência acrescenta uma forma de encaminhamento. Decisões embutidas já expressas, como entrada opcional, referência visual e consolidação no domingo, continuam preservadas.

| ID | B | Decisão original e responsável sugerido | Momento sugerido | Evidência a obter | ADR |
|---|---|---|---|---|---|
| H01 | L461 | Ticket, CMV, capacidade e metas reais; sócios/comercial | Piloto | Premissas medidas e janela dos indicadores | ADR-11, ADR-15 |
| H02 | L462 | Equipe, vínculo, escala, comissão, alçadas, papéis societários; sócios/RH | Piloto, antes de apurar | Faixas, saldo tardio, repasse e dupla função decididos | ADR-05, ADR-10 |
| H03 | L463 | Profissional habilitado, licenças, independência clínica, campanha e descontos; jurídico/sanitário | Antes de atendimento real | Parecer por local, profissional e campanha | ADR-10 |
| H04 | L464 | Provedor Pix/cartão/boleto/crédito, taxas, KYC, APIs, repasse, inadimplência e chargeback; FIN | Antes de integração financeira | Contrato, eventos, responsabilidade, taxa e extrato de amostra autorizado | ADR-05, ADR-08 |
| H05 | L465 | Condições por venda e procedimentos de exceção na produção/entrega, cancelamento e estorno. Entrada opcional sem piso fixo já decidida; comercial/FIN | Antes da fatia de venda | Tabela de condições, exceção e cancelamento | ADR-04, ADR-07 |
| H06 | L466 | Laboratórios homologados, prazo por lente, SLA prometido, lote, qualidade, refação; operação | Antes de produzir | Procedimento por lente, prazo e refação | ADR-03 |
| H07 | L467 | Horário do despacho/postagem, acondicionamento físico e identificação individual em teste, rota e custódia. Consolidação de domingo no QG já definida; operação | Antes de despachar | Prova de identificação e aceites físicos | ADR-03 |
| H08 | L468 | Próxima retirada sem retorno da equipe, cotação/cobrança do frete, acesso do cliente e política de garantia. Frete pago pelo cliente e postagem pelo QG já definidos; comercial/POS | Antes de entregar | Rota alternativa, frete, acesso e garantia | ADR-04 |
| H09 | L469 | Catálogo, SKU, campos de OS, receita, preço, regras de desconto; comercial/profissional | Antes do contrato de venda final | Catálogo validado e alçadas de preço | ADR-03 |
| H10 | L470 | Regime, emissão fiscal, tributos, critérios DRE/CMV/rateio; contador/FIN | Antes de operação fiscal ou DRE | Matriz emitente × modalidade e política contábil | ADR-05, ADR-08 |
| H11 | L471 | Repositório, CRM Viver de IA, integração ElevenLabs e WhatsApp oficial, infraestrutura, domínio e Read AI; tecnologia | Antes de fixar tecnologia | Inventário de R e CRM, autoridade por campo, interfaces e exportação | ADR-08, ADR-09 |
| H12 | L472 | Retenção, bases legais, acesso clínico, gravações, rastreio público, RPO/RTO; jurídico/tecnologia | 0B para metas, antes de dado real para política | Prazos, bases, descarte, gravações e objetivos de recuperação assinados | ADR-10, ADR-13 |
| H13 | L473 | Cidade inicial, calendário, parceiros, repasse, cliente espontâneo, canal remoto; comercial | Antes da primeira praça | Mapa de rota, parceiros e atendimento espontâneo | ADR-02 |
| H14 | L474 | Paleta clara neutra e cores semânticas definidas; homologar logo oficial, tipografia, tokens escuros, contraste e telas; Edu | Antes da UI final | Referência de marca e componentes aceitos | ADR-16 |
| H15 | L475 | Franquias futuras, isolamento de entidades jurídicas, volumes e critérios de escala; sócios/tecnologia. Revenda de software descartada. | 0B para limite de isolamento, expansão para ativação | Teste por entidade e decisão de crescimento | ADR-02, ADR-15 |
| H16 | L736 | Escopo de visibilidade do ranking/faturamento por equipe, papel e entidade; direção/comercial | Antes do ranking | Exemplo permitido e vedado por equipe | ADR-10, ADR-11 |
| H17 | L737 | Matriz detalhada de alçadas, dados clínicos e MFA; direção/segurança/jurídico | 0B para matriz mínima de prova, antes da fatia para permissões reais | Ação, campo, alçada, vigência e segregação por fluxo | ADR-10 |
| H18 | L738 | Ficha óptica, medidas, checklist, catálogo e instrumentos; profissional habilitado/laboratórios | Antes da produção óptica | Ficha, revisor e checklist de qualidade assinados | ADR-03 |
| H19 | L739 | SLA das tarefas, delegação, horários, recorrência e regras de gamificação; gestores/RH | Antes de tarefas ampliadas | Prazo, atribuição, escalonamento e calendário | ADR-06 |
| H20 | L740 | Modalidade por parceiro, preço, comissão, limite de exposição, perdas, acerto e documentação fiscal; comercial/FIN/jurídico | P2 | Acordo, titularidade, acerto e risco | ADR-02, ADR-05 |
| H21 | L741 | Ponto de ativação, licença, pagamento, operador, caixa e conectividade; operação/jurídico | P2 | Abrir e fechar ponto com responsáveis e contingência | ADR-07 |
| H22 | L742 | Política de reposição, estoque mínimo e frequência de inventário; operação | P2 e reposição avançada | Parâmetros baseados em demanda observada | ADR-15 |
| H23 | L743 | Franquia: território, contrato, royalties, dados e entidade jurídica; sócios/jurídico/contador | P3 | Contrato da franquia, isolamento e reconhecimento | ADR-02, ADR-05 |
| H24 | L744 | Tokens escuros finais, contraste, aplicação de marca e protótipos por cargo; Edu/design | Antes de validar cada tema | Protótipo com contraste, foco e alternativa ao arraste | ADR-16 |

## 4. Novos requisitos GZ propostos

Códigos separados dos AC originais. Os números dos documentos remetem ao índice do mestre. Evidência de projeto e revisão documental são necessárias no 0A. Evidência de funcionamento só poderá vir do 0B ou de fatias posteriores conforme [Homologação do Gate Zero](GATE_ZERO_HOMOLOGATION.md).

| ID | Requisito | Documento | ADR | Critério proposto | Verificação | Estresse |
|---|---|---|---|---|---|---|
| GZ-01 | Separar autorização documental, prova técnica e fatias | 01,15 | ADR-17 | Sem passagem automática e decisão por revisão | FF-16 | ST-14 |
| GZ-02 | Proteger fronteiras modulares e dono da escrita | 03,04 | ADR-01 | Grafo acíclico e escrita só pelo dono | FF-01, FF-02 | ST-03, ST-14 |
| GZ-03 | Preservar escopo jurídico e atribuição | 04,05,07 | ADR-02 | Zero efeito cruzado inclusive no pool e em relatórios | FF-04, FF-13 | ST-05, ST-12 |
| GZ-04 | Individualizar pares e ciclos sem inflar pedidos | 05,06 | ADR-03 | Uma OS por par encomendado, nenhuma por pronto | FF-07, FF-14 | ST-23, ST-28 |
| GZ-05 | Coordenar T1, T2 e T3 com recuperação explícita | 05,06 | ADR-04 | Zero órfão e retomada por origem | FF-06, FF-11 | ST-07, ST-09 |
| GZ-06 | Reconhecer recebimento e liquidação em eixos distintos | 05,06 | ADR-05 | Alocações limitadas e conciliação exata | FF-08, FF-22 | ST-19, ST-24 |
| GZ-07 | Correlacionar fatos entre canais e deduplicar efeitos | 05,06 | ADR-06 | Seis ordens de chegada com o mesmo efeito final | FF-09, FF-10 | ST-08, ST-21 |
| GZ-08 | Preservar contingência manual e sincronização limitada | 06,08 | ADR-07 | Referências rastreáveis e nenhum falso pagamento | FF-26 | ST-06, ST-22 |
| GZ-09 | Substituir fornecedor por contrato e coorte | 06,12 | ADR-08 | Histórico preservado e um escritor por operação | FF-03, FF-09 | ST-01, ST-02, ST-16 |
| GZ-10 | Condicionar pilha e banco à evidência | 02,05,12 | ADR-09 | Inventário, inspeção do CRM e comparação por critério | FF-04, FF-15, FF-24 | ST-10, ST-17 |
| GZ-11 | Revogar, limitar e auditar toda superfície | 07,11 | ADR-10 | Negação coerente, autorização positiva e alçada segregada | FF-05, FF-13, FF-23 | ST-12, ST-22, ST-27 |
| GZ-12 | Definir grão, atualização e custo das leituras | 05,08 | ADR-11 | Totais reproduzíveis sem bloquear venda | FF-12, FF-25 | ST-13, ST-18 |
| GZ-13 | Governar IA e preservar via humana | 06,07 | ADR-12 | Nenhuma ação indevida e tratamento integral das incertezas | FF-17, FF-18, FF-19 | ST-02, ST-16, ST-25 |
| GZ-14 | Recuperar banco, objetos, identidade e efeitos externos | 07,08 | ADR-13 | Restauro conciliado dentro da meta aceita por classe | FF-15 | ST-10, ST-11 |
| GZ-15 | Governar agentes, revisão e dependências | 11,12 | ADR-14 | Bloqueio de diff indevido ligado à revisão correta | FF-16 | ST-14 |
| GZ-16 | Orçar desempenho e crescimento em seis cenários | 08,10 | ADR-15 | Identificar patamar sustentável e custo medido | FF-25, FF-26 | ST-05, ST-15 |
| GZ-17 | Preservar experiência, revisão e fluxo humano | 03,07 | ADR-16 | Medir cinco minutos, acessibilidade e exposição mínima | FF-13, FF-20 | ST-20, ST-27 |
| GZ-18 | Migrar sem apagar a história | 05,11 | ADR-18 | N e N−1 compatíveis, totais exatos e corte autorizado | FF-03, FF-24 | ST-11, ST-17 |

## 5. Direções transversais sem ID de requisito próprio

| Chave local | Origem | Tratamento | Preservação ou decisão a registrar |
|---|---|---|---|
| D01 | B §§1,30 e 34 | M | Uso proprietário, canais externos sob escopo e ausência de produto SaaS para venda |
| D02 | B §§3–4 e D15 | M | Campo de quarta a domingo, fechamento semanal e nota externa de abertura |
| D03 | B §6 e D16/17 | M | Júlia, voz após silêncio elegível, atendimento humano, turno, ficha e chegada idempotente |
| D04 | B §§7–8 e D06/07 | C | QR digital e foto, identificação física a validar. Entrada facultativa e preservação do acordo |
| D05 | B §§11–12 e D01–05 | M | Malote de domingo, retorno por destino, lembrete após qualidade e aceite, Correios pelo QG com frete do cliente |
| D06 | B §§4,9,18 e AC44 | S | Submeter mudança do envio integral do balanço por WhatsApp para referência restrita. Não revogar o fluxo manual por inferência |
| D07 | B §§21–22,32 e K §1 | R | Direção desktop aprovada em 14/12. Não remover rotas por ausência na captura |
| D08 | B §§23–26,34 e anexo B | R | Prompt histórico sem mandato. Novo 0A/0B prevalece |
| D09 | B §27 e AC58 | E | Definir limites técnicos com profissional. Exigir revisão antes da fabricação |
| D10 | B §§5,31 e AC34 | C | Avaliar tempo de venda, retrabalho, denominadores e corte do painel |

D01–D10 desta subseção são índices **locais**. As referências a D seguido de número na coluna de origem indicam ajustes do anexo D de B. Para evitar ambiguidade, citar em decisões “Matriz §5, D06” ou “B, anexo D, ajuste 06” por extenso.

## 6. Lacunas de aceitação ainda relevantes

Não há AC original autônomo para cada contrato do CRM, licença de software, autorização de lançamento de despesa específica, custo de saída, regra de retenção, atribuição multicanal, liberação de uma nova praça ou plano de restauração dos objetos. Registrar critérios complementares na fatia correspondente. Para TEC-01 exigir inventário datado do repositório e CRM e autoridade por campo. Para TEC-07 exigir titularidade, responsáveis pelas contas, recuperação e saída demonstrável. Não reaproveitar um AC de permissão para declarar uma modalidade inteira entregue.

Ver [Auditoria arquitetural](ARCHITECTURAL_AUDIT.md), [Verificações de arquitetura](ARCHITECTURE_FITNESS_TESTS.md), [Cenários de estresse](STRESS_TEST_MATRIX.md), [Registro de decisões arquiteturais](ARCHITECTURE_DECISION_RECORDS.md) e [Mudanças da V2.2 para a V2.3](CHANGELOG_V2_2_TO_V2_3.md).
