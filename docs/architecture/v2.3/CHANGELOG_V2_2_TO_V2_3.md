# Olhaí! OS · Mudanças da V2.2 para a V2.3

**14 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Natureza da edição.** Revisão documental de 15/12/2026 preparada para Eduardo Hannari. Os 115 requisitos, 76 AC e 24 H da linha de base foram conservados. A parte final do mestre reproduz B sem alteração. A camada de revisão anterior a ela e os documentos associados explicitam as mudanças. Nenhuma alteração de repositório, produto em operação, permissão ou contrato ocorreu.

## 1. Registro de diferenças

G é a diretriz atual, B é o mestre de 12/12, K é o adendo de 14/12 e V é a captura das 19h33. A é a auditoria anterior. Evidências em [Auditoria arquitetural](ARCHITECTURAL_AUDIT.md). Salvo direção expressa, cada alteração abaixo é proposta, com responsável sugerido. M, C, R, S, P e E seguem [Matriz de rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md).

| Mudança | Base e tratamento | Revisão, motivo e efeito | Destino e validação |
|---|---|---|---|
| Δ01 | B §§24/26/34, K §§3/7 e G §21 · R | G separa fase documental e comprovação. O antigo início automático de execução fica sem efeito. Evita aprovação tácita | 01, 15 · Edu · ADR-17 |
| Δ02 | B §§1–2 e 30, TEC-07 · M | Conservar uso proprietário. Distinguir acesso de parceiros da comercialização do sistema | 01, 04 · Produto · GZ-03 |
| Δ03 | B §§2,20 e anexo A · C | Mapear 15 módulos e 12 clusters para 28 responsabilidades com matriz de dependências. Facilita mudança interna sem duplicação de interface | 03, 04 · Arquitetura · GZ-02 |
| Δ04 | B §§19,28,30,33 · C | Distinguir organização, entidade, unidade, evento, ponto e concessão. Restringir reutilização de cliente ao perímetro permitido | 05, 07 · Segurança · GZ-03 |
| Δ05 | VND-02/04, AC03/60, PNT-01 · R | Distinguir linha, par, componente, pronto e encomenda. Evitar OS perdida ou artificial | 05, 06 · Produto e operação · GZ-04 |
| Δ06 | B §§7,24 e K §5 · R | Acordo antes do fechamento local, efeito externo depois. Evitar pagamento sem pedido íntegro e sem peça | 05, 06 · FIN · GZ-05 |
| Δ07 | B §§10–12,27 e 29 · C | Separar indisponibilidade para venda, consumo, trânsito e custódia. Conferir destino, ciclo e qualidade no servidor | 04–06 · Operação · ST-07/28 |
| Δ08 | B §19 e PGT-01/04 · R | Substituir a interpretação linear do pagamento por fatos independentes, sem apagar o estado antigo. Permitir parcelas, estornos e depósitos agrupados | 05, 06 · FIN · GZ-06 |
| Δ09 | TEC-02/03, AC08/43 · C | Identidade por transporte, comando, efeito e consumidor. Um UUID de origem sozinho é insuficiente | 05, 06 · Engenharia · GZ-07 |
| Δ10 | B §§4,9,18, AC44 e A AUD-07 · S | Propor troca de balanço integral em mensagem por referência restrita e acesso à tarefa. Preservar conferente e lançador. Exige aceite separado | 07, 15 · Edu e privacidade · ST-27 |
| Δ11 | B §20, PNT-03 e K §5 · R | Distinguir operação manual, rascunho e sincronização automática. Venda definitiva sem rede fica fora da proposta inicial | 06, 08 · Operação · GZ-08 |
| Δ12 | B §§6,16,24, CFG-02 · R | Planejar voz, WhatsApp, Meta e despesa assistida conforme o mínimo do primeiro evento. Fatias futuras de IA não anulam P0 | 06, 07, 15 · Comercial · GZ-13 |
| Δ13 | TEC-01/06, H11 · E | Avaliar PostgreSQL, Supabase e alternativa existente por critérios comuns. Sem decisão definitiva antes de R e CRM | 02, 12 · Arquitetura · GZ-10 |
| Δ14 | TEC-06, CFG-02 · C | Contratos C01–C17, versão, falhas, tradutores e plano de saída, sem presumir capacidades externas | 06 · Integrações · GZ-09 |
| Δ15 | ACL-01/05, CFG-03/04 · C | Explicitar revogação online, ação, campo, sessão, pool, arquivos, aprovações e segregação. Cargos finais continuam abertos | 07 · Segurança · GZ-11 |
| Δ16 | B §§5,31 e TEC-05 · C | Fixar granularidade, denominador, coorte, corte, fonte e estado provisório. Evitar duplicar venda e confundir sell-out com receita própria | 05 · Dados e CTL · GZ-12 |
| Δ17 | IA-01/04 e FOP-02 · C | Validar ferramentas, distinguir rascunho e ato, prever benchmark, limites de contexto e continuação manual | 07 · Produto e privacidade · GZ-13 |
| Δ18 | TEC-04 e A AUD-06/15 · C | Cópia separada para objetos, identidade, regras, chaves, supressões e banco. Metas de recuperação sujeitas a ensaio e custo | 08 · Operação técnica · GZ-14 |
| Δ19 | B §§13,20,30 e G §14 · C | Seis níveis de capacidade, estimativas de custo condicionais, orçamento móvel e critérios de expansão | 08 · Direção · GZ-16 |
| Δ20 | B §§21/32, K §1 e V · R | Aplicar a direção clara mais recente. Preservar marca, neutralidade e significado das cores, com contraste a validar | 03 · Edu e design · GZ-17 |
| Δ21 | K §2, A §5 e G §17 · C | Instrução compartilhada, revisão de diff, autoria e controle de dependência. Nenhum arquivo de agente foi instalado | 11 · Engenharia · GZ-15 |
| Δ22 | B §§20,33 e G §10 · C | Compatibilidade de contratos, dados antigos e filas offline. Remoção só após medição e autorização | 05, 11 · Dados · GZ-18 |
| Δ23 | B §§23,34 e G §§18–19 · C | Acrescentar FF-01 a FF-28 e ST-01 a ST-28, sem mudar critérios originais ou declarar aprovação | 09, 10 · QA e especialistas · Gate 0B futuro |
| Δ24 | B §§24,30,34 · P | Postergar ativação de rede, contratos de franquia, royalties e infraestrutura distribuída. Manter preparação arquitetural e prioridades | 04, 12, 15 · Direção · ST-03/04/05 |
| Δ25 | B §§25,34 e G §§22–24 · C | H01–H24 continuam abertos. Acrescentar 18 GZ, 18 ADRs propostos, registro de evidências, revisão e relatório | 12–16 · Fundador · Gate 0A |

## 2. Precedências que evitam regressão

| Referência anterior | Regra preservada nesta edição |
|---|---|
| B, anexo C supõe Google e Meta, WhatsApp não oficial e sinal de 30% a 50% | Meta inicial, WhatsApp oficial, Google opcional e entrada sem piso, inclusive boleto integral |
| Anexo C pressupõe recepção pelo vendedor e horários individuais | Pós-venda exerce a recepção, agenda por evento e turno. A segunda vaga de acompanhante segue em aberto |
| Anexo C usa semana de segunda a sábado, comissão por faturamento e exemplos de escala | Campo de quarta a domingo, fechamento dominical e base paga, confirmada e elegível. Percentuais e dia de pagamento seguem em aberto |
| Anexos A/C admitem etiqueta ou OS física e acompanhamento pelo QR | QR interno digital opaco e foto. Embalagem numerada só após prova. Token do cliente é distinto. Não exigir impressora no evento |
| Anexo D descreve retorno ao QG | O corpo B admite também destino de retirada direto. O QG confere retorno de ausentes e realiza postagem pelos Correios |
| Anexo A previa checklist amplo e anexo B pedia quinze botões | Nota de abertura externa. Manter capacidade dos módulos sem obrigar menu de quinze itens |
| Anexo B instrui implementação imediata. Diagnóstico anterior sugeriu subdivisões | A autorização atual termina no 0A. Se uma fatia futura for subdividida, não fechar a primeira sem pagamento de teste, reenvio e offline conforme escopo aprovado |
| B §§21/32 e K §1 têm paletas distintas | Canvas #F6F5F1 passa à referência #F7F7F7. Grafite #3D423E passa a #252525. Borda #DAD8D1 passa a #EAEAEA. Branco #FFFFFF permanece. Seleção neutra e uso funcional de cor. Tema escuro e logo do software ainda requerem validação |

## 3. Controle de versão

Cada decisão futura deve apontar o número de mudança acima, a versão de B/K, o ID de requisito, AC e H atingidos, o ADR aplicável, autoria, justificativa, dependências e impacto de reversão. Preservar cópia aprovada antes de promover nova edição. Se uma alteração for rejeitada, a versão de origem permanece para o ponto afetado, respeitadas as restrições atuais de execução. A referência de branch/commit só deve ser preenchida com evidência direta.

Ver [Matriz de rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) e [Homologação do Gate Zero](GATE_ZERO_HOMOLOGATION.md).
