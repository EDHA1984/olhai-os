# Olhaí! OS · Arquitetura de referência V1

**03 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Decisão em análise · ADR-01.** Uma aplicação com módulos de negócio, banco relacional e contratos internos explícitos. O desenho mantém a venda consistente dentro de uma transação local e permite substituir uma integração sem reescrever o pedido. O custo é disciplinar limites dentro de uma mesma aplicação e conviver com falhas de processo e de banco compartilhadas.

## 1. Alternativas examinadas sob os mesmos critérios

| Critério | Camadas horizontais convencionais | Monólito modular | Microsserviços por domínio |
|---|---|---|---|
| Primeira entrega e suporte | Poucos elementos. Bom para cadastro simples | Um ciclo de versão. Trabalho inicial em contratos e limites | Múltiplas implantações, identidades, rastreamento e plantão distribuído |
| Venda, estoque, OS e títulos | Transação local simples. Risco de escrita por repositórios compartilhados | Coordenação local por portas públicas e transação curta | Consistência entre serviços exige protocolo, estados intermediários e reconciliação |
| Mudança de fornecedor | Custo baixo se as camadas já separam integrações. Alto se DTOs vazarem | Tradução no adaptador com testes por capacidade | Também depende de contratos. A rede acrescenta modos de falha |
| Isolamento de falhas | Processo e banco comuns | Mesmos limites físicos, com cotas de recursos, trabalho assíncrono seletivo e bloqueio localizado | Pode isolar processo e escalar separadamente. Falha em cadeia continua possível |
| Comprovação necessária | Acesso indevido entre camadas e crescimento do acoplamento | Grafo sem ciclos, propriedade de escrita, restauração e carga | Tudo ao lado, mais compatibilidade distribuída, falha parcial e operação por serviço |
| Quando escolher | Protótipo descartável ou sistema muito pequeno com poucas invariantes cruzadas | Melhor compromisso para múltiplas regras sensíveis e volume ainda incerto | Domínio estável com perfil de carga ou exigência de isolamento próprio e equipe capaz de operá-lo |

Uma base em camadas já existente e adequada seria encapsulada gradualmente. A recomendação depende da inspeção do repositório e CRM prevista em TEC-01. Usar DDD estratégico para distinguir significados, por exemplo “recebido” no laboratório, no pagamento e no extrato. Reservar objetos de domínio elaborados para regras com invariantes reais. Cadastros simples admitem validação e persistência diretas dentro do próprio módulo.

## 2. Limites da fundação

| Parte | Inclui | Exclui |
|---|---|---|
| Núcleo compartilhado mínimo | Tipos de ID opaco, moeda e precisão, instante, correlação, versão e estrutura de erro | Entidade Cliente universal, repositório genérico, percentual de comissão, estados comuns de “pago” e “entregue” |
| Capacidades comuns com dono | IAM mantém vínculo, sessão e decisão de acesso. ORG mantém hierarquia. CTL mantém aprovação e ocorrência. Infraestrutura protege trilha. DOC controla artefato | A capacidade de registrar uma ação não decide a regra comercial. Evento, praça e capacidade pertencem a EVT e AGD |
| Aplicação | Coordena caso de uso, idempotência, transação, política e resposta. Só usa contratos públicos | Não calcula preço ou comissão, não grava tabela de domínio por conta própria |
| Domínios | Regras, transições, registros, versões e eventos de negócio | SDK, tela, SQL de outro dono, URL de integração |
| Infraestrutura | Persistência privada por módulo, identidade técnica, relógio, arquivos, filas, telemetria e recuperação | Aprovar devolução ou interpretar crédito |
| Integrações | Adaptadores de entrada/saída traduzem semântica, identificadores e falhas | Autoridade sobre saldo interno ou acesso irrestrito de robôs |
| Inteligência | Seleção de ferramenta, contexto reduzido, validação, prévia, avaliação e contingência | SQL livre, decisão clínica, financeira ou de crédito autônoma |
| Apresentação | Experiência web responsiva, estados explícitos, formulários contextuais e projeções | Regras críticas exclusivas do cliente, persistência independente por card |

A configuração comum guarda versão, autor, vigência e escopo. A interpretação pertence ao dono. Promoção em CAT, comissão em CMS, autorização em IAM e disponibilidade em EST. Entrada de nova regra no núcleo requer uso comprovado por dois contextos, mesma semântica e ADR com custo de remoção. Na dúvida, manter no contexto de origem.

## 3. C4 em notação Mermaid

As figuras são visões estáticas em níveis C4. As setas indicam quem inicia uma relação, com ação e meio. A caixa delimita o sistema ou contêiner. Um contêiner é uma unidade de execução ou armazenamento. Componentes são responsabilidades internas, sem implantação própria. Todas as tecnologias são candidatas.

### Nível 1 · Contexto

```mermaid
flowchart TD
  A["Pessoa · Equipe de campo e QG"] -->|"Vende e confere por interface autenticada"| S["Sistema · Olhaí! OS"]
  B["Pessoa · Direção e financeiro"] -->|"Decide e concilia por interface autenticada"| S
  P["Pessoa · Laboratório ou parceiro"] -->|"Opera só atribuições"| S
  C["Pessoa · Cliente"] -->|"Acompanha pedido por acesso mínimo futuro"| S
  S -->|"Solicita contato autorizado e recebe resultados"| M["Externo · CRM, canais e voz"]
  S -->|"Solicita processamento e reconcilia"| F["Externo · Pagamento, banco e fiscal"]
  S -->|"Intercambia remessas ou rastreio aprovado"| L["Externo · Laboratório e transporte"]
  S -->|"Envia contexto permitido"| I["Externo · Modelo de IA ou OCR"]
```

O laboratório pode atuar como usuário da interface restrita ou como sistema integrado no futuro. O cliente não herda o acesso de um operador. Os sistemas externos não fazem parte da transação da venda.

### Nível 2 · Contêineres

```mermaid
flowchart TD
  U["Usuários e parceiros autorizados"] -->|"HTTPS"| W
  subgraph S["Olhaí! OS · fronteira de gestão"]
    W["Interface responsiva · navegador ou PWA"] -->|"HTTPS e contrato HTTP"| A["Aplicação modular · API e casos de uso"]
    A -->|"Transação e consulta por escopo"| D[("Banco relacional · PostgreSQL candidato")]
    A -->|"Grava ou lê objeto protegido"| O[("Arquivos privados · versões e hashes")]
    J["Processador de tarefas · mesma versão da aplicação"] -->|"Reivindica trabalho e usa módulos donos"| D
    J -->|"Valida arquivos por permissão"| O
    A -->|"Métricas e rastros reduzidos"| T["Observabilidade · coleta restrita"]
    J -->|"Métricas e rastros reduzidos"| T
  end
  A -->|"Verifica identidade e vínculo"| ID["Externo · Provedor de identidade candidato"]
  J -->|"Adaptadores e limites por conta"| X["Externo · Fornecedores"]
  X -->|"Retorno autenticado se documentado"| A
```

O processador pode começar como tarefa controlada da mesma aplicação. Separar seu processo quando o volume ou a necessidade de isolamento justificar. Mesmo repositório e versão, sem banco paralelo. A trilha de domínio persiste na transação. Uma falha do coletor não apaga a trilha.

### Nível 3 · Aplicação, fechamento de venda

```mermaid
flowchart TD
  W["Interface"] -->|"Fechar venda · C03"| H
  subgraph API["Aplicação · transação T1"]
    H["Entrada · sessão, idempotência e autorização"] -->|"Comando contextual"| X["Coordenador de fechamento"]
    X -->|"Validar referência e preço"| V["VND · pedido, linhas e pares"]
    X -->|"Comprometer disponibilidade"| E["EST · reserva ou consumo único"]
    X -->|"Emitir por par encomendado"| P["OS · ordem e QR"]
    X -->|"Pactuar e iniciar"| F["FIN e PGT · título e intenção"]
    X -->|"Persistir resultado e fatos"| O["Auditoria e caixa de saída"]
  end
  O -->|"Após confirmação local"| J["Processador de tarefas"]
```

Os módulos usam a mesma unidade de trabalho local. O desenho não autoriza o coordenador a editar seus registros. Se uma foto ainda não estiver disponível, o módulo mantém pendência explícita e bloqueia o avanço que dela depende. O envio de arquivos não prolonga bloqueios de estoque.

### Nível 3 · Aplicação, recebimento e conciliação

```mermaid
flowchart TD
  X["Fornecedor ou importação autorizada"] -->|"C05 · comprovante técnico"| G
  M["Operador autorizado"] -->|"C05 · evidência manual"| R
  subgraph API["Aplicação · fronteira financeira"]
    G["Adaptador de entrada · verifica autenticidade"] -->|"Mensagem única"| B["Caixa de entrada durável"]
    B -->|"Normaliza e correlaciona"| R["PGT · resolve identidade econômica"]
    R -->|"Ambiguidade"| I["CTL · revisão sem nova baixa"]
    R -->|"Efeito identificado"| T["Coordenador T2"]
    T -->|"Confirma fato"| P["PGT · transação e efeito"]
    T -->|"Aloca e lança"| F["FIN · título e razão"]
    F -->|"Disponibiliza fatos para cotejo"| C["FIN · conciliação em três níveis"]
  end
  Z["Extrato e liquidação validados"] -->|"C06 · evidência independente"| C
```

### Nível 3 · Aplicação, custódia e entrega

```mermaid
flowchart TD
  U["Operador, scanner ou Kanban"] -->|"C08 a C10 · ação pedida"| A
  subgraph API["Aplicação · conferência e liberação"]
    A["IAM · ator, ponto e alçada"] -->|"Atribuição válida"| T["Coordenador T3"]
    T -->|"Verificar ciclo e parecer"| O["OS · produção e qualidade humana"]
    T -->|"Verificar destino e guardar prova"| L["LOG · custódia e entrega"]
    T -->|"Verificar condição vigente"| F["FIN e VND · saldo e acordo"]
    T -->|"Confirmar movimento aplicável"| E["EST · peça e localização"]
    T -->|"Registrar impedimento após recusa"| C["CTL · divergência deduplicada"]
  end
  L -->|"Fato confirmado"| D["Leitura autorizada · lista e Kanban"]
```

Recusa operacional gera registro seguro fora de uma transação revertida. O comando malsucedido não cria falsa entrega. A mesma prova sozinha não concede acesso. Se faltar a versão atual ou uma verificação crítica, bloquear a liberação.

## 4. Caminho de evolução

1. **Manter limites no mesmo processo.** Cada módulo expõe somente suas capacidades públicas. API First é útil na fronteira móvel, em parceiros e na colaboração entre equipes. Não serializar em HTTP uma chamada interna sem consumidor remoto.
2. **Medir custo de mudança.** Em cada alteração registrar módulos atingidos, contratos incompatíveis, tempo de espera, regressões e consumo. Uma troca de voz que modifique a regra de venda reprova ST-02/16.
3. **Conter primeiro.** Usar orçamento de conexão, consulta e trabalho por classe. Testar réplica de leitura ou processo dedicado quando o custo medido justificar. Uma réplica atrasada não decide saldo ou reserva.
4. **Extrair seletivamente.** Candidato inicial seria processamento de documentos ou comunicação, condicionado a falha recorrente apesar de contenção, escala diferente ou obrigação de isolamento. Exigir dono, contrato, histórico exportável, custo comparado, plano de indisponibilidade e reversão. Comparar leituras em sombra antes de mudar um escritor por vez. Rejeitar extração que destrua atomicidade sem compensação comprovada.
5. **Royalties futuros.** Um consumidor de fatos comerciais autorizados e regras contratuais próprias pode propor obrigações ao FIN. Não há leitura direta das tabelas de pedidos, nem cobrança de assinatura do software. Mudança de contrato exigirá acordo, eventuais extensões aditivas e testes.

## 5. Experiência que a estrutura deve sustentar

A referência desktop de 14/12 prevalece na direção aprovada. Fundo #F7F7F7, superfícies #FFFFFF, bordas #EAEAEA, cinza auxiliar #858585 e primário #252525. Manter seis posições de indicadores para a visão executiva quando autorizadas, performance, próximos eventos e Olhaí! Intelligence. Lucro líquido fica indisponível ou provisório até apuração válida. A equipe comercial recebe indicadores apropriados ao próprio escopo. Verde apenas para vendas/sucesso, amarelo para atenção, tangerina para risco alto, vermelho para atraso ou queda nociva. Roxo e azul discretos como informação. Texto e ícone explicam a direção do indicador. As tonalidades complementares de K são candidatas.

O cinza #858585 sobre branco produz cerca de 3,69 para 1 pela fórmula de luminância da WCAG, abaixo da referência de 4,5 para 1 para texto normal. Reservar para uso compatível ou escurecer texto auxiliar mediante aceite. Conferir foco, componentes, fonte, tamanhos, zoom, modo escuro e alternativa ao arraste. Nenhum resultado de teste de interface foi produzido.

| Rotina | Caminho mínimo proposto | Falha e critério observável |
|---|---|---|
| Recepção | Buscar no evento e tocar em Chegou | Outro evento pede correção, repetição dá uma presença. Registrar quantas vezes se digita o mesmo dado |
| Venda móvel | Reusar ficha, configurar pares, pactuar pagamento e confirmar uma vez | Estado pendente preserva referência. Medir duração total, tempo de provedor, ajuda, tentativas, abandono e correções |
| Laboratório | Abrir volume, conferir par, ver próxima ação | Um card por par. Ação recusada permanece na etapa original, com motivo e alternativa por teclado |
| Retirada | Conferir par e pessoa, resolver saldo quando aplicável, registrar entrega | Qualidade, destino, custódia e alçada atuais antes de liberar. Zero entregas indevidas |
| Direção | Filtrar evento e abrir origem autorizada do número | Exibir corte, reconciliação e incompletude. Mesma coorte reproduz o indicador |

Estados comuns de B §21 permanecem. Na validação futura, observar operadores iniciantes e recorrentes, em celular e rede limitada. Contar passos, necessidade de ajuda, tempo até autonomia, erro e retrabalho. Meta proposta de p90 até 5 minutos na venda de referência, medindo também quem não concluiu. O objetivo original é cinco minutos. O percentil é uma proposta de avaliação. Evitar tela nova se um atalho contextual resolve a ação. Personalização, drawer, busca avançada e mapa final dependem de protótipo. Nenhuma configuração interna aparece só porque existe na arquitetura.

## 6. Referências de desenho consultadas em 15/12/2026

- [Martin Fowler, Monolith First](https://martinfowler.com/bliki/MonolithFirst.html) e [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html). Fronteiras ajustáveis e custo de uma divisão prematura.
- [Eric Evans, DDD Reference](https://www.domainlanguage.com/ddd/reference/). Vocabulário, contextos e relações. A divisão em módulos é proposta própria.
- [Building Evolutionary Architectures](https://evolutionaryarchitecture.com/), de Neal Ford, Rebecca Parsons e Patrick Kua, entre os autores da obra. Evolução por incrementos e verificações objetivas.
- [C4 Model, níveis de diagramas](https://c4model.com/diagrams). Contexto, contêineres e componentes.
- [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/), critérios 1.4.1, 1.4.3, 1.4.11, 2.1.1 e 2.5.7. Contraste, teclado e alternativas ao arraste.

Ver [Domínios e dependências](DOMAIN_MAP.md), [Dados, integridade e indicadores](DATA_ARCHITECTURE.md), [Contratos e integrações](INTEGRATION_CONTRACTS.md) e [Verificações de arquitetura](ARCHITECTURE_FITNESS_TESTS.md).
