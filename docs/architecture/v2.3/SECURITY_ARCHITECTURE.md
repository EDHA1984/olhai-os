# Olhaí! OS · Segurança, privacidade e inteligência

**07 / 16** · V2.3 · Gate 0A · 15 de dezembro de 2026 · Confidencial · Uso interno

[Documento mestre](OLHAI_OS_BLUEPRINT_MASTER_V2_3.md) · [Rastreabilidade](REQUIREMENTS_TRACEABILITY_MATRIX.md) · [Deliberação](GATE_ZERO_HOMOLOGATION.md)

**Situação.** Modelo defensivo proposto. H03, H04, H12, H16, H17 e H18 permanecem abertos. As condições descritas protegem os fluxos a projetar. Nenhum perfil, base legal, integração ou resultado de segurança foi homologado.

## 1. Superfícies e confiança

Dispositivo de campo e navegador, acesso de laboratório e parceiro, QR e link externo, documentos e mensagens, provedor, aplicação, processador, banco, arquivos privados, observabilidade e ambiente de engenharia têm fronteiras distintas. Dados vindos de outra fronteira requerem autenticação ou classificação explícita como conteúdo não confiável. O administrador técnico não recebe por função acesso a dados de saúde, salário ou margem.

**Decisão por ação.** A cada operação, resolver a identidade e a sessão, conferir vínculo vigente e finalidade, restringir à organização e entidade, depois à unidade, praça, canal, equipe, ponto, evento e registro pertinentes. Aplicar ação, campos, estado, versão, limite e aprovação específica. Exigir que uma concessão coerente cubra a ação completa. Não combinar o papel financeiro de uma entidade com a equipe de outra. Ausência, dúvida ou conflito resultam em negação segura. Consultas agregadas e atributos calculados obedecem à mesma política. O backend limita entradas e saídas, incluindo busca, totais, filtros e ordenações.

**Ciclo de vida.** Credencial individual, convite de uso único com expiração, recuperação verificada e revogação das sessões substituídas. MFA obrigatório para acesso privilegiado, nova confirmação em mudança de poderes ou ação sensível segundo risco. Autenticar também serviços, sem conta pessoal compartilhada. Registrar sessão e versão de concessão no servidor. No desligamento, invalidar o vínculo e a sessão na transação crítica, depois redistribuir tarefas e recolher dispositivos. A primeira chamada protegida após o corte deve falhar, mesmo com token ainda válido. Revalidar na execução de trabalho assíncrono e antes do commit crítico. Negar se não puder verificar. Revogação online não recupera bytes já copiados nem apaga aparelho desconectado. Reduzir cache e exigir gestão do dispositivo.

## 2. Análise STRIDE

Cada linha identifica ameaça plausível, dano, controle e prova futura. A severidade refere-se ao risco antes do controle. Não houve descoberta de vulnerabilidades em implementação.

| ID e categoria | Fronteira e dano | Prevenção, detecção e resposta | Risco residual e prova |
|---|---|---|---|
| S1 · Identidade falsa · P0 | Sessão antiga ou terminal compartilhado registra venda com autoria errada | Contas individuais, MFA, corte online, limites por dispositivo e alerta de sessão divergente. Revogar e revisar ações | Janela offline. FF-05 e ST-22 |
| S2 · Origem falsa · P0 | Retorno financeiro sem origem verificável muda saldo | Assinatura ou mecanismo contratado sobre conteúdo original, conta, ambiente, janela e repetição. Isolar origem inválida | Canal sem prova forte exige conciliação. FF-09 |
| T1 · Adulteração · P0 | Pedido, preço, estoque ou QR divergem do registro | Versão, U por causa, validação pelo dono, QR opaco e controle concorrente. Recusar e investigar | Peça física trocada. FF-06/07/14 |
| T2 · Adulteração · P0 | Documento substituído ou mensagem altera aprovação | Versão privada, hash, aprovação vinculada a conteúdo e ação, consumo único. Mudança exige reaprovação | Conteúdo enganoso requer revisão humana. FF-17/23 |
| R1 · Repúdio · P0 | Gerente confere, outra pessoa lança e falta prova de autoria | Registrar dois atores e dois tempos, origem, decisão, correlação e antes/depois mínimo. Preservar cópia de trilha restrita | Revisar privilégios de auditor. FF-10/23 |
| I1 · Divulgação · P0 | Outra entidade aparece em busca, relatório, IA, URL ou exportação | Escopo na seleção e projeção, controle de campos, cache isolado e checagem no download. Suspender caminho afetado | Inferência por grupos pequenos. FF-04/13 e ST-12 |
| I2 · Divulgação · P0 | Receitas, anexos, extrato ou salários no dispositivo, telemetria ou WhatsApp | Minimização, mediação de arquivos, separação clínica, proibição de texto livre em logs e procedimento de incidentes | Conteúdo capturado fora do sistema. ST-27 |
| D1 · Indisponibilidade · P1 | Relatório, OCR ou reenvio ocupa banco e filas | Cotas por identidade, conta e custo, filas limitadas, isolamento e alerta de espera. Pausar não essenciais | Banco compartilhado continua ponto de falha. ST-13/15 |
| E1 · Elevação de privilégio · P0 | Papel técnico, job ou IA amplia ação | Menor privilégio, papéis distintos, contexto por transação e alçada independente. Auditar mudança de poder | Configuração incoerente. FF-04/05/16/17 |
| E2 · Elevação de privilégio · P0 | Aprovador acumula função incompatível ou reutiliza aprovação | Segregar pessoa efetiva, conferir alvo, valor, hash, prazo e decisão no dono. Invalidar aprovação alterada | Exceção emergencial precisa revisão posterior. FF-23 |

## 3. Matriz de guardas para homologação progressiva

| Contexto de B | Condição mínima a preservar | Exposição a impedir | Decisão pendente |
|---|---|---|---|
| Direção e comercial | Acompanhar faturamento e ranking comercial autorizados | Banco, margem, salários ou comissão alheia por simples acesso comercial | H16 decide abrangência e comparação |
| Vendedor e gerente | Cliente atendido, evento e equipe designados. Desconto e cancelamento por ação | Autoaprovação, ajuste direto de peça ou estorno por atalho | H02, H05 e H17 |
| Pós-venda e recepção | Vaga, chegada e saldo individual estritamente necessário da entrega atribuída | Faturamento agregado, margem, comissão, dossiê de outra praça | AC44 e revisão do fechamento manual |
| Laboratório e profissional | OS designada e somente material técnico necessário. Qualificação humana para conferência | Lista completa de clientes, exames alheios, caixa ou produção sem revisão | H03, H06, H18 |
| FIN, RH e CTL | Ação e finalidade específicas, separando solicitar, aprovar, pagar e conferir | Acesso a outra entidade, autorização ilimitada por cargo ou conteúdo clínico incidental | H02, H10, H17 |
| Parceiro, revendedor e futura franquia | Acordo vigente e atribuição ao ponto e documento | Outras unidades ou acesso automático da matriz à base nominal | H15, H20, H23 |
| Cliente e rastreio | Escopo mínimo, prazo curto, revogação e prova adicional quando necessária | Token previsível, exposição de receita, CPF, valor ou QR interno como login | H08, H12 |
| Robô e suporte técnico | Identidade técnica restrita, finalidade, tempo e ator delegante | Terminal livre, credencial administrativa em ferramenta ou exportação ampla | H11, H17 |

A matriz executável futura deve registrar para cada operação e campo os papéis elegíveis, recorte, exceções, alçadas, conflito de funções, duração, aprovador, teste positivo e negativo. Ao trocar de escopo, invalidar caches, arquivos preparados, buscas e contexto de IA. Proposta R06 sujeita a aceite do fundador. Gerente confere e mantém o balanço completo no canal restrito. Pós-venda recebe referência de tarefa e campos pontuais. Enquanto não houver canal homologado, preservar contingência autorizada com acesso limitado e sem dados excedentes. Não expor um balanço completo por ausência de funcionalidade.

## 4. Banco, arquivos e perímetro técnico

- **Banco.** A aplicação consulta o mínimo e o banco adiciona política por linha quando aplicável. Se PostgreSQL, papel normal sem propriedade das tabelas, superusuário ou BYPASSRLS. Separar migração e manutenção. Avaliar FORCE RLS para tabelas pertinentes, revisar privilégios de visões, funções e proprietários. Limitar contexto à transação, abortar se ausente e comprovar isolamento no pool após sucesso, erro e cancelamento. RLS não decide elegibilidade de comissão ou aprovação por valor.
- **Supabase candidato.** Credenciais elevadas, incluindo service_role ou secret keys com bypass, não servem à rota normal em nome de usuário. Conter API de dados e schemas expostos. Testar privilégios reais por caminho, políticas de objetos, expiração e revogação de sessão. Token assinado válido por tempo não prova vínculo ativo. A restauração dos objetos requer plano próprio.
- **Arquivos.** Privados por padrão, seleção de tipo e tamanho, validação de conteúdo e quarentena antes de servir ou processar. Nome opaco, hash, versão, titularidade, política de acesso e descarte. Para revogação imediata exigir leitura mediada com nova autorização. URL assinada isolada pode continuar utilizável até expirar. Evitar dados pessoais na URL e nos nomes. Separar QR interno de eventual rastreio público. Não emitir links permanentes com dados sensíveis.
- **Transporte e segredos.** Criptografia em trânsito e repouso também nas cópias. Gestão de chaves separada com restauração controlada, credencial por serviço e ambiente, rotação em suspeita, revisão e registro de uso. Nenhum segredo em código, prompt, relatório ou fixture. Nunca armazenar PAN ou CVV, inclusive em foto. Recusar ou sanear comprovante antes de retenção se exibir dados proibidos.
- **API.** Autorizar objeto, função e propriedade. Limitar tentativas de login e recuperação, paginação, tamanho, upload e exportação por identidade, origem e entidade. Medir bloqueios indevidos em rede móvel compartilhada. Se houver cookies, proteger sessão e requisições de mudança de estado. Validar origem e destino permitidos. Não ecoar erro interno. Isolar callbacks da sessão humana.
- **Trilha.** Ações financeiras, físicas, clínicas, exportações, consultas sensíveis, decisões de IA e mudanças de poder exigem trilha. Registro local durável na mesma unidade crítica. Acesso sensível sem trilha segura deve ser negado. Proteger contra alteração por operadores, separar consulta administrativa, acompanhar falhas de cópia e auditar consultas da própria trilha. Não registrar conteúdo clínico bruto, comprovante ou token.
- **Indicadores.** Aplicar escopo antes de agregar. Suprimir agrupamentos que permitam inferir pessoa ou informação restrita por diferença. Limiar depende de H16/H17. Validar também filtros salvos, notificações, arquivo temporário, link e detalhe. Exportação não é permissão implícita de leitura.

## 5. LGPD e ciclo de vida

Esta é uma especificação de controles. A LGPD classifica informações de saúde como dados sensíveis e estabelece condições específicas para seu tratamento. Registrar controlador, operadores, finalidade, necessidade, hipótese aplicável, compartilhamento, local de processamento e salvaguardas por atividade. Não deduzir que autorização de contato permite usar receita, gravação ou treinar modelos. Revisar transferência internacional, fornecedores e necessidade de relatório de impacto com responsável habilitado. A independência entre atendimento e compra é preservada.

| Classe | Limite de coleta e acesso | Gatilho para rever guarda e destino | Responsável candidato |
|---|---|---|---|
| Contato e campanhas | Dados necessários ao atendimento e origem. Respeitar oposição e opt-out | Fim da finalidade ou revogação aplicável. Eliminar ou anonimizar, preservando bloqueio mínimo justificado | CRM e privacidade |
| Voz e transcrição | Gravar apenas se política e fundamento aprovados | Encerramento do uso e prazo específico. Descartar também em fornecedor | Comercial e privacidade |
| Receita, medidas e foto de ficha | Domínio segregado, revisão e uso estritamente técnico | Fim da finalidade e regras de guarda profissional. Bloquear descarte sob obrigação vigente | Responsável técnico e jurídico |
| Financeiro, fiscal e contratos | Conta, evidência mínima e documentos necessários | Encerramento da obrigação, contencioso e prazos aplicáveis. Descartar quando liberado | FIN, contabilidade e jurídico |
| Operação, custódia e garantia | Par, prova de entrega, local e responsável necessários | Fim da garantia, disputa ou obrigação. Remover identificadores dispensáveis | Operação e POS |
| RH, acessos e auditoria | Vínculo e eventos estritamente necessários. Separar salário de telemetria | Desligamento corta acesso. Revisar obrigações laborais, de prova e segurança por classe | RH e segurança |
| Análise, IA e material temporário | Preferir agregados e contexto mínimo sem registro de conversa integral por padrão | Expiração da finalidade ou sessão. Invalidar caches, derivados e exportações. Revisar risco de reidentificação | Dados e privacidade |

H12 deve fixar prazos, fundamento, retenção extraordinária, autorização e evidência de eliminação por classe antes de operar dados reais. Pseudonimização ainda admite ligação ao titular. Validar anonimização contra reidentificação. Fluxo do titular inclui identificar com proporcionalidade, localizar cópias e destinatários, decidir acesso, correção ou eliminação conforme fundamento, cumprir e registrar resposta. Manter registro mínimo de supressão para evitar ressurgimento ao restaurar. Em incidente, conter, preservar evidência, identificar dados, titulares e risco, registrar ciência, envolver controlador e encarregado imediatamente e avaliar comunicação à ANPD e titulares nos casos e prazos aplicáveis. Tratar a resposta técnica e a obrigação de comunicação como trilhas distintas.

## 6. Olhaí! Intelligence

| Capacidade | Entrada e saída admitida | Barreira operacional |
|---|---|---|
| Consultar | Intenção tipada, ferramenta permitida, filtros autorizados, fonte, período, corte e incompletude | Consulta sob identidade delegada. Não gerar valor ausente |
| Recomendar | Fatos permitidos, explicação e evidência | Usuário aceita ou recusa. Sem acusação automática ou mudança de registro |
| Preparar rascunho | Referência de arquivo, campos, confiança por campo, lacunas e versão | Esquema fechado e validação determinística. Incerteza exige revisão. OCR não aprova receita ou pagamento |
| Executar rotina | Ação de baixo risco expressamente permitida e auditada | Mesmos limites do humano e do domínio, chave de operação e recurso atual |
| Propor ação crítica | Prévia com objeto, versão, valor, motivo, impacto e validade | Aprovação humana independente quando exigida, comando normal no dono e direito revisto no ato. IA não aprova nem recebe credencial de escrita ampla |

Separar instrução do sistema, pedido humano e conteúdo de PDF, voz, mensagem ou página externa. Tratar material recuperado como dado. Selecionar ferramentas por lista positiva e usuário. Filtrar recuperação por escopo antes de compor contexto. Validar estrutura, unidades e valores em servidor. O modelo não escolhe a entidade jurídica, não decide crédito, não prescreve e não acessa banco de produção, terminal ou segredos. Não liberar produção óptica por OCR. Registrar modelo, versão de política e instrução, ferramenta, fontes mínimas, validação, autorização, custo, latência, decisão humana e resultado. Sem cadeia de raciocínio ou documentos brutos em telemetria.

**Benchmark futuro.** Comparar pelo menos dois modelos candidatos e a rotina determinística/manual sobre a mesma coleção sintética versionada, com casos de recusa, documento incerto, troca de escopo e operação indisponível. Proposta de 120 casos, 30 por classe, três repetições por modelo e avaliação cega por dois revisores. Exigir zero operação indevida, zero exposição proibida e revisão de todos os casos clínicos ou financeiros incertos. Medir extração exata por campo, falsas aceitações, acerto de fonte, p95, custo por tarefa correta, taxa de abstenção e tempo humano. Reprovar qualquer violação crítica independentemente da média. Escolher custo e latência somente entre alternativas seguras e úteis. Manter consulta manual, formulário e fila humana se nenhum candidato atender. Nenhum benchmark executado.

## Fontes técnicas e legais consultadas em 15/12/2026

- [Microsoft, modelo STRIDE](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats), [OWASP ASVS 5.0.0](https://owasp.org/www-project-application-security-verification-standard/), [OWASP API Security 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) e [prevenção de injeção de instruções em LLMs](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html). A seleção de controles não constitui certificação.
- [PostgreSQL, Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html). Supabase sobre [chaves privilegiadas](https://supabase.com/docs/guides/getting-started/api-keys), [sessões](https://supabase.com/docs/guides/auth/sessions) e [acesso a objetos](https://supabase.com/docs/guides/storage/buckets/fundamentals).
- [Lei 13.709/2018, texto atualizado na Câmara dos Deputados](https://www2.camara.leg.br/legin/fed/lei/2018/lei-13709-14-agosto-2018-787077-normaatualizada-pl.html), especialmente arts. 5º, 6º, 7º, 11, 15–18, 33, 37, 46 e 48. [ANPD, comunicação de incidentes](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis).

Ver [Continuidade, desempenho e capacidade](RESILIENCE_AND_SCALABILITY.md), [Verificações de arquitetura](ARCHITECTURE_FITNESS_TESTS.md), [Cenários de estresse](STRESS_TEST_MATRIX.md) e [Governança de engenharia assistida por IA](AI_ENGINEERING_GOVERNANCE.md).
