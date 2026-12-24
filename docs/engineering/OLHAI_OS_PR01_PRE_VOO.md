# Olhaí! OS · Pré-voo do primeiro PR de código

**15 de dezembro de 2026 · Uso interno · Preparação do Gate 0B**

O primeiro PR de código do Olhaí! OS entrega build reproduzível, testes mínimos, fronteiras entre módulos e checagens de PR. Neste documento, **PR 01** é o nome da etapa de bootstrap. **PR #1** é a numeração histórica relatada para a mudança documental no GitHub.

## Revisão de 23/12/2026

Ver [estado e evidências da base](../governance/FOUNDATION_STATUS.md). Usar o SHA completo da revisão autorizada na execução. O PR #1 estava aberto na conferência. As capturas e falhas de acesso a seguir documentam a revisão anterior.

## Base histórica de 15/12/2026

| Evidência | Estado |
|---|---|
| Identidade da base | Edu confirmou que os anexos representam `EDHA1984/olhai-os`. A captura mostra `main` em `9007aec`, seis commits e `docs/`, `CLAUDE.md` e `README.md` na raiz. |
| Diagnóstico anterior | A captura mostra atividade em `docs/fase-00-diagnostico`. A auditoria independente examinou o diagnóstico em `a48f9e9` e registrou seu parecer na seção 22. O estado atual do PR documental segue pendente de leitura. |
| Integridade do material | As duas cópias recebidas do Blueprint V2.2 em Markdown têm o mesmo SHA-256. Os 16 arquivos locais do pacote V2.3 conferem byte a byte com o ZIP. |
| Base para edição | Pendente. A captura traz SHA abreviado. O ambiente atual contém os documentos e o navegador sem sessão GitHub recebeu 404. A confirmação de SHA completo, instruções, árvore e controles depende do checkout autorizado. |

## Decisões por etapa

| Quando | Decisão ou trabalho | Quem fecha |
|---|---|---|
| Antes da primeira edição | Confirmar B01–B04. Registrar atos de execução, SHA completo, arquivos, ambiente e ferramenta. Fechar A1/A7 para o bootstrap. Proposta técnica de A1: monólito modular, contratos por domínio, um dono de escrita por fato e transação local. Node LTS e TypeScript estrito são candidatos se a árvore confirmada continuar documental. | Edu aprova direção e escopo. Responsável técnico valida checkout, ambiente e ferramenta. Revisor humano avalia o recorte. |
| Antes do merge do bootstrap | Confirmar B05 e o candidato exato. A combinação exigida é revisão independente, checks obrigatórios e evidência vinculada à árvore candidata. Verificar a proteção vigente ou o controle compensatório registrado no projeto. | Responsável técnico, revisor humano e integrador. |
| Em paralelo ao bootstrap | Preparar B06 com escopos sintéticos para o PR 02. Inventariar a fronteira do CRM e a disponibilidade dos contratos externos. Usar as conclusões do diagnóstico sobre governança, revogação e acoplamento como insumo da revisão. Para B04, propor CRM como capacidade externa e desligada na prova. | Arquitetura, segurança e responsável pelo CRM. |
| Antes das provas que dependem disso | A2 trata par individual e OS. A3 trata títulos, pagamentos, repasses e comissão. A4 trata contingência de rede. A6 fixa os objetivos das provas de capacidade e recuperação. A5 e o fluxo de fechamento de campo vão para o marco do AC44. | Edu, responsáveis técnicos e donos de operação, financeiro e privacidade conforme a frente. |

## Checagens que o bootstrap precisa demonstrar

| Checagens | Evidência do candidato |
|---|---|
| QG-01, QG-02 e QG-03 | Diff mapeado a BE-01 e BE-02 e aos caminhos liberados. Build em ambiente limpo com lockfile e verificação de tipos registrada separadamente. |
| QG-04 e QG-05 | Lint executado. Teste mínimo descoberto e aprovado. Fixture alterada reprova pelo comportamento esperado. |
| QG-08 · FF-01 no recorte | O grafo aceita importação pela interface pública e rejeita, em controles distintos, um ciclo e uma importação interna indevida. |
| QG-11 · FF-16 no recorte | Scanner sinaliza uma fixture sem credencial real. Inventário registra versões, licenças, origem e justificativa de dependências. |
| QG-12 · FF-16 e ST-14 no recorte | Mudança sintética fora do caminho autorizado ou que enfraqueça checagem produz evidência de recusa. As provas de escrita de outro domínio e quebra de contrato ficam para o marco em que existirem. |

**Disparo proposto.** GitHub Actions roda as checagens a cada abertura ou atualização elegível do PR e registra revisão, resultado e caminhos alterados. Em paralelo, Codex lê diff e logs autorizados. Alterações em CI, acesso, contratos, esquema, dinheiro ou recuperação recebem revisão aprofundada. O parecer é vinculado ao SHA e revisto quando o candidato muda. Falha obrigatória bloqueia o merge afetado. Um risco crítico comum à fundação pausa os trabalhos que dependam dela. O encaminhamento automático de revisão ao Codex depende de uma integração aprovada. Até lá, a CI pode gerar o pedido de revisão para encaminhamento humano.

## Primeira instrução para o OpenClaude no checkout autenticado

> Abra a cópia de trabalho existente de `EDHA1984/olhai-os` e execute primeiro a inspeção em leitura da seção 2 de `ENGINEERING_READINESS.md`. Confirme o repositório, a branch padrão e o SHA completo de HEAD e compare com o remoto se a sessão permitir. Confira diferenças locais, instruções aplicáveis, manifests, workflows e possíveis branches ou PRs que já tratem dos mesmos caminhos. Use `9007aec` e `a48f9e9` como referências históricas. Leia o diagnóstico no Git se estiver disponível e anote divergências que mudem o recorte do bootstrap. Devolva o inventário B02, os caminhos previstos e a proposta B04. Se houver divergência ou evidência faltante, registre o campo e o impacto. A edição começa com B01–B04 registrados e segundo `OPENCLAUDE_BOOTSTRAP_PROMPT.md`. Vincule a entrega ao SHA e às saídas reais dos checks.

**Estado desta passagem.** Base documental conferida e recorte de execução preparado. SHA completo, conteúdo atual de `CLAUDE.md`, inventário Git, aceite técnico, revisão independente do recorte e testes do bootstrap seguem pendentes.

Fontes: captura do repositório de 15/12/2026, auditoria independente de 14/12 (§§3 e 22), Blueprint V2.3, ficha de homologação, prontidão de engenharia, backlog, gates e prompt de bootstrap.
