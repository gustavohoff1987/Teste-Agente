# Relatório da implantação — Fase 1 (preparação e validação) e ajustes antes da Fase 2

Agente Diagnóstico Territorial da Força de Trabalho na Saúde — Google Cloud Run (serviço de análise) e GitHub Pages (interface).
Comando de implantação de 01/11/2026 (`COMANDO_IMPLANTACAO_REVISADO (1).txt`), Fase 1, e comando de ajustes antes da Fase 2,
teste de gatilho e validação real do Gemini, de 02/11/2026 (`COMANDO_AJUSTES_PRE_FASE2.txt`). Ramo `implantacao/cloud-run-pages`.

**Situação (02/11/2026):** a Fase 1 está concluída (execução 41375485808, commit `b8ae7fb`, os 8 jobs em sucesso). O comando de
ajustes antes da Fase 2 também:
- os ajustes das seções 2 a 5 estão feitos e verificados (execução 41492208661, commit `381523a`, os 8 jobs em sucesso);
- o teste de gatilho passou (seção H);
- a validação real do Gemini foi feita com sucesso (execução 41506330654: 15 chamadas reais de 20, sem 429; seção M).

**Conclusão: 100% das etapas do comando.** O responsável apagou o segredo do ambiente `gemini-real` (V-7) e ativou a
varredura de segredos e a proteção de push (providência 3), ambas conferidas com o `gh` em 02/11/2026. O último CI do ramo
está em sucesso (seção I).

Nada foi publicado: nenhum recurso no Google Cloud, nenhuma configuração do GitHub feita pelo agente (o ambiente, o segredo e
as proteções foram configurados pelo responsável), nenhum merge e nenhum pull request. As únicas chamadas reais ao Gemini
foram as 15 da validação autorizada. **Parecer: Pronto para implantação** (seção L). A Fase 2 pode começar, operação por
operação, com "AUTORIZO F2-n"; o gcloud está instalado e autenticado (P-1, conferida em 02/11/2026). Próxima operação: F2-0
(verificação prévia, só leitura), com P-2 (a trava e os alertas conferidos no Console pelo responsável).

## A. Base escolhida, commit e evidências

**Base: `feat/desafio-adversarial-conversacional`, commit `b50272d` (29/10/2026).** Ramo `implantacao/cloud-run-pages` criado
a partir dele.

| Ramo | Último commit | CI do último commit | Situação em relação à base |
|---|---|---|---|
| `feat/desafio-adversarial-conversacional` | `b50272d` (29/10, 20:19 UTC) | execução 40948024661: os 7 jobs em sucesso (backend 1.168 aprovados e 63 pulados, os de dados reais; dados reais 1.231 aprovados e nenhum pulado; frontend, navegador, governança e resumo) | a base |
| `feat/novos-blocos-incrementais` | `849b40d` (29/10, 18:43 UTC) | execução 40933587141: os 7 jobs em sucesso | 23 commits atrás da base; os 2 exclusivos são `9cf13f8` (Gemini sem teto local, enviado por engano a este ramo) e a reversão dele, `849b40d`. O efeito líquido é só a entrada do registro sobre a reversão; a mudança em si está na base desde `dd5743f` (26/10) |
| `claude/ux-adjustments-coordinates-vm8esj` | `ff8a5fa` (25/10) | — | contido na base (ancestral) |
| `ajustes-ux-diagnostico-territorial-20261024` | `2635582` (25/10) | — | contido na base (ancestral) |
| `main` | `6284151` (09/10) | — | só a SPEC; ancestral da base; não modificado |

Fundamento: a base é a mais completa (contém todos os outros ramos, exceto o par de commits sem efeito líquido), é o ramo
principal de desenvolvimento declarado no `ci.yml` desde 26/10/2026 e tem o CI verde em todos os jobs no último commit.
Nenhuma alteração relevante fica de fora. A escolha não se apoiou na data dos commits.

Repositório: `gustavohoff1987/Teste-Agente`, público, ramo padrão `main`, sem Pages, sem ambientes, sem segredos e sem
variáveis do Actions (lidos pela API em 01/11/2026); único workflow ativo, o `ci.yml`. Em 02/11/2026, pela API pública sem
autenticação: público (`private: false`, `visibility: public`), sem Pages e sem ambientes.

Commits da Fase 1 no ramo: `938717d` (hospedagem: serviço, interface, contêiner e verificações), `04e22dd` (documentação da
implantação), `2863e47` (roteiros com o serviço noutro endereço), `b75fa65` (aviso de ocupado), `41b97bb` (medições),
`b8ae7fb` (teto total das sessões) e `5aad80b` (este relatório). Commits dos ajustes de 02/11/2026: seção M.

## B. Arquivos, classificação das mudanças e mecanismos preservados

**Mudanças de comportamento** (classificadas antes de codar, todas previstas — escopo e compatibilidade —, registradas em
[REGISTRO_DE_COMPORTAMENTO.md](../REGISTRO_DE_COMPORTAMENTO.md), três entradas de 01/11/2026):

| Item do comando (seção 4) | Implementação |
|---|---|
| 1. Upload de 15 MB = 15.000.000 bytes | `backend/carga.py` (`MAX_UPLOAD_BYTES`, limite do pedido) e `backend/main.py`; `frontend/src/paginaUnica.ts` (`LIMITE_DO_ARQUIVO`, `recusaDoArquivo`), `App.tsx`, `JanelaDeEnvio.tsx`; textos, recusas e testes |
| 2. Estados de conexão e mensagem institucional | `frontend/src/conexao.ts` e `AvisoDaConexao.tsx`; `App.tsx`, `SessionPrivacy.tsx`, `painelApi.ts`, `AreaDeAnalise.tsx`, `AnalysisAssistant.tsx`, `historicoConversa.ts`, `styles.css`. O aviso de ocupado só sai com a resposta de uma rota com limite (a lista de `carga.py`) ou depois de 20 s (correção da primeira execução do CI, seção I) |
| 3. Nova tentativa moderada | `conexao.ts`: tentativa curta de 2 s; depois 5, 10, 20, 40, 60 e 120 s; pausa com a aba oculta; botão |
| 4. Nome oficial completo | `index.html`, `App.tsx` (título e rodapé), mensagem institucional |
| 5. CORS restrito | `main.py`: `ADT_ALLOWED_ORIGINS` (produção: só `https://gustavohoff1987.github.io`; desenvolvimento: o Vite local), só `Content-Type` e `X-ADT-Session`, pré-verificação de 2 h |
| 6. `/docs`, `/redoc` e `/openapi.json` fora em produção | `ADT_DOCUMENTACAO_DA_API=0`, já no `Dockerfile` |
| 7. Limites de memória, por sessão e fila de operações pesadas | `carga.py`: vagas (2), fila (8), espera (20 s), 6 pedidos por sessão, 503 com `ocupado`; as rotas pesadas fora do laço de eventos. `conversation_session.py`: o teto total dos resultados guardados passou de 256 para 128 MiB pela medição (seção C); os 32 MiB por sessão ficam |
| 8. Recusa de planilhas malformadas ou desproporcionais | `carga.conferir_xlsx` (100 vezes com piso de 10 MB, ou 150 MB) e `conferir_csv` (6 milhões de células), com a TPL-13 |
| 9. Aquecimento antes da porta | `main._lifespan` (a porta do Uvicorn só abre depois), com a duração no log |
| Seção 6.3 (mensagem de configuração) | `llm_bridge`: a chave inválida (400 `API_KEY_INVALID`) é problema de configuração, como 401/403 |
| Seção 6.2 (provedor simulado) | `llm_bridge._endereco`: `ADT_GEMINI_ENDERECO_DE_TESTE`, só na própria máquina |

**Sem mudança de comportamento do produto** (novos arquivos de implantação e testes): `Dockerfile`, `.dockerignore`,
`backend/requirements-conteiner.txt`; `.github/workflows/` (`ci.yml` com as três alterações permitidas;
`validacao-gemini-real.yml`, `imagem.yml`, `pages.yml`, `teste-gatilho.yml`); `.github/scripts/` (`medir_conteiner.py`,
`planilhas_de_teste.py`, `verificar_chave_google.py`, `conferir_protecao.py`, `validar_gemini_conteiner.py`);
`backend/tests/` (`test_hospedagem.py`, `test_implantacao.py`, `serve_gemini_http.py`, `serve_ui_conteiner.py`,
`ui_conexao.py`, `ui_hospedagem.py`, `ui_sessao.py`; `run_ui_checks.py`, `ui_support.py`, `ui_pagina_unica.py`,
`serve_ui_offline.py`, `test_brazil_cache.py` ajustados); `scripts/implantacao/verificacao_previa.py`;
`scripts/validar_gemini_real.py` (teto rígido); `Docs/implantacao/`.

**Divergências:** a da RQ-FLX-17 (seção F), apresentada na Fase 1, foi aprovada pelo responsável em 02/11/2026, opção (a):
registrada, sem alteração do código (registro de comportamento, entrada de 02/11/2026). Nenhuma divergência aprovada foi
contrariada; a SPEC (inclusive a TPL-09) não foi alterada. A classificação dos ajustes de 02/11/2026 está na seção M.

**Mecanismos preservados:** os contratos analíticos e metodológicos, as fórmulas, os parâmetros, os critérios estatísticos e
as regras espaciais (as análises pelo contêiner são idênticas às da referência, seção C); a governança da autoridade analítica
do modelo conversacional (a conferência de fidelidade, a triagem, nenhum dado ao provedor); a integridade da base pelo
manifesto; a sessão em memória com o prazo de 1.800 s e o catálogo de interações; a consulta da sessão a cada 30 s; a decisão
de 26/10/2026 de não ter teto local de chamadas ao Gemini.

## C. Contêiner (medições no runner do GitHub, não no Cloud Run)

A imagem foi construída e executada no job `conteiner` do `ci.yml` (sem envio a registro), com `--cpus=1 --memory=2g
--memory-swap=2g` e `/tmp` em tmpfs dentro do limite. Medições do artefato `medicoes-do-conteiner` da execução 41372746893
(commit `41b97bb`); a memória das sessões no teto atual, da execução 41375485808 (commit `b8ae7fb`, que só muda esse teto).
Runner: x86_64 com 4 CPUs, limitado a 1 pelo cgroup. **Limitações:** a CPU do runner não é a vCPU do Google; não se reproduz a
restrição de CPU entre requisições, a partida a frio real, a rede, o balanceador nem o escalonamento do Cloud Run. Nada
daqui é confirmação na nuvem; os recursos de produção serão os do Cloud Run. Valores de memória em MiB (cgroup).

**Partida e imagem**

| Medida | Valor no runner |
|---|---|
| Limites lidos no cgroup | `cpu.max` 100000 100000 (1 CPU), `memory.max` 2147483648 (2 GiB), swap 0, `/tmp` em tmpfs, usuário 10001 |
| Imagem | 350,9 MiB descompactada; cerca de 126 MiB comprimida (`docker save` com `gzip -1`, estimativa do que o Artifact Registry guarda) |
| Porta aberta e saúde respondendo | 10,1 s e 10,2 s; o aquecimento (8,5 s: base 7,7 s, biblioteca conversacional 0,8 s) termina antes da porta |
| Memória em repouso, depois da partida | 343,8 MiB (pico 347,6 MiB) |
| Reinício (do `docker start` à saúde) | 9,6 s |
| Encerramento com SIGTERM | 0,6 s, código 0, encerramento no log |
| Gravações fora de `/tmp` | nenhuma (`docker diff`) |

**Análises** — as 21 consultas medidas deram respostas **idênticas** às da referência em processo (o mesmo código e as
mesmas versões fixadas dos testes com dados reais, sem os campos voláteis): o exame da base; 12 análises em `/api/analyze`
(densidade, quantitativos também com todas as competências, relatório, distribuição, comparações, evolução e tendência,
agregação, ranking, espacial, referência mais próxima e critérios combinados) e a rotatividade com planilha; 5 gráficos da
página única, o mapa e as contagens da escolha dos territórios. Tempos de 0,09 a 7,4 s (evolução e tendência); os gráficos
da página única, de 0,14 a 0,27 s. Maior resposta: evolução e tendência, 20,3 MiB (3,8 MiB transferidos com gzip), abaixo
do limite de 32 MiB do HTTP/1. Memória máxima nas análises: 563,9 MiB (pico 630 MiB).

**Planilhas** (geradas no CI, sem dados reais; o gráfico é o de densidade de todos os territórios, com o código territorial
escolhido como no painel Colunas)

| Caso | Desfecho | Exame: s; MiB máx. | Gráfico: s; MiB máx.; itens |
|---|---|---|---|
| CSV pequeno (100 KB) | aceito | 0,15; 438,6 | 0,31; 437,6; 1.072 |
| XLSX pequeno (100 KB) | aceito | 0,38; 437,5 | 0,43; 437,5; 1.198 |
| CSV médio (3 MB) | aceito | 1,26; 440,7 | 1,86; 449,6; 5.570 |
| XLSX médio (3 MB) | aceito | 5,82; 446,0 | 6,22; 448,0; 5.570 |
| CSV de 14,9 MB | aceito | 5,09; 687,8 | 5,03; 683,8; 5.570 |
| XLSX de 14,9 MB | aceito | 33,6; 730,8 | 33,2; 694,4; 5.570 |
| CSV de 15.000.000 bytes (160.936 linhas) | aceito | 4,85; 707,5 | 5,32; 711,1; 5.570 |
| XLSX de 15.000.000 bytes (281.998 linhas) | aceito | 33,9; 721,7 | 33,5; 737,9; 5.570 |
| CSV e XLSX de 15.000.001 bytes, 20 MB e CSV de 40 MB | recusados pelo tamanho (413, "Arquivo acima do limite de 15 MB; nenhum dado foi analisado."), em até 0,1 s | — |
| XLSX malformado e truncado | inválidos (422, "Não foi possível interpretar este arquivo Excel…") | — |
| XLSX com expansão desproporcional (400 MB descompactados) | recusado antes da leitura (422, com a TPL-13), em 0,003 s | — |
| Dois envios simultâneos de 14,9 MB (CSV e XLSX) | aceitos, em 7,8 s e 38,7 s; 855,9 MiB máx. | — |

O XLSX custa de 6 a 7 vezes o CSV do mesmo tamanho, a cada análise: o arquivo é reenviado e lido de novo em cada pedido.

**Memória das sessões** (gráficos de todos os municípios, 8 por sessão, até o teto recusar o primeiro de uma sessão nova; com
as sessões cheias, os envios de planilha)

| Teto total (JSON) | Guardado | Memória real das sessões | Base + sessões | + CSV de 14,9 MB | + XLSX de 15 MB | + dois XLSX de 15 MB juntos (pico) |
|---|---|---|---|---|---|---|
| 256 MiB (antes; execução 41372746893) | 104 gráficos em 13 sessões | 812,9 MiB (3,18 × o JSON) | 1.156,0 MiB | 1.402,6 MiB | 1.463,8 MiB | 1.834,8 MiB (**89,6%** dos 2 GiB) |
| **128 MiB** (agora; execução 41375485808) | 56 gráficos em 7 sessões | 459,5 MiB (3,59 × o JSON) | 802,9 MiB | 1.063,2 MiB | 1.099,3 MiB | 1.488,5 MiB (**72,7%** dos 2 GiB) |

Com o teto antigo, o pior caso ficava a 0,4 ponto do alerta de 90% da medição; com uma instância só, a falta de memória
reinicia o serviço e perde todas as sessões. Pelo item 7 da seção 4, o teto total foi reduzido para 128 MiB (registro de
01/11/2026), e o pior caso medido caiu para 72,7%. No teto, o gráfico é calculado e mostrado, sem a referência para a
conversa, e nenhuma sessão é encerrada.

**Concorrência** (cada usuário simulado repete abertura em paralelo, exame da base, gráficos leves e pesados, mapa, escolha
dos territórios, planilha de 3 MB e conversa com o Gemini simulado de 2 a 20 s, com pausas de 0,2 a 1 s — bem mais intenso que
uma pessoa —, e a consulta da sessão a cada 30 s; 45 s por rodada)

| Vagas | Usuários | Pedidos | Simultâneos (máx.) | Ocupados (503) | Erros | `/api/health` p50/p95/máx. (ms) | Memória máx. (MiB) | Gráfico de todos os municípios p95 (s) | Conversa p95 (s) |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 27 | 4 | 0 | 0 | 2/12/263 | 444,8 | 0,31 | 12,0 |
| 2 | 5 | 141 | 11 | 0 | 0 | 2/117/511 | 768,6 | 0,83 | 15,1 |
| 2 | 10 | 210 | 13 | 0 | 0 | 25/305/876 | 953,4 | 2,77 | 16,6 |
| 2 | 20 | 368 | 22 | 76 | 0 | 17/386/725 | 1.079,6 | 6,64 | 19,3 |
| 1 | 10 | 205 | 15 | 1 | 0 | 8/171/345 | 703,9 | 3,46 | 16,1 |
| 1 | 20 | 397 | 21 | 92 | 0 | 10/246/542 | 898,9 | 4,29 | 19,1 |

Nenhum 429 (não há plataforma no runner); todo 503 foi a resposta legível de ocupado; nenhum erro sem resposta legível; nenhuma
falta de memória. A saúde respondeu abaixo de 1 s durante as operações pesadas: elas não bloqueiam o laço de eventos.

**Definidos pela medição** (aplicados no [roteiro da Fase 2](ROTEIRO_FASE2.md), F2-6):

- **Concorrência do Cloud Run: 40.** O máximo medido foi de 22 pedidos em andamento com 20 usuários simulados. Com 40, a
  abertura de páginas (3 a 4 pedidos paralelos) e a conversa longa não esbarram no limite da plataforma, que seguraria os
  pedidos ou responderia 429 sem CORS (no navegador, falha de rede e o aviso de indisponibilidade) antes do limite legível do
  próprio serviço (ocupado). As operações pesadas já são limitadas pelo serviço; as leves pesam pouco na memória.
- **Timeout: 150 s.** Na conversa, nenhuma chamada nova ao Gemini começa depois de 20 s e cada uma vai até 75 s (cerca de 95 s),
  mais até 20 s de espera por vaga para ler a base; a tela desiste aos 100 s. Nas pesadas, até 20 s de fila e 33,9 s do XLSX
  de 15 MB (71 s com dois juntos).
- **Semáforo das operações pesadas: 2 vagas, fila de 8, espera de 20 s (mantidos).** Com 1 vCPU, 1 ou 2 vagas dão vazão
  parecida (20 usuários: 368 e 397 pedidos; 76 e 92 ocupados), mas com 1 vaga um XLSX de 15 MB (cerca de 34 s) seguraria todas
  as outras operações pesadas, que receberiam "ocupado" depois de 20 s de fila. O custo de memória da segunda vaga está na
  medição do pior caso (sessões no teto e dois XLSX juntos).

## D. Interface

- **Build:** `npm run build` (TypeScript, testes do Node e Vite) no job `frontend`; no job `conteiner`, também o build do
  Pages (`ADT_BASE_DA_PAGINA=/Teste-Agente/`, serviço noutro endereço), os dois sem nenhuma ocorrência do padrão de chave. O
  `base` padrão continua `/`. `VITE_API_BASE_URL` é variável do repositório (não secreta), criada só no F2-9.
- **Pages:** `pages.yml` (build sem ambiente; publicação no ambiente `github-pages`, Node 22.23.4 fixado, `npm ci`,
  verificações, padrão de chave no build). A origem do CORS é `https://gustavohoff1987.github.io` (sem caminho).
- **Comunicação com o backend e recursos visuais:** `ui_hospedagem.py` passou (recursos sob `/Teste-Agente/`, fonte embutida,
  nome oficial no título, serviço noutro endereço com CORS para a base, o gráfico com a sessão, o CSV e o modelo XLSX,
  documentação da API desligada, CORS só da origem da página), e os roteiros da página única, da área de análise e do mapa
  passaram com a base versionada na mesma topologia (seleção, gráficos, mapa, envio de planilha, Histórico, Nova sessão). A
  página não tem rotas internas (só a âncora `#topo`).
- **Estados de conexão (A a G):** `conexao.test.mjs` (relógio simulado) e `ui_conexao.py`, com o serviço de verdade parado e
  restabelecido no contêiner, passaram: A e B (o serviço parado na abertura: o aviso de partida e, depois da tentativa curta, a
  indisponibilidade com o texto institucional, sem detalhes técnicos), G (o botão, a pausa com a aba oculta e o
  restabelecimento automático com "Conexão restabelecida."), F (arquivo malformado e acima de 15 MB), D (a conversa sem o
  Gemini), C (o ocupado com o aviso e a nova tentativa sozinha do gráfico) e E (o reinício do contêiner com a sessão aberta:
  o aviso de sessão expirada ou indisponível, distinto da indisponibilidade).

## E. Gemini

- **Testes simulados:** pytest (`test_hospedagem.py`, provedor simulado por HTTP no formato real) e, no contêiner, os 13
  cenários da medição, todos corretos e sem detalhe técnico na tela: sucesso; demora de 5 s; saída fora do contrato com as 2
  regenerações (3 chamadas) e a reserva; tempo esgotado aos 75 s, 503 e 500 (espera por indisponibilidade); 429 por minuto
  (RetryInfo de 3 s) e o retorno depois da espera; chave inválida (400 `API_KEY_INVALID`) e recusada (403), como configuração;
  429 por dia (QuotaFailure), com espera até a virada do dia no horário do Pacífico; e o motor funcionando sem o Gemini.
- **Validação real (02/11/2026): feita, com sucesso.** Execução 41506330654: 15 chamadas reais de 20, sem interrupção e
  sem nenhum 429; as 10 respostas redigidas pelo Gemini passaram na conferência de fidelidade (8 na primeira tentativa, 2
  depois de uma regeneração), em 1,03 a 3,93 s (mediana de 1,5 s); a chave inválida apareceu como problema de configuração.
  Detalhes na seção M.
- **Validação real (preparada na Fase 1, executada em 02/11/2026):** `validacao-gemini-real.yml` com o job `conferir-protecao` (sem ambiente e
  sem segredos) e o job `validacao` (ambiente `gemini-real`), teto de 20 chamadas somadas, 429 real encerra, chave inválida
  noutro contêiner e relatório sanitizado conferido contra o padrão de chave. O mecanismo é demonstrado por testes com
  respostas simuladas da API (`test_implantacao.py`): para sem chamadas quando o repositório não está público (desde
  02/11/2026), o ambiente não existe, não tem revisor, aceita outras etiquetas ou ramos, o gatilho não é a etiqueta ou o
  commit não pertence ao ramo; sem o segredo, nenhum pedido sai. Desde 02/11/2026, as mensagens começam com pelo menos 10 s
  entre si (precaução desta validação, não um limite da aplicação: o nível gratuito admite 15 chamadas por minuto, e um
  429 real encerra a validação), o roteiro registra o
  tempo de cada mensagem e o resumo sanitizado sai também nas anotações da execução (`anotar_validacao.py`), legíveis pela API
  pública do GitHub sem login.
  A validação real dependia de "AUTORIZO A VALIDAÇÃO REAL DO GEMINI" (providências V-1 a V-7), concedida em 02/11/2026.
- **Chamadas por mensagem (medidas):** 1 por mensagem numa conversa típica, 0 nas respondidas localmente ("Obrigado!") e até 3
  com as regenerações. Na validação real: 1 nas redigidas pelo Gemini na primeira tentativa, 2 nas duas com regeneração, 0
  nas respondidas pelo canal sistêmico ou localmente.
- **Capacidade frente ao nível gratuito:** 15 requisições por minuto (RPM), 250 mil tokens por minuto (TPM) e 500
  requisições por dia (RPD) para o `gemini-3.5-flash-lite`, conferidos pelo responsável no AI Studio em 02/11/2026, no projeto
  da chave em uso (o provedor pode mudá-los): cerca de 15 mensagens por minuto e 500 por dia, somando todos os usuários. Sem teto local (decisão de
  26/10/2026): a proteção é a espera após o 429 e a resposta determinística de reserva.
- **Segurança da chave:** o histórico público (5 ramos e 8 pull requests) não tem nenhuma ocorrência dos padrões de chave do
  Google; o padrão do comando (`AIza` + 35) não cobre o formato da chave em uso (`AQ.`), e a verificação confere os dois. Uma
  ocorrência existe só num stash local, nunca enviado (providência 4). A imagem, os builds da interface e os artefatos foram
  conferidos em cada execução do job `conteiner`, sem nenhuma ocorrência; o `.dockerignore` exclui `.env`.
- **Secret Manager:** preparado no roteiro (F2-4): segredo `gemini-api-key` cadastrado pelo responsável no Console (P-4), lido
  só pela conta de execução, na versão fixada.

## F. Sessão de 30 minutos (TPL-09, RQ-FLX-17)

1. **Comportamento efetivo:** a consulta periódica, a reconexão e as atividades automáticas não renovam o prazo; só as
   interações do catálogo renovam; a expiração ocorre aos 1.800 s sem interação; o encerramento é imediato. Conferido pelo
   código (`conversation_session.py`, `conversationSession.ts`), pelos testes existentes, por `ui_sessao.py` (prazo reduzido
   só no servidor de teste: consulta sem renovação, interação com renovação, expiração com o aviso, encerramento imediato e aba
   congelada) e pela API do contêiner (1.800,0 s ao criar; 1.797,0 s depois de 3 s com a consulta; 1.800,0 s depois da
   interação; 410 depois do encerramento e depois do reinício).
2. **Permanência da instância:** enquanto uma aba com sessão ativa consulta a sessão a cada 30 s, a instância recebe uma
   requisição a cada 30 s e não fica ociosa. Sem requisições, o Cloud Run pode manter a instância ociosa por até 15 minutos e
   depois encerrá-la. Abas em segundo plano (o Chrome espaça os temporizadores; com o tempo, a uma vez por minuto), aparelhos em
   repouso e navegadores móveis (que suspendem a página) espaçam ou suspendem as consultas: sem consultas por mais de 15
   minutos, a instância pode ser encerrada, e a sessão se perde antes dos 30 minutos. Reproduzido em `ui_sessao.py` com a aba
   congelada (nenhuma consulta sai; a sessão expira no servidor; ao voltar, a tela avisa).
3. **Limites das consultas:** elas não protegem contra a troca de instância pelo Cloud Run (que ocorre em operação normal),
   nova revisão, falta de memória, reinício ou suspensão pela trava. Em todos esses casos, as sessões em memória se perdem; a
   interface mostra "A sessão anterior expirou ou ficou indisponível no servidor." e começa outra (reproduzido em
   `ui_conexao.py` com o reinício do contêiner).
4. **Impacto financeiro (medido):** cada consulta leva cerca de 1 ms no contêiner (p95 de 1,2 ms) e cada pré-verificação do
   CORS, menos de 1 ms (válida por 2 h); com o arredondamento de 100 ms, cada consulta isolada conta 0,1 s. São 12 s faturáveis
   por hora de aba aberta com sessão ativa e 6 s até a expiração de 30 minutos: cerca de 0,02% da trava por hora de aba.
5. **Testes:** `ui_sessao.py` e `ui_conexao.py` passaram (seção I).

**Divergência aprovada em 02/11/2026:** a RQ-FLX-17 garante que "a reconexão tecnicamente possível antes da expiração
mantém a mesma sessão"; com sessões em memória e mínimo 0 instâncias, a perda antes do prazo é possível nos casos dos itens
2 e 3. Riscos: perder análises não exportadas e a conversa; a interface avisa e começa outra sessão, sem confundir com a
indisponibilidade do serviço. Alternativas apresentadas: (a) registrar a divergência sem alterar o código, a recomendada, a
menos complexa, coerente com as decisões de não ter banco nem instância mínima; (b) complementar o aviso, o que exige alterar
a TPL-09; (c) instância mínima, cerca de US$ 20 por mês, acima da trava de R$ 11; (d) persistência das sessões, contrária à
decisão de não usar banco. **O responsável adotou a opção (a)**: a divergência está no registro de comportamento (entrada de
02/11/2026) e no README ("Sessões"), sem mudança no código, na TPL-09 ou na SPEC.

## G. Custos

**Na trava (Cloud Run, custo bruto, sem a franquia):** 1 vCPU + 2 GiB a cerca de US$ 0,000029 por segundo de instância ativa
(US$ 0,000024 da vCPU e US$ 0,0000025 por GiB, cobrança por requisição; a conferir na tabela do Google). R$ 11 (cerca de US$ 2)
cobrem cerca de 69 mil segundos, **cerca de 19 h de instância ativa por mês** (a franquia gratuita cobriria cerca de 50 h, mas a
trava não a desconta). Com cobrança por requisição, a instância só conta enquanto há requisição em andamento (pedidos
simultâneos contam uma vez), na partida e no encerramento, arredondado a 100 ms.

Segundos faturáveis por interação, **estimados com os tempos do runner** (a vCPU do Google pode ser mais lenta ou mais rápida):

| Interação | Segundos faturáveis |
|---|---|
| Partida a frio (depois de 15 min sem uso) e encerramento | cerca de 11 s |
| Abrir a página (saúde, sessão e estado do Gemini, em paralelo) | 0,1 s |
| Usar os dados do Brasil (exame da base) | 0,3 s |
| Cada mudança no gráfico (gráfico, mapa e contagens) | 0,2 a 0,5 s |
| Análise completa pelo motor (`/api/analyze`, pela API; a página única usa o gráfico) | 0,7 a 7,4 s |
| Mensagem na conversa (a requisição dura o tempo do Gemini, que só a validação real mede) | cerca de 2 a 5 s (estimativa) |
| Planilha CSV de 3 MB: exame e cada gráfico | 1,3 s e 1,9 s |
| Planilha CSV de 15 MB: exame e cada gráfico | 4,9 s e 5,3 s |
| Planilha XLSX de 15 MB: exame e cada gráfico (reenviada e lida de novo) | 33,9 s e 33,5 s |
| Aba aberta com sessão ativa (consultas) | 12 s por hora |

**Horas e interações por mês até a trava (estimativas):** uma sessão típica com a base do Brasil (abrir, 20 mudanças no
gráfico, 5 mensagens e a aba aberta por 30 minutos) consome cerca de 30 s: **cerca de 2.300 sessões por mês** (cerca de 75 por
dia), ou cerca de 1.700 se cada uma começar com partida a frio. Com uma planilha CSV de 3 MB e 10 gráficos, cerca de 40 s
(1.700 por mês); com um XLSX de 15 MB e 10 gráficos, cerca de 390 s (**cerca de 175 por mês**). Só a aba aberta, sem
interações: cerca de 5.700 horas de aba por mês.

- **Fora da trava:** Artifact Registry acima de 0,5 GB (2 versões de cerca de 126 MiB cabem); Secret Manager acima da
  franquia; Cloud Logging acima de 50 GiB; tráfego de saída que não entre na trava (detalhe no
  [roteiro](ROTEIRO_FASE2.md#custos-fora-da-trava-estimativas-conferir-no-console)). Sem Cloud Build e sem varredura de
  vulnerabilidades.
- **Riscos de cobrança excedente:** a trava tem atraso e não cobre outros serviços; a partida a frio é cobrada; a conversa é
  cobrada durante a espera pelo Gemini; um XLSX de 15 MB consome cerca de 34 s de CPU a cada análise.
- **Medidas preventivas:** máximo de 1 instância, cobrança por requisição, sem aumento de CPU na partida, vagas e fila para
  operações pesadas, limite de 15 MB, o pedido abandonado na fila sai sem calcular, o log de acesso do Uvicorn desligado (o
  Cloud Run já registra as requisições), a política de limpeza do Artifact Registry e a verificação prévia (F2-0).

## H. Gatilhos

- **`ci.yml` no ramo de preparação: comprovado.** Cada envio do ramo disparou o CI: execuções 41369463989 (`2863e47`),
  41372746893 (`41b97bb`) e 41375485808 (`b8ae7fb`).
- **Gatilhos por etiqueta** (`validacao-gemini-real-*`, `imagem-*`, `publicacao-pages-*`): não podem ser comprovados na Fase 1
  (enviar etiquetas não está autorizado). A sintaxe dos workflows passou no actionlint (job `conteiner`), e os testes de
  `test_implantacao.py` conferem que só há os gatilhos previstos, sem `workflow_dispatch`, `repository_dispatch` ou
  `workflow_run`. O `teste-gatilho.yml` está pronto e só roda depois de "AUTORIZO O TESTE DE GATILHO", concedida em
  02/11/2026.
- **Teste de gatilho (02/11/2026): comprovado.** A etiqueta `teste-gatilho-20261102`, enviada às 18:02:12 UTC ao último
  commit verificado (`381523a`, execução 41492208661 em PASS), acionou em 1 s a execução 41496728825 do `teste-gatilho.yml`,
  que não está no ramo padrão. O job `registrar` terminou em sucesso em 31 s e registrou `ref: refs/tags/teste-gatilho-20261102`,
  `commit: 381523ae7403…` e `evento: push`. A etiqueta foi apagada em seguida no GitHub e na cópia local, e o apagamento não
  iniciou nenhuma execução. Os workflows protegidos usam o mesmo mecanismo (`push` de etiqueta com o padrão de cada um).
- **Se um gatilho não funcionar:** parar e apresentar as alternativas — ramo dedicado de acionamento com regra de ramo no
  ambiente; os arquivos de workflow no `main` (exige autorização para modificar o `main`); ou a validação real executada pelo
  responsável num terminal separado, com `scripts/validar_gemini_real.py`.

## I. Testes

Antes de cada envio, só as checagens de segundos do AGENTS.md (`py_compile`, `tsc --noEmit`, a governança depois do commit e
o padrão de chave nos arquivos alterados); os testes completos rodaram só no GitHub Actions.

| Execução | Commit | Resultado |
|---|---|---|
| 41369463989 | `2863e47` | 6 de 8 jobs em sucesso; o `conteiner` falhou em três pontos (abaixo) e, com ele, o `resumo` |
| 41372746893 | `41b97bb` | os 8 jobs em sucesso; os 6 roteiros de navegador do contêiner e da sessão passaram |
| 41375485808 | `b8ae7fb` | os 8 jobs em sucesso; a medição sem nenhum problema, com o pior caso de memória a 72,7% dos 2 GiB |
| 41492208661 | `381523a` (ajustes de 02/11/2026) | os 8 jobs em sucesso: `backend` 1.237 aprovados e 63 pulados (os de dados reais); `dados-reais` 1.300 aprovados e nenhum pulado; `frontend`, 160 testes do Node e nenhuma falha; navegador, contêiner e governança em ordem. Os 12 testes novos são a conferência do repositório público, o ritmo das mensagens, as anotações e o passo do workflow |
| 41510828308 | `da65a1c` (relatório de 02/11/2026) | os 8 jobs em sucesso |
| 41516575786 | `4d32bb4` (parecer revisto) | os 8 jobs em sucesso |
| 41529991952 | `c762c2e` (limites do Gemini, P-1 e segurança) | os 8 jobs em sucesso |

Na execução 41375485808: `backend`, 1.225 testes aprovados e 63 pulados (os de dados reais, que rodam no job seguinte);
`dados-reais`, 1.288 aprovados e nenhum pulado; `frontend`, os 160 testes do Node e o build; navegador, os 8 roteiros do
`ui-block1`, o do `ui-conversational` e os 6 do `conteiner` (hospedagem, conexão, página única, área de análise e mapa com a
base versionada, e a sessão); `governanca` em ordem.

**Problemas encontrados e corrigidos na Fase 1:**
- antes do primeiro envio: a chave inválida do Gemini (resposta real 400 `API_KEY_INVALID`) caía como falha interna, sem a
  espera de configuração; as rotas pesadas bloqueavam o laço de eventos (a saúde e a consulta da sessão esperavam o cálculo);
  o arquivo enviado era lido inteiro antes da conferência do tamanho; as mensagens de erro mostravam o código HTTP, e a falha
  de rede no gráfico mostrava o texto técnico do navegador; a verificação de saúde da interface era única, sem nova tentativa;
  o padrão de chave do comando não cobria o formato da chave em uso;
- na execução 41369463989: **o aviso de ocupado sumia no instante em que aparecia** (defeito do produto: a resposta da
  interação da sessão, que não espera vaga, o tirava; `b75fa65`); e dois defeitos da própria medição (as planilhas iam ao
  gráfico sem a escolha do código territorial, que o nome da coluna nunca estabelece; a conferência do prazo esperava 1.800
  exatos, e o serviço devolve o tempo restante com fração; `41b97bb`);
- na mesma revisão, a medição da memória das sessões não chegava ao teto pedido pelo comando (139 MiB de 256): passou a encher
  as sessões até o teto e a medir os envios com elas cheias, e a concorrência passou a registrar os pedidos simultâneos
  (`41b97bb`);
- na execução 41372746893: **o pior caso de memória chegou a 89,6% dos 2 GiB** (sessões no teto de 256 MiB e dois XLSX de
  15 MB juntos): o teto total foi reduzido para 128 MiB (`b8ae7fb`).

**Só se confirma no Cloud Run:** a partida a frio real (com a CPU do Google e sem o aumento na partida), a restrição de CPU
entre requisições, a latência da rede, o balanceador (que devolve 429 acima da concorrência com uma instância), o encerramento
por ociosidade e a troca de instâncias, o consumo efetivo da trava e o tráfego de saída.

## J. Providências que dependem do responsável

Em ordem, com o porquê. O passo a passo está em [PROVIDENCIAS_DO_RESPONSAVEL.md](PROVIDENCIAS_DO_RESPONSAVEL.md).

| Ordem | Providência | Situação em 02/11/2026 | Por quê |
|---|---|---|---|
| 1 | Decidir a divergência da RQ-FLX-17 | resolvida: opção (a) | a sessão pode se perder antes dos 30 minutos com mínimo 0 instâncias (seção F) |
| 2 | Decidir a política dos dados com o repositório público | resolvida: a caracterização e o repositório público no README | o README dizia que o repositório devia ser privado; o Pages e as proteções dos ambientes dependem de ele ser público no plano gratuito |
| 3 | Ativar a varredura de segredos e a proteção de push | feita em 02/11/2026; as duas ativadas, conferidas com o `gh`, nenhum alerta aberto | barram o envio acidental de uma chave ao repositório público |
| 4 | Descartar o `stash@{0}`, depois de extrair os três scripts soltos de `.local/`, e proteger o `main` localmente | feita em 02/11/2026, com a autorização do responsável (seção M) | o stash guardava o `backend/.env` com a chave, que um `stash pop` seguido de commit publicaria; o `main` não tem `.gitignore` |
| 5 | Instalar o `gh` | feita em 02/11/2026 | com ele, o agente lê o log e os artefatos das execuções |
| 6 | Teste de gatilho | feito: comprovado (seção H) | comprova que uma etiqueta aciona um workflow que não está no ramo padrão, antes de a validação real e a Fase 2 dependerem disso |
| V-1 a V-6 | Validação real do Gemini | feita, com sucesso (seção M) | sem ela, o parecer não podia ser "Pronto para implantação" |
| V-7 | Apagar o segredo `GEMINI_API_KEY` do ambiente `gemini-real` | feita em 02/11/2026: o ambiente está sem segredos (conferido com o `gh`) | a validação acabou; era só a cópia no GitHub, e a chave continua válida |
| P-1 | Instalar o gcloud e autenticá-lo | feita em 02/11/2026: versão 591.0.0, conta Google do responsável, projeto `agente-diagnostico-territorial`, configuração `default` (conferido só em leitura) | toda a Fase 2 usa o gcloud |
| P-2 | Conferir a trava e os alertas no Console | feita em 02/11/2026: limite de R$ 11 do Cloud Run (Configurado; 50, 80 e 100%) e orçamento de alertas de R$ 11 (25, 50, 75 e 100%), sem alteração | a Fase 2 só começa com o controle de gastos confirmado |
| P-3 a P-9 | Os ambientes `producao` e `github-pages`, o segredo no Secret Manager e a restrição da chave, o Pages, as aprovações, as autorizações F2-n e as conferências no navegador | pendentes | cada operação da Fase 2 depende delas (seção K) |

## K. Roteiro da Fase 2

[ROTEIRO_FASE2.md](ROTEIRO_FASE2.md): F2-0 a F2-13, com os comandos revisados e não executados, o efeito, o custo esperado e
como desfazer cada operação, e os custos fora da trava. A concorrência (40) e o timeout (150 s) do F2-6 vêm da medição
(seção C). Ajustes de 02/11/2026 (seção 4 do comando):
- a política de limpeza do Artifact Registry protege por etiqueta (regra Keep) a imagem em uso e a anterior, a da reversão, e
  começa em simulação (F2-2), com os registros de auditoria de gravação de dados do Artifact Registry ligados no próprio F2-2:
  pela documentação do Google, o resultado da simulação só aparece neles, e o processo periódico do Google faz efeito em cerca
  de um dia;
- a marcação `em-uso` e `anterior` a cada implantação e reversão (F2-6);
- as exclusões só no F2-13, operação nova com autorização própria, depois de uma simulação com pelo menos três versões que
  preserve as duas imagens. **Revisto em 02/11/2026 pelo responsável:** a F2-2 fica só com o repositório, e a política de
  limpeza, a simulação e os registros `DATA_WRITE` ficam adiados (F2-13, só se necessária). Sem limpeza automática, nada é
  apagado; as etiquetas `em-uso` e `anterior` da F2-6 continuam;
- o 404 de `/docs` sem `curl -f` e o CORS pelos cabeçalhos, sem `Access-Control-Allow-Origin` para uma origem estranha e com
  ele para `https://gustavohoff1987.github.io` (F2-8);
- as conferências na interface ficam com o responsável, no navegador, e as do agente, só pela API (F2-9 a F2-11; P-9);
- o gcloud: não instalado em 02/11/2026 de manhã; instalado e autenticado depois pelo responsável (P-1).

## L. Parecer (revisto em 02/11/2026)

**Pronto para implantação.** Revisto depois de o responsável ativar as proteções do repositório; antes, era "Pronto com
ressalvas", com uma única ressalva, a varredura de segredos e a proteção de push desativadas.
- **O que a Fase 1 pede** está implementado e verificado no CI com o Gemini simulado:
  - a imagem roda com 1 CPU e 2 GiB e parte em cerca de 10 s, com o aquecimento antes da porta;
  - dá as mesmas respostas da referência em todas as famílias;
  - recusa o que deve recusar antes de ler e mantém a saúde respondendo sob carga;
  - cabe na memória no pior caso medido: 72,7% dos 2 GiB, depois do ajuste do teto das sessões;
  - a interface aberta pelo Pages trata os estados A a G.
- **A validação real do Gemini**, que faltava, foi feita com sucesso em 02/11/2026 (seção M):
  - 15 chamadas reais de 20, sem 429;
  - todas as respostas redigidas pelo Gemini passaram na conferência de fidelidade;
  - a chave inválida foi tratada como problema de configuração.
- **O gatilho por etiqueta** está comprovado (seção H).

- **As proteções do repositório**, conferidas com o `gh` em 02/11/2026, estão ativas: a varredura de segredos
  (`secret_scanning`) e a proteção de push (`secret_scanning_push_protection`), sem nenhum alerta aberto. Com o repositório
  público e a chave passando por segredos do GitHub e do Secret Manager, elas barram o envio acidental de uma chave. Seguem
  desativados, como opcionais, os padrões genéricos, a verificação de validade e as atualizações de segurança do Dependabot.

Nenhuma ressalva impede a implantação. A Fase 2 continua dependendo, operação por operação, de "AUTORIZO F2-n".

Riscos que só se confirmam na Fase 2 e não impedem o início dela:
- **Medições:** são do runner do GitHub. A partida a frio, a CPU entre requisições, a rede, o balanceador e o consumo real da
  trava só se confirmam no Cloud Run (F2-8 e F2-12).
- **Planilha XLSX de 15 MB:** leva cerca de 34 s por análise no runner, porque é reenviada e lida de novo a cada pedido. É o
  principal risco de espera para quem a usa e de consumo da trava; o CSV do mesmo tamanho leva cerca de 5 s.
- **Nível gratuito do Gemini:** admite 15 chamadas por minuto e 500 por dia para todos os usuários juntos (conferido em
  02/11/2026; o provedor pode mudar). Acima disso, a conversa
  espera e usa a resposta determinística de reserva (decisão de 26/10/2026, sem teto local).

Pré-requisito da Fase 2: o gcloud instalado e autenticado (P-1) — feito em 02/11/2026.

Resolvidas em 02/11/2026:
- a validação real do Gemini, com o segredo do ambiente `gemini-real` apagado depois (V-7);
- o gatilho por etiqueta;
- a divergência da RQ-FLX-17 (opção a);
- a política dos dados com o repositório público;
- o stash local com a chave (descartado, com o `main` protegido localmente);
- a varredura de segredos e a proteção de push (ativadas pelo responsável).

## M. Ajustes antes da Fase 2, teste de gatilho e validação real (02/11/2026)

**Decisões do responsável (seção 1 do comando):** a caracterização das bases ("informações agregadas, de natureza pública, que
não expõem dados pessoais ou sensíveis de cidadãos"), a procedência (dados oficiais do Ministério da Saúde, com extração
autorizada), a natureza (agregados por território e competência, sem registros individuais nem identificadores;
redistribuição permitida), o repositório público, a opção (a) para a RQ-FLX-17 e a chave atual mantida.

**Classificação (regra 1 do AGENTS.md), pela leitura, antes de codar:**
- a política dos dados no README e nos documentos: documentação, sem mudança de comportamento (o sistema, os dados versionados
  e a interface continuam iguais); a SPEC não trata de licença, privacidade do repositório nem data de extração, e nada nela é
  contrariado;
- as duas anotações internas da biblioteca conversacional (B-0190 e B-0299): arquivo do produto, sem mudança de
  comportamento (não são exibidas nem enviadas ao provedor);
- a conferência do repositório público, o ritmo, os tempos e as anotações da validação real: workflows e scripts de
  implantação, fora do produto;
- a opção (a) da RQ-FLX-17: divergência aprovada, no registro de comportamento;
- o roteiro e as providências: documentação.

**Ajustes feitos**

| Seção do comando | Ajuste | Commit |
|---|---|---|
| 2 | README, "Política dos dados do Brasil": a caracterização com o texto exato; item 8, o repositório público (o Pages e as proteções dos ambientes dependem disso no plano gratuito); item 9, a procedência e a natureza, sem a pendência da procedência; sem a pendência da licença e da redistribuição; "Origem da base Brasil" e a operação online sem tratar o repositório como privado. Ficam o manifesto, os originais preservados, os arquivos fora do frontend, nenhum registro ao Gemini e a governança metodológica; as salvaguardas das planilhas enviadas não mudam | `4e30a97` |
| 2 | `DADOS_BRASIL_VALIDACAO.md`, `BLOCO2_ETAPA1_REFERENCIAS_PROXIMIDADE.md` e `OTIMIZACAO_LATENCIA.md` (nota de atualização na análise de 12/10/2026), no mesmo sentido; nenhum documento menciona a data de extração; as duas anotações da biblioteca conversacional | `4e30a97` |
| 3 | `conferir_protecao.py`: o job `conferir-protecao` dos três workflows protegidos encerra a execução, sem chamadas nem envio, se o repositório não estiver público (a primeira conferência); os testes cobrem o repositório privado, interno, com visibilidade incoerente, ausente ou ilegível | `4e30a97` |
| 5 e 7 | Validação real: pelo menos 10 s entre o início das mensagens (precaução desta validação; o nível gratuito admite 15 chamadas por minuto, e um 429 real a encerraria), o tempo de cada mensagem, a falha técnica com o relatório gravado e o resumo sanitizado em até quatro anotações da execução (`anotar_validacao.py`), com os testes | `19f2fa5` |
| 1, 2 e 5 | A divergência aprovada da RQ-FLX-17 no registro, no README e na seção F; as providências atualizadas (1 e 2 resolvidas; 3 a 6 pelas conferências abaixo) | `381523a` |
| 4 | O roteiro (F2-2, F2-5, F2-6, F2-8 a F2-11, o F2-13 novo e os custos), a P-1 com a instalação do gcloud e a P-9 nova | `381523a` |
| 5 a 7 | As orientações complementares (o `gh`, a segurança do repositório e o stash), os resultados do teste de gatilho e da validação real, o parecer revisto, as providências e, no F2-2, a remoção do arquivo temporário com a política do projeto | o commit deste relatório |

**Conferências da seção 5 (só leitura)**

| Conferência | Resultado em 02/11/2026 |
|---|---|
| GitHub CLI (`gh`) | não instalado (nem no PATH, nem nas pastas de instalação, nem no `winget`) |
| Acesso à API do GitHub | até a instalação do `gh`, só a API pública sem autenticação, até 60 consultas por hora; nenhum token extraído de armazenamento de credenciais. Ela entrega o repositório, as execuções, os jobs, as anotações e os ambientes, mas não o log dos jobs (403) nem os artefatos (401). Depois, o `gh` autenticado (abaixo) |
| Varredura de segredos e proteção de push | sem autenticação, não conferíveis (o bloco `security_and_analysis` não vem na resposta pública); com o `gh`, desativadas; depois, **ativadas** pelo responsável e conferidas de novo, sem nenhum alerta aberto (abaixo) |
| Stash com `backend/.env` | não descartado: `git stash list` mostra `stash@{0}: On main: !!GitHub_Desktop<main>`; o exame só pelos metadados está abaixo |
| gcloud (P-1) | de manhã, não instalado; depois, instalado pelo responsável e conferido só em leitura: Google Cloud SDK 591.0.0, conta Google do responsável ativa, projeto `agente-diagnostico-territorial`, configuração `default` ativa (usado pelo caminho completo, fora do PATH da sessão) |
| Repositório | público (`private: false`, `visibility: public`) |

**Orientações complementares do responsável (02/11/2026): GitHub CLI e stash local**

- **`gh` disponível e autenticado.** O responsável instalou e autenticou o GitHub CLI num PowerShell separado. Nesta sessão, o
  executável não está no PATH (herdado de antes da instalação) e é usado pelo caminho completo,
  `C:\Program Files\GitHub CLI\gh.exe`, versão 2.103.3, sem reiniciar o Claude Code. `gh auth status`, com as linhas do token
  filtradas: conta `gustavohoff1987`, credencial no cofre do sistema (keyring), escopos `gist`, `read:org`, `repo` e
  `workflow`, protocolo HTTPS. Nenhum token foi exibido, copiado ou extraído. Passa a ser a forma preferida de consultar as
  execuções, os logs e os artefatos.
- **Segurança do repositório, com o `gh` (permissão de administrador):** a varredura de segredos (`secret_scanning`), a
  proteção de push (`secret_scanning_push_protection`), os padrões genéricos (`secret_scanning_non_provider_patterns`), a
  verificação de validade (`secret_scanning_validity_checks`) e as atualizações de segurança do Dependabot estão
  **desativadas**. O agente não as altera: ativar a varredura e a proteção de push continua sendo a providência 3. Depois da
  validação real, o responsável ativou as duas: com o `gh`, `secret_scanning` e `secret_scanning_push_protection` aparecem
  ativados e não há nenhum alerta aberto. Os padrões genéricos, a verificação de validade e as atualizações de segurança do
  Dependabot seguem desativados, como opcionais.
- **Stash `stash@{0}`, só pelos metadados e nomes**, sem abrir conteúdo nem calcular nada sobre os arquivos `.env`. Criado
  pelo GitHub Desktop em 17/10/2026, 19:25 (−03), no `main` (`6284151`, que só tem a SPEC e nenhum `.gitignore`); commits
  `73427d3` (cópia de trabalho) e `17d88e5` (índice, idêntico à cópia de trabalho), nenhum enviado ao GitHub. Guarda 11.114
  arquivos, todos como adicionados em relação ao `main`:

  | Categoria | Arquivos |
  |---|---|
  | `frontend/node_modules` (dependências instaladas; o `npm ci` as recria) | 10.001 |
  | `.local/`: caches do npm (382), logs de execuções do Actions baixados em 17/10 (257), temporários do pytest (252), saídas de roteiros de interface, de execuções e de investigações (`ui*`, `run*`, `remediation*` e outras, com cópias da base do Brasil; 117) e três scripts soltos (`integrity_exploration.py`, `test_investigation_ui.py`, `update_view_controls.py`) | 1.011 (sem os `.env`) |
  | caches do Python (`__pycache__`) | 69 |
  | `frontend/dist` e `frontend/.vite` (build e cache) | 8 |
  | arquivos `.env`: `backend/.env` e 24 nos temporários do pytest em `.local/` | 25 |
  | código, testes ou documentação do produto | **nenhum** |

  Nove arquivos guardados (as cópias de `Dados_Brasil.xlsx`, uma linha de base de integridade e uma imagem do build) têm a
  mesma versão em algum ramo; os demais só existem no stash, e todos são artefatos locais que o `.gitignore` deste ramo ignora
  (`.local/`, `node_modules/`, `__pycache__/`, `frontend/dist/`).
- **Proteção do `backend/.env` contra commit:** neste ramo, o `.gitignore` o ignora (`git check-ignore`: linha 10, `.env`;
  também `.env.*`, com exceção de `.env.example`), e ele não está no índice. Não há proteção no `main`, que não tem
  `.gitignore`: foi assim que, em 17/10, o GitHub Desktop pôs o `.env` e os artefatos no stash ao trocar de ramo. Um
  `git stash pop` ou `apply` neste ramo devolveria o `backend/.env` já adicionado ao índice, e o `.gitignore` não impede o
  commit de arquivo já adicionado.
- **Recomendação:** havia evidência suficiente para descartar o stash. Ele não guardava código, testes nem documentação do
  produto, só artefatos locais que se recriam ou que só têm valor de histórico, e o `.env`, cuja chave continua no AI Studio.
  O que podia merecer preservação: os três scripts soltos de `.local/`.
- **Feito com a autorização expressa do responsável (02/11/2026):**
  1. os três scripts foram extraídos para `.local/`, pelos identificadores dos objetos, sem exibir o conteúdo:
     `integrity_exploration.py` (1.707 bytes), `test_investigation_ui.py` (516) e `update_view_controls.py` (2.192). Nenhum
     existia lá antes, e o `git hash-object` dos gravados confere com os do stash. Padrão de chave: 3 arquivos examinados,
     nenhuma ocorrência;
  2. o `stash@{0}` (`73427d3e2b`, conferido logo antes) foi descartado, e a lista de stashes está vazia. Os objetos dele ficam
     no banco local do git, sem nenhuma referência, até a coleta de lixo do próprio git; nunca foram enviados ao GitHub;
  3. `.env`, `.env.*` e `.local/` estão no `.git/info/exclude`, local e não versionado, que vale para todos os ramos. Num
     repositório sem `.gitignore`, como o `main`, elas ignoram o `backend/.env`, os `.env.*` e o `.local/`; neste ramo, o
     `.gitignore` tem precedência e continua deixando o `.env.example` versionável. Nenhum arquivo rastreado foi afetado.
- **Anotações da validação real (decisão técnica):** ficam como estão (`19f2fa5`, já verificado pelos testes). Retirá-las
  seria mais uma alteração no workflow e mais uma execução do CI, contra a orientação de evitar alterações desnecessárias.
  Elas só repetem o relatório sanitizado, já conferido contra o padrão de chave. Com o `gh`, a fonte principal do resultado
  passa a ser o artefato e o log da execução, e as anotações servem de conferência rápida. O espaçamento de 10 s entre as
  mensagens não depende do acesso. Ele evita o 429 real do nível gratuito e continua necessário.

**Andamento**

| Etapa | Situação | Peso |
|---|---|---|
| Ajustes das seções 2 a 5 | feitos | 35% |
| CI do último commit | PASS: execução 41492208661, `381523a`, os 8 jobs | 15% |
| Teste de gatilho | comprovado: execução 41496728825; etiqueta apagada | 10% |
| Validação real (V-2 a V-6) | feita, com sucesso: execução 41506330654 | 30% |
| Relatório final e parecer revisto | este relatório (seção L) | 10% |
| **Conclusão** | **100% das etapas do comando**; o V-7 e a providência 3 também feitos pelo responsável | |

**Teste de gatilho:** comprovado em 02/11/2026 (seção H). A etiqueta `teste-gatilho-20261102` no `381523a` acionou a execução
41496728825 em 1 s, que terminou com sucesso em 31 s; a etiqueta foi apagada.

**Validação real do Gemini (02/11/2026), passo a passo:**
- **V-2 e V-3:** o responsável criou o ambiente `gemini-real`. A conferência, só em leitura pelo `gh`, encontrou:
  - o revisor obrigatório `gustavohoff1987`, com "Prevent self-review" e o bypass de administradores desativados
    (`can_admins_bypass: false`);
  - implantações só por regras próprias (`custom_branch_policies: true`, `protected_branches: false`), com uma única regra, a
    etiqueta `validacao-gemini-real-*`, e nenhuma de ramo;
  - nenhum segredo nem variável no ambiente ou no repositório, e nenhum outro ambiente.

  A função `conferir()` do `conferir_protecao.py`, a mesma do job `conferir-protecao`, foi rodada localmente com a API real
  pelo `gh`, sem enviar etiqueta, para a etiqueta `validacao-gemini-real-20261102` no `381523a`. Ela conferiu as cinco
  condições: o repositório público, o ambiente, o revisor, a regra da etiqueta e o commit no ramo.
- **V-4:** o responsável cadastrou a chave atual como segredo `GEMINI_API_KEY` do ambiente. O `gh` conferiu só o nome e a
  data (19:00:04 UTC), e não há segredo no repositório.
- **V-5:** a etiqueta `validacao-gemini-real-20261102` foi enviada às 19:03:17 UTC ao `381523a` e acionou a execução
  41506330654. O job `conferir-protecao` passou em 8 s, e o job `validacao` esperou a aprovação, sem nenhuma chamada antes
  dela.
- **V-6:** o responsável aprovou às 19:23 UTC. O job `validacao` levou 4 min (19:23:22 a 19:27:21 UTC), assim:
  - dependências fixadas, 15 s;
  - a imagem do mesmo commit, 22 s, sem envio a registro;
  - os dois contêineres de 1 CPU e 2 GiB prontos, 10 s;
  - a validação, 3 min 1 s.
  
  Todos os passos terminaram em sucesso. O resultado vem de três fontes, que coincidem:
  - o artefato `validacao-gemini-real`, baixado com o `gh` para uma pasta nova e conferido de novo: nenhuma ocorrência do
    padrão de chave;
  - o log, em que a chave só aparece mascarada (`***`);
  - as quatro anotações.
- **V-7, feito pelo responsável:** o segredo `GEMINI_API_KEY` saiu do ambiente `gemini-real`, que está sem segredos
  (conferido com o `gh`, só pelos nomes). Era só a cópia no GitHub; a chave continua válida.

**Resultado da validação real**

| Medida | Resultado |
|---|---|
| Chamadas reais | **15 de 20**: 3 pelo caminho HTTP do contêiner, 11 no roteiro e 1 com a chave inválida. Sem interrupção e sem nenhum 429 |
| Ritmo | 18 mensagens em 3 min 1 s, com pelo menos 10 s entre o início de duas, abaixo do limite de 15 chamadas por minuto do nível gratuito; o intervalo foi precaução do teste, não limite da aplicação |
| Provedor | configurado, modelo `gemini-3.5-flash-lite`, disponível |
| Autenticação e modelo | a interpretação pelo Gemini em 1,12 s, com 1 chamada |
| Caminho HTTP: a pergunta sobre o resultado e a explicação mais simples | respondidas pelo canal sistêmico, sem chamada (0,42 s e 0,53 s), todas com status 200 |
| Caminho HTTP: a pergunta conceitual | redigida pelo Gemini e aprovada na conferência de fidelidade na segunda tentativa (1 regeneração): 3,93 s, 2 chamadas |
| Roteiro `validar_gemini_real.py` | 13 mensagens, todas com status 200, código 0. 9 redigidas pelo Gemini e aprovadas na conferência (`GEMINI_VALIDADO`): continuidade, explicação do resultado, explicação progressiva (3), outra formulação, paráfrase metodológica (2) e governança. 8 passaram na primeira tentativa e 1 na segunda, em 1,03 a 2,50 s. 3 foram respondidas localmente, sem chamada (0,01 a 3,52 s; entre elas, o pedido de recomendar uma política, do cenário de governança). A pergunta de cobertura veio pelo canal contextual, sem texto redigido pelo Gemini (3,15 s); pela contagem, ela usou a 11ª chamada do roteiro |
| Reserva determinística | nenhuma: todo texto do Gemini apresentado passou na conferência |
| Chave propositalmente inválida (outro contêiner) | a recusa do provedor apareceu como problema de configuração (`causa: configuracao`, escopo `acesso`), sem detalhe técnico, em 0,14 s |
| Tempos das respostas redigidas pelo Gemini | de 1,03 a 3,93 s, com mediana de 1,5 s (10 respostas); a mais longa foi a que precisou de regeneração |
| Sigilo | relatório, anotações e log sem nenhuma ocorrência do padrão de chave; nenhum texto de mensagem ou de resposta no relatório publicado |

Observação de manutenção: a execução avisou que a ação `actions/upload-artifact` fixada (v4.6.2) é de Node.js 20 e roda
forçada no Node.js 24 do GitHub. Não afetou o resultado; a troca por uma versão para Node.js 24 fica para quando ela estiver
fixada no repositório.

## N. Comando consolidado: atualizações finais e continuidade da Fase 2 (02/11/2026)

**Atualizações documentais e conferências (seções 1 a 4 do comando), só em leitura:**
- **Limites do Gemini:** conferidos pelo responsável no AI Studio em 02/11/2026, no projeto da chave em uso, para o
  `gemini-3.5-flash-lite` no nível gratuito: 15 requisições por minuto (RPM), 250 mil tokens por minuto (TPM) e 500
  requisições por dia (RPD). O provedor pode mudá-los. As referências a "cerca de 10 por minuto" foram trocadas nos documentos
  e nos comentários das ferramentas de validação. Os 10 s entre as mensagens da validação real foram precaução daquele teste,
  não limite da aplicação. Nenhum código da integração, tratamento de 429, governança conversacional ou configuração de
  infraestrutura mudou, e a validação real não foi repetida.
- **P-1 concluída:** Google Cloud SDK 591.0.0, conta Google do responsável ativa, projeto `agente-diagnostico-territorial`,
  configuração `default` ativa (`gcloud --version`, `auth list`, `config list` e `config configurations list`). O executável
  está fora do PATH desta sessão e é usado pelo caminho completo. Nenhum recurso do Google Cloud foi criado, alterado ou
  consultado além disso.
- **Segurança do GitHub (com o `gh`):** repositório público; varredura de segredos e proteção de push ativadas; nenhum alerta
  aberto; o ambiente `gemini-real` continua configurado e sem segredos (V-7); nenhum segredo de repositório; nenhum stash
  local; os três scripts preservados em `.local/`; o `gh` autenticado na conta `gustavohoff1987`. A chave no AI Studio foi
  mantida, segundo o responsável.
- **CI:** o último commit antes deste comando, `4d32bb4`, passou nos 8 jobs (execução 41516575786). O commit destas
  atualizações (`c762c2e`), só de documentação e comentários, passou nos 8 jobs (execução 41529991952).

**Fase 2: registro das operações** (cada uma só depois de "AUTORIZO F2-n"; o roteiro está em
[ROTEIRO_FASE2.md](ROTEIRO_FASE2.md))

| Operação | Situação |
|---|---|
| F2-0 — verificação prévia (só leitura) | **feita** com "AUTORIZO F2-0": 0 falhas; os 2 itens MANUAL confirmados pela P-2 |
| F2-1 — habilitar as APIs | **feita** com "AUTORIZO F2-1" (abaixo) |
| F2-2 — repositório do Artifact Registry | **concluída** com o escopo simplificado: repositório mantido, política de limpeza retirada, `DATA_WRITE` desligado pelo responsável no Console (abaixo) |
| F2-3 — contas de serviço e federação restrita ao ambiente `producao` | **feita** com "AUTORIZO F2-3" (abaixo) |
| F2-4 — leitura do segredo pela conta de execução | **feita** com "AUTORIZO F2-4" (abaixo) |
| F2-3 — correção da federação | **feita** com "AUTORIZO F2-3" (abaixo) |
| F2-5 — enviar a imagem | **feita**: a primeira tentativa falhou na federação; depois da correção, a imagem foi enviada (abaixo) |
| F2-6 — implantar no Cloud Run, sem acesso público | **feita** com "AUTORIZO F2-6" (abaixo) |
| F2-7 — liberar o acesso público | **feita** com "AUTORIZO F2-7" (abaixo) |
| F2-8 — testes de produção sem o Gemini | **feita** com "AUTORIZO F2-8" (abaixo) |
| F2-9 — publicar a interface | **feita** com "AUTORIZO F2-9" e conferida pelo responsável no navegador (abaixo) |
| F2-10 — teste de produção com o Gemini real | **feita** com "AUTORIZO F2-10" (abaixo) |
| F2-11 — suspender, conferir a mensagem institucional e restaurar | **feita** com "AUTORIZO F2-11" (abaixo) |
| F2-12 — conferência final (só leitura) | **feita** pelo agente com "AUTORIZO F2-12"; os números de faturamento são do responsável, no Console (abaixo) |
| F2-13 — política de limpeza | adiada (só se necessária) |

**F2-0 (02/11/2026).** `scripts/implantacao/verificacao_previa.py`, com o gcloud pelo caminho completo e
`CLOUDSDK_CORE_DISABLE_PROMPTS=1` (o gcloud não oferece habilitar APIs). Resultado:
- **OK:** conta Google do responsável, projeto `agente-diagnostico-territorial`, região `us-central1`, conta de
  faturamento vinculada (`018DD6-38822B-764E9C`).
- **Nenhum recurso da implantação ainda:** as APIs do Cloud Run, do Artifact Registry e do Secret Manager estão desligadas
  (então não há serviço, repositório nem segredo); nenhuma conta de serviço criada e nenhum pool de identidade.
- **APIs:** o Cloud Build e o Container Scanning (não previstos) estão desligados. Ligadas, as que o Google habilita por padrão
  num projeto novo (BigQuery e afins, Cloud Logging, Monitoring, Trace, Storage, Datastore, Dataform, Dataplex e as de
  gerenciamento): sem custo sem uso, e nenhuma é usada pela implantação além do Logging e do Monitoring do Cloud Run.
- **MANUAL (P-2):** o orçamento de alertas de R$ 11 (a listagem pelo gcloud exige a API de orçamentos, que não está
  habilitada no projeto, e nada foi habilitado para isso) e a trava de R$ 11 do Cloud Run: conferência do responsável no
  Console.

**Problema encontrado e corrigido na primeira execução:** o script tomava uma listagem que falhava por "nenhum recurso" (as
listagens do Cloud Run, do Artifact Registry e do Secret Manager falham com as APIs desligadas, e uma falha de permissão
passaria do mesmo jeito). Agora, com a API desligada, o item diz isso; com a API ligada, a falha da listagem é FALHA; a falha
da própria lista de APIs também. Teste novo em `test_implantacao.py`. A F2-0 foi repetida com o script corrigido, com o
mesmo resultado e os três itens explícitos. (Na conferência manual das listagens, o `gcloud` sem extensão no Git Bash falha
por montar mal o caminho do SDK; o certo é o `gcloud.cmd`, que é o que o script encontra.)

**P-2 (02/11/2026), concluída pelo responsável no Console:** o limite de gastos mensal de R$ 11 do projeto, com status
Configurado, só do Cloud Run, com alertas de 50, 80 e 100%; e o orçamento geral de alertas de R$ 11 por mês, com 25, 50, 75
e 100%. As configurações financeiras não foram alteradas.

**F2-1 (02/11/2026).** `gcloud services enable` das sete APIs no projeto de hospedagem `agente-diagnostico-territorial`
(operação `acf.p2-338451103854-4c947d6e-…`, concluída com sucesso). Conferência só em leitura: `run`, `artifactregistry`,
`secretmanager`, `iam`, `iamcredentials`, `sts` e `cloudresourcemanager` ligadas; `cloudbuild` e `containerscanning`
desligadas. O Google ligou junto, como dependências, `containerregistry.googleapis.com` e `pubsub.googleapis.com`, sem custo
sem uso e não usadas pelo roteiro. Nenhum recurso criado; o projeto da chave do Gemini não foi tocado.

**F2-2 (02/11/2026).**
- **Repositório:** `agente-diagnostico-territorial`, Docker, `us-central1`, modo padrão, chave gerenciada pelo Google, 0 MB.
  Antes da criação, a listagem confirmou que não havia repositório.
- **Auditoria:** a política IAM do projeto foi lida para um arquivo temporário fora do repositório. Ela não tinha
  `auditConfigs` e tinha 6 bindings. Recebeu só `artifactregistry.googleapis.com` com `DATA_WRITE` e foi gravada de volta
  com o etag (novo etag `BwZfU5kPhJo=`). O arquivo temporário foi apagado. Na conferência, a entrada de auditoria está
  presente e os 6 bindings continuam lá. Nenhum membro foi exibido.
- **Limpeza:** as três regras (`manter-em-uso-e-anterior`, `manter-a-mais-recente` e `apagar-as-demais-depois-de-1-dia`)
  estão aplicadas com `cleanupPolicyDryRun: true`. Nada é apagado até a F2-13.
- **Problemas de execução no Windows**, sem efeito em nenhum recurso:
  - Pelo Git Bash, o `gcloud.cmd`, cujo caminho tem espaços, recebeu mal um argumento entre aspas, e o `cmd.exe` não chegou a
    rodar a criação.
  - Pelo PowerShell, o script Python em linha perdeu as aspas, e a saída JSON veio com BOM.
  - Contorno: executar os comandos pelo PowerShell e usar scripts em arquivo. O roteiro registra isso em "Execução no
    Windows".

**F2-2, escopo simplificado (02/11/2026).** Depois da execução, o responsável decidiu manter só o repositório. Adiou os
registros de auditoria `DATA_WRITE` e a política de limpeza (em simulação ou com exclusões) e preservou os registros de
auditoria padrão. A mensagem chegou quando a operação já tinha terminado. O roteiro foi atualizado (F2-2 e F2-13), e a
retirada dos dois itens já aplicados foi apresentada para autorização. O repositório fica.

**F2-2, escopo simplificado, execução (02/11/2026, "AUTORIZO F2-2"):**
- **Política de limpeza:** as três regras foram retiradas com `delete-cleanup-policies`. O repositório continua vazio e sem
  nenhuma regra. O indicador `cleanupPolicyDryRun: true` ficou, inerte sem regras; uma política futura começaria em
  simulação.
- **Registros `DATA_WRITE`:** não saem pelo gcloud. Gravar a política sem `auditConfigs` deixa a configuração como está, porque
  o gcloud só atualiza os campos presentes (etag `BwZfVAt0dwk=`; o resto da política, igual). Gravar a entrada sem nenhum tipo
  de registro é recusado pelo Google (`INVALID_ARGUMENT`), e nada muda. A outra via, a API com um token impresso pelo gcloud,
  contraria a regra de não extrair tokens e não foi usada. O agente pediu ao responsável que desmarque o "Data Write" do
  Artifact Registry no Console (IAM e administrador → Registros de auditoria). Os 6 bindings estão preservados em todas as
  leituras, e os arquivos temporários foram apagados.

**F2-2 concluída (02/11/2026).** O responsável desmarcou o "Data Write" do Artifact Registry no Console. A conferência só em
leitura mostrou:
- a política do projeto sem nenhuma configuração de auditoria (`auditConfigs` vazio), como no início; os registros padrão
  do Google seguem;
- os 6 bindings intactos;
- o repositório `agente-diagnostico-territorial` vazio e sem política de limpeza.

**F2-3 (02/11/2026).** Pelo PowerShell, com o gcloud chamado pelo Python embutido do SDK (`platform\bundledpython\python.exe
lib\gcloud.py`), sem o `cmd.exe`, que interpretaria o `&&` e as aspas da condição.
- **Contas de serviço:** `adt-execucao@agente-diagnostico-territorial.iam.gserviceaccount.com` e
  `adt-envio-imagem@agente-diagnostico-territorial.iam.gserviceaccount.com`, ativas e sem nenhuma chave criada.
- **Permissões:**
  - `roles/artifactregistry.writer` só no repositório, para a conta de envio;
  - `roles/iam.workloadIdentityUser` sobre a conta de envio, só para
    `principal://…/workloadIdentityPools/github/subject/repo:gustavohoff1987/Teste-Agente:environment:producao`;
  - nenhuma permissão sobre a conta de execução, e nenhum papel das contas novas no projeto.
- **Federação:** o pool `github` e o provedor OIDC `teste-agente`, `ACTIVE`, com o emissor
  `https://token.actions.githubusercontent.com` e a condição restrita ao repositório, ao ambiente `producao` e ao subject.
- **Valores para a P-3** (não secretos, variáveis do ambiente `producao`):
  - `GCP_PROVEDOR_DE_IDENTIDADE` = `projects/338451103854/locations/global/workloadIdentityPools/github/providers/teste-agente`;
  - `GCP_CONTA_DE_ENVIO_DE_IMAGEM` = `adt-envio-imagem@agente-diagnostico-territorial.iam.gserviceaccount.com`.
- **Problemas encontrados e corrigidos:**
  - o nome de exibição da conta de envio passava de 100 caracteres e foi recusado, sem criar nada; o nome foi encurtado, e o
    roteiro também;
  - a conta padrão do Compute (`338451103854-compute@developer.gserviceaccount.com`), criada pelo Google ao habilitar o Cloud
    Run, seria apontada como "não prevista" pela verificação prévia e travaria a F2-0 antes da F2-6. O script passou a
    reconhecê-la (OK, não usada pelo serviço), com teste. A conta não foi alterada.

**P-4 e P-3 (03/11/2026), feitas pelo responsável e conferidas só em leitura:**
- **P-4:** o segredo `gemini-api-key` existe no projeto de hospedagem, com replicação automática e a versão 1 `enabled`
  (criada em 03/11/2026, 00:43 UTC), com a chave atual, segundo o responsável. O valor não foi lido. Ainda não há permissões
  sobre ele, nem outros segredos. A restrição da chave à Generative Language API e o projeto da chave sem faturamento ficam
  como informados pelo responsável: o agente não lê o projeto da chave.
- **P-3** (chamada de P-5 na mensagem do responsável): o ambiente `producao` tem o revisor obrigatório `gustavohoff1987`,
  "Prevent self-review" e o bypass de administradores desativados, e só a regra de etiqueta `imagem-*`, sem regras de ramo.
  Tem as variáveis `GCP_PROVEDOR_DE_IDENTIDADE` e `GCP_CONTA_DE_ENVIO_DE_IMAGEM`, com os valores da F2-3, e nenhum segredo.
- **CI:** o último commit (`0818488`) passou nos 8 jobs (execução 41553222496).

**F2-4 (03/11/2026).** O papel `roles/secretmanager.secretAccessor` foi dado no segredo `gemini-api-key` só para
`adt-execucao` (novo etag `BwZfVPpit6g=`). Conferência:
- a política do segredo tem esse único vínculo;
- nenhuma conta nova tem papel no projeto;
- a versão 1 continua `enabled`;
- o valor do segredo não foi lido.

**F2-5, primeira tentativa (03/11/2026, "AUTORIZO F2-5").**
- **Etiqueta:** `imagem-20261103-1`, no `e2e64f4` (CI em PASS, execução 41558414040), acionou a execução 41561015736. O job
  `conferir-protecao` passou. O responsável aprovou o job `imagem` (P-5), que construiu a imagem e passou no teste rápido do
  contêiner.
- **Falha no passo da federação:** `unauthorized_client: The given credential is rejected by the attribute condition`. Nada
  foi enviado ao Artifact Registry.
- **Causa, conferida só em leitura:** o repositório usa o `sub` com identificadores imutáveis (`use_immutable_subject: true`,
  prefixo `repo:gustavohoff1987@322563090/Teste-Agente@1411794822`). O token chega com
  `repo:gustavohoff1987@322563090/Teste-Agente@1411794822:environment:producao`, e a condição e o vínculo da F2-3 esperavam
  `repo:gustavohoff1987/Teste-Agente:environment:producao`.
- **Correção proposta** (altera os recursos da F2-3): a condição passa a conferir os identificadores imutáveis do repositório
  e do dono, o ambiente e o `sub` novo; o vínculo `workloadIdentityUser` da conta de envio passa para o `sub` novo; o vínculo
  antigo sai. Depois, uma nova execução do job, com nova aprovação (P-5).

**Correção da federação (03/11/2026, "AUTORIZO F2-3").**
- **Provedor `teste-agente`:** ativo. A condição confere `assertion.repository_id == '1411794822'`,
  `assertion.repository_owner_id == '322563090'`, o ambiente `producao` e o `sub` `repo:gustavohoff1987@322563090/Teste-Agente@1411794822:environment:producao`. O mapeamento ganhou
  `attribute.repository_id`.
- **Conta `adt-envio-imagem`:** tem só o vínculo `workloadIdentityUser` com o `sub` novo; o antigo foi retirado. Nenhuma
  conta nova tem papel no projeto.
- **Roteiro:** a F2-3 foi atualizada com esse formato.

**F2-5 concluída (03/11/2026).**
- **Execução:** a mesma 41561015736 foi reexecutada (`gh run rerun --failed`) e aprovada pelo responsável (P-5). Todos os
  passos passaram: a construção, o teste rápido do contêiner, a federação e o envio.
- **Imagem:** `us-central1-docker.pkg.dev/agente-diagnostico-territorial/agente-diagnostico-territorial/servico-de-analise`,
  com o digest **`sha256:6988e2e9496c71b3caec50704d8710abe65d2aeb99f50fefb670d4a400b1a86e`** e a etiqueta
  `e2e64f4b78446e8116e60c52c992c7678a40717e`. O repositório tem 118,7 MB, dentro da franquia.
- **Commit `dfd2bf7`:** a mensagem dele anunciava esta conclusão, mas, por uma falha do agente na hora de gravar, ele só
  levou o registro da primeira tentativa. O conteúdo completo veio no commit seguinte.

**F2-6 (03/11/2026, "AUTORIZO F2-6").**
- **F2-0 de novo:** 0 falhas. Com as APIs ligadas, nenhum serviço, repositório, segredo, conta ou pool fora do previsto; a
  conta padrão do Compute aparece como OK; os itens MANUAL foram confirmados pela P-2.
- **Implantação:** revisão `agente-diagnostico-territorial-00001-48n`, com 100% do tráfego e as condições `Ready`,
  `ConfigurationsReady` e `RoutesReady` verdadeiras. Endereço: `https://agente-diagnostico-territorial-338451103854.us-central1.run.app`
  (também `https://agente-diagnostico-territorial-woz4embaja-uc.a.run.app`).
- **Configuração efetiva, conferida só em leitura:**
  - a imagem pelo digest `sha256:6988e2e9…1a86e`;
  - 1 vCPU e 2 GiB; mínimo 0 e máximo 1 instância; concorrência 40 e timeout de 150 s;
  - cobrança por requisição, sem aumento de CPU na partida, ambiente `gen2`;
  - a conta `adt-execucao`;
  - `ADT_ALLOWED_ORIGINS=https://gustavohoff1987.github.io`, `ADT_DOCUMENTACAO_DA_API=0` e `GEMINI_API_KEY` do segredo
    `gemini-api-key`, versão 1;
  - a sonda TCP na porta 8080 (24 × 10 s) e `ingress: all`.
- **Acesso:** a política de invocação não tem nenhum membro. Sem login, o serviço responde **403**.
- **Partida na nuvem** (Cloud Logging):
  - a instância começou às 23:03:07 UTC;
  - o aquecimento terminou em 13,6 s (base do Brasil 12,5 s, biblioteca conversacional 1,1 s), contra 8,5 s no runner;
  - a porta abriu às 23:03:27, cerca de 20 s depois do início, e a sonda passou na 2ª tentativa.
- **Teste pelo proxy autenticado: não feito.** O `gcloud run services proxy` precisa de um componente extra do gcloud, cuja
  instalação foi recusada no modo não interativo. O agente não instalou nada nem usou um token impresso pelo gcloud. A
  saúde por HTTP fica para a F2-8, depois do acesso liberado; a partida e a sonda estão comprovadas pelos registros.
- **Marcação:** a etiqueta `em-uso` está no digest implantado. Na primeira implantação não há `anterior`.

**F2-7 (03/11/2026, "AUTORIZO F2-7").**
- **Acesso:** a política de invocação tem só `roles/run.invoker` para `allUsers` (etag `BwZfZ8p30ew=`).
- **Saúde sem login:** HTTP 200 em 25,2 s, uma partida a frio, porque a instância tinha encerrado por ociosidade. A resposta
  foi `{"status":"ok","llm":false,"version":"0.1.0"}`. O campo `llm` é fixo no código (`main.health`) e não indica
  o estado do Gemini.
- **Gemini:** `/api/llm/status` mostra `configured: true`, `gemini-3.5-flash-lite`, `disponivel: true` e 0 chamadas no dia;
  a chave chegou pelo segredo. Nenhuma chamada ao provedor foi feita.

**F2-8 (03/11/2026, "AUTORIZO F2-8").** Só requisições à API pública, com a instância já ativa:
- **Saúde:** 200 em 0,25 s.
- **Documentação:** `/docs` e `/openapi.json` respondem 404, sem `curl -f`.
- **CORS:** sem `Access-Control-Allow-Origin` para uma origem estranha; com ele para `https://gustavohoff1987.github.io`.
  A pré-verificação responde 200, com os métodos GET e POST, os cabeçalhos com `Content-Type` e `X-ADT-Session` e a
  validade de 7.200 s.
- **Base do Brasil:** o exame responde 200 em 1,09 s, na versão `c4d82eeee4e4`, a governada pelo manifesto. O gráfico dos
  estados (densidade, 202406) responde 200 em 0,78 s, com 27 itens.
- **Envio pequeno:** um CSV sintético de 100.000 bytes, do gerador do CI e sem dados reais. O exame responde 200 em
  0,81 s; o gráfico de todos os territórios, 200 em 1,39 s, com 1.072 itens, o mesmo do CI.
- **Gemini:** 0 chamadas antes e depois.
- **Fora do teste:** o envio acima de 15 MB, coberto pelo CI, para não gastar dados móveis.

**P-6 (03/11/2026), feita pelo responsável e conferida só em leitura com o `gh`:**
- **Pages:** origem GitHub Actions (`build_type: workflow`), endereço `https://gustavohoff1987.github.io/Teste-Agente/`,
  HTTPS obrigatório. Nenhum workflow de modelo do Pages foi criado.
- **Ambiente `github-pages`:** revisor obrigatório `gustavohoff1987`, com "Prevent self-review" e o bypass de
  administradores desativados, e só a regra de etiqueta `publicacao-pages-*`, sem regras de ramo. Sem segredos nem
  variáveis.
- **Variável do repositório:** `VITE_API_BASE_URL=https://agente-diagnostico-territorial-338451103854.us-central1.run.app`,
  que passa na validação do `pages.yml`.
- **Conferência de proteção:** a função `conferir()` do `pages.yml`, rodada localmente com a API real e sem enviar
  etiqueta, confere para `publicacao-pages-20261103-1` no `4b701ed`. O CI desse commit está em PASS (execução
  41744759859).

**F2-9 (03/11/2026, "AUTORIZO F2-9").**
- **Etiqueta:** `publicacao-pages-20261103-1`, no `4b701ed`, acionou a execução 41751939348. Os jobs `conferir-protecao` e
  `build` passaram: `npm ci`, os testes, o build com `ADT_BASE_DA_PAGINA=/Teste-Agente/` e a conferência do padrão de chave.
  O responsável aprovou o job `publicar` (P-7) às 01:15 UTC, e ele terminou em sucesso.
- **Conferência só pela API:** `https://gustavohoff1987.github.io/Teste-Agente/` responde 200, com o título oficial; o
  script `assets/index-DOALu701.js` responde 200 e traz o endereço do serviço; a saúde do serviço responde 200.
- **Conferência no navegador (P-9):** do responsável.

**P-9 da F2-9 (03/11/2026), conferência do responsável no navegador:** a interface carregou pelo endereço público, a
seleção do Distrito Federal, os indicadores e o mapa de Brasília funcionaram. A conversa não foi usada nessa conferência.

**Conferência do agente nos registros do Cloud Run** (só leitura, as últimas 3 horas):
- todas as requisições da página responderam 200: o exame da base, 4 gráficos (`/api/painel`), a escolha de territórios,
  o mapa, a abertura, a renovação e o encerramento da sessão e as pré-verificações de CORS;
- 60 consultas da sessão, a cada 30 s, da aba aberta;
- nenhum erro 5xx. O único 403 e os dois 404 da janela são os testes esperados da F2-6 e da F2-8.
- Gemini: 0 chamadas no dia.

**F2-10 (03/11/2026, "AUTORIZO F2-10").**
- **Antes (01:59 UTC):** `/api/llm/status` com o Gemini configurado e disponível, e 0 chamadas no dia.
- **Na página publicada, o responsável** mandou as três mensagens: a pergunta sobre o resultado, a explicação mais simples e
  a pergunta conceitual. Ele informou que as respostas vieram normalmente.
- **Depois:** **5 chamadas** no dia, dentro do teto de 5, sem espera de cota.
- **Registros do Cloud Run** (só status e tempos, sem conteúdo): 6 `POST /api/llm/interpret-context`, entre 02:05:30 e
  02:08:22 UTC, todas com 200, de 1,07 a 2,75 s.
- **Última hora:** 212 respostas 200 e uma 410. A 410 foi às 01:48:38 UTC, antes do teste: a consulta de uma sessão
  aberta às 01:18:14 e parada havia 30 minutos. É a expiração prevista (a consulta periódica não renova o prazo), e a
  página abriu outra sessão. Nenhum 5xx.

**F2-11 (03/11/2026, "AUTORIZO F2-11").**
- **Suspensão:** o `allUsers` saiu da política de invocação (etag `BwZfaj48Rx0=`), que ficou sem membros. A mudança levou
  cerca de 80 s para valer: das 23:36:19 às 23:37:31 (horário local) a saúde ainda respondia 200, e às 23:37:42 passou a 403.
- **Conferência no navegador (P-9):** o responsável recarregou a página e viu "Serviço temporariamente indisponível".
- **Restauração:** o `allUsers` voltou (etag `BwZfalVlgMg=`), e a saúde respondeu 200 às 23:42:47, na primeira tentativa.
- **Custo:** nenhum. As requisições recusadas não ativam a instância.
- **Observação para uma suspensão de emergência:** a recusa não é imediata; conte com cerca de 1 a 2 minutos.

**F2-12 (03/11/2026, "AUTORIZO F2-12"), só leitura.**
- **Serviço:** a revisão `agente-diagnostico-territorial-00001-48n`, com 100% do tráfego, pelo digest
  `sha256:6988e2e9…1a86e`; 1 vCPU, 2 GiB, máximo 1, concorrência 40, timeout de 150 s; acesso público (`allUsers`).
- **Imagem:** a etiqueta `em-uso` no digest implantado.
- **Segredo:** lido só pela `adt-execucao`.
- **Projeto:** sem configurações de auditoria extras.
- **F2-0 de novo:** 0 falhas, com todos os limites do serviço conferidos (mínimo 0, máximo 1, 1 vCPU, 2 GiB, cobrança por
  requisição, sem aumento de CPU na partida).
- **Uso desde a implantação** (registros do Cloud Run, de 03/11 às 23:00 UTC até a conferência):
  - 329 requisições: 306 com 200, 20 com 403 (as conferências da suspensão e a da F2-6), 2 com 404 (a documentação
    desligada, de propósito) e 1 com 410 (a expiração de sessão prevista); nenhum 5xx;
  - 5 partidas de instância, todas a frio, com mínimo 0;
  - 92,8 s com requisição em andamento, contando os pedidos simultâneos uma vez;
  - a rota mais frequente foi a consulta da sessão a cada 30 s, com 170 requisições.
- **Estimativa de cobrança:** cerca de 3,5 min faturáveis (as requisições, cerca de 20 s por partida e o arredondamento
  de 100 ms das consultas isoladas), perto de US$ 0,006, uns 0,3% da trava. Está de acordo com a estimativa da seção G.
- **Faturamento:** os números oficiais ficam com o responsável, no Console (Faturamento → Relatórios, filtrado pelo Cloud
  Run; Cloud Run → serviço → Métricas → "Billable container instance time"). Eles podem levar até um dia para aparecer.
  A trava e os alertas, sem alteração, foram conferidos na P-2.

**Fase 2 concluída** (F2-0 a F2-12). A F2-13, a política de limpeza, continua adiada.
- **Serviço:** `https://agente-diagnostico-territorial-338451103854.us-central1.run.app`.
- **Interface:** `https://gustavohoff1987.github.io/Teste-Agente/`.
- **Problemas encontrados e corrigidos na Fase 2:**
  - a verificação prévia tomava uma listagem que falhava por "nenhum recurso" e tratava a conta padrão do Compute como
    não prevista; ambos corrigidos, com testes;
  - o nome de exibição da conta de envio passava de 100 caracteres;
  - a federação esperava o `sub` antigo do GitHub; foi corrigida para os identificadores imutáveis;
  - a F2-2 foi simplificada pelo responsável;
  - o proxy autenticado do gcloud exige um componente não instalado.
- **Observações de operação:** a suspensão leva cerca de 1 a 2 minutos para valer; a partida a frio na nuvem leva cerca de
  20 a 25 s; sem limpeza automática, as imagens antigas saem só à mão (nunca a `em-uso` nem a `anterior`).

Ponto de retomada: nenhuma operação pendente. A F2-13 só será apresentada se o armazenamento justificar.


## O. Segunda publicação da interface: https://diagnostico-territorial.github.io/ (04/11/2026)

Plano aprovado em etapas, M-0 a M-5 (roteiro, seção própria). A publicação atual, o Cloud Run, o Gemini, os orçamentos e as
proteções não mudam até a M-3, que só acrescenta uma origem ao CORS.

**M-0 (só leitura):**
- **Destino:** `diagnostico-territorial/diagnostico-territorial.github.io` existe e é público, no plano gratuito da
  organização; a responsável é administradora. Ele tem só o `README.md`, no commit inicial `eae2d55`, e o Pages já está ativo
  pela origem GitHub Actions, respondendo 200.
- **Actions do destino:** ativas, todas as ações permitidas, workflows com leitura por padrão. A política da organização não
  foi lida: exige o escopo `admin:org`, que não foi pedido.
- **Ambiente `github-pages` do destino:** revisor `gustavohoff1987` e bypass desativado. A regra ainda é `branch:main` e
  precisa virar a etiqueta (P-M1). Sem variáveis nem segredos; o `main` sem proteção; a varredura de segredos e a proteção de
  push desativadas (P-M1).
- **Teste-Agente:** o último CI em PASS (`a7444fb`, execução 41763209485); o Pages atual responde 200.
- **Cloud Run:** a revisão `00001-48n` com o digest `em-uso`; a F2-0 sem falhas. O CORS de hoje só aceita
  `https://gustavohoff1987.github.io`, e o endereço novo ainda não recebe o cabeçalho, como esperado antes da M-3.
- **Interface na raiz:** o código da interface não tem nenhum caminho fixo em `/Teste-Agente/`; só os testes de hospedagem e
  o CI o assumiam.

**M-1 (no Teste-Agente):**
- **Classificação (regra 1):** os testes, o CI, o script de conferência e a documentação ficam fora do produto, sem mudança
  de comportamento. O CORS com a segunda origem muda o que o navegador observa, mas a mudança é de configuração do Cloud Run,
  na M-3. A entrada no registro de comportamento vai no commit da M-3, quando a mudança passar a valer.
- **Testes de hospedagem:** `serve_ui_conteiner.py` e `ui_hospedagem.py` aceitam o caminho da página (`ADT_PAGINA_BASE`,
  padrão `/Teste-Agente/`). A suíte nova `conteiner-raiz` do `run_ui_checks.py` serve o build na raiz e roda o
  `ui_hospedagem.py`.
- **CI:** o job `conteiner` constrói também o `frontend/dist-raiz`, confere nele o padrão de chave e roda a suíte nova. Nada
  foi removido ou afrouxado.
- **`conferir_origem.py`:** novo, com os testes no `test_implantacao.py`. O teste do CORS com as duas origens está no
  `test_hospedagem.py`.
- **Modelo do workflow do destino:** `Docs/implantacao/destino/publicar.yml`, também conferido por teste. As conferências do
  destino usam as cópias revisadas dos scripts guardadas lá, não as do commit conferido. Por isso o `conferir_protecao.py` não
  precisou mudar: no destino, ele confere o ambiente `github-pages` e o commit da etiqueta no `main`.

**CI da M-1:** o commit `40574da` passou nos 8 jobs (execução 41768167419). No log, a suíte `conteiner-raiz` roda o
`ui_hospedagem.py` com `HOSPEDAGEM PASS: recursos sob /`, e a de `/Teste-Agente/` continua passando. O padrão de chave
foi examinado em `dist`, `dist-pages` e `dist-raiz`, sem ocorrência.

**P-M1 (04/11/2026), feita pela responsável e conferida com o `gh`:**
- **Varredura e proteção de push:** ativadas, sem alertas. Na primeira conferência ainda estavam desativadas; a
  responsável as ativou de novo.
- **Ambiente `github-pages`:** revisor `gustavohoff1987`, "Prevent self-review" e bypass desativados, e só a regra de
  etiqueta `publicacao-pages-*`.
- **Variável:** `VITE_API_BASE_URL` com o endereço do serviço.
- **Pages:** pela origem GitHub Actions. Sem segredos.

**M-2 (04/11/2026, "AUTORIZO M-2"):** dois commits no `main` do destino.
- **`8f21afc`:** `.github/workflows/publicar.yml` e as cópias de `conferir_protecao.py`, `conferir_origem.py` e
  `verificar_chave_google.py`, idênticas às do Teste-Agente no `40574da` pelos identificadores dos objetos
  (`c1dcce8e7cf6`, `2dd5441b3d9d`, `5a3f58128027` e `477e2e37f0cf`), e `origem.txt` com
  `40574da5d40073e84285f83e6c0997502b3e8f0a`.
- **`9a1c4fd`:** o README. A mensagem do `8f21afc` já o citava, mas, por uma falha do agente na gravação, ele foi enviado
  sem o README; o commit seguinte o completou.
- **Antes do envio:** a sintaxe YAML e o padrão de chave, sem ocorrência. A proteção de push aceitou os envios.
- **Conferência:** o workflow `Publicação da interface (GitHub Pages)` está ativo e sem nenhuma execução. A única execução
  do destino é a do `pages build and deployment` automático do GitHub, no commit inicial, às 03:08 UTC, anterior à M-2.
  Os dois sites respondem 200, sem mudança.

**M-3 (04/11/2026, "AUTORIZO M-3").**
- **F2-0 de novo:** 0 falhas.
- **Atualização:** `gcloud run services update ... --update-env-vars="^##^ADT_ALLOWED_ORIGINS=https://gustavohoff1987.github.io,https://diagnostico-territorial.github.io"`
  criou a revisão `agente-diagnostico-territorial-00002-wgk`, com 100% do tráfego e o mesmo digest
  (`sha256:6988e2e9…1a86e`, `em-uso`). Seguem iguais: 1 vCPU, 2 GiB, máximo 1, concorrência 40, timeout de 150 s, a conta
  `adt-execucao`, `ADT_DOCUMENTACAO_DA_API=0` e o segredo `gemini-api-key:1`. A revisão `00001-48n` fica para a reversão.
- **CORS pelos cabeçalhos:** as duas origens recebem o próprio `Access-Control-Allow-Origin`; uma origem estranha não
  recebe nenhum. A pré-verificação da origem nova responde 200, com GET, POST e os cabeçalhos da interface.
- **Registro de comportamento:** entrada de 04/11/2026.

**CI da M-3:** a execução 41818195221 do `3830b67` (só documentação) falhou no job `conteiner`, no `ui_mapa.py`, numa
asserção sobre os pontos esmaecidos do mapa. O mesmo roteiro passou nos dois commits anteriores. Pelo AGENTS.md, os
jobs que falharam foram reexecutados uma vez, e os 8 passaram. A falha foi instável e sem relação com a mudança; se
voltar, vale investigar o `ui_mapa.py` à parte.

**M-4 (04/11/2026, "AUTORIZO M-4").**
- **Etiqueta:** `publicacao-pages-20261104-1` no `9a1c4fd` do destino, que fixa a origem `40574da`, acionou a execução
  41824685815.
- **Conferências e build:** o job `conferir` passou nas cinco conferências, com as cópias dos scripts, e na origem, que
  pertence ao ramo e tem o CI em sucesso. O build na raiz também passou, com a conferência do padrão de chave.
- **Publicação:** a responsável aprovou o job `publicar` (P-M2), que terminou em sucesso às 23:49 UTC.
- **Conferência só pela API:** `https://diagnostico-territorial.github.io/` responde 200, com o título oficial. O script
  `/assets/index-Cr5slcgr.js` fica na raiz, responde 200 e traz o endereço do serviço; o HTML não cita `/Teste-Agente/`.
  A publicação do Teste-Agente e o serviço continuam respondendo 200.

**M-5 (04/11/2026, "AUTORIZO M-5"), parte do agente, só leitura:**
- **Serviço:** a revisão `00002-wgk` com 100% do tráfego.
- **CORS:** as duas origens recebem o próprio `Access-Control-Allow-Origin`.
- **Gemini:** 0 chamadas no dia.
- **Registros:** nenhuma requisição desde a publicação nova, à espera da conferência da responsável nos dois sites.

**Correção pedida junto com a M-5: a caixa da conversa inteira na janela com zoom de 100%.** O registro de comportamento
(entrada de 04/11/2026) descreve a causa e a correção, e o roteiro `ui_caixa_conversa.py` a testa em sete resoluções.
A correção fica no ramo e só chega aos dois sites numa nova publicação, que depende de autorização. Na publicação do
destino, isso exige atualizar o `origem.txt` (M-2) e uma nova etiqueta (M-4).

**CI da correção:** o commit `c5ea08d` passou nos 8 jobs (execução 41938613245). No log, `CAIXA DA CONVERSA PASS`
aparece nas sete resoluções, e os 9 roteiros da suíte `bloco1` passaram.

**M-6 (05/11/2026, "AUTORIZO M-6 exclusivamente"; a M-7, a republicação no endereço antigo, não foi feita a pedido da
responsável, porque esse endereço será despublicado depois da validação do novo).**
- **Destino:** o commit `b86be4d` passou o `origem.txt` para `c5ea08d5f44592674e86db4b63f657df1ef01d86`. Os scripts de
  conferência e o workflow do destino seguem idênticos aos desse commit.
- **Publicação:** a etiqueta `publicacao-pages-20261104-2` acionou a execução 41942820595; as conferências e o build
  passaram. A responsável aprovou a publicação, que terminou às 00:43 UTC.
- **Conferência só pela API:** a página responde 200, com o título oficial. O CSS publicado traz a correção da caixa
  (`calc(100dvh - 16px)` e `clamp(96px,28dvh,220px)`), e o script, o `ResizeObserver` e o endereço do serviço. O
  endereço antigo segue na versão anterior, sem mudança.

**CI do registro da M-6:** o commit `0e83b1c` passou (execução 41943538129).

**D-1 (05/11/2026, só a D-1, a pedido da responsável): o endereço antigo despublicado.**
- **Execução:** `gh api -X DELETE repos/gustavohoff1987/Teste-Agente/pages` respondeu 204, e o repositório passou a
  `has_pages: false`.
- **Resultado:** o cache do GitHub serviu a aplicação por cerca de 8 minutos. Desde as 01:12 UTC,
  `https://gustavohoff1987.github.io/Teste-Agente/`, o `index.html` e o script respondem 404.
- **Endereço novo:** `https://diagnostico-territorial.github.io/` continua respondendo 200, com o título oficial, e a saúde
  do serviço também responde 200.
- **Preservados, a pedido da responsável:**
  - o repositório Teste-Agente, público e não arquivado;
  - os cinco workflows, todos ativos, e o `pages.yml` não foi desativado. Sem o Pages, o job de publicação não tem onde
    publicar, e ele continua exigindo a aprovação no ambiente protegido;
  - o Cloud Run, com o CORS ainda aceitando as duas origens até a D-2;
  - a variável `VITE_API_BASE_URL` e o ambiente `github-pages` do Teste-Agente, até a D-3.
- **Reversão:** reativar o Pages do Teste-Agente pela origem GitHub Actions e publicar de novo com uma etiqueta.

**Publicação controlada do `55f42b6` (05/11/2026, "AUTORIZO a publicação controlada da correção aprovada no commit
55f42b6"): primeiro o backend, depois o endereço novo.**

- **O commit:** `55f42b6` (a base do Brasil escolhida pelo pedido, a confirmação de execução dos pedidos na área e o mapa
  pedido sem os pontos como "feito só em parte") e o anterior, `cda9c41`, vieram de outra sessão do Claude. O CI do
  `cda9c41` falhou; o do `55f42b6` passou nos 8 jobs (execução 41956767169). Desde o `7be5dbb`, nenhum dos dois alterou a
  SPEC, os dados, o Dockerfile, as dependências da imagem nem os workflows.
- **Imagem:** a etiqueta `imagem-20261105-1` no `55f42b6` acionou a execução 42009973493 do `imagem.yml`. A conferência
  do ambiente `producao` passou, e a responsável aprovou o job. Ele construiu a imagem, passou no teste rápido do contêiner
  e a enviou pela federação: `sha256:0b5bd9a639b4d03259b2df6ada8c70630b801271043a3ec24778825d76f596eb`.
- **Cloud Run:**
  - a F2-0 de novo, sem falhas;
  - `gcloud run services update ... --image=...@sha256:0b5bd9a6…` gerou a revisão `agente-diagnostico-territorial-00003-dk5`,
    com 100% do tráfego;
  - a configuração antes e depois só difere na imagem e no marcador interno do gcloud (`client.knative.dev/nonce`):
    limites, variáveis (as duas origens do CORS), segredo `gemini-api-key:1`, conta, sonda, acesso público e orçamentos
    iguais;
  - etiquetas: `em-uso` no digest novo e `anterior` no `6988e2e9…`, o da revisão `00002-wgk`.
- **Testes do serviço:**
  - a saúde responde 200; `/docs` e `/openapi.json` respondem 404;
  - o CORS e a pré-verificação funcionam para as duas origens, e uma origem estranha não recebe o cabeçalho;
  - o exame da base, na versão `c4d82eeee4e4`, e o gráfico dos estados, com 27 itens, respondem 200;
  - o CSV sintético de 100 KB dá 1.072 itens;
  - nenhuma chamada ao Gemini.
- **Endereço novo:**
  - o commit `34cdbb3` do destino passou o `origem.txt` para `55f42b6`; os scripts e o workflow do destino seguem
    idênticos aos desse commit;
  - a etiqueta `publicacao-pages-20261105-1` acionou a execução 42012858205; as conferências e o build passaram, e a
    responsável aprovou a publicação, que terminou às 10:49 UTC. Conferido pela API: a aprovação registrada é de
    `gustavohoff1987`, no ambiente `github-pages` do destino; os jobs `conferir`, `build` e `publicar` passaram;
  - a página responde 200, com o título oficial, e o script `index-Cy040QSP.js` traz o endereço do serviço e o texto novo
    do `55f42b6`.
- **Preservados:** o endereço antigo segue em 404, sem nenhuma publicação lá; não houve merge no `main` nem mudança na SPEC.
- **Reversão:**
  - serviço: `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
    --region=us-central1 --to-revisions=agente-diagnostico-territorial-00002-wgk=100` e a etiqueta `em-uso` de volta ao
    digest `anterior`;
  - interface: o `origem.txt` do destino de volta a `c5ea08d` e uma etiqueta nova.

**Conferência da publicação, a pedido da responsável:** nenhuma outra execução ficou pendente nos dois repositórios; o
endereço novo responde 200 com o script `index-Cy040QSP.js`, e o antigo, 404. O CI do registro (`aa0f4e5`) passou nos
8 jobs (execução 42013938980).

**F2-0 interrompida e corrigida (05/11/2026), na preparação da publicação do `cb1f301`.** A verificação parou com
`subprocess.TimeoutExpired` em `gcloud billing budgets list`, após 120 s. A correção foi só no script; nada foi publicado.

- **Causa do travamento:** a API de orçamentos (`billingbudgets.googleapis.com`) está desligada no projeto. Nesse caso, o gcloud
  pergunta se deve habilitá-la e fica parado esperando a resposta. As execuções anteriores evitavam isso passando
  `CLOUDSDK_CORE_DISABLE_PROMPTS=1` de fora (F2-0 de 02/11/2026), e o script não o fazia sozinho. A conclusão vem do código do
  SDK e da resposta em 3,3 s com as perguntas desligadas; a pergunta não foi reproduzida, para não chegar perto do caminho que
  habilita a API.
- **O limite não valia no Windows:** o `subprocess.run(timeout=...)` encerra o `cmd.exe` do `gcloud.cmd`, mas continua esperando o
  Python aberto por ele, que segura os canais de saída. Medido com um `.cmd` de teste: limite de 2 s, retorno aos 12,1 s. Com a
  correção, 2,2 s, e o Python encerrado junto.
- **Correção:** o gcloud roda sem entrada e sem a oferta de habilitar APIs, com limite real de 30 s nos orçamentos e 120 s nas
  demais consultas. O `TimeoutExpired` não encerra mais o script. Orçamentos sem resposta ficam MANUAL. As demais verificações
  obrigatórias que não se concluem são FALHA; as listagens de contas de serviço e de pools de identidade passavam caladas quando
  falhavam, e uma lista de APIs vazia passava por "API desligada". O script sai com 2 quando, sem falhas, resta item MANUAL.
- **F2-0 de novo (29 s):** 0 falhas e 2 itens MANUAL: o orçamento de alertas (a API desligada) e a trava de R$ 11. Conta, projeto,
  região, faturamento, os limites do serviço e os recursos estão como previsto: 32 APIs ligadas, sem o Cloud Build e sem o
  Container Scanning, 1 serviço, 1 repositório, 3 contas de serviço, 1 segredo e 1 pool.
- **Preservados:** nenhuma configuração do Google Cloud, recurso financeiro ou credencial foi alterado. A API de orçamentos segue
  desligada, conferida depois da execução.

**Publicação controlada do `cb1f301` (05 e 06/11/2026, "AUTORIZO a publicação controlada do commit cb1f301"): primeiro o backend,
depois o endereço novo.**

- **O commit:** o `cb1f301` traz a Seleção de Territórios unificada, a unidade de análise explícita, os totais individualizados com
  a ressalva das somas e os ajustes da interface. O CI dele passou nos 8 jobs (execução 42125703054). Desde o `55f42b6`, no backend
  só mudou o `backend/painel.py`, que acrescenta `brasil_completo` e `estados` ao `contexto`. A SPEC, os dados, o Dockerfile, as
  dependências da imagem, os workflows, o `.github/scripts`, o modelo do destino e o `scripts/implantacao` não mudaram.
- **Tentativa interrompida:** uma sessão na nuvem parou na F2-0, com 7 falhas, todas de autenticação, porque lá o gcloud não está
  autenticado (P-1); nada foi criado nem mudado. Neste computador, a F2-0 travou como descrito no bloco anterior, e a correção foi
  para o `e8f0427` (CI em sucesso nos 8 jobs, execução 42145671984). Esse commit não entra na imagem nem na interface: a publicação
  seguiu fixada no `cb1f301`, por SHA.
- **Antes da imagem:**
  - a F2-0, com o script do `e8f0427`, deu 0 falhas e 2 itens MANUAL, e a conferência dos dois no Console (P-2) foi confirmada antes
    de a imagem ser construída: os valores estão como o previsto;
  - a conferência pública do serviço deu 12 OK e 2 falhas, ambas previstas: são as dos campos novos do `cb1f301`.
- **Imagem:** a etiqueta `imagem-20261105-2` no `cb1f301` acionou a execução 42151388466 do `imagem.yml`. A conferência do ambiente
  `producao` passou, e a aprovação registrada é de `gustavohoff1987`. O job construiu a imagem, passou no teste rápido do contêiner
  e a enviou pela federação: `sha256:4ac2726d6541c4913967c53656858112634c02f397d82475a73d3719ce66ec92`.
- **Cloud Run:**
  - a F2-0 de novo, sem falhas, com os mesmos 2 itens MANUAL;
  - `gcloud run services update ... --image=...@sha256:4ac2726d…` gerou a revisão `agente-diagnostico-territorial-00004-wr4`, com
    100% do tráfego;
  - a configuração antes e depois só difere na imagem e no marcador interno do gcloud (`client.knative.dev/nonce`): limites,
    variáveis (as duas origens do CORS), segredo `gemini-api-key:1`, conta, sonda e acesso público iguais;
  - etiquetas: `em-uso` no digest novo e `anterior` no `0b5bd9a6…`, o da revisão `00003-dk5`;
  - armazenamento: 3 versões e 262,8 MB, abaixo da franquia de 0,5 GB, porque as versões compartilham camadas. A F2-13 segue adiada.
- **Testes do serviço** (`conferir_servico_cb1f301.py`, só leitura): 14 OK e 0 falhas.
  - a saúde responde 200; `/docs` e `/openapi.json` respondem 404;
  - o CORS e a pré-verificação funcionam para as duas origens, e uma origem estranha não recebe o cabeçalho;
  - o exame da base, na versão `c4d82eeee4e4`, e o gráfico dos estados, com 27 itens, respondem 200;
  - novo: o Amazonas inteiro dá 62 municípios e o total da fonte estadual, 5.990, igual ao do nível estados
    (`UF-CONTAGEM-ESTADUAL-1`);
  - novo: o Brasil inteiro dá o total nacional, 502.495, que não é a soma dos municípios (817.419);
  - nenhuma chamada ao Gemini.
- **Endereço novo:**
  - o commit `79db003` do destino passou o `origem.txt` para `cb1f301`; os scripts e o workflow do destino seguem idênticos aos
    desse commit, conferidos pelos identificadores dos objetos;
  - a etiqueta `publicacao-pages-20261106-1` acionou a execução 42197254484; as conferências e o build passaram, e a publicação
    terminou às 10:08 UTC. Conferido pela API: a aprovação registrada é de `gustavohoff1987`, no ambiente `github-pages` do
    destino; os jobs `conferir`, `build` e `publicar` passaram;
  - a página responde 200, com o título oficial, e o script `index-Dbf5AvC8.js` traz o endereço do serviço e os textos novos do
    `cb1f301`.
- **Preservados:** o endereço antigo segue em 404, sem nenhuma publicação lá; não houve merge no `main` do Teste-Agente nem mudança
  na SPEC; a API de orçamentos segue desligada, entre as mesmas 32 APIs ligadas, conferida depois da publicação.
- **Reversão:**
  - serviço: `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
    --region=us-central1 --to-revisions=agente-diagnostico-territorial-00003-dk5=100`, com a etiqueta `em-uso` de volta ao
    `0b5bd9a6…` e `anterior` no digest novo. Com a interface nova no ar, a única perda é o quadro de totais;
  - interface: o `origem.txt` do destino de volta a `55f42b6` e uma etiqueta nova. O backend novo segue compatível com a interface
    antiga.

**Saída da F2-0 redirecionada no Windows (06/11/2026).** Redirecionada, a F2-0 caía com `UnicodeEncodeError` na seta do item da
trava, porque o Python escrevia em cp1252: 5 das 20 linhas, sem o resumo e com a saída 1. A saída agora é sempre em UTF-8 e,
redirecionada no Windows, começa com a marca BOM, que mantém a seta e os acentos no PowerShell 5.1. Conferido com a F2-0 real, só
leitura, no console, no `cmd.exe`, no PowerShell 5.1 com o console em cp850 e no Git Bash: as 20 linhas e a saída 2 em todos. Nada
foi publicado, e nada mudou no Google Cloud.

**Limpeza do Artifact Registry (06/11/2026, a pedido da responsável).** Antes de apagar, a lista foi apresentada a ela.
- **Imagem apagada:** a da 1ª versão, `sha256:6988e2e9…` (etiqueta `e2e64f4b…`, de 03/11/2026), usada só pelas revisões
  `00001-48n` e `00002-wgk`, sem tráfego. As duas continuam listadas no Cloud Run, mas não podem mais voltar ao ar. Ficaram a
  `em-uso` (`4ac2726d…`, revisão `00004-wr4`) e a `anterior` (`0b5bd9a6…`, revisão `00003-dk5`).
- **Política de limpeza (F2-13), com as exclusões ligadas (`--no-dry-run`):**
  - manter as etiquetas `em-uso` e `anterior`;
  - manter as 2 versões mais recentes;
  - apagar as demais com mais de 1 dia.

  Só a regra das 2 mais recentes apagaria a imagem em produção se duas imagens fossem enviadas antes de uma implantação. Por
  isso, a responsável escolheu também a proteção por etiqueta, e as etiquetas passam a ser movidas em toda publicação: `em-uso`
  na imagem nova e `anterior` na que estava em uso (roteiro, F2-6 e F2-13).
- **Espaço:** 3 versões e 262,8 MB antes; 2 versões e 190,7 MB depois. As camadas saíram horas depois do manifesto, e os dois
  valores ficam abaixo da franquia de 0,5 GB.
- **"Limpeza do source":** não há nada a limpar. Não existe nenhum bucket nos 3 projetos da conta, o Cloud Build está desligado,
  há um único repositório no Artifact Registry e nada no `gcr.io`.
- **D-3:** a responsável decidiu que um workflow desativado conta como uso. A variável `VITE_API_BASE_URL` e o ambiente
  `github-pages` do Teste-Agente ficam até o `pages.yml`, que usa os dois, sair do ramo.
- **Correção do bloco da D-1:** o `pages.yml` está desativado (`disabled_manually`). A última mudança registrada pelo GitHub é de
  04/11/2026, 22:17 (horário de Brasília), depois do registro da D-1, que o dava como ativo.
- **Preservados:** o Cloud Run, as APIs, as configurações financeiras e o Teste-Agente não mudaram.

**Publicação controlada do `590bf8b` com a D-2 (07/11/2026, "AUTORIZO a publicação controlada do commit
590bf8b7c9dd8c6f70bb467c2a8e72910189036e"; a D-2 autorizada junto, com a origem atual do Pages confirmada antes).**

- **O commit:** o `590bf8b` traz a navegação por níveis, os números do lugar em uso (`/api/painel/lugar`), "Selecionar por
  critérios" com os grupos por proximidade (`/api/painel/criterios`) e os ajustes da interface. O CI dele passou nos 7 jobs e no
  `resumo` (execução 487, `42343498342`). Desde o `cb1f301`:
  - não mudaram o Dockerfile, o `.dockerignore`, as dependências da imagem, os workflows, o `.github/scripts`, o modelo do
    destino, os dados nem a SPEC;
  - no `scripts/implantacao`, só as correções da F2-0 (`e8f0427` e `8fac88e`);
  - no backend, o CORS não mudou no código.
- **Antes da imagem:**
  - a F2-0 deu 0 falhas e 2 itens MANUAL;
  - a P-2 foi confirmada pela responsável no Console: o orçamento de alertas de R$ 11 mensais e o limite de gastos de R$ 11 ativo
    para o Cloud Run, com redefinição mensal;
  - a conferência nova do serviço, rodada como linha de base contra a produção do `cb1f301`, deu 12 OK e 5 falhas previstas: as 2
    da origem antiga, ainda aceita antes da D-2, e as 3 das rotas novas, ainda em 404.
- **Imagem:** a etiqueta `imagem-20261107-1` no `590bf8b` acionou a execução 42373212889 do `imagem.yml`. A conferência do
  ambiente `producao` passou, e a aprovação registrada é de `gustavohoff1987`. O job construiu a imagem, passou no teste rápido
  do contêiner e a enviou pela federação: `sha256:b672817073013f82adb959913fb31bd6355f7cd6e97101c20334ff28ab9a348e`.
- **Origem do Pages, conferida pela API antes da D-2:** `https://diagnostico-territorial.github.io/`, sem domínio próprio, com
  HTTPS obrigatório e como o único site Pages da conta e da organização. O endereço antigo responde 404.
- **Cloud Run:**
  - a F2-0 de novo, sem falhas, com os mesmos 2 itens MANUAL;
  - `gcloud run services update ... --image=...@sha256:b6728170…
    --update-env-vars=ADT_ALLOWED_ORIGINS=https://diagnostico-territorial.github.io` gerou a revisão
    `agente-diagnostico-territorial-00005-js5`, com 100% do tráfego;
  - a configuração antes e depois só difere na imagem, na origem do CORS e no marcador interno do gcloud
    (`client.knative.dev/nonce`). Limites, `ADT_DOCUMENTACAO_DA_API=0`, segredo `gemini-api-key:1`, conta, sonda e acesso público
    ficaram iguais;
  - etiquetas, movidas depois de a revisão nova responder: `anterior` no `4ac2726d…` e `em-uso` no digest novo. O `0b5bd9a6…`
    ficou só com a etiqueta do commit, para a limpeza automática.
- **Testes do serviço** (`conferir_servico_590bf8b.py`, só leitura, sem credencial): 17 OK e 0 falhas.
  - as 14 de antes, com a origem antiga agora conferida como recusada: a saúde responde 200 e `/docs` e `/openapi.json`, 404;
  - o CORS e a pré-verificação funcionam para `https://diagnostico-territorial.github.io`;
  - a origem antiga não recebe o cabeçalho, e a pré-verificação dela responde 400. Uma origem estranha também não recebe;
  - o exame da base, na versão `c4d82eeee4e4`, e o gráfico dos estados, com 27 itens, respondem 200;
  - o Amazonas inteiro dá 5.990, igual ao nível estados, e o Brasil inteiro, 502.495, que não é a soma dos municípios (817.419);
  - novo: `/api/painel/lugar` dá o Brasil pela fonte nacional, com 502.495 médicos e densidade 2,36;
  - novo: `/api/painel/criterios` dá 89 municípios com densidade abaixo de 0,5 em jun/2024 e, a até 200 km, 6 grupos e
    8 isolados; o maior tem 46 municípios e 1.235 km;
  - nenhuma chamada ao Gemini.
- **Endereço novo:**
  - o commit `17b4880` do destino passou o `origem.txt` para `590bf8b`. Os scripts e o workflow do destino seguem idênticos aos
    desse commit, conferidos pelos identificadores dos objetos;
  - a etiqueta `publicacao-pages-20261107-1` acionou a execução 42374165582. As conferências e o build passaram, e a publicação
    terminou às 12:54 UTC. Conferido pela API: a aprovação registrada é de `gustavohoff1987`, no ambiente `github-pages` do
    destino, e os jobs `conferir`, `build` e `publicar` passaram;
  - a página responde 200, com o título oficial. O script `index-BNIXBSjc.js` traz o endereço do serviço, as rotas novas e os
    textos de "Selecionar por critérios".
- **Preservados:**
  - o endereço antigo segue em 404, sem nenhuma publicação lá;
  - não houve merge no `main` do Teste-Agente nem mudança na SPEC;
  - a API de orçamentos segue desligada, entre as mesmas 32 APIs ligadas;
  - a variável `VITE_API_BASE_URL` e o ambiente `github-pages` do Teste-Agente ficam até a D-3.
- **Reversão:**
  - serviço: `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
    --region=us-central1 --to-revisions=agente-diagnostico-territorial-00004-wr4=100`, com a etiqueta `em-uso` de volta ao
    `4ac2726d…` e `anterior` no `b6728170…`. A `00004-wr4` ainda aceita as duas origens. Para voltar à imagem anterior só com a
    origem nova, use `gcloud run services update ... --image=...@sha256:4ac2726d…` no lugar do `update-traffic`;
  - só a D-2: `gcloud run services update ...
    --update-env-vars="^##^ADT_ALLOWED_ORIGINS=https://gustavohoff1987.github.io,https://diagnostico-territorial.github.io"`;
  - interface: o `origem.txt` do destino de volta a `cb1f301db7c181100e12411260cf8fa63f8c8279` e uma etiqueta nova. As rotas que a
    interface do `cb1f301` usa responderam no backend novo, na conferência acima.

Ponto de retomada: a publicação do `590bf8b` está concluída, com a D-2. Falta a D-3: a variável e o ambiente do Teste-Agente, que
ficam até o `pages.yml` sair do ramo, e a documentação do endereço antigo no README e no roteiro. A conferência da responsável no
endereço novo (V) também fica registrada quando ela a informar.

## P. Job `conteiner` no Ubuntu 26.04: a causa das divergências e a correção (07/11/2026)

**O que falhou.** A execução 488 do CI (commit `74310c68`, só de documentação; tentativas 1 e 2) falhou no job `conteiner`
com "análise diferente da referência" em quatro famílias: espacial, referência mais próxima, critérios combinados e página
única: espacial (escolha dos territórios). As outras 17 saíram idênticas. A 487 (`590bf8b`, o mesmo código) tinha passado.

**Causa.**
- Entre a 487 e a 488, o `ubuntu-latest` passou do Ubuntu 24.04 (glibc 2.39) para o 26.04 (glibc 2.43). O GitHub faz essa
  migração de 19/10 a 19/11/2026 (actions/runner-images#14748). A imagem (Debian trixie, glibc 2.41, o mesmo digest), o
  CPython 3.11.18, as 33 bibliotecas fixadas, o código e os dados não mudaram.
- O runner 26.04 usa os pacotes do Ubuntu na variante amd64v3, compilada para x86-64-v3, com FMA (actions/runner-images#14600:
  *"Ubuntu 26.04 is the first of our images with the `amd64v3` architecture variant"*).
- A `hypot` da glibc (`sysdeps/ieee754/dbl-64/e_hypot.c`, o mesmo algoritmo na 2.39, na 2.41 e na 2.43) escolhe o algoritmo
  na compilação: com FMA (`#ifdef __FP_FAST_FMA`), `sqrt(fma(...))`; sem FMA, a correção de Borges. Ela não tem escolha pela
  CPU em tempo de execução, ao contrário de `sin`, `atan2`, `exp`, `log` e `pow`. A imagem e o Ubuntu 24.04 usam a compilação
  genérica, sem FMA. As duas versões diferem em 1 ULP em 12,8% das entradas (de 1.000.000 de pares aleatórios) e em 740 das
  5.570 latitudes reduzidas dos municípios.
- A geodésica do PROJ (o problema inverso de Karney, que o backend usa pelo `Geod.inv` do pyproj) normaliza senos e cossenos
  com a `hypot`. No par MOJUI DOS CAMPOS [150475] → ALTINHO [260080] (linha 2898 da família espacial), a primeira das 15
  chamadas que diverge é a normalização da latitude reduzida de ALTINHO: 0,9999270468533382 na compilação genérica (+0,464 ULP
  do valor exato) e 0,9999270468533381 na amd64v3 (−0,536 ULP). A iteração leva a diferença adiante, e a distância sai
  2.155,734755000499 km e 2.155,7347550004965 km, os valores do contêiner e da referência na 488.
- A referência em processo rodava no runner, com a libm do runner, e a comparação com o contêiner era exata.

**Prova.** No Docker local, com o mesmo CPython, as mesmas bibliotecas e o mesmo código, trocando só a libm do Ubuntu 26.04:
- com a genérica, as 21 famílias saem idênticas às do contêiner;
- só com o arquivo da libm da amd64v3, divergem exatamente as quatro famílias da 488;
- só com a `hypot` da amd64v3, o resultado é o mesmo, nas 21 famílias;
- só com a `cbrt` ou só com a `atanh`, nenhuma diferença.

**Alcance.** Só as distâncias em precisão integral diferem, em até 2,3 × 10⁻¹² km (cerca de 2 nm, abaixo da precisão do método,
de cerca de 15 nm). Nenhum valor muda ao arredondar ao milímetro. Os territórios, as referências escolhidas, os empates, os
limiares, a ordem, as contagens e os textos são idênticos. Não há erro de cálculo: o defeito estava no teste, cujo ambiente da
referência não era fixado. A produção roda a imagem trixie, a mesma do contêiner do CI, e nada foi republicado.

**Correção (decisão de 07/11/2026: a referência na imagem, com a equivalência no runner).** O `medir_conteiner.py` compara
cada análise com duas referências em processo (`.github/scripts/comparar_respostas.py`):
- na própria imagem, a comparação é exata. Um `docker run` da imagem medida, sem rede e sem a chave do Gemini, monta o commit só
  para leitura em `/src` (`referencia_na_imagem.py`). O código e os dados vêm do commit, e o Python, as bibliotecas e a libm,
  da imagem. Isso confere o empacotamento sem depender do sistema do runner.
- no runner, a referência de antes (o ambiente dos testes com dados reais) precisa ser equivalente. É exata em chaves, textos,
  inteiros, booleanos, nulos, ordem, tamanhos e empates; nos números decimais, aceita diferença relativa de até 1e-9 (1 mm em
  1.000 km), e o `medicoes.json` registra quantos números diferem e a maior diferença. Essa tolerância afrouxa a comparação
  exata com o runner, pela causa acima; o rigor bit a bit fica na comparação com a imagem.
- Testes em `backend/tests/test_comparar_respostas.py`:
  - na comparação exata, 1 ULP já reprova;
  - a equivalência reprova textos, inteiros, booleanos, nulos, ordem, tamanhos, chaves, tipos, empates e números fora da
    tolerância;
  - o comando da referência na imagem está conferido;
  - os arquivos chegam byte a byte.
- **Resultado no CI.** A execução 489 (commit `d988fb15`) passou nos 7 jobs e no `resumo`, e o job `conteiner` rodou no
  Ubuntu 26.04 (glibc 2.43).
  - As 21 famílias saíram idênticas, bit a bit, à referência na imagem (glibc 2.41, com o código de `/src/backend/main.py`).
  - As 21 também saíram equivalentes à do runner, sem nenhuma diferença fora dos números decimais.
  - Só distâncias diferiram, nas mesmas quantidades da reprodução local: espacial 1.642 números (até 4,6 × 10⁻¹⁵ relativo),
    referência mais próxima 4.881 (até 6,1 × 10⁻¹³), critérios combinados 3.254 (até 6,1 × 10⁻¹³) e página única espacial 25
    (até 9,3 × 10⁻¹⁶).
  - A maior diferença fica cerca de 1.600 vezes abaixo da tolerância de 1e-9.

Ponto de retomada: a D-3, na seção Q.

## Q. D-3: a retirada da publicação antiga (07/11/2026)

**Antes da D-3, a publicação antiga já estava desligada e não podia publicar** (conferido com o `gh` e por HTTP em 07/11/2026):
- o `pages.yml` estava desativado (`disabled_manually`, desde 04/11/2026, 22:17) e só existia no ramo `implantacao/cloud-run-pages`;
  o `main` não tem workflows;
- o Teste-Agente não tinha site do Pages (a API respondia 404), e `https://gustavohoff1987.github.io/Teste-Agente/` respondia
  404;
- mesmo reativado, o job de publicação esperaria aprovação no ambiente `github-pages`;
- desde a D-2, o CORS do serviço recusa a origem antiga.

**A variável e o ambiente não são compartilhados** (conferido antes de apagar):
- nos workflows dos 7 ramos remotos, só o `pages.yml` usava a variável `VITE_API_BASE_URL` do repositório e o ambiente
  `github-pages`;
- nenhum script do Teste-Agente lê os dois. O CI passa `VITE_API_BASE_URL` direto nos builds de teste, e a F2-0 não os consulta;
- o destino tem workflow, ambiente `github-pages`, variável `VITE_API_BASE_URL` e site próprios. O `conferir_protecao.py` de lá
  lê o ambiente do próprio repositório (`GITHUB_REPOSITORY`). O `conferir_origem.py` lê do Teste-Agente só a comparação de
  commits e as execuções do CI, que são públicas;
- o ambiente `github-pages` do Teste-Agente não tinha segredos nem variáveis, e o repositório não tem segredos.

**D3-a (commit `168cf183`; a execução 490 do CI passou nos 7 jobs e no `resumo`).**
- O `pages.yml` saiu do ramo.
- Em `test_implantacao.py`, os testes deixam de conferir o `pages.yml`. Um teste novo exige que nenhum workflow do
  Teste-Agente publique no Pages nem use a variável ou o ambiente, e o modelo do destino continua conferido.
- Os comentários de `conferir_protecao.py` e `vite.config.ts` e os documentos foram atualizados: AGENTS.md, README, roteiro
  (F2-9) e providências (P-6 e P-7).
- Ficam, porque são usados pelo `imagem.yml`, pelo `validacao-gemini-real.yml`, pelo CI ou pelo destino:
  - `conferir_protecao.py`, `conferir_origem.py` e `verificar_chave_google.py`;
  - o suporte a `VITE_API_BASE_URL` e `ADT_BASE_DA_PAGINA` na interface;
  - o build do CI em `/Teste-Agente/`, que confere a publicação fora da raiz.
- O registro do workflow continua desativado, e a etiqueta `publicacao-pages-20261103-1` fica como histórico.

**D3-b (executada em 07/11/2026, às 21:10 de Brasília, ou 00:10 UTC de 08/11).** Logo antes de apagar, com o `pages.yml` já fora do
ramo, a busca nos workflows dos ramos remotos não achou nenhum uso. Os dois comandos responderam 204:
- `gh api -X DELETE repos/gustavohoff1987/Teste-Agente/actions/variables/VITE_API_BASE_URL`;
- `gh api -X DELETE repos/gustavohoff1987/Teste-Agente/environments/github-pages`.

Configuração salva antes, para recriar (o endereço do Cloud Run não é segredo):
- a variável `VITE_API_BASE_URL` = `https://agente-diagnostico-territorial-338451103854.us-central1.run.app`, criada em
  04/11/2026;
- o ambiente `github-pages`: revisor obrigatório `gustavohoff1987` (id 322563090), autorrevisão permitida, sem bypass de
  administradores e implantação só pela etiqueta `publicacao-pages-*`; não tinha segredos nem variáveis.

**Para desfazer.** Desfazer não reativa a publicação antiga, porque o Teste-Agente não tem site do Pages.
- a variável: `gh api -X POST repos/gustavohoff1987/Teste-Agente/actions/variables -f name=VITE_API_BASE_URL -f
  value=<o endereço acima>`;
- o ambiente: `gh api -X PUT repos/gustavohoff1987/Teste-Agente/environments/github-pages --input ambiente.json`, com o
  `ambiente.json` assim:
  `{"wait_timer": 0, "prevent_self_review": false, "reviewers": [{"type": "User", "id": 322563090}], "can_admins_bypass": false,
  "deployment_branch_policy": {"protected_branches": false, "custom_branch_policies": true}}`.
  Depois, `gh api -X POST repos/gustavohoff1987/Teste-Agente/environments/github-pages/deployment-branch-policies -f
  name='publicacao-pages-*' -f type=tag`;
- o `pages.yml`: `git revert 168cf183`.

**Conferências depois da limpeza (só leitura), todas sem falha.**
- Teste-Agente:
  - os ambientes são `gemini-real` e `producao`, este com o revisor, e não há variáveis;
  - o `pages.yml` está fora do ramo, com o registro desativado, e o `imagem.yml` está ativo;
  - não há site do Pages, e o endereço antigo responde 404.
- Destino:
  - o `publicar.yml` está ativo;
  - o ambiente `github-pages` tem o revisor e só a etiqueta `publicacao-pages-*`;
  - a variável `VITE_API_BASE_URL` tem o endereço do serviço;
  - o site está construído, e o `origem.txt` aponta o `590bf8b`;
  - a interface responde 200, com o `index-BNIXBSjc.js`.
- Cloud Run:
  - a `00005-js5` tem 100% do tráfego, com a imagem `b6728170…` (`em-uso`);
  - o `anterior` está no `4ac2726d…`, com a `00004-wr4` para voltar;
  - o máximo é de 1 instância, e o `ADT_ALLOWED_ORIGINS` tem só `https://diagnostico-territorial.github.io`.
- Serviço: as 17 conferências por HTTP passaram, sem nenhuma chamada ao Gemini. Elas cobrem a saúde, a documentação desligada,
  o CORS (a origem nova aceita e a antiga recusada), a base, os gráficos, `/api/painel/lugar` e `/api/painel/criterios`.
- Artifact Registry: a política de limpeza já apagou a imagem `0b5bd9a6…`, e ficam só a `em-uso` e a `anterior`. A revisão
  `00003-dk5`, que usava essa imagem, não volta mais ao ar.
- Faturamento: nada foi consultado nem alterado. O orçamento e a trava de gastos só se conferem no Console (P-2).

A D-3 está concluída. Nada foi republicado, e os algoritmos analíticos não mudaram.

Ponto de retomada: nenhuma operação pendente. A conferência V da interface no endereço novo será registrada quando for
informada.

## R. Publicação controlada do `dbc7fe3` (08/11/2026)

**"AUTORIZO a publicação controlada do commit dbc7fe3e57df806d6093ff005c4a8e545eb029c5"**, do mesmo jeito que o `590bf8b`
(seção O). Junto com a P-2, a pessoa responsável confirmou o plano: no Cloud Run, só a troca da imagem, sem mudar o CORS
nem outra configuração. O comando do update foi apresentado antes e executado só depois do OK.

- **O commit:** o `dbc7fe3` traz a Seleção com uma ferramenta por vez, "Por critérios" com o mini mapa ao vivo, "Agrupar
  territórios", os conjuntos todos a até X km entre si (Conjunto A, B…), o agrupamento só pela distância, a distância e a
  referência dos conjuntos na Escolha dos territórios e os conjuntos nas comparações, com as contagens por tipo. O CI dele
  passou nos 7 jobs e no `resumo` (execução 496, `42494073105`). Desde o `590bf8b`:
  - não mudaram o Dockerfile, o `.dockerignore`, as dependências da imagem, os dados, a SPEC, o modelo do destino nem o
    `scripts/implantacao`;
  - em `.github`, mudaram só os scripts do CI da seção P (`comparar_respostas.py`, `medir_conteiner.py` e
    `referencia_na_imagem.py`), o nome de um passo do `ci.yml` e o texto de abertura do `conferir_protecao.py`, com a mesma
    lógica. O `pages.yml` saiu na D-3 (seção Q);
  - no backend, o CORS não mudou no código.
- **Antes da imagem:**
  - a F2-0 deu 0 falhas e 2 itens MANUAL;
  - a P-2 foi confirmada no Console pela pessoa responsável: o orçamento e o limite de R$ 11;
  - a conferência nova do serviço, rodada como linha de base contra a produção do `590bf8b`, deu 16 OK e 5 falhas
    previstas, todas no que o `dbc7fe3` traz:
    - a até 200 km, 6 grupos em cadeia, o maior com 1.235 km, com os nomes "Grupo 1…";
    - no Pará, a até 100 km, 4 grupos, nenhum da referência, o maior com 309 km;
    - o agrupamento só pela distância, recusado (422);
    - o conjunto sem distância na Escolha dos territórios;
    - a ordenação sem o conjunto.
- **Imagem:** a etiqueta `imagem-20261108-1` no `dbc7fe3` acionou a execução 42498311690 do `imagem.yml`. A conferência do
  ambiente `producao` passou, e a aprovação registrada é de `gustavohoff1987`. O job construiu a imagem, passou no teste rápido
  do contêiner e a enviou pela federação: `sha256:a5a34815e1ee411143ac9efdbe359bb47d43d9884422aa353c8a74ed6c5ed7ee`.
- **Cloud Run:**
  - a F2-0 de novo, logo antes do update, sem falhas, com os mesmos 2 itens MANUAL;
  - `gcloud run services update agente-diagnostico-territorial --project=agente-diagnostico-territorial --region=us-central1
    --image=...@sha256:a5a34815…` gerou a revisão `agente-diagnostico-territorial-00006-q6c`, com 100% do tráfego;
  - a configuração antes e depois só difere na imagem e no marcador interno do gcloud (`client.knative.dev/nonce`). O CORS (só
    `https://diagnostico-territorial.github.io`), os limites, `ADT_DOCUMENTACAO_DA_API=0`, o segredo `gemini-api-key:1`, a
    conta, a sonda e o acesso público ficaram iguais;
  - etiquetas, movidas depois de a revisão nova responder: `anterior` no `b6728170…` (`590bf8b`) e `em-uso` no digest novo. O
    `4ac2726d…` (`cb1f301`) ficou só com a etiqueta do commit, para a limpeza automática; depois dela, a `00004-wr4` não volta
    mais ao ar.
- **Testes do serviço** (`conferir_servico_dbc7fe3.py`, só leitura, sem credencial): 21 OK e 0 falhas.
  - as 16 de antes, como na publicação do `590bf8b`: a saúde, a documentação desligada, o CORS (a origem nova aceita; a antiga
    e uma estranha, recusadas), a base, os gráficos, os totais do Amazonas e do Brasil, `/api/painel/lugar` e os 89 municípios
    com densidade abaixo de 0,5 em jun/2024 em `/api/painel/criterios`;
  - novo: desses 89, a até 200 km, 20 conjuntos, nenhum acima de 200 km (o maior com 192,7 km), com os nomes Conjunto A, B, C…;
  - novo: no Pará, com densidade abaixo de 0,5 em jun/2024, a até 100 km, 6 conjuntos, nenhum acima de 100 km (o maior com
    90,6 km). Entre eles estão os três da referência do comando de 07/11/2026: Igarapé-Miri, Limoeiro do Ajuru, Moju e Muaná;
    Bagre, Curralinho e Oeiras do Pará; e Acará e Concórdia do Pará. Anajás, Baião e Melgaço ficam sem conjunto;
  - novo: só pela distância, sem critério de valor, os 144 municípios do Pará a até 50 km entre si: 43 conjuntos, o maior com
    48,2 km;
  - novo: na Escolha dos territórios, com a referência nos municípios do Brasil com densidade a partir de 1, o conjunto de
    Igarapé-Miri e Moju tem a distância de 22,2 a 30,0 km e a referência Abaetetuba, pelo membro Moju, sem "Distância não se
    aplica ao conjunto";
  - novo: na ordenação por densidade dos municípios do Pará, o conjunto fica entre os municípios (posição 16 de 145), com a
    contagem separada: 144 unidades e 1 conjunto;
  - nenhuma chamada ao Gemini (0 antes e 0 depois).
- **Interface:**
  - o commit `f0fc36c` do destino passou o `origem.txt` para `dbc7fe3`. O `publicar.yml`, o `conferir_origem.py` e o
    `verificar_chave_google.py` do destino são iguais aos desse commit. O `conferir_protecao.py` de lá ficou igual ao do
    `590bf8b`, porque a origem só mudou o texto de abertura;
  - a etiqueta `publicacao-pages-20261108-1` acionou a execução 42500439213. As conferências e o build passaram, e a publicação
    terminou às 16:42 UTC. Conferido pela API: a aprovação registrada é de `gustavohoff1987`, no ambiente `github-pages` do
    destino, e os jobs `conferir`, `build` e `publicar` passaram;
  - a página responde 200, com o título oficial. O script `index-CDs4gAcg.js` traz o endereço do serviço e os textos "Por
    critérios", "Agrupar territórios" e "Conjunto".
- **Preservados:**
  - o endereço antigo segue em 404;
  - não houve merge no `main` do Teste-Agente nem mudança na SPEC;
  - a API de orçamentos segue desligada, e a F2-0 conta 32 APIs ligadas, como antes;
  - o faturamento não foi alterado: o orçamento e a trava só se conferem no Console (P-2).
- **Reversão** (o serviço e a interface juntos):
  - serviço: `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
    --region=us-central1 --to-revisions=agente-diagnostico-territorial-00005-js5=100`, com a etiqueta `em-uso` de volta ao
    `b6728170…` e `anterior` no `a5a34815…` (F2-6). A `00005-js5` tem a mesma configuração, com a imagem do `590bf8b`;
  - interface: o `origem.txt` do destino de volta a `590bf8b7c9dd8c6f70bb467c2a8e72910189036e` e uma etiqueta nova.

Ponto de retomada: a publicação do `dbc7fe3` está concluída. A conferência V da interface no endereço novo será registrada
quando for informada.

## S. Publicação controlada do `d44b7d4f` (15 e 16/11/2026)

**"AUTORIZO a publicação controlada do commit d44b7d4f9dc574547ea70f0c521c577b2b421452, pelo seu plano, com estas mudanças"**
(15/11/2026). As mudanças pedidas pela pessoa responsável:
1. a revisão nova entra primeiro sem tráfego e com uma etiqueta. No endereço dela, medir do lado de quem pede, com a partida a
   frio separada do tempo de cada pedido: o Detector com todos os municípios (a primeira vez, com a calibração, e a segunda), o
   Simulador com Agrolândia (2 anos) e com o Pará como unidade, e o Detector com uma planilha pequena e, logo depois, de novo
   com a base do Brasil; o pico de memória e os reinícios por falta de memória. Limites: nenhum pedido chega a 100 s, mesmo o
   primeiro depois da partida a frio; a memória fica abaixo de 1,6 GiB; nenhum reinício. Fora deles, parar, com o tráfego na
   revisão atual e sem mudar CPU, memória, timeout ou instâncias. Dentro deles, a conferência no endereço da etiqueta e só então
   100% do tráfego para a revisão nova, com `--to-latest` (o tráfego volta a seguir a revisão mais recente, como antes da
   publicação) e sem a etiqueta;
2. a conferência do serviço com valores do Detector e do Simulador na base do Brasil em jun/2024;
3. os tempos e a memória medidos neste registro.

- **O commit:** o `d44b7d4f` traz os comandos V22 e V23, 32 commits desde o `dbc7fe3`:
  - o Detector de Sinais e o Simulador de Cenários, nas rotas `/api/detector` e `/api/simulador`, já entre as operações
    pesadas do serviço;
  - a população do Ministério da Saúde e os 19 nomes corrigidos na base (versão `faa54169c5b6`; antes, `c4d82eeee4e4`);
  - as coordenadas das ferramentas pela camada oficial e a malha das divisas na interface.

  O CI dele passou nos 7 jobs e no `resumo` (execução 43763195817). Desde o `dbc7fe3`, não mudaram o Dockerfile, o
  `.dockerignore`, as dependências da imagem, o CORS, a SPEC, os scripts do `.github` nem o modelo do destino.
- **Antes da imagem:**
  - a F2-0 deu 0 falhas e 2 itens MANUAL, e a P-2 foi confirmada no Console pela pessoa responsável;
  - a conferência nova do serviço (só leitura, sem credencial), rodada como linha de base contra a produção do `dbc7fe3`, deu
    12 OK e 28 falhas previstas. A produção ainda tinha a base `c4d82eeee4e4`: os pedidos do painel com a base nova recebiam
    422 ("A base Brasil foi atualizada"), e as rotas novas, 404. O primeiro pedido pegou uma partida a frio: 25,1 s.
- **Imagem:** a etiqueta `imagem-20261115-1` no `d44b7d4f` acionou a execução 43783164522 do `imagem.yml`, aprovada no ambiente
  `producao` por `gustavohoff1987`: `sha256:cb15d7df63105bc083031f3dd71d6669d0ef83326bc21f9054da1987a957e1bd`.
- **Cloud Run, primeiro sem tráfego:**
  - a F2-0 de novo, logo antes do update, sem falhas, com os mesmos 2 itens MANUAL;
  - o primeiro comando, com `--tag=v3`, foi recusado na validação, sem mudar nada: a etiqueta de tráfego do Cloud Run precisa de
    pelo menos 3 caracteres. A pessoa responsável aprovou `--tag=v3-nova`;
  - `gcloud run services update agente-diagnostico-territorial --project=agente-diagnostico-territorial --region=us-central1
    --image=...@sha256:cb15d7df… --no-traffic --tag=v3-nova` criou a revisão `agente-diagnostico-territorial-00007-coj`, sem
    tráfego, no endereço `https://v3-nova---agente-diagnostico-territorial-woz4embaja-uc.a.run.app`. No modelo da revisão, só a
    imagem mudou (além do marcador interno do gcloud). Durante as medições, os 100% ficaram fixados na `00006-q6c`.
- **Medições no endereço `v3-nova`** (16/11/2026, das 01:21 às 01:22 UTC), depois de a instância da conferência do update se
  desligar, para o primeiro pedido pegar uma partida a frio de verdade. "No serviço" é o tempo registrado pelo Cloud Run:

| Pedido | Do lado de quem pede | No serviço |
|---|---|---|
| Detector, todos os municípios, o 1º depois da partida a frio (com a calibração) | 27,5 s | 26,1 s |
| Detector, todos os municípios, o 2º | 4,8 s | 3,7 s |
| Simulador, Agrolândia, 2 anos (o 1º do Simulador, com a retroprojeção) | 7,5 s | 7,2 s |
| Simulador, Pará como unidade | 0,3 s | 0,05 s |
| Detector, planilha de teste (20 distritos) | 0,6 s | 0,25 s |
| Detector, todos os municípios, logo depois da planilha | 5,0 s | 4,6 s |

  - **Partida a frio:** 20,1 s do início da instância à porta aberta, com 13,3 s de aquecimento (base do Brasil 12,0 s;
    biblioteca conversacional 1,2 s). Do primeiro pedido, cerca de 20 s foram a partida e cerca de 7,4 s, o pedido.
  - **Reinícios:** uma instância só, a da medição. Nenhum reinício, nenhum aviso de falta de memória e nenhum erro nos registros.
  - **Memória:** pico de 22% dos 2 GiB (cerca de 0,44 GiB), na linha de 99% do Cloud Monitoring, às 22h24 de Brasília, pela
    leitura da pessoa responsável no Console. O gcloud deste computador não lê séries de métricas, e nenhuma API foi habilitada.
  - **Limites respeitados:** o maior tempo foi de 27,5 s, a memória ficou bem abaixo de 1,6 GiB, e não houve reinício. Para
    comparação, no processo, num computador comum e com a mesma base, o Detector com todos os municípios levou 4,9 s na
    primeira vez e 3,0 s na segunda, com pico de 536 MiB com dois pedidos juntos.
- **Conferência no endereço `v3-nova`:** 47 OK e 0 falhas. Ela confere a saúde, a documentação desligada, o CORS (a origem do
  Pages aceita; a antiga e uma estranha, recusadas; a pré-verificação das duas rotas novas), a base `faa54169c5b6` e 23 respostas
  iguais às deste commit no painel, no Detector e no Simulador (tudo exato, menos os números decimais, até 1e-9 relativo, a régua
  do CI). Ela confere também os valores pedidos:
  - Detector, todos os municípios: 40 críticos, 436 elevados, 978 moderados, 4.116 sem alerta e 0 sem comparações suficientes,
    com 5.570 pontos no mapa;
  - Brochier (RS): sem alerta, com os sinais 8 a 10 em "descontinuidade de registro";
  - Simulador, Agrolândia (SC), 2 anos: de 23 para 28 médicos (27,8), faixa de 21,3 a 37,2, conferida;
  - Simulador, Abelardo Luz (SC), vindo de "Simular recuperação": meta de 79 e acréscimo de 14 em jun/2025;
  - Simulador, Pará como unidade: faixa indisponível (189 casos para 200);
  - nenhuma chamada ao Gemini (o contador igual antes e depois).

  A primeira rodada acusou 9 diferenças, todas no SHA-256 da camada de coordenadas que as respostas trazem (e na chave de
  execução de um pedido do painel, que o inclui). Na cópia de trabalho do computador da conferência, o arquivo da camada tem fim
  de linha CRLF (o conteúdo é o mesmo), e o gabarito tinha sido calculado com ela. O serviço responde o SHA-256 do arquivo do
  commit, `1929129964a0…`, o mesmo registrado no README. Com o gabarito refeito a partir do commit exportado (`git archive`),
  a conferência passou inteira.
- **Tráfego:** `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
  --region=us-central1 --to-latest --remove-tags=v3-nova` (16/11/2026, 01:40 UTC) deixou 100% na `00007-coj`, seguindo a
  revisão mais recente, como antes da publicação, e sem etiqueta.
- **Etiquetas da imagem:** `em-uso` no `cb15d7df…` e `anterior` no `a5a34815…` (`dbc7fe3`, revisão `00006-q6c`). O
  `b6728170…` (`590bf8b`) ficou só com a etiqueta do commit, para a limpeza automática; depois dela, a `00005-js5` não volta
  mais ao ar.
- **Conferência na produção**, no endereço principal, depois da troca: as mesmas verificações, 47 OK e 0 falhas.
- **Interface:**
  - o commit `94752ec` do destino passou o `origem.txt` para `d44b7d4f`. O `publicar.yml`, o `conferir_origem.py` e o
    `verificar_chave_google.py` de lá são iguais aos desse commit; o `conferir_protecao.py` ficou como no `dbc7fe3`;
  - a etiqueta `publicacao-pages-20261115-1` acionou a execução 43787740797. Os jobs `conferir`, `build` e `publicar` passaram,
    com a aprovação de `gustavohoff1987` no ambiente `github-pages` do destino, e a publicação terminou às 01:49 UTC de 16/11;
  - pela web: a página responde 200 com o título oficial. O script `index-CXDaSkqw.js` traz o endereço do serviço e os textos
    novos ("Detector de Sinais", "Simulador de Cenários", "Por exemplo: enfermeiros"); a malha das divisas sai com 1.428.796
    bytes e o SHA-256 `b509836495fa…`; o endereço antigo segue em 404.
- **Observação, anterior a esta publicação:** desde 08/11, 13 pedidos à produção receberam 500 ("The request was aborted after
  waiting too long for an available instance"), todos em partidas a frio, entre eles pedidos de sessão e de exame da base. Nada
  foi mudado; fica para decisão da pessoa responsável.
- **Preservados:**
  - não houve merge no `main` do Teste-Agente nem mudança na SPEC;
  - a API de orçamentos segue desligada, e a F2-0 conta 32 APIs ligadas, como antes;
  - o faturamento não foi alterado: o orçamento e a trava só se conferem no Console (P-2);
  - os limites do serviço (1 vCPU, 2 GiB, mínimo 0 e máximo 1 instância, concorrência 40, timeout 150 s) não mudaram.
- **Reversão** (o serviço e a interface juntos):
  - serviço: `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
    --region=us-central1 --to-revisions=agente-diagnostico-territorial-00006-q6c=100`, com a etiqueta `em-uso` de volta ao
    `a5a34815…` e `anterior` no `cb15d7df…` (F2-6). A `00006-q6c` tem a mesma configuração, com a imagem do `dbc7fe3`;
  - interface: o `origem.txt` do destino de volta a `dbc7fe3e57df806d6093ff005c4a8e545eb029c5` e uma etiqueta nova.

Os scripts da conferência e da medição ficam fora do repositório, numa pasta local ignorada pelo Git.

Ponto de retomada: a publicação do `d44b7d4f` está concluída. A conferência V da interface pela pessoa responsável será
registrada quando for informada.

## T. Publicação controlada do `7b8bedc2` (19/11/2026)

**"AUTORIZO a publicação controlada do commit 7b8bedc25272de8aaa9b185e05232594fd3ee79a, como a do d44b7d4f (seção S de
Docs/implantacao/RELATORIO_IMPLANTACAO.md), com as diferenças da Parte 2 do comando"** (19/11/2026). As diferenças, na Parte 2
do comando final do AJ-22:
1. conferir de novo, com o AJ-22, que o backend só mudou em textos e comentários (sem as cadeias de texto, o código de
   `detector.py`, `comparativos.py`, `perfil_da_base.py` e `simulador.py` é o mesmo do `d44b7d4f`) e que não mudaram o
   Dockerfile, o `.dockerignore`, as dependências da imagem, os dados, a SPEC, o `.github`, o modelo do destino, o
   `scripts/implantacao` nem o CORS;
2. a revisão nova primeiro sem tráfego, com uma etiqueta. No endereço dela, a conferência com o gabarito feito a partir deste
   commit (`git archive`), com os valores da seção S, os textos novos e nenhuma chamada ao Gemini, e os tempos do lado de quem
   pede, com os limites da seção S: nenhum pedido chega a 100 s, nem o primeiro depois da partida a frio; nos registros, nenhum
   reinício e nenhum aviso de falta de memória. A memória não é lida no Console, porque o cálculo é o mesmo do `d44b7d4f`.
   Dentro dos limites, 100% do tráfego com `--to-latest`, sem a etiqueta, e a mesma conferência na produção;
3. o `origem.txt` do destino para este commit, com uma etiqueta nova, e a conferência pela web: a página, o script com o serviço
   e os textos novos, as duas fichas em PDF com os bytes do commit e o endereço antigo em 404;
4. a reversão como na seção S: o serviço de volta à revisão `00007-coj` e o `origem.txt` de volta ao `d44b7d4f`.

Junto com a P-2, a pessoa responsável decidiu que, na medição, uma 2ª instância aberta com a 1ª ainda atendendo conta como
"instância a mais": é relatada e não para a publicação.

- **O commit:** o `7b8bedc2` traz os ajustes pré-publicação e a correção das fichas (AJ-01 a AJ-22), 19 commits desde o
  `d44b7d4f`, com as duas fichas metodológicas em PDF (`frontend/public/fichas/`). O CI dele passou nos 7 jobs e no `resumo`
  (execução 44455184828). Desde o `d44b7d4f`:
  - no backend, mudaram só `detector.py`, `comparativos.py`, `perfil_da_base.py` e `simulador.py`. Sem as cadeias de texto (as
    docstrings, os textos e as partes literais das f-strings) e sem os comentários, a árvore sintática dos quatro é a mesma do
    `d44b7d4f`. A mesma comparação acusa a diferença no `main.py` entre o `dbc7fe3` e o `d44b7d4f`, como deve;
  - não mudaram o Dockerfile, o `.dockerignore`, as dependências da imagem, os dados, a SPEC, o `.github`, o modelo do destino, o
    `scripts/implantacao` nem o CORS (o `main.py` é o mesmo). Na imagem, só esses quatro arquivos são novos.
- **O gabarito**, feito a partir do commit exportado (`git archive`), tem os 23 pedidos da seção S e mais um: o detalhe de
  Catarina (CE), crítico, com o declínio e o abaixo do que já teve na mesma queda. Comparado com o gabarito do `d44b7d4f`, nenhum
  número e nenhuma estrutura mudaram, só 87 textos: "limite fixo" no lugar de "por convenção" nas frases, "forma de projetar" no
  lugar de "jeito de projetar", o nome e as frases do sinal 10 e a frase da mesma queda.
- **Antes da imagem:**
  - a F2-0 deu 0 falhas e os 2 itens MANUAL. Na primeira rodada, a leitura da conta de faturamento falhou uma vez; repetida,
    respondeu (faturamento ativo), e a F2-0 inteira, rodada de novo, passou. A P-2 foi confirmada no Console pela pessoa
    responsável: a trava de R$ 11 do Cloud Run e o orçamento de alertas de R$ 11, como antes;
  - a conferência nova do serviço (só leitura, sem credencial), rodada às 10:32 UTC como linha de base contra a produção do
    `d44b7d4f`, deu 37 OK e 21 falhas previstas, todas no que o `7b8bedc2` traz: 16 respostas diferentes só nos textos, os dois
    textos novos do Detector e, na página, o script sem os textos novos e as duas fichas em 404. Os valores da seção S se
    repetiram. O primeiro pedido pegou uma partida a frio: 24,9 s.
- **Imagem:** a etiqueta `imagem-20261119-1` no `7b8bedc2` acionou a execução 44508608944 do `imagem.yml`, aprovada no ambiente
  `producao` por `gustavohoff1987`. O job passou no teste rápido do contêiner e enviou
  `sha256:29f4a743d1ce68b04559873d87be4200d946548ef2b7b0f0e256c6d1dae71388`, o mesmo digest da imagem com o nome do commit no
  Artifact Registry.
- **Cloud Run, primeiro sem tráfego:**
  - a F2-0 de novo, logo antes do update, sem falhas, com os mesmos 2 itens MANUAL;
  - o comando, mostrado com o digest e executado depois do OK da pessoa responsável, `gcloud run services update
    agente-diagnostico-territorial --project=agente-diagnostico-territorial --region=us-central1 --image=...@sha256:29f4a743…
    --no-traffic --tag=aj22-nova` (19/11/2026, 11:37 UTC), criou a revisão `agente-diagnostico-territorial-00009-deq`, sem
    tráfego, no endereço `https://aj22-nova---agente-diagnostico-territorial-woz4embaja-uc.a.run.app`. O número 8 ficou com a
    troca do tráfego de 16/11, que conta como geração do serviço sem criar revisão;
  - no modelo da revisão, só mudaram a imagem e o nome da revisão. Durante as medições, os 100% ficaram fixados na `00007-coj`.
- **Medições no endereço `aj22-nova`** (19/11/2026, das 11:53 às 11:54 UTC), depois de a instância da conferência do update se
  desligar (às 11:53:12), para o primeiro pedido pegar uma partida a frio de verdade. "No serviço" é o tempo registrado pelo
  Cloud Run:

| Pedido | Do lado de quem pede | No serviço |
|---|---|---|
| Detector, todos os municípios, o 1º depois da partida a frio (com a calibração) | 31,9 s | 30,4 s |
| Detector, todos os municípios, o 2º | 5,1 s | 4,1 s |
| Simulador, Agrolândia, 2 anos (o 1º do Simulador) | 3,6 s | 3,4 s |
| Simulador, Pará como unidade | 0,3 s | 0,03 s |
| Detector, planilha de teste (20 distritos) | 0,6 s | 0,3 s |
| Detector, todos os municípios, logo depois da planilha | 6,5 s | 5,4 s |

  - **Partida a frio:** 23,2 s do início da instância à porta aberta, com 15,3 s de aquecimento (base do Brasil 13,5 s;
    biblioteca conversacional 1,8 s). Do primeiro pedido, cerca de 23 s foram a partida e cerca de 8,6 s, o pedido.
  - **Instâncias e reinícios:** uma instância só, a da medição. Nenhuma instância a mais, nenhum reinício, nenhum aviso de falta
    de memória e nenhum erro nos registros.
  - **Limites respeitados:** o maior tempo foi de 31,9 s. A memória não foi lida no Console, como pedido: o cálculo é o mesmo do
    `d44b7d4f`, que teve pico de 22% dos 2 GiB (seção S).
- **Conferência no endereço `aj22-nova`:** 50 OK e 0 falhas. São as 47 verificações da seção S, com o pedido de Catarina a mais
  no gabarito e duas verificações novas: 24 respostas iguais às deste commit (tudo exato, menos os números decimais, até 1e-9
  relativo, a régua do CI), a saúde, a documentação desligada, o CORS e a base `faa54169c5b6`. Ela confere também:
  - os valores da seção S: no Detector com todos os municípios, 40 críticos, 436 elevados, 978 moderados, 4.116 sem alerta e 0
    sem comparações suficientes, com 5.570 pontos no mapa; Brochier (RS) sem alerta, com os sinais 8 a 10 em "descontinuidade de
    registro"; no Simulador, Agrolândia (SC), 2 anos, de 23 para 28 médicos (27,8), com a faixa de 21,3 a 37,2, conferida;
    Abelardo Luz (SC), vindo de "Simular recuperação", com a meta de 79 e o acréscimo de 14 em jun/2025; o Pará como unidade, com
    a faixa indisponível (189 casos para 200);
  - os textos novos: o sinal 10 como "Perda em relação à referência" nos cinco detalhes, sem o nome antigo em nenhuma resposta;
    e, em Catarina (CE), "2 desses sinais são a mesma queda vista de ângulos diferentes e contam como um evento só.";
  - nenhuma chamada ao Gemini (o contador igual antes e depois).

  Nos registros da conferência, a mesma instância atendeu tudo, sem partida nova e sem erros.
- **Tráfego:** `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
  --region=us-central1 --to-latest --remove-tags=aj22-nova` (19/11/2026, 11:57 UTC) deixou 100% na `00009-deq`, seguindo a
  revisão mais recente, como antes da publicação, e sem etiqueta.
- **Etiquetas da imagem:** `em-uso` no `29f4a743…` e `anterior` no `cb15d7df…` (`d44b7d4f`, revisão `00007-coj`). O
  `a5a34815…` (`dbc7fe3`) ficou só com a etiqueta do commit, para a limpeza automática; depois dela, a `00006-q6c` não volta
  mais ao ar.
- **Conferência na produção**, no endereço principal, depois da troca: as mesmas verificações, 50 OK e 0 falhas.
- **Interface:**
  - o commit `85788d9` do destino passou o `origem.txt` para `7b8bedc2`. O `publicar.yml`, o `conferir_origem.py` e o
    `verificar_chave_google.py` de lá são iguais aos desse commit; o `conferir_protecao.py` ficou como no `dbc7fe3`;
  - a etiqueta `publicacao-pages-20261119-1` acionou a execução 44519664675. Os jobs `conferir`, `build` e `publicar` passaram,
    com a aprovação de `gustavohoff1987` no ambiente `github-pages` do destino, e a publicação terminou às 12:28 UTC de 19/11;
  - pela web: a página responde 200 com o título oficial. O script `index-pZ_U-k0Q.js` traz o endereço do serviço e os textos
    novos ("Perda em relação à referência", "Ficha metodológica (PDF)", "limite fixo"), além dos de antes. As duas fichas,
    `/fichas/ficha-detector.pdf` (832.589 bytes, SHA-256 `767b5b9bb066…`) e `/fichas/ficha-simulador.pdf` (799.356 bytes, SHA-256
    `4c2127a44cee…`), respondem 200, como `application/pdf`, com os mesmos bytes do commit. A malha das divisas segue a mesma, e
    o endereço antigo segue em 404.
- **Observação, anterior a esta publicação:** na linha de base, a produção do `d44b7d4f` abriu uma 2ª instância (motivo
  "AUTOSCALING") no 4º pedido seguido do Detector, que esperou a partida dela: 31,8 s no serviço. A 1ª instância seguiu
  atendendo, sem erro nem aviso de memória. O mesmo já tinha acontecido em 17/11, às 23:16 UTC. Desde a seção S, mais 6 pedidos
  receberam 500 ("The request was aborted after waiting too long for an available instance"), todos em partidas a frio, 1 em
  16/11 e 5 em 17/11. Nada foi mudado; fica para decisão da pessoa responsável, como na seção S.
- **Preservados:**
  - não houve merge no `main` do Teste-Agente nem mudança na SPEC;
  - a API de orçamentos segue desligada, e a F2-0 conta 32 APIs ligadas, como antes;
  - o faturamento não foi alterado: o orçamento e a trava só se conferem no Console (P-2);
  - os limites do serviço (1 vCPU, 2 GiB, mínimo 0 e máximo 1 instância, concorrência 40, timeout 150 s), o CORS, a
    documentação desligada e o segredo não mudaram.
- **Reversão** (o serviço e a interface juntos):
  - serviço: `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
    --region=us-central1 --to-revisions=agente-diagnostico-territorial-00007-coj=100`, com a etiqueta `em-uso` de volta ao
    `cb15d7df…` e `anterior` no `29f4a743…` (F2-6). A `00007-coj` tem a mesma configuração, com a imagem do `d44b7d4f`;
  - interface: o `origem.txt` do destino de volta a `d44b7d4f9dc574547ea70f0c521c577b2b421452` e uma etiqueta nova.

Os scripts da conferência e da medição ficam fora do repositório, numa pasta local ignorada pelo Git.

Ponto de retomada: a publicação do `7b8bedc2` está concluída. A conferência V da interface pela pessoa responsável será
registrada quando for informada.

## U. Publicação controlada do `66e324fb` (19/11/2026)

**"Autorizo publicar"** (19/11/2026), depois do relato final do comando de partida (PA-01 e PA-02), que deixava a publicação para
depois, com as medições na nuvem. A publicação seguiu o plano da seção T. Junto com a P-2, a pessoa responsável pediu:
- nenhuma leitura de memória no Console;
- uma 2ª instância relatada, sem parar;
- o tamanho real da imagem no Artifact Registry, depois do envio;
- a linha de base dos erros "The request was aborted after waiting too long for an available instance" registrada aqui.

- **O commit:** o `66e324fb` traz o PA-01 (`ee8e39e0`: os produtos prontos da base gerados na construção da imagem e carregados
  pelo aquecimento) e a PA-02 (`324389e1` e `66e324fb`: a página espera o serviço ligar e repete uma vez, como na DA-26, os pedidos
  que só leem ou calculam e falham por rede). O CI dele passou nos 7 jobs e no `resumo` (execução 44586128616). Desde o
  `7b8bedc2`:
  - na imagem, mudaram só o aquecimento (`backend/main.py`), o módulo novo `backend/produtos_prontos.py` e o passo novo do
    `Dockerfile`; não mudaram as dependências, o `.dockerignore`, os dados, a SPEC, os workflows, o modelo do destino, o
    `scripts/implantacao` nem o CORS;
  - o cálculo não mudou: o gabarito feito a partir do commit exportado (`git archive`) tem as 24 respostas idênticas, campo a
    campo, às do gabarito do `7b8bedc2`.
- **Antes da imagem:**
  - a F2-0 deu 0 falhas e os 2 itens MANUAL, e a P-2 foi confirmada no Console pela pessoa responsável: a trava de R$ 11 do Cloud
    Run e o orçamento de alertas de R$ 11, como antes;
  - a conferência do serviço, como linha de base contra a produção do `7b8bedc2`, deu 57 OK e 1 falha prevista: no script da
    página, a marca da PA-02 (o texto "The operation was aborted.", só no `frontend/src/conexao.ts` do `66e324fb`). O primeiro
    pedido pegou uma partida a frio da produção, sem os produtos (18:55 UTC): 24,3 s do início da instância à porta aberta, com
    15,0 s de aquecimento (base do Brasil 13,5 s; biblioteca conversacional 1,6 s), e 30,0 s do lado de quem pede.
- **Linha de base dos erros de partida:** 19 pedidos recusados pela plataforma com "The request was aborted after waiting too long
  for an available instance", de 08/11 a 19/11/2026: o primeiro em 09/11, às 13:59 UTC, e o último em 17/11, às 23:16 UTC. Por dia:
  3 em 09/11, 1 em 10/11, 2 em 12/11, 1 em 13/11, 6 em 14/11, 1 em 16/11 e 5 em 17/11. Por revisão: 13 na `00006-q6c` (`dbc7fe3`),
  6 na `00007-coj` (`d44b7d4f`) e nenhum na `00009-deq` (`7b8bedc2`, no ar das 11:57 às 20:43 UTC de 19/11). Todos em partidas a
  frio. É a referência para acompanhar o efeito do PA-01 e da PA-02.
- **Imagem:** a etiqueta `imagem-20261119-2` no `66e324fb` acionou a execução 44601770170 do `imagem.yml`, aprovada no ambiente
  `producao` por `gustavohoff1987`. Na construção, o passo dos produtos gerou 62,2 MB; o job passou no teste rápido do contêiner e
  enviou `sha256:c81c3ff82b32618214e6b4f6857c5fc0bfb940ba9cb6fb6756186b4fa9ae822f`, o mesmo digest da imagem com o nome do commit.
  **Tamanho real no Artifact Registry: 125,9 MiB** (a do `7b8bedc2` e a do `d44b7d4f`, 113,7 MiB cada; a estimativa do job
  `conteiner` era 124,1 MiB). Duas cópias, cerca de 252 MiB, cabem no 0,5 GB gratuito.
- **Cloud Run, primeiro sem tráfego:**
  - a F2-0 de novo, logo antes do update, sem falhas, com os mesmos 2 itens MANUAL;
  - o comando, mostrado com o digest e executado depois do OK da pessoa responsável, `gcloud run services update
    agente-diagnostico-territorial --project=agente-diagnostico-territorial --region=us-central1 --image=...@sha256:c81c3ff8…
    --no-traffic --tag=pa-nova` (19/11/2026, 20:24 UTC), criou a revisão `agente-diagnostico-territorial-00011-nor`, sem tráfego,
    no endereço `https://pa-nova---agente-diagnostico-territorial-woz4embaja-uc.a.run.app` (o número 10 ficou com a troca do
    tráfego da seção T, às 11:57 UTC). No modelo da revisão, só mudaram a imagem e o nome da revisão;
  - a primeira partida na nuvem com os produtos foi a da instância da conferência do update (20:24:35 UTC): o processo do
    servidor no ar 6,2 s depois do início da instância, "Produtos prontos da imagem carregados em 1,7 s", aquecimento de 3,4 s
    (base do Brasil 2,2 s; biblioteca conversacional 1,2 s) e a porta confirmada pela sonda de partida, na 1ª tentativa, 9,6 s
    depois do início.
- **Medições no endereço `pa-nova`** (19/11/2026, das 20:40 às 20:41 UTC), depois de a instância da conferência do update se
  desligar (às 20:39:53), para o primeiro pedido pegar uma partida a frio de verdade. "No serviço" é o tempo registrado pelo
  Cloud Run:

| Pedido | Do lado de quem pede | No serviço |
|---|---|---|
| Detector, todos os municípios, o 1º depois da partida a frio | 26,2 s | 24,8 s |
| Detector, todos os municípios, o 2º | 5,6 s | 4,5 s |
| Simulador, Agrolândia, 2 anos (o 1º do Simulador) | 0,4 s | 0,07 s |
| Simulador, Pará como unidade | 0,4 s | 0,07 s |
| Detector, planilha de teste (20 distritos) | 1,0 s | 0,6 s |
| Detector, todos os municípios, logo depois da planilha | 6,2 s | 5,2 s |

  - **Partida a frio:** a instância começou às 20:40:14 UTC. O processo do servidor ficou no ar 11,3 s depois (a subida do
    contêiner e a importação do app); os produtos foram carregados em 2,1 s, e o aquecimento levou 4,1 s (base do Brasil 2,6 s;
    biblioteca conversacional 1,5 s). A porta abriu 15,5 s depois do início, e a sonda de partida do Cloud Run a confirmou na 2ª
    tentativa, 20,2 s depois. Do primeiro pedido, cerca de 20 s foram a partida e cerca de 4,6 s, o pedido, o mesmo tempo do
    segundo: o custo de primeiro uso do Detector saiu.
  - **Instâncias e reinícios:** uma instância só, a da medição. Nenhuma instância a mais, nenhum reinício, nenhum aviso de falta
    de memória e nenhum erro nos registros. Nenhuma 2ª instância abriu até o fim desta publicação.
  - **Limites respeitados:** o maior tempo foi de 26,2 s. A memória não foi lida no Console, como pedido.

| Partida a frio na nuvem | Aquecimento | Porta confirmada | 1º Detector (quem pede) | 1º Simulador (quem pede) |
|---|---|---|---|---|
| Seção S, `d44b7d4f` (16/11) | 13,3 s | 20,1 s | 27,5 s | 7,5 s |
| Seção T, `7b8bedc2` (19/11, 11:53) | 15,3 s | 23,2 s | 31,9 s | 3,6 s |
| Produção do `7b8bedc2` (19/11, 18:55) | 15,0 s | 24,3 s | — | — |
| Esta seção, `66e324fb`: conferência do update | 3,4 s | 9,6 s | — | — |
| Esta seção, `66e324fb`: medição | 4,1 s | 20,2 s | 26,2 s | 0,4 s |

  O aquecimento caiu de cerca de 15 s para 3 a 4 s. A porta confirmada depende também da subida do contêiner (6,2 s e 11,3 s nas
  duas partidas desta seção) e de em qual tentativa a sonda de partida a encontra (na 2ª, 4,7 s depois de a porta abrir); as duas
  coisas são da plataforma, e a configuração do serviço não mudou.
- **Conferência no endereço `pa-nova`:** 50 OK e 0 falhas, as mesmas verificações da seção T: as 24 respostas iguais às deste
  commit, os valores da seção S, os textos do AJ-09 e do AJ-10 e nenhuma chamada ao Gemini.
- **Tráfego:** `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
  --region=us-central1 --to-latest --remove-tags=pa-nova` (19/11/2026, 20:43 UTC) deixou 100% na `00011-nor`, seguindo a revisão
  mais recente, como antes da publicação, e sem etiqueta.
- **Etiquetas da imagem:** `em-uso` no `c81c3ff8…` e `anterior` no `29f4a743…` (`7b8bedc2`, revisão `00009-deq`). O `cb15d7df…`
  (`d44b7d4f`) ficou só com a etiqueta do commit, para a limpeza automática; depois dela, a `00007-coj` não volta mais ao ar. O
  `a5a34815…` (`dbc7fe3`) já foi apagado pela limpeza, como previsto na seção T.
- **Conferência na produção**, no endereço principal, depois da troca: as mesmas verificações, 50 OK e 0 falhas.
- **Interface:**
  - o commit `d5553ff` do destino passou o `origem.txt` para `66e324fb`. O `publicar.yml`, o `conferir_origem.py` e o
    `verificar_chave_google.py` de lá são iguais aos desse commit; o `conferir_protecao.py` ficou como no `dbc7fe3`;
  - a etiqueta `publicacao-pages-20261119-2` acionou a execução 44611939151. Os jobs `conferir`, `build` e `publicar` passaram,
    com a aprovação de `gustavohoff1987` no ambiente `github-pages` do destino, e a publicação terminou às 20:48 UTC;
  - pela web: a página responde 200 com o título oficial. O script `index-D-YoTi7C.js` traz o endereço do serviço, os textos de
    antes e a marca da PA-02. As duas fichas respondem 200, como `application/pdf`, com os mesmos bytes do commit (SHA-256
    `767b5b9bb066…` e `4c2127a44cee…`), a malha das divisas segue a mesma e o endereço antigo segue em 404.
- **Preservados:**
  - não houve merge no `main` do Teste-Agente nem mudança na SPEC;
  - a API de orçamentos segue desligada, e a F2-0 conta 32 APIs ligadas, como antes;
  - o faturamento não foi alterado: o orçamento e a trava só se conferem no Console (P-2);
  - os limites do serviço (1 vCPU, 2 GiB, mínimo 0 e máximo 1 instância, concorrência 40, timeout 150 s, sem o reforço de CPU na
    partida), o CORS, a documentação desligada e o segredo não mudaram.
- **Reversão** (o serviço e a interface juntos):
  - serviço: `gcloud run services update-traffic agente-diagnostico-territorial --project=agente-diagnostico-territorial
    --region=us-central1 --to-revisions=agente-diagnostico-territorial-00009-deq=100`, com a etiqueta `em-uso` de volta ao
    `29f4a743…` e `anterior` no `c81c3ff8…` (F2-6). A `00009-deq` tem a mesma configuração, com a imagem do `7b8bedc2`;
  - interface: o `origem.txt` do destino de volta a `7b8bedc25272de8aaa9b185e05232594fd3ee79a` e uma etiqueta nova.

Os scripts da conferência e da medição ficam fora do repositório, numa pasta local ignorada pelo Git.

Ponto de retomada: a publicação do `66e324fb` está concluída. Ficam para acompanhar: os erros "waiting too long for an available
instance" frente à linha de base (19 de 08/11 a 19/11) e a conferência V da interface pela pessoa responsável, que será
registrada quando for informada.

## V. Publicação da interface do `526fcff3`: versão 1.0.0 (15/12/2026)

Só a interface. A pessoa responsável enviou do computador dela o commit `3754596` ao `main` do destino e a etiqueta
`publicacao-pages-20261215-1`, e aprovou a execução 49659285729 no ambiente `github-pages` de lá; a publicação terminou com
sucesso (15/12/2026). O serviço não fez parte dela, e a release da versão 1.0.0 não foi criada, por pedido da pessoa responsável.

- **O commit:** o `526fcff3` (`526fcff3dcc9b06902f9c8c3932594ec70b73e27`, no ramo `implantacao/cloud-run-pages`) traz a versão
  1.0.0. O CI dele passou nos 7 jobs e no `resumo` (execução 538, `49644229532`). Desde o `66e324fb` (seção U):
  - na interface, só o rodapé, com "Versão 1.0.0" no lugar de "Protótipo experimental v0.1" e o link "Código-fonte (AGPL 3.0)"
    para o repositório, numa nova aba (`App.tsx`, `paginaUnica.ts` e `styles.css`), e a versão 1.0.0 no `frontend/package.json`
    e no `package-lock.json`;
  - no backend, só a versão que o serviço informa (`VERSAO` em `backend/main.py`, em `/api/health` e na descrição da API);
  - o restante são testes e documentação, entre eles o README da versão 1.0.0, o `README-development.md`, o `CITATION.cff` e o
    `LICENSE`;
  - não mudaram o Dockerfile, o `.dockerignore`, as dependências da imagem, os dados, a SPEC, o `.github`, o modelo do destino
    nem o `scripts/implantacao`.

  O `c6dab56`, que veio depois no ramo, é só documentação e não entra na página.
- **Interface:**
  - o commit `3754596` do destino (22:01 UTC) só passou o `origem.txt` de `66e324fb` para `526fcff3`. O `publicar.yml`, o
    `conferir_origem.py` e o `verificar_chave_google.py` de lá são iguais aos desse commit; o `conferir_protecao.py` ficou como
    no `dbc7fe3`;
  - pelo Git, em leitura pública, a etiqueta `publicacao-pages-20261215-1` aponta o `3754596`. A execução 49659285729,
    aprovada pela pessoa responsável no ambiente `github-pages` do destino, terminou com sucesso, como ela informou. Desta vez, os
    jobs e a aprovação não foram conferidos pela API: a sessão que fez este registro não tinha acesso à API do destino;
  - pela web (das 22:18 às 22:26 UTC): a página responde 200 com o título oficial, publicada às 22:10:35 UTC (`last-modified`).
    O script `index-D4VmTKo-.js` traz o endereço do serviço, os textos do rodapé novo ("Versão", "1.0.0", "Código-fonte (AGPL
    3.0)", "(abre numa nova aba)", o endereço do repositório e `noopener noreferrer`), os textos de antes e a marca da PA-02, e
    não traz mais "Protótipo experimental"; a folha de estilo `index-BQRHi32i.css` traz a regra nova dos links do rodapé
    (`.pagina-rodape a`). As duas fichas respondem 200, como `application/pdf`, com os mesmos bytes do commit (SHA-256
    `767b5b9bb066…` e `4c2127a44cee…`), e a malha das divisas segue a mesma (1.428.796 bytes, SHA-256 `b509836495fa…`);
  - no Chromium, só abrindo a página (janela de 1366 × 900): o rodapé diz "Agente Diagnóstico Territorial da Força de Trabalho
    na Saúde · Versão 1.0.0 · Código-fonte (AGPL 3.0)". O link leva a `https://github.com/gustavohoff1987/Teste-Agente`, com
    `target="_blank"` e `rel="noopener noreferrer"`, sublinhado e no turquesa de texto, e "(abre numa nova aba)" fica só para
    leitores de tela. Ao abrir, a página pediu ao serviço só `/api/health` e `/api/llm/status`, os dois com 200, sem erro no
    console, e a declaração de privacidade apareceu por cima, como sempre.
- **O serviço:** o `/api/health` da produção, lido às 22:26 UTC, responde `{"status": "ok", "llm": false, "version": "0.1.0"}`,
  a versão do serviço antes do `526fcff3`. A versão 1.0.0 no serviço só chega com uma imagem nova, que não foi pedida; até lá, o
  rodapé diz 1.0.0, e o serviço, 0.1.0.
- **Preservados:**
  - não houve merge no `main` do Teste-Agente nem mudança na SPEC;
  - o endereço antigo não foi conferido desta vez, por decisão da pessoa responsável: está desativado desde 07/11/2026 (D-3,
    seção Q), e nada mudou nele.
- **Reversão** (só a interface): o `origem.txt` do destino de volta a `66e324fbdfa82ae01a1871e5d9b5cb193ee31731` e uma etiqueta
  nova. O serviço fica como está, porque não fez parte desta publicação.

Os scripts da conferência pela web ficam fora do repositório.

Ponto de retomada: a publicação da interface do `526fcff3` está concluída. Ficam: a versão 1.0.0 no serviço, que depende de uma
imagem nova, se for pedida; a release da versão 1.0.0, ainda não criada nesta data (foi criada em 18/12/2026: etiqueta `v1.0.0`, no
commit `5466b93`, arquivada no Zenodo com o DOI `10.5281/zenodo.25398133`); os erros "waiting too long for an available instance"
frente à linha de base da seção U; e a conferência V da interface pela pessoa responsável, que será registrada quando for
informada.
