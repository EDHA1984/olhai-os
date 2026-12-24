# Registro de decisões e divergências · 23/12/2026

A coluna de evidência descreve o que já consta nas fontes. As condições de fechamento são propostas de verificação. Nenhuma taxa ou solução técnica foi aprovada por esta revisão.

**Fontes** · [B — V2.2](../product/specs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md) · [D — dossiê comercial](../product/commercial/Olhai_OS_Dossie_Comercial.pdf) · [M — matriz](../architecture/v2.3/REQUIREMENTS_TRACEABILITY_MATRIX.md) · [S — cenários](../architecture/v2.3/STRESS_TEST_MATRIX.md) · [V — direção visual](../architecture/v2.3/ARCHITECTURE_BLUEPRINT_V1.md).

| ID | Estado | Evidência e interpretação | Responsável e prova de fechamento |
| --- | --- | --- | --- |
| DEC-01 | Registrada | B PGT-05 e H05 permitem entrada opcional sem piso fixo. O exemplo R$ 200 de R$ 700 não fixa uma entrada mínima | Comercial e Financeiro · simular entrada zero, parcial e integral, respeitando as condições da venda |
| DEC-02 | Pendente | B RH-04 e H02 deixam calendário e repasse em aberto. D p. 4 descreve fechamento domingo, pagamento segunda e cartão confirmado elegível antes do depósito. Preservar crédito único ao vendedor original. 2% é ilustrativo | Eduardo e Financeiro · confirmar calendário, evento de elegibilidade, faixa de saldo tardio e reversões. Provar que o depósito posterior não gera nova comissão |
| DEC-03 | Pendente | B VND-02 e VND-04 exigem identidade por par sob encomenda, QR da OS e foto da armação. D pp. 6–7 descreve foto da ficha e código físico do saquinho. Guardar separadamente as identidades de visita, venda, par, OS e embalagem. A foto da ficha não substitui automaticamente a da armação | Operação e responsável clínico · fechar H09/H18, definir fotos exigidas, acesso, retenção e etapa de validação. Simular dois pares na mesma venda, um com pendência |
| DEC-04 | Pendente | D pp. 6–7 e B TEC-03. Fluxo proposto de chegada, ficha, captura, associação física, sincronização, conferência, recolhimento e despacho. A baixa de entrega ao cliente é separada. Falta definir o que pode ser persistido localmente | Operação e Engenharia · sem rede, reenviar a captura duas vezes. Exigir uma presença, uma venda e uma OS por par encomendado. Manter divergências em fila e impedir avanço sem conferência exigida |
| DEC-05 | Registrada | V registra contraste de 3,69:1 para #858585 sobre branco. O token visual de apoio não deve ser aplicado a texto normal sobre branco | Design · medir contraste do par efetivo em ambos os temas e registrar evidência antes de homologar |
| DEC-06 | Proposta | M AC56 cobre lote parcial de OS. S ST-26 cobre também transferência e compra incompletas. ST-26 não aparece literalmente na matriz original. Este vínculo complementar não torna os três processos equivalentes | Estoque e Engenharia · testar remessa 30/28 com duas pendências e compra 980 + 20 com repetição sem duplicar saldo. Conferir AC56 separadamente |
| DEC-07 | Pendente | A direção de monólito modular e banco relacional consta no ADR-01 e no pré-voo. O provedor e a autorização de provisionamento exigem registro próprio | Eduardo e responsável técnico · fechar A1/A7 para o recorte e registrar a decisão de persistência antes da etapa de dados |

## Exemplo de conferência financeira

Venda de R$ 1.000 com R$ 300 confirmados no cartão e R$ 700 recebidos na semana seguinte. Se a regra do dossiê for homologada, a uma taxa fictícia constante de 2%, esperar R$ 6 e R$ 14 para o vendedor original. Na conciliação do depósito, esperar R$ 0 adicional. Se houver estorno, verificar o ajuste contra a regra aprovada antes de liberar a apuração.

## Escopo da revisão

M conserva 24 questões H, 10 requisitos marcados para revisão e 9 dependentes de evidência. Esses grupos podem se sobrepor. Este registro destaca divergências verificadas e não encerra automaticamente as questões H. Consulte o [inventário](DOCUMENT_REGISTER.md) para localizar as fontes.
