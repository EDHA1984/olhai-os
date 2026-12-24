# Módulos de negócio

Consulte o [mapa de domínios](../architecture/v2.3/DOMAIN_MAP.md) antes de criar uma pasta. Uma tela pode reunir informações de vários domínios. O domínio responsável pela regra controla sua alteração.

Crie uma pasta por domínio aprovado quando houver uma especificação própria. Use o README de cada pasta para responder às perguntas abaixo e vincule os documentos originais.

| Seção | Pergunta |
| --- | --- |
| Escopo | Que operação o módulo controla? O que cabe aos demais? |
| Requisitos | Quais IDs e critérios da [matriz](../architecture/v2.3/REQUIREMENTS_TRACEABILITY_MATRIX.md) se aplicam? |
| Dados e acesso | Que dados ele altera, quais consulta e quem pode executar cada ação? |
| Contratos | Quais entradas, saídas e transições são válidas? Como tratar repetição ou falha? |
| Evidências | Qual teste comprova a regra? Onde está o resultado e qual revisão foi testada? |
| Pendências | Que decisão falta e quem pode aprová-la? |

## Exemplo de teste proposto

Simule uma venda de R$ 700 com entrada de R$ 200. Entregue duas vezes a confirmação do mesmo pagamento, com o mesmo identificador fictício. Verifique que o financeiro registrou um único recebimento e que o saldo continua em R$ 500. Registre separadamente o resultado observado e a revisão executada.
