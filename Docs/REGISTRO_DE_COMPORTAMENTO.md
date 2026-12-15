# Registro de mudanças de comportamento

Este registro guarda, em ordem cronológica, **toda mudança no que o usuário ou um consumidor da API
observa**. Isso inclui telas, fluxos, mensagens, cálculos, valores padrão, validações, exportações,
contratos da API e dados versionados. **Remoções de funções também entram.** Vale para qualquer autor:
pessoas, Claude, Codex ou envio de arquivos pela web do GitHub.

Vigência: commits posteriores a `dbaa0bd` (15/10/2026). O comportamento anterior está descrito no
`README-development.md` e nos documentos temáticos de `Docs/`. Até 15/12/2026, esse README técnico era o `README.md`:
nas entradas anteriores a essa data, "README" é o que hoje está em `README-development.md`.

## Como cumprir a regra

1. **Mudou comportamento:** no **mesmo commit**, acrescente uma entrada abaixo (a mais recente
   primeiro) e atualize o documento temático correspondente (`README-development.md` ou `Docs/...`).
2. **Alterou arquivos do produto sem mudar comportamento** (refatoração, ganho de desempenho sem
   efeito visível, atributo usado só por testes): escreva na mensagem do commit a linha
   `Comportamento: sem alteração — <motivo>`. Pela web do GitHub, use o campo de descrição do commit.
3. **Commit já publicado sem registro:** acrescente aqui uma entrada que cite o hash curto dele.
   O histórico não precisa ser reescrito.

O job `governanca` do CI (`.github/scripts/verificar_governanca.py`) recusa commits que alterem
`frontend/`, `backend/` (fora de `backend/tests/`), `dados/` ou os arquivos de dados da raiz sem
cumprir uma das três opções. Para conferir antes do push: `python .github/scripts/verificar_governanca.py`.

### Modelo de entrada

```markdown
### AAAA-MM-DD · `hash curto` · título curto
- **Antes:** como funcionava.
- **Agora:** como passa a funcionar.
- **Permanece:** o que continua igual e poderia parecer afetado.
- **Motivo:** decisão ou defeito que levou à mudança.
- **Documentação e testes:** o que foi atualizado junto.
```

## Entradas

### 2026-12-15 · Versão 1.0.0: o rodapé com a versão e o link do código-fonte, e a mesma versão no serviço
- **Classificação (regra 1):** item 5 do pedido do responsável pelo produto de 15/12/2026, na preparação da versão 1.0.0 (com o
  `CITATION.cff` e o README). Decorre do pedido (escopo). Compatibilidade: a SPEC não trata do rodapé da página, da versão do
  sistema nem de um link para o código-fonte, e nenhuma divergência aprovada trata deles; o nome oficial no título e no rodapé
  (entrada de 01/11/2026, hospedagem) continua. **Mudança prevista.**
- **Antes:** o rodapé da página dizia "Agente Diagnóstico Territorial da Força de Trabalho na Saúde · Protótipo experimental
  v0.1", sem link; o serviço informava a versão 0.1.0 em `/api/health` (`"version": "0.1.0"`) e na descrição da API
  (`/openapi.json`, quando ligada); `frontend/package.json` estava na versão 0.1.0.
- **Agora:**
  - o rodapé diz "Agente Diagnóstico Territorial da Força de Trabalho na Saúde · Versão 1.0.0 · Código-fonte (AGPL 3.0)", e
    "Código-fonte (AGPL 3.0)" é um link para o repositório (https://github.com/gustavohoff1987/Teste-Agente), aberto numa nova
    aba (`rel="noopener noreferrer"`, com "(abre numa nova aba)" para leitores de tela), no turquesa de texto e sublinhado, como
    os outros links da página (`.pagina-rodape a`, em `styles.css`);
  - a versão vem de uma constante só em cada lado: `VERSAO` e `CODIGO_FONTE` em `frontend/src/paginaUnica.ts`, e `VERSAO` em
    `backend/main.py`, usada em `/api/health` (`"version": "1.0.0"`) e na descrição da API;
  - `frontend/package.json` e `frontend/package-lock.json` na versão 1.0.0.
- **Permanece:** o nome oficial no rodapé e no título; o tom de apoio do texto do rodapé, que continua fora da impressão;
  `status` e `llm` em `/api/health`; a documentação da API desligada na imagem de produção; nenhum recurso de fora é pedido pela
  página (o link só é seguido quando a pessoa o aciona); nenhum cálculo, dado, resposta do motor ou texto da análise muda.
- **Motivo:** pedido do responsável pelo produto de 15/12/2026 (itens 3 a 5): a versão 1.0.0 identificada na interface, no
  serviço, no `CITATION.cff` e no README, e o acesso ao código-fonte sob a AGPL 3.0 a partir da página.
- **Documentação e testes:** `README-development.md` ("Hospedagem: Cloud Run e GitHub Pages", o rodapé); testes:
  `frontend/tests/paginaUnica.test.mjs` (a versão do rodapé igual à do `package.json`, o endereço do repositório e o texto do
  rodapé em `App.tsx`), `backend/tests/test_upload_api.py` (`test_versao_do_servico_e_a_da_interface`: `/api/health` e a
  descrição da API com a versão do `package.json`) e o roteiro de navegador `backend/tests/ui_hospedagem.py` (o rodapé
  desenhado, com o link, o endereço e a nova aba, nas suítes `conteiner` e `conteiner-raiz`).

### 2026-11-19 · PA-02: a página que espera o servidor ligar — os pedidos esperam a partida, e os que só leem ou calculam se repetem depois de uma falha de rede
- **Classificação (regra 1):** PA-02 do comando de partida do responsável (19/11/2026). Decorre do pedido (escopo).
  Compatibilidade: a SPEC não trata da indisponibilidade do serviço inteiro nem da partida da plataforma, leitura já registrada
  em 01/11/2026, na hospedagem. A repetição segue a DA-26 (até 1 nova tentativa por etapa determinística idempotente; também
  RQ-DEG-10 e CFG-OPR): **uma repetição só**, por decisão da pessoa responsável de 19/11/2026, porque a espera pelo serviço já
  cobre a partida. A primeira versão (`324389e1`, não publicada) repetia até 2 vezes, com a leitura de que a DA-26 trataria só das
  etapas que o motor executa; foi ajustada no commit seguinte, da mesma rodada. Só se repete o pedido que não chegou ao serviço
  (falha de rede), nunca o que o motor executou e respondeu. A sessão não muda: a consulta e os eventos saem como antes e nunca se
  repetem, e nenhuma repetição cria um evento de interação sem a ação da pessoa (AT-175): o pedido repetido leva a mesma ação,
  que não tinha chegado ao serviço. **Mudança prevista.**
- **Antes:** o observador dos pedidos da página (`observarRespostas`, em `frontend/src/conexao.ts`) só avisava o monitor da
  conexão. Com o serviço iniciando, os pedidos saíam na hora, e as respostas da plataforma sem CORS (como "The request was
  aborted after waiting too long for an available instance") chegavam como falha de rede: a tela mostrava o erro, e um clique em
  "Dados do Brasil" durante a partida podia pedir um novo clique.
- **Agora:**
  - **espera:** com o monitor em "verificando" ou "iniciando", os pedidos esperam o serviço responder antes de sair, até o prazo
    da verificação (`PRAZO_DA_VERIFICACAO_MS`), com o aviso de partida de sempre ("O serviço está iniciando…"). Se o monitor for
    para "indisponível", ou o prazo passar, eles saem e falham (ou respondem) como antes, com o aviso e o "Tentar novamente";
  - **repetição:** o pedido que só lê ou calcula e falha por rede espera o serviço responder de novo (a verificação que a falha
    dispara) e se repete uma vez (`REPETICOES_DEPOIS_DA_FALHA`); depois, o erro aparece como antes. Vale para as leituras
    (GET, menos a consulta da sessão), a criação da sessão, o exame da base do Brasil, o painel (gráfico, referências,
    territórios, critérios, lugar e mapa), o Detector, o Simulador, a análise e a descrição da base (`REPETIVEIS`);
  - **nunca se repetem sozinhos:** a conversa (`/api/llm/interpret`, `/api/llm/interpret-context` e `/api/exploration/interpret`),
    porque cada repetição gastaria cota do Gemini e poderia duplicar a mensagem; os eventos da sessão (`/api/session/interact`,
    `/revision` e `/close`); o pré-exame de planilha (`/api/preflight`); qualquer envio de arquivo; os pedidos cancelados pela
    própria página; e as respostas legíveis do serviço, inclusive o ocupado (503 com `ocupado`), com o tratamento de sempre;
  - o monitor ganha a espera (`aguardar`, que termina com o serviço respondendo, indisponível, no prazo ou com o cancelamento) e
    o marco das respostas do serviço (`marco`).
- **Permanece:** os textos e os estados da conexão (A a G) e os prazos deles; a verificação da abertura e as novas tentativas
  automáticas; `ROTAS_COM_LIMITE` e o ocupado; a nova tentativa sozinha do gráfico e do mapa no ocupado; a sessão
  (`conversationSession.ts` não muda: a consulta a cada 30 s, o tratamento do 410 e a sessão encerrada; a consulta e os eventos
  saem na hora, sem esperar nem se repetir); nada é guardado no navegador; a aceitação da privacidade antes de qualquer pedido; o
  cancelamento pela tela, que continua cancelando, também durante a espera; os resultados.
- **Motivo:** PA-02 do comando; os erros nas partidas a frio (19 desde 08/11).
- **Documentação e testes:** `README.md` (estados da conexão, B). Testes no mesmo commit: `frontend/tests/conexao.test.mjs`
  (novos, com o relógio simulado: a espera até o online, com o pedido saindo uma vez; a desistência quando o monitor vai para
  indisponível; a repetição uma vez só, também das leituras, da criação da sessão, do exame e do mapa; a desistência e o
  cancelamento durante a repetição; nenhuma repetição na conversa, nos eventos da sessão, no pré-exame, no envio de arquivo, no
  cancelado e no ocupado; a consulta e os eventos da sessão na hora, com a criação da sessão e a conversa esperando; o
  cancelamento durante a espera; a espera do monitor. Mudam de propósito: o monitor falso dos dois testes da observação ganha os
  métodos que o observador passou a consultar, com as mesmas conferências) e `backend/tests/ui_partida.py` (novo, na suíte
  `conteiner`: o contêiner parado e ligado de novo, a página aberta antes de ele abrir a porta e a plataforma do Cloud Run
  imitada nos pedidos; "Dados do Brasil" e uma mensagem durante a partida esperam e concluem sem erro, sem segundo clique e com
  a mensagem enviada uma vez; a falha de rede no gráfico se repete sozinha; a da conversa não é reenviada).

### 2026-11-19 · PA-01: o servidor que liga mais rápido — os produtos prontos da base vêm na imagem e o aquecimento os carrega
- **Classificação (regra 1):** PA-01 do comando de partida do responsável (19/11/2026), contra os erros nas partidas a frio ("The
  request was aborted after waiting too long for an available instance", 19 desde 08/11). Na dúvida, tratada como mudança: os
  resultados não mudam, mas a partida, o primeiro uso das ferramentas e o log do servidor mudam. Decorre do pedido e não contraria
  a SPEC nem uma divergência aprovada: a SPEC não trata do aquecimento (como já registrado em 01/11/2026), e o reaproveitamento por
  versão verificada existe desde 21/10/2026 (`Docs/OTIMIZACAO_LATENCIA.md`, U8). **Mudança prevista.**
- **Antes:** antes de abrir a porta, o aquecimento fazia a mesma inspeção da base do Brasil que a interface pede primeiro,
  interpretando as fontes e calculando os resultados da versão (no CI, 7,3 s de 9,7 s até a porta abrir; no Cloud Run, 13,5 s
  de 23,2 s em 19/11/2026). O primeiro Detector montava a base das séries e a calibração, e o primeiro Simulador, a retroprojeção
  (no computador de referência, 6,7 s), refeitos a cada partida.
- **Agora:**
  - a imagem leva os **produtos prontos** da base e do código dela (`backend/produtos_prontos.py`), gerados num passo novo do
    `Dockerfile`, logo depois do `COPY backend/`, pelo próprio app e sem o provedor de IA: o exame do aquecimento e o primeiro
    Detector e o primeiro Simulador com a base do Brasil e os valores padrão. Ficam em `/app/prontos`, do root, que o usuário do
    serviço (10001) só lê. São o conteúdo dos guardados de memória que esses pedidos preenchem: os quadros das fontes, os
    resultados da versão (`request_memo`), o índice da fonte municipal, as conferências do perfil da fonte, a base das séries,
    as calibrações do Detector (municípios e estados), as retroprojeções do Simulador e os quadros comparativos da data padrão;
  - na partida, o aquecimento os carrega nesses mesmos guardados **antes da inspeção**, que então não calcula nada disso; o
    primeiro Detector e o primeiro Simulador também usam o que já está pronto. A carga só acontece com a mesma chave (a versão da
    base verificada pelo manifesto, a camada de coordenadas, o código do backend, o Python e as bibliotecas) e com o arquivo
    íntegro (tamanho e SHA-256 conferidos antes da leitura). Sem o arquivo, com outra chave, com o arquivo alterado ou com
    `ADT_BRASIL_CACHE_MAX_MB=0`, nada é carregado e tudo é calculado como antes;
  - o log do servidor ganha uma linha antes da do aquecimento: "Produtos prontos da imagem carregados em N s." ou "Produtos
    prontos da imagem não usados (motivo): a base é calculada como antes."; o diagnóstico da partida (`PARTIDA`) guarda o
    desfecho e a duração;
  - formato: pickle, o mesmo da memória entre requisições, porque os produtos são quadros do pandas e matrizes do numpy (um
    formato que não executa código pediria um conversor por produto, ou o pyarrow, que a imagem não tem). Por isso o arquivo é
    gerado na mesma construção, fica numa pasta que o serviço não grava e só é lido com a chave certa e o SHA-256 conferido. As
    marcas de somente leitura das matrizes vão na chave e são reaplicadas na carga.
- **Permanece:** todos os números, níveis, textos dos resultados e rotas (com e sem os produtos, as respostas são idênticas);
  a configuração do Cloud Run (CPU, memória, instâncias, concorrência, timeout, sem o reforço de CPU na partida); a sessão; o
  aquecimento antes de a porta abrir, com `ADT_AQUECIMENTO=0` desligando-o; a conferência da base pelo manifesto no aquecimento
  e a cada requisição; o limite dos quadros guardados (`ADT_BRASIL_CACHE_MAX_MB`); a espera do primeiro pedido pelo aquecimento;
  a linha "Aquecimento concluído em … (base do Brasil …; biblioteca conversacional …)", que a medição do contêiner lê, agora
  com a carga dos produtos dentro da parte da base; as planilhas enviadas, calculadas como antes; nada é gravado em execução.
- **Motivo:** PA-01 do comando; o perfil da partida, por etapa (`Docs/OTIMIZACAO_LATENCIA.md`, seção 4.11), mostrou que o exame
  da base, a retroprojeção e a base das séries com a calibração dependem só da versão da base e do código.
- **Documentação e testes:** `README.md` (a memória da versão e a partida da hospedagem), `Docs/OTIMIZACAO_LATENCIA.md` (U12, a
  seção 4.11 e os testes) e o cabeçalho do `Dockerfile`. Testes no mesmo commit: `backend/tests/test_produtos_prontos.py` (novo:
  na base sintética, as mesmas respostas pelo caminho pronto, sem nenhum dos cálculos que os produtos evitam; sem a pasta, com
  outra chave, com o arquivo alterado ou cortado e com `ADT_BRASIL_CACHE_MAX_MB=0`, o cálculo de sempre, sem ler o arquivo; o
  limite dos quadros; a carga sem gravar nada; o aquecimento com e sem os produtos e a linha do log. Na base versionada, no job
  `dados-reais`: com e sem os produtos, os mesmos resultados com a régua de decimais do CI no exame, no Detector em jun/2024 e
  jun/2021, nos casos do Simulador da seção S do relatório de implantação e em dois gráficos do painel) e
  `.github/scripts/medir_conteiner.py` (a partida tem de carregar os produtos; o primeiro Detector e o primeiro Simulador depois
  dela; a mesma partida e os mesmos usos noutro contêiner com a pasta dos produtos vazia, que tem de dizer "ausentes"; o tempo de
  cada etapa num processo à parte; as 21 respostas continuam idênticas à referência na própria imagem, agora pelo caminho pronto).

### 2026-11-19 · AJ-22: no modo leve, 88% só nos tons da rampa em uso; os decis, as faixas com mais de 5 rótulos e o cinza de fora voltam a 62%
- **Classificação (regra 1):** AJ-22, Parte 1 do comando final do responsável (19/11/2026), lacuna 1 do relato da rodada final.
  Decorre do pedido e não contraria a SPEC nem uma divergência aprovada: corrige o alcance do AJ-16, da mesma rodada.
  **Mudança prevista.**
- **Antes (desde o AJ-16, `127c84aa`):** no modo leve, a opacidade dependia da camada em uso (`pelaRampaOrdinal(camadaFinal)`):
  toda bolha das camadas `grupos` e `faixas` ia a 88%. Isso pegou mais do que o pedido: os decis e as faixas com mais de 5 rótulos
  (que usam a cor única, com as linhas de corte, porque `corOrdinal` dá `null` acima de 5 tons) e o cinza das bolhas de fora das
  faixas digitadas também passaram de 62% para 88%.
- **Agora:** a regra é pela cor de cada bolha. **88% só quando a cor é um tom da rampa em uso**: `tonsDaRampa(camadaFinal,
  totalGrupos, totalFaixas, paleta)` dá os tons dos grupos ou das faixas de 1 a 5 tons (a lista da paleta do esquema) e, com mais
  de 5 ou outra camada, a lista vazia; `opacidadeNoLeve(bolha, tons)` dá 88% à bolha com um desses tons. Os decis, as faixas com
  mais de 5 rótulos e o cinza de fora voltam a 62%, como antes do AJ-16. O gráfico recebe os tons na propriedade `tonsDaRampa`
  (no lugar de `gruposOuFaixas`), sempre a mesma lista para os mesmos dados, para a camada leve, memorizada, não redesenhar à toa.
- **Permanece:** os quintis, os quartis e as faixas de até 5 tons a 88% (o 1º grupo, como desenhado, a 2,17:1 no claro e a
  2,30:1 no escuro); a cor única e as outras camadas a 62%; a apagada (35%); a vazada; o esmaecer com o destaque da análise
  (30%); o modo normal (88% em todas as bolhas não vazadas); o mapa; o gráfico do Detector (62% no modo leve); a pintura
  (`pintar`, no mesmo formato).
- **Motivo:** lacuna 1 do relato da rodada final; AJ-22 do comando.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (as cores, o modo leve e a tabela das cores do escuro). Testes no
  mesmo commit: `frontend/tests/modoEscuro.test.mjs` (o teste do AJ-16 passa a cobrir a regra nova, bolha a bolha pela pintura —
  quintis, quartis e faixas de até 5 tons a 88%; decis, mais de 5 faixas, o cinza de fora e a cor única a 62% — e os tons como a
  mesma lista; as conferências do código-fonte seguem a implementação nova) e `backend/tests/ui_area_de_analise.py` (os 5.570
  municípios, no claro e no escuro, cada bolha à vista pela cor e pela opacidade: cor única, quintis, decis e faixas digitadas com
  o cinza de fora).

### 2026-11-18 · AJ-17 e AJ-19: o modo simples avisa quando usa a faixa escolhida no avançado; "−0%" vira "0%" nas tabelas da Ficha B
- **Classificação (regra 1):** AJ-17 e AJ-19 do comando da rodada final da correção das fichas do responsável (18/11/2026).
  Decorrem do pedido e não contrariam a SPEC nem uma divergência aprovada: o Simulador é a exceção aprovada à exclusão de projeção
  (FAM-08, Caso 4), o aviso só diz o que o cenário já usa, e o pedido ao motor não muda. **Mudança prevista.** O backend não mudou.
- **Antes:**
  - **AJ-17:** a faixa escolhida no modo avançado (5 ou 9 em cada 10) valia também no modo simples, como a forma de projetar, mas
    só a forma era avisada; o documento dizia que o modo simples usava 8;
  - **AJ-19:** no estudo que imprime as tabelas das faixas (`scripts/calibrar_simulador.py`, `_pct`), o sinal vinha do valor antes
    de arredondar: −0,3 saía "−0%" (e 0,4, "+0%"). A Ficha B trazia "−0%" em três células da Tabela 7 (estados como unidade, 5 em
    cada 10) e explicava o "−0%" na leitura das tabelas.
- **Agora:**
  - **AJ-17:** com a faixa diferente de 8, o modo simples mostra, logo depois do aviso da forma, no mesmo estilo e papel
    (`simulador-faixa-do-avancado`, `role="status"`): "Este cenário usa a faixa de 9 em cada 10, escolhida no modo avançado, e não
    a de 8 em cada 10. “Voltar ao padrão”, no alto, desfaz essa escolha." Com a de 8, sem aviso; com a forma e a faixa trocadas,
    os dois avisos. Na Ficha B (o modo simples): "A forma de projetar é a escolhida pela base, e a faixa é a de 8 em cada 10; se
    outra foi escolhida no modo avançado, o modo simples a usa e avisa.";
  - **AJ-19:** o sinal vem do número já arredondado: o que arredonda para zero sai "0%", sem sinal. Na Ficha B, as três células
    passam a "0% a +2% (p)" e "0% a +4% (p)", e sai da leitura das tabelas a frase do "−0%". O PDF da Ficha B foi gerado de novo,
    uma vez, depois das duas mudanças (23 folhas, 799.356 bytes, sem fonte Type 3).
- **Permanece:** o pedido do modo simples (a faixa já ia nos dois modos) e o "Voltar ao padrão", que já devolvia a faixa de 8; o
  seletor da faixa, só no modo avançado; os outros números das tabelas; `Docs/SIMULADOR_DE_CENARIOS.md`, que já escrevia "0%" nas
  tabelas dos estados; a Ficha A.
- **Motivo:** lacuna 4 do relato final da rodada anterior (o modo simples com a faixa do avançado; o "−0%"); AJ-17 e AJ-19 do
  comando.
- **Documentação e testes:** `Docs/SIMULADOR_DE_CENARIOS.md` (o modo simples, as limitações e os testes) e a Ficha B
  (`Docs/fichas/ficha_simulador.html`, com o PDF). Testes no mesmo commit: `frontend/tests/simulador.test.mjs` (o identificador novo
  no modo simples e o aviso, logo depois do da forma), `backend/tests/ui_simulador.py` (a faixa de 9: o aviso, o pedido de antes,
  com a faixa, e a resposta com a de 9; a de 8, sem aviso; a forma e a faixa trocadas, os dois avisos, que o "Voltar ao padrão"
  desfaz, com a faixa de volta a 8) e `backend/tests/test_fichas_metodologicas.py` (teste novo: os casos do `_pct` e a Ficha B sem
  "−0%").

### 2026-11-18 · AJ-16: no modo leve, as bolhas dos grupos e das faixas a 88%, como no modo normal
- **Classificação (regra 1):** AJ-16 do comando da rodada final da correção das fichas do responsável (18/11/2026). Decorre do
  pedido e não contraria a SPEC, que não trata da opacidade, nem uma divergência aprovada: os 62% do modo leve eram uma escolha de
  desenho registrada aqui ("pela sobreposição de milhares de bolhas", na entrada de 25/10/2026; mantidos na do AJ-12), e esta
  entrada traz a exceção. **Mudança prevista.**
- **Antes:** acima de 400 bolhas (o modo leve), toda bolha não apagada era desenhada a 62%, também com a cor dos grupos e das
  faixas: a ponta das rampas ficava a 1,70:1 da superfície no claro e a 1,74:1 no escuro, abaixo dos 2:1 que o AJ-12 garantiu a
  88%, e, onde as bolhas se sobrepõem, a transparência somava tons da mesma rampa, numa mistura que parecia outro grupo.
- **Agora:** com a camada de grupos ou de faixas em uso (`pelaRampaOrdinal(camadaFinal)`, levada ao gráfico na propriedade
  `gruposOuFaixas`), as bolhas do modo leve ficam a 88%, como no modo normal (`opacidadeNoLeve`): o 1º grupo, como desenhado, a
  2,17:1 da superfície no claro e a 2,30:1 no escuro. Vale para a camada inteira, como no modo normal: também nos decis (só as
  linhas de corte, na cor única) e nas bolhas de fora das faixas digitadas (o cinza neutro).
- **Permanece:** as outras camadas a 62% (na cor única, a transparência mostra onde há muitas bolhas e passa: 2,28:1 no claro e
  2,99:1 no escuro); a pintura apagada (35%), a vazada (inteira) e o esmaecer da camada inteira com o destaque da análise (30%);
  o gráfico do Detector de Sinais, que pinta pelo nível (62% no modo leve); a pintura (`pintar`, no mesmo formato), a legenda dos
  grupos e faixas e o mapa (os pontos já são opacos).
- **Motivo:** lacuna 2 do relato final da rodada anterior; AJ-16 do comando.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` ("Eixos, marcas e cores", com o modo leve, e a tabela das cores
  do escuro). Testes no mesmo commit: `frontend/tests/modoEscuro.test.mjs` (teste novo do AJ-16: 88% só nos grupos e nas faixas, as
  outras camadas a 62%, a apagada e a vazada iguais, os contrastes a 62% e a 88%, o esmaecer e o gráfico do Detector sem a
  propriedade) e `backend/tests/ui_area_de_analise.py` (com os 5.570 municípios no modo leve: a cor única a 62%; os quintis a 88%,
  com o 1º quintil a 2,17:1 no claro e a 2,30:1 com o aparelho no escuro; sem os grupos, de volta aos 62%).

### 2026-11-18 · AJ-15: no escuro, o traço de cima do painel das ferramentas na cor do selecionado
- **Classificação (regra 1):** AJ-15 do comando da rodada final da correção das fichas do responsável (18/11/2026). Decorre do
  pedido e não contraria a SPEC nem uma divergência aprovada: estende ao painel das ferramentas a variável do selecionado do
  AJ-11, que tinha deixado esse traço na tinta. **Mudança prevista.**
- **Antes:** o traço de cima do painel do Detector e do Simulador (`.analise-ferramenta-painel`) era da tinta: no escuro, um traço
  creme (14,2:1 com o painel) logo abaixo do botão da ferramenta, já verde-azulado desde o AJ-11, enquanto o traço do painel da
  aba já era verde-água.
- **Agora:** o traço usa `--cor-borda-selecionado`, como o do painel da aba: no escuro, o verde-água `#4fbdc6`, a 8,05:1 com o
  painel (`#171716`), da mesma família do botão da ferramenta; no claro, a variável é a própria tinta, e nada muda.
- **Permanece:** o painel é o mesmo nas duas ferramentas, e a regra do celular só mexe no espaçamento. Continuam na tinta os outros
  usos dela como borda: o passar do mouse dos controles do alto, as etiquetas, os cursores das réguas e os marcados da legenda da
  Série temporal e da contagem por classe de tendência — estes dois ficam junto das cores dos dados, e o verde-água se confundiria
  com a cor única das bolhas no escuro (`#1ba3b5`). O número das etapas do Simulador (o único fundo da tinta) também continua.
- **Motivo:** lacuna 1 do relato final da rodada anterior; AJ-15 do comando.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (seção "Modo escuro", o item selecionado). Testes no mesmo commit:
  `frontend/tests/modoEscuro.test.mjs` (o teste do AJ-11, que fixava o traço do painel das ferramentas na tinta, passa a fixar a
  variável nova e os usos da tinta que continuam), `backend/tests/ui_detector.py` e `backend/tests/ui_simulador.py` (a cor calculada
  do traço, no claro e com o aparelho no escuro).

### 2026-11-18 · AJ-07: as exportações com os nomes da tela — "limite fixo" no CSV e nas notas do método — e as referências às fichas
- **Classificação (regra 1):** AJ-07 do comando de correção das fichas do responsável (18/11/2026, versão 3). Decorre do pedido e
  não contraria a SPEC nem uma divergência aprovada: a D-A, como o responsável a estendeu, pede o tipo de critério sempre à vista,
  e ele continua nas exportações, com o nome que o responsável escolheu para a tela em 18/11/2026 ("limite fixo"). O campo
  `criterio` da API não muda. **Mudança prevista.** O backend não mudou.
- **Antes:** a coluna "Tipo de critério" de "Exportar a lista (CSV)" e as notas de "Exportar o método (JSON)" traziam o valor do
  motor, "por convenção" (AJ-05: "só a tela muda o nome"); a referência do JSON do Detector era "Docs/DETECTOR_E_SIMULADOR_V3.md,
  Partes A e B"; a do JSON da avaliação dos métodos do Simulador citava a Ficha B pela "seção 6".
- **Agora:**
  - **CSV da lista do Detector:** "Tipo de critério" com o nome da tela, "limite fixo" ou "comparado com a base", pela mesma
    tabela da lista (`ROTULOS_DOS_CRITERIOS`);
  - **"Exportar o método (JSON)":** nas notas exportadas, "por convenção" vira "limite fixo", na exportação e pela mesma tabela
    (`comOsNomesDaTela`); a nota da resposta da API continua com o termo, porque descreve os valores do campo `criterio`;
  - **referência do JSON do Detector:** "Ficha metodológica A — Detector de Sinais Territoriais (fichas/ficha-detector.pdf)", como
    o Simulador já fazia com a Ficha B;
  - **referência do JSON da avaliação dos métodos:** a Ficha B, com a seção pelo título, "A avaliação dos métodos no histórico da
    base", que não depende da numeração.
- **Permanece:** o campo `criterio` da resposta ("por convenção" ou "comparado com a base") e a nota do motor; os números, os
  campos e as colunas das exportações; os nomes internos (como `entenda.jeito`).
- **Motivo:** AJ-07 do comando: os arquivos baixados com os nomes da tela.
- **Documentação e testes:** a nota de 18/11/2026 em `Docs/DETECTOR_E_SIMULADOR_V3.md` (que dizia que as exportações continuavam
  com "por convenção"), `Docs/DETECTOR_DE_SINAIS.md` (os níveis e as exportações), `Docs/SIMULADOR_DE_CENARIOS.md` (a avaliação
  exportada) e `README.md`. Testes no mesmo commit: `frontend/tests/detector.test.mjs` (teste novo do AJ-07: a coluna do CSV com
  "limite fixo" e "comparado com a base", o campo da resposta igual, as notas exportadas sem "por convenção" e a nota da resposta
  com o termo, a referência da Ficha A); `frontend/tests/simulador.test.mjs` (a referência pelo título, o mesmo da seção da fonte da
  Ficha B); `backend/tests/ui_detector.py` (o CSV e o JSON baixados da tela, território a território, com o campo do motor; as
  notas sem "por convenção" e a referência); `backend/tests/ui_simulador.py` (a referência da avaliação exportada). Mudam de
  propósito, pela decisão nova: a referência esperada do JSON do Detector, no teste das exportações de `detector.test.mjs`; o
  comentário de `NA_TELA` em `ui_detector.py` e a docstring de `backend/tests/test_ajustes_pre_publicacao.py`, que diziam que as
  exportações e as notas continuavam com "por convenção" (decisão do AJ-05).

### 2026-11-18 · AJ-06: as fichas metodológicas reescritas para quem usa o Agente, com a Inter estática e sem o bastidor do desenvolvimento
- **Classificação (regra 1):** AJ-06 do comando de correção das fichas do responsável (18/11/2026, versão 3). Decorre do pedido e
  não contraria a SPEC nem uma divergência aprovada: as fichas continuam documentos de leitura, servidos com a interface (AJ-03),
  com o mesmo título, idioma, arquivos e destinos que a tela abre; só o conteúdo e a letra mudam. **Mudança prevista.** O backend
  não mudou.
- **Antes:** as duas fichas (`ficha-detector.pdf`, 19 folhas e 1.469.258 bytes; `ficha-simulador.pdf`, 20 folhas e 1.417.774
  bytes) foram escritas como documento de desenvolvimento: marcas de estado ("Implementado", "Hipótese ou limitação", "Não
  implementado"), caminhos de arquivo, rotas e campos da API, códigos da SPEC, das decisões e dos avisos, hashes da base, a seção
  das exportações e a das versões, e as palavras "motor", "código" e "página"; "por convenção" aparecia onde explicavam o campo
  `criterio`. A letra era a Inter variável do site (`frontend/src/tipografia/`), que o Chromium embutia como Type 3, com fontes
  de reserva do sistema para os símbolos que ela não tem. O assunto do PDF trazia os caminhos e os SHA-256; as palavras-chave, o
  caminho da fonte; o aplicativo, `scripts/gerar_fichas.py`.
- **Agora:**
  - **Para quem usa o Agente** (gestão, área técnica, pesquisa), só o método: o que a ferramenta mede, como mede, com que
    critérios e limites, como ler o resultado e o que ele não diz, em linguagem simples, com cada termo técnico explicado na
    primeira vez e cada fórmula acompanhada da explicação em palavras. Cada ficha abre com a **leitura rápida** (uma folha) e
    traz na abertura para quem é, a base e a data dos números ("base do Brasil, médicos, registros até jun/2024"), a versão do
    método como nas exportações (`DETECTOR-SINAIS/V3/1`, `SIMULADOR-CENARIOS/V3/1`) e a data da ficha.
  - **Ficha A (Detector):** leitura rápida e 15 seções, com os ids de antes — o que é, a base e os registros, os níveis e os tipos
    de critério ("limite fixo"), a régua, os 12 sinais um a um (no sinal 10, o nome e os textos do AJ-09 e a referência de cada
    tipo de território; no sinal 11, o critério de X% da taxa do Brasil na data, com 2,01 em jun/2021 e 2,36 em jun/2024),
    condições, parâmetros, ajustar critérios, estados e conjuntos, a mesma queda (com a frase do AJ-10), o aviso da base, o
    histórico, a régua da data (os números da base em uso em "Exportar o método (JSON)"), a meta de "Simular recuperação" e
    "Limites e o que o Detector não faz". Saíram as exportações e as versões. 21 folhas, 832.589 bytes.
  - **Ficha B (Simulador):** leitura rápida e 14 seções, com os ids de antes — o que é, os modos, as formas de projetar (em
    linguagem simples, com o nome do método entre parênteses), a forma escolhida pela base, a faixa, "A avaliação dos métodos no
    histórico da base" (o título que a exportação cita), as premissas, as intervenções, a meta, as referências, os conjuntos e o
    todo, a hipótese, os avisos de horizonte (sem os códigos) e "Limites e o que o Simulador não faz". Saíram as exportações e as
    versões; os itálicos também. 23 folhas, 799.446 bytes.
  - **A letra:** a Inter em versão estática, só das fichas (`Docs/fichas/fontes/`: os pesos 400, 600 e 700 do subconjunto latino,
    com a licença OFL), embutida como TrueType — nenhuma fonte Type 3 e nenhuma fonte de reserva além da Arial do rodapé. A folha
    `ficha.css` usa só esses pesos (os 650 e 750 viraram 600 e 700) e não tem mais as regras das marcas nem do `code`.
  - **As propriedades do PDF:** o assunto, as palavras-chave e o aplicativo dizem o que a ficha é, sem caminhos e sem SHA-256; a
    impressão digital da fonte e do estilo continua nas chaves da conferência (`FonteSHA256`, `EstiloSHA256` e `FonteArquivo`).
- **Permanece:** os títulos ("Ficha metodológica A — Detector de Sinais Territoriais" e "Ficha metodológica B — Simulador de
  Cenários Territoriais"), o idioma, os nomes dos PDFs e as pastas; os destinos que a tela abre (Ficha A: `o-que-e`, `sinais`,
  `niveis` e `dados`; Ficha B: `o-que-e`, `forma-escolhida` e `faixa`); a acessibilidade (PDF com tags, sumário lateral e texto
  selecionável), o gerador e a conferência com a fonte; os números e as tabelas da base do Brasil; os arquivos de fonte do site,
  idênticos. As referências técnicas que saíram das fichas continuam na documentação do repositório.
- **Motivo:** AJ-06 do comando: as fichas tinham sido escritas para quem desenvolve.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` e `Docs/SIMULADOR_DE_CENARIOS.md` (a ficha de cada ferramenta e o
  teste das fichas), as fontes em `Docs/fichas/` (as duas fichas, `ficha.css` e `fontes/`), os PDFs gerados de novo e
  `scripts/gerar_fichas.py` (os metadados). Testes no mesmo commit, em `backend/tests/test_fichas_metodologicas.py`: o texto à
  vista sem o bastidor (as marcas, os caminhos, as rotas e os campos da API, os códigos, os hashes, "motor", "código", "página",
  "por convenção", "jeito", o nome antigo do sinal 10 e nomes com "_" ou em camelCase) e só com os caracteres da letra das fichas;
  as seções do comando, na ordem, com os ids de antes e todas no sumário; a abertura com a versão do método, a base e a data; os
  textos novos do sinal 10 e da mesma queda e o título da avaliação dos métodos; a letra estática, com os pesos que existem em
  arquivo, sem itálico, e os arquivos de fonte do site com o SHA-256 de antes; nenhuma fonte Type 3 e as propriedades do PDF sem
  caminhos e sem SHA-256. Muda de propósito, pela decisão nova: o teste do vocabulário das fichas (AJ-05), que aceitava "por
  convenção" onde a ficha explicava o campo `criterio` — agora, o termo e o campo não aparecem.

### 2026-11-18 · AJ-10: a frase da "mesma queda" diz que os sinais são a mesma queda vista de ângulos diferentes
- **Classificação (regra 1):** AJ-10 do comando de correção das fichas do responsável (18/11/2026, versão 3). Decorre do pedido e
  não contraria a SPEC nem uma divergência aprovada: a Proposta V3 ("Sinais que vêm da mesma queda contam como um evento só, e a
  tela diz isso") continua; só a frase fica mais clara. **Mudança prevista.** No backend, só o texto que a pessoa lê.
- **Antes:** na linha do território, na lista (`detector-linha-nota`), e no detalhe (`detector-mesma-queda`): "A, B e C vêm da
  mesma queda: contam como um evento."; no sinal 12, "Sinais juntos": "4 desses sinais vêm da mesma queda e contam como um
  evento."
- **Agora:** "A, B e C são a mesma queda vista de ângulos diferentes: contam como um evento só." e "4 desses sinais são a mesma
  queda vista de ângulos diferentes e contam como um evento só."
- **Permanece:** o nome do conceito, "mesma queda", nas regras do sinal 12, na nota do método ("Sinais que vêm da mesma queda
  contam como um evento"), na coluna "Sinais da mesma queda (um evento)" do CSV e no título da seção da ficha; quais sinais são da
  mesma queda (o motor decide, como antes).
- **Motivo:** AJ-10 do comando.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` e as fichas. Testes no mesmo commit: `frontend/tests/detector.test.mjs`
  (o teste novo do AJ-09 e do AJ-10 confere a frase e que a antiga não está em nenhum texto da tela). Mudam de propósito, pela
  decisão nova: em `detector.test.mjs`, a frase da mesma queda; em `backend/tests/test_detector.py`, os dois textos do sinal 12
  (`habitual`); em `backend/tests/ui_detector.py`, as três conferências de "vêm da mesma queda: contam como um evento.".

### 2026-11-18 · AJ-09: o sinal 10 passa a se chamar "Perda em relação à referência"
- **Classificação (regra 1):** AJ-09 do comando de correção das fichas do responsável (18/11/2026, versão 3). Decorre do pedido e
  não contraria a SPEC nem uma divergência aprovada: a Proposta V3 (tabela B.2), aprovada pelo responsável, chamava o sinal de
  "Mais longe da referência"; o responsável troca o nome no comando, e a Proposta V3 ganha uma nota, como a de 18/11/2026.
  Nenhum cálculo, critério, nível, chave, campo ou valor muda. **Mudança prevista.** No backend, só textos que a pessoa lê e
  comentários.
- **Antes:** "Mais longe da referência" — o nome sugeria distância em km, que é o sinal 11, e nem sempre o território fica mais
  longe (Barra Bonita, SP, passou de 1,27 para 0,72 vez a taxa da referência: estava 27% acima e ficou 28% abaixo, quase à mesma
  distância). "O que significa": "A taxa do território ficou mais distante, para baixo, da taxa da referência."; o exemplo:
  "Índice 100: taxa igual à da referência. De 90 para 75: ficou 15 pontos mais longe dela."; sem comparações bastantes, "… se
  este afastamento da referência chega ao nível …".
- **Agora:** **"Perda em relação à referência"** — na lista, no filtro "Sinal", no detalhe do território, na frase do sinal 12, no
  "não dá para" do perfil da base, no painel "Ajustar critérios", na dica do mapa e do gráfico, no CSV (o cabeçalho
  "Perda em relação à referência: nível", agora pelo nome da tela, como as colunas dos sinais 1–2 e 8, e os valores de "Sinais com
  nível" e "Sinais da mesma queda") e nos sinais que o Detector leva ao Simulador; também nas fichas metodológicas (AJ-06) e no
  estudo de calibração (`scripts/calibrar_detector.py`). "O que significa": "A taxa do território piorou em relação à da
  referência: caiu mais, ou subiu menos, que ela."; o exemplo: "Índice 100: taxa igual à da referência. De 90 para 75, o
  território perdeu 15 pontos em relação a ela; de 130 para 115 também, mesmo continuando acima."; sem comparações bastantes,
  "… se esta perda em relação à referência chega ao nível …".
- **Permanece:** a chave `defasagem`, os campos e os números do sinal; a frase do "Por quê" ("A taxa passou de 1,27 para 0,72
  vezes a dos demais municípios de São Paulo em 2 anos"); "Índice ante a referência" e as demais colunas do CSV; o texto aprovado
  da Proposta V3 (atualizado por nota) e as entradas antigas deste registro.
- **Motivo:** AJ-09 do comando: um nome que não sugira distância e que diga o que o sinal mede.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` (a tabela dos sinais, a nota do sinal 10 e as duas tabelas de
  calibração), `Docs/PERFIL_DA_BASE_DETECTOR_SIMULADOR.md`, a nota de 18/11/2026 (à noite) em `Docs/DETECTOR_E_SIMULADOR_V3.md` e
  as fichas. Testes no mesmo commit: `backend/tests/test_detector.py` (o nome, a chave, "O que significa", o exemplo e a falta de
  história do sinal 10); `frontend/tests/detector.test.mjs` (teste novo do AJ-09 e do AJ-10: o nome no filtro, nas linhas e no
  CSV, cabeçalho e valores, e nenhum texto da tela do Detector nem do Simulador com o nome antigo); `backend/tests/ui_detector.py`
  (o nome no filtro e nos critérios; nenhum texto com o nome antigo na tela nem no CSV exportado). Mudam de propósito, pela
  decisão nova: em `test_detector.py`, a lista dos nomes dos sinais e a frase do sinal 12; em
  `backend/tests/test_ferramentas_qualquer_base.py`, o "não dá para" do perfil da base; em `detector.test.mjs`, a frase da mesma
  queda, a lista dos nomes, a tabela dos critérios, as linhas do território e os sinais levados ao Simulador.

### 2026-11-18 · AJ-12 e AJ-13: os grupos e faixas começam um passo mais longe da superfície, e o contorno dos rótulos das bolhas volta a 3 px opacos
- **Classificação (regra 1):** AJ-12 e AJ-13 do comando de correção das fichas do responsável (18/11/2026, versão 3). Decorrem do
  pedido e não contrariam a SPEC nem uma divergência aprovada (as regras do gráfico de bolhas do Adendo BOL-20261021 não tratam
  de cor): só mudam as cores dos grupos e faixas e o contorno dos rótulos. O AJ-13 desfaz a escolha de 06/11/2026 (etapa 6 do
  comando, item 7: o contorno fino, 2 px, e translúcido), pelo pedido novo do responsável. **Mudança prevista.**
- **Antes:**
  - a rampa dos grupos e faixas foi conferida com a cor cheia, mas as bolhas são desenhadas com 88% de opacidade: desenhada, a cor
    do 1º grupo ficava abaixo dos 2:1 que a rampa segue — 1,88:1 no claro (`#86b6ef`) e 1,94:1 no escuro (`#184f95`) —, e os
    pontos pequenos desse grupo (os territórios com menos profissionais por habitante) quase sumiam;
  - o contorno dos rótulos das bolhas era fino e translúcido (2 px, a 60%): sobre uma bolha de tom parecido, a leitura dependia
    só dele (no escuro, "RS" sobre a bolha de SP ficava a 1,95:1).
- **Agora:**
  - **AJ-12:** a rampa começa um passo mais longe da superfície, nos dois modos; a opacidade não muda. Claro: 2 tons `#6da7ec`,
    `#1c5cab`; 3 tons `#6da7ec`, `#2a78d6`, `#104281`; 4 tons `#6da7ec`, `#3987e5`, `#256abf`, `#104281`; 5 tons `#6da7ec`,
    `#3987e5`, `#256abf`, `#184f95`, `#0d366b`. Escuro: 2 e 3 tons como antes; 4 tons `#1c5cab`, `#2a78d6`, `#5598e7`,
    `#9ec5f4`; 5 tons `#1c5cab`, `#2a78d6`, `#5598e7`, `#86b6ef`, `#b7d3f6`. Desenhado a 88%, o 1º grupo fica a 2,17:1 no claro e
    a 2,30:1 no escuro; as rampas passam nas regras de rampa ordinal (luminosidade em ordem, passos de pelo menos 0,06, um só
    matiz). O gráfico, as legendas e os grupos no mapa tiram a cor de `corOrdinal` e mudam juntos;
  - **AJ-13:** o contorno dos rótulos das bolhas é de 3 px, opaco, na cor da superfície do gráfico, nos dois modos, como os
    outros rótulos do desenho.
- **Permanece:** a rampa contínua do mapa (os pontos são desenhados sem transparência), as rampas de aumento e de redução e as
  cores da tendência; a opacidade das bolhas (88%; no modo leve, com muitas bolhas, 62%); a posição dos rótulos e a regra que
  evita a sobreposição.
- **Motivo:** AJ-12 e AJ-13 do comando, das capturas do modo escuro.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a tabela das paletas, as cores e os rótulos das bolhas) e
  `Docs/MAPA_DA_PAGINA_UNICA.md` (a rampa contínua deixou de ser a dos grupos do escuro). Testes no mesmo commit:
  `frontend/tests/modoEscuro.test.mjs` (teste novo: a ponta de cada rampa ordinal, de 1 a 5 tons, desenhada a 88% sobre a
  superfície, a 2:1 ou mais nos dois modos, com a opacidade conferida no componente; os valores do comando; a rampa contínua do
  mapa, as de aumento e de redução iguais; o contorno dos rótulos de 3 px e opaco); `backend/tests/ui_navegacao.py` (o contorno
  calculado dos rótulos, de 3 px, opaco e na cor da superfície, nos dois modos, além da conferência de que não se sobrepõem).
  Mudam de propósito, pela decisão nova: em `frontend/tests/painel.test.mjs`, a cor da faixa 1 e de `corOrdinal` do 1º e do 5º
  grupo no claro (`#86b6ef` e `#104281` viram `#6da7ec` e `#0d366b`); em `frontend/tests/modoEscuro.test.mjs`, as rampas de 4 e
  de 5 tons do escuro e as cores do 1º e do 5º grupo (`#184f95` e `#9ec5f4` viram `#1c5cab` e `#b7d3f6`).

### 2026-11-18 · AJ-11: no modo escuro, o item selecionado com fundo verde-azulado escuro, texto claro e borda verde-água
- **Classificação (regra 1):** AJ-11 do comando de correção das fichas do responsável (18/11/2026, versão 3). Decorre do pedido e
  não contraria a SPEC nem uma divergência aprovada: a decisão do modo escuro de 23/10/2026 continua (a página segue o aparelho,
  sem botão, e a impressão é sempre clara); só muda a cor do selecionado no escuro. **Mudança prevista.**
- **Antes:** o item selecionado usava a tinta como fundo (`background: var(--cor-tinta)`). No claro, um bloco escuro; no escuro, a
  tinta vira creme, e o selecionado era o elemento mais claro da tela (15:1 com a página): a aba ativa chamava mais atenção que o
  conteúdo e competia com o verde-água dos botões principais.
- **Agora (só no escuro):** fundo verde-azulado escuro `#1a3d3c`, texto `#e6e5df` e borda verde-água `#4fbdc6` — o texto a 9,4:1 (o
  apoio das abas, a 78%, a 6,4:1), a borda a 5,3:1 do fundo novo e a 8:1 do painel. Variáveis novas, nos dois blocos de
  `styles.css`: `--cor-selecionado`, `--cor-sobre-selecionado`, `--cor-borda-selecionado` e `--contorno-selecionado` (no claro,
  a tinta, o branco, a tinta e nenhum contorno). Passam a usá-las as abas das análises (`.analise-familia`) e o traço de cima do
  painel da aba (`.analise-aba-painel`); os controles segmentados; as abas, os botões pressionados e as etiquetas dos marcados da
  escolha dos territórios; o botão das ferramentas e as funções abertas; e os botões pressionados (secundários, como Lista, Mapa
  e Gráfico; as letras; "Só o estado"; as ferramentas; os contadores de nível; os modos e os atalhos de data). Onde o item não
  tem borda (os segmentos e o botão das ferramentas, cuja borda é a do campo), o contorno de 1 px vem por dentro, só no escuro.
- **Permanece:** o modo claro idêntico (o estilo calculado de cada item selecionado é o de antes); o número das etapas do
  Simulador e o "Começar a análise"; todo uso da tinta como cor de texto ou de borda, inclusive o traço de cima do painel das
  ferramentas (`.analise-ferramenta-painel`, fora da lista do comando); a impressão clara; as classes do Tailwind.
- **Motivo:** AJ-11 do comando, das capturas do modo escuro.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (seção "Modo escuro" e "Testes"). Testes no mesmo commit:
  `frontend/tests/modoEscuro.test.mjs` (teste novo do AJ-11: as variáveis nos dois blocos, o claro igual à tinta e sem contorno,
  os contrastes do escuro — texto, apoio a 78%, texto secundário e a borda com o fundo novo, o painel e a página — e as regras que
  usam as variáveis; o único fundo da tinta que sobra é o das etapas); `backend/tests/ui_modo_escuro.py` (a aba ativa e "Só os
  estados" pressionado com o fundo `#1a3d3c`, a borda verde-água e o texto claro; o traço do painel da aba verde-água; com o
  aparelho no claro, os mesmos itens com o estilo de antes). Nenhum teste fixava o creme do selecionado; as conferências de
  legibilidade dos pressionados continuam.

### 2026-11-18 · AJ-08: a lista do Detector com cada cabeçalho numa linha e as frases já buscadas guardadas por pedido
- **Classificação (regra 1):** AJ-08 do comando de correção das fichas do responsável (18/11/2026, versão 3). Decorre do pedido e
  não contraria a SPEC nem uma divergência aprovada: as garantias do AJ-04 continuam (o detalhe só para quem tem mais de um sinal,
  dois de cada vez, só depois que a lista do pedido em uso chegou), e a página não calcula nem redige resultado. **Mudança
  prevista.** O backend não mudou.
- **Antes:**
  - numa tela de 1366 px, o "Entenda" de "Alerta" e o de "Último registro" desciam para a linha de baixo do cabeçalho;
  - a lista de um pedido já visto voltava da memória da tela, mas os detalhes (as frases dos outros sinais) eram apagados a cada
    troca de pedido e pedidos de novo ao voltar — por exemplo, em "Voltar ao padrão".
- **Agora:**
  - **cada cabeçalho da lista fica numa linha** — o rótulo, a seta de ordenação e o "Entenda" —, sem rolagem horizontal, quando a
    área da lista tem pelo menos 1.100 px (consulta de contêiner na área da lista, `.detector-rolagem`; numa tela de 1366 px, ela
    tem cerca de 1.250 px); mais estreita, o cabeçalho quebra como antes. Os botões, os `data-testid` e os nomes acessíveis
    continuam;
  - **as frases já buscadas não são pedidas de novo:** os detalhes que chegaram certos ficam guardados por pedido, com a mesma
    chave da lista guardada (a versão da base, a planilha, a seleção, a data, a janela e os critérios), e saem junto com ela (os
    seis últimos pedidos). Voltar a um pedido já visto ("Voltar ao padrão", trocar o "Até" e voltar, mudar a seleção e voltar)
    traz a lista e as frases da memória; abrir um território usa o detalhe guardado; um detalhe com erro não fica guardado e é
    pedido de novo ao voltar; a resposta atrasada de outro pedido nunca entra na lista à vista. Nada vai para o armazenamento do
    navegador, e "Nova sessão" recarrega a página e limpa tudo.
- **Permanece:** a lista, as colunas, os filtros, a ordem e as páginas; os cartões do celular; as regras compartilhadas de
  `.ferramenta-tabela` (a tabela do Simulador, a do Perfil da base e o histórico de sinais não mudam), o componente "Entenda" e os
  estilos `.entenda-*`; o limite de seis pedidos na memória; a troca de página, que já não repetia pedidos.
- **Motivo:** AJ-08 do comando: o cabeçalho numa linha e nenhum pedido repetido ao voltar a uma lista já vista.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` ("Na tela" e "Testes") e `Docs/PAINEL_INTEGRADO_INTERFACE.md`. Testes no
  mesmo commit: `frontend/tests/detector.test.mjs` (teste novo do AJ-08: a memória — só o detalhe que chegou certo, só com a
  lista guardada, por pedido e no mesmo limite; a resposta de outro pedido fora da lista à vista; os trechos da tela que usam a
  memória; nenhum armazenamento do navegador; o cabeçalho numa linha só na lista do Detector, com as regras compartilhadas iguais);
  `backend/tests/ui_detector.py` (o cabeçalho numa linha a 1366 px, sem rolagem horizontal; voltar ao padrão sem pedir de novo
  os detalhes que já chegaram; um detalhe que falhou — o roteiro faz o motor responder com erro — pedido de novo ao voltar ao
  pedido dele, com as frases da resposta nova). Muda de propósito, pela decisão nova: o comentário de `ui_detector.py` que dizia
  que as frases eram pedidas de novo ao voltar ao padrão (decisão do AJ-04; agora, as frases vêm da memória).

### 2026-11-18 · AJ-04: a lista do Detector com um sinal por linha e a coluna "Sinal"; a dica do mapa e do gráfico com o sinal
- **Classificação (regra 1):** AJ-04 do comando de ajustes pré-publicação do responsável (18/11/2026, versão 6). Decorre do
  pedido e não contraria a SPEC nem uma divergência aprovada: a D-A continua (o nível sempre escrito, com o tipo de critério; um
  nível por território, o maior entre os sinais, sem soma nem índice), e a página não calcula nem redige resultado — as frases são
  as do motor, da lista e do detalhe. **Mudança prevista.** O backend não mudou.
- **Antes:** a lista tinha quatro colunas (Território · Alerta · Por quê · Último registro), uma linha por território: "Alerta"
  trazia o nível do sinal principal, e "Por quê", a frase dele com a contagem dos outros ("Só 1 médico (+1 sinal)"); o nome do
  sinal não aparecia na lista. A dica dos pontos do mapa dizia só o nível ("nível elevado"), e a das bolhas, os números.
- **Agora:**
  - **Cinco colunas — Território · Sinal · Alerta · Por quê · Último registro — e cada sinal com nível numa linha**, do mais grave
    ao menos grave (no empate, na ordem dos sinais, como o motor ordena). Cada território é um grupo de linhas, com o nome e o
    último registro uma vez para o grupo. "Sinal" traz o nome do sinal, o mesmo do filtro "Sinal"; "Alerta", o nível dele e o tipo
    de critério ("limite fixo" ou "comparado com a base"); "Por quê", a frase do motor sobre ele: a do principal é a da lista, sem
    "(+N sinais)", e a de cada outro é a do detalhe do território (`fenomenos[].situacao`). Sem sinal com nível, uma linha só,
    como antes ("Sem alerta", "Sem comparações suficientes" ou "Sem nível (conjunto)", com o motivo), com "Sinal" vazio.
  - A página **pede o detalhe só dos territórios à vista com mais de um sinal com nível**, dois de cada vez, e só depois que a
    lista do pedido em uso chegou; enquanto a frase não chega, a linha diz "Carregando a frase deste sinal…" e, se o pedido
    falha, "A frase deste sinal está nos detalhes do território.". Abrir a linha usa o detalhe já pedido. Voltar a um pedido já
    calculado (por exemplo, "Voltar ao padrão") traz a lista da memória da tela e pede de novo as frases dos territórios à vista.
  - "Vêm da mesma queda: contam como um evento" aparece também numa linha a mais do território, na lista.
  - **No celular**, cada território é um cartão: o nome e o último registro no alto; em cada sinal, o nome e o alerta numa linha e
    o porquê abaixo.
  - **A dica do mapa e do gráfico** nomeia o sinal pintado (o principal do alerta; com o filtro "Sinal", aquele sinal), com o
    nível, e diz quantos outros sinais com nível o território tem: "ABELARDO LUZ (SC) · Menos médicos por habitante · elevado; mais
    3 sinais com nível".
- **Permanece:** o alerta do território (o maior nível) e o sinal principal; o resumo, os contadores ("de N territórios"), os
  filtros, a ordem e as páginas por território (com o filtro "Sinal", o território vem com todos os seus sinais); a cor e o
  tamanho no mapa e no gráfico pelo maior nível; o CSV da lista (uma linha por território, com os sinais com nível numa coluna); a
  resposta e os números do motor; os identificadores `detector-linha` (agora o grupo de linhas do território), `detector-abrir`,
  `detector-alerta`, `detector-nivel`, `detector-criterio`, `detector-por-que`, `detector-ultimo` e `detector-registro`.
- **Motivo:** AJ-04 do comando: "nenhum resultado do Detector aparece sem o nome do sinal", e cada sinal com nível com o seu
  nível e a sua frase.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` ("Na tela" e "Testes"), `Docs/PAINEL_INTEGRADO_INTERFACE.md` e
  `README.md`. Testes no mesmo commit: `frontend/tests/detector.test.mjs` (teste novo do AJ-04: a ordem dos sinais, as frases da
  lista e do detalhe, o caso de "Nenhum médico registrado", a linha única sem sinal, os cabeçalhos, os grupos de linhas, o detalhe
  pedido só para quem tem mais de um sinal e dois de cada vez, os cartões do celular; e a dica do mapa e do gráfico);
  `backend/tests/ui_detector.py` (ABELARDO LUZ/SC, real, com quatro sinais de dois níveis: as linhas, os nomes do filtro, os
  níveis, os critérios e as frases das respostas reais da lista e do detalhe, a linha da mesma queda e o nome e o último registro
  uma vez; a dica do ponto do mapa, com e sem o filtro "Sinal", e a da bolha). Mudam de propósito, pela estrutura nova: em
  `ui_detector.py`, a primeira linha conferida é a de cima do território; com o filtro "Elevado", a linha de cima de cada
  território diz "Elevado", e as outras, "Elevado" ou "Moderado" (antes, todo nível à vista era "Elevado"); "o padrão já
  calculado vem da memória da tela" conta só os pedidos da lista; os detalhes são lidos das respostas pedidas pela tela, ao abrir
  a linha ou antes; o cartão do celular tem o nome e o último registro no alto. Em `ui_simulador.py`, o detalhe de MANAUS é
  esperado pelo pedido dele, e o de ABELARDO LUZ (que a lista já pode ter pedido) pela tela.

### 2026-11-18 · AJ-03: as fichas metodológicas em PDF; "Como foi calculado", "Como os métodos se saíram no passado" e a linha de versões saem da tela
- **Classificação (regra 1):** AJ-03 do comando de ajustes pré-publicação do responsável (18/11/2026, versão 6). Decorre do
  pedido e não contraria a SPEC nem uma divergência aprovada: nenhum resultado e nenhuma funcionalidade saem da página — só a
  informação de método e técnica, que vai para as fichas —, e os números de calibração continuam nas exportações. A Proposta V3
  descrevia "Como os métodos se saíram no passado" no modo avançado (C.8) e o "Ver explicação completa" dos "Entenda" (A.4); o
  comando do responsável, que aprovou a V3, troca essas seções pela ficha e pela exportação, e a explicação inteira continua em
  "Ver explicação completa". **Mudança prevista.** O backend não mudou. Nada vai ao provedor de IA.
- **Antes:**
  - **Detector:** "Ver explicação completa", no "Entenda" da ferramenta, abria **"Como foi calculado"** (`detector-metodo`: as
    notas, os três níveis, a régua da data por porte, a régua dos estados e o monitoramento) e a linha das versões; os "Entenda"
    dos cabeçalhos "Alerta" e "Por quê" vinham do motor e explicavam o método (porte, patamar, percentil e "1 em cada N"); o alto
    do detalhe e o histórico de sinais mostravam o nível sem o nome do sinal;
  - **Simulador:** "Ver explicação completa" (da ferramenta, depois de um cálculo, e dos "Entenda" da forma de projetar e da
    faixa) abria **"Como os métodos se saíram no passado"** (`simulador-validacao`: a escolha de cada nível, as faixas por porte e
    prazo e o erro de cada método), nos dois modos, e a tela tinha a linha das versões (`simulador-versoes`: o método, a base, a
    versão da base, a janela e o último registro).
- **Agora:**
  - **Duas fichas metodológicas em PDF**, independentes, para não especialistas e com a precisão técnica: a **Ficha A —
    Detector de Sinais Territoriais** e a **Ficha B — Simulador de Cenários Territoriais** (fontes em `Docs/fichas/`, HTML com
    `ficha.css`; PDFs em `frontend/public/fichas/`, gerados por `scripts/gerar_fichas.py` com o Chromium do Playwright, sem
    dependência nova). Os PDFs têm título, idioma pt-BR, sumário navegável, texto selecionável, marcação de acessibilidade (PDF com
    tags), os destinos nomeados das seções e a impressão digital SHA-256 da fonte e da folha de estilo. Os números são os da
    documentação e os que `scripts/calibrar_detector.py` (com a opção nova `--regua-da-data`) e `scripts/calibrar_simulador.py`
    reproduzem com a base versionada, sempre com a versão da base, a do método e a data de referência. Usam "forma de projetar"
    e "limite fixo"; "por convenção" só explica o valor do campo `criterio` das exportações. São documentos de leitura: não
    alteram nem substituem as fichas de método de `backend/definicoes.py`.
  - **Na tela, um link visível "Ficha metodológica (PDF)"** nas duas ferramentas (`detector-ficha`, `simulador-ficha`), que abre a
    ficha numa nova aba, com a base da página (`ADT_BASE_DA_PAGINA`); os PDFs saem com os arquivos estáticos da interface.
  - **"Ver explicação completa"** do "Entenda" da ferramenta (nas duas) e dos "Entenda" da forma de projetar e da faixa
    (Simulador) é um link para a seção certa da ficha (`#nameddest=<seção>`), numa nova aba.
  - **Detector:** sem "Como foi calculado" e sem a linha das versões. A régua da data, a régua dos estados, o monitoramento, os
    níveis, as notas e as versões continuam em "Exportar o método (JSON)", como antes, com os números do motor. Os cabeçalhos
    **Sinal, Alerta, Por quê e Último registro** têm "Entenda" escritos pela página, com os nomes da base, que explicam só o campo
    (o do último registro cita o território e a data da primeira linha à vista e diz que o número, sozinho, não explica o alerta);
    o "Ver explicação completa" deles leva à seção da ficha. Junto da lista, as **ressalvas de leitura**: "raro" quer dizer
    incomum nesta base, não comprovadamente pior, e o que o nível não é; a distância só como contexto (quando a base tem o sinal
    11); o estado como unidade, com régua própria; e os conjuntos, sem nível (os dois últimos, quando há). O alto do detalhe e o
    histórico de sinais nomeiam o sinal do alerta.
  - **Simulador:** sem "Como os métodos se saíram no passado" e sem a linha das versões, nos dois modos. **"Exportar a avaliação
    dos métodos (JSON)"** (`simulador-exportar-avaliacao`, no alto, desligado até haver um cálculo) leva a retroprojeção da base
    em uso tal como o motor a manda (a escolha de cada nível, com os candidatos, as faixas por porte e prazo e a tabela dos erros),
    com as versões do método e da base, o último registro, a janela, as notas e as limitações, e diz que é a avaliação dos métodos
    no histórico da base, e não uma análise do território escolhido. No modo avançado, a linha **"Janela deste cálculo: de … a …
    (a janela padrão). Cada cenário parte do último registro usável do território nessa janela."** fica no lugar da janela que
    estava na linha das versões. As ressalvas de interpretação do Simulador já estavam na tela (o cenário hipotético, a contagem,
    os avisos e a faixa) e não foram repetidas.
- **Permanece:** todos os resultados e funcionalidades das duas ferramentas; "Exportar o método (JSON)" e "Exportar a lista
  (CSV)" do Detector e as exportações do Simulador, com os mesmos campos (a avaliação dos métodos é uma exportação nova); os
  "Entenda" dos sinais e os sete campos da explicação completa, do motor; a Área de Análise (o "Ver explicação completa" dela não
  muda); a resposta e os números do motor; o último registro da base, no aviso do alto da página.
- **Motivo:** AJ-03 do comando: a informação de método e técnica sai da tela e vai para as fichas em PDF, sem que nada essencial
  à interpretação de um resultado fique só no PDF.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md`, `Docs/SIMULADOR_DE_CENARIOS.md`, `Docs/PAINEL_INTEGRADO_INTERFACE.md`,
  `README.md`, a nota de 18/11/2026 em `Docs/DETECTOR_E_SIMULADOR_V3.md` e o mapa do `AGENTS.md` (`scripts/gerar_fichas.py`).
  Testes no mesmo commit: `backend/tests/test_fichas_metodologicas.py` (novo: os dois PDFs válidos, com título, idioma, tags,
  sumário, texto selecionável e os destinos de todas as seções, inclusive as que a página abre, e a correspondência com a fonte e
  o estilo atuais; o vocabulário das fontes); `frontend/tests/fichas.test.mjs` (novo: os endereços na base da página, com a
  seção, os PDFs nos arquivos estáticos e os links numa nova aba); `frontend/tests/detector.test.mjs` (a régua, o monitoramento e
  as versões na exportação do método, com os números do motor; a tela sem "Como foi calculado"; os "Entenda" da página e as
  ressalvas; o nome do sinal no detalhe e no histórico; o link do "Entenda"); `frontend/tests/simulador.test.mjs` (a avaliação
  exportada com a retroprojeção do motor, a janela do cálculo, a ficha e a tela sem a validação e as versões);
  `backend/tests/ui_detector.py`, `ui_simulador.py`, `ui_planilha_de_teste.py` e `ui_hospedagem.py` (os PDFs servidos com a
  interface, em `/` e em `/Teste-Agente/`; o "Ver explicação completa" na seção certa; as exportações campo a campo com a
  resposta do motor). **Teste apagado e onde fica a cobertura:** o teste Node "a régua da data em palavras" conferia as frases da
  tabela de "Como foi calculado", que saiu da tela; a régua continua conferida com o motor, território a território, em
  `backend/tests/test_detector.py`, e na exportação, em `frontend/tests/detector.test.mjs` (teste do AJ-03) e em
  `backend/tests/ui_detector.py` (passo 7: as faixas vizinhas, "sem comparações suficientes" e o corte de 100%). Mudam de
  propósito: os passos de `ui_detector.py` e `ui_simulador.py` que abriam "Como foi calculado", "Como os métodos se saíram no
  passado" e a linha das versões passam a conferir a ficha e as exportações com os mesmos números; em `ui_planilha_de_teste.py`,
  as paradas desses painéis dão lugar às dos quatro "Entenda" da lista (de 47 para 49 paradas). `scripts/capturar_telas.py` deixa
  de abrir os painéis que saíram (a captura 24 passa a ser "24-simulador-estado-sem-faixa").

### 2026-11-18 · AJ-05: os termos na tela do Detector e do Simulador — "limite fixo" no lugar de "por convenção" e "forma" no lugar de "jeito"
- **Classificação (regra 1):** AJ-05 do comando de ajustes pré-publicação do responsável (18/11/2026, versão 6). A troca de "jeito"
  por "forma" decorre do pedido e não contraria a SPEC nem uma divergência aprovada: **mudança prevista**. A retirada de "por
  convenção" da tela **falhou no teste de compatibilidade**: contrariava a divergência aprovada D-A como o responsável a estendeu
  em 13/11/2026 ("alerta" para os três níveis, **sempre com o tipo de critério**; Proposta V3, seção B.1: "O tipo de critério
  sempre aparece"). Consulta ao responsável em 18/11/2026, antes de implementar essa parte, com três opções (como pedido no
  comando; "limite fixo" no lugar do termo; ou manter). **Decisão do responsável: trocar por "limite fixo"** — a tela diz
  "limite fixo" ou "comparado com a base", e o tipo de critério continua sempre à vista: a D-A não muda. Decisão complementar do
  mesmo dia: as fichas metodológicas também dizem "limite fixo", e "por convenção" só aparece nelas para explicar o campo das
  exportações. No backend, mudaram só palavras dos textos que a tela mostra; nenhum número, campo, critério ou regra. Nada vai ao
  provedor de IA. A SPEC e a base não foram editadas.
- **Antes:**
  - **Detector:** abaixo do nível, na lista e no detalhe, "por convenção" (o valor do campo `criterio` do motor) ou "comparado com
    a base"; em "Ajustar critérios", os tipos "por convenção", "por convenção (exploratório)" e, no sinal 7, "por convenção e
    comparado com a base"; nos textos do motor, "Por convenção, pelo número de médicos no último registro: …", "Por convenção: o
    limite é o mesmo para todos os territórios…", "Moderado, por convenção: os 2 últimos registros…", "Os limites são uma
    convenção…" e, no "Entenda" do Alerta, "“por convenção”, um limite igual para todos";
  - **Simulador:** "Jeito de projetar: … (escolhido pela base)", "Continuar como vinha (o jeito escolhido pela base)", "outros
    jeitos de projetar", "Dinâmica: segue o jeito escolhido pela base", "Este cenário usa um jeito de projetar escolhido no modo
    avançado…" e, no painel "Poucos médicos, no cenário", "Os limites são os do Detector, por convenção"; nos textos do motor,
    "Usamos este jeito porque…", "Este jeito foi escolhido por você…", "nenhum jeito de projetar errou menos…", "A faixa de 8 em
    cada 10 só existe para o jeito de projetar e a janela…", "Com outro jeito ou outra janela…" e as notas; no perfil da base,
    "o jeito de projetar que a base escolheu" e "Escolher o jeito de projetar do Simulador…".
- **Agora:**
  - **Detector:** o tipo de critério na tela é **"limite fixo"** (um limite igual para todos os territórios) ou "comparado com a
    base" (`detectorModel.rotuloDoCriterio`), na lista, no detalhe e em "Ajustar critérios" ("limite fixo", "limite fixo
    (exploratório)" e, no sinal 7, "limite fixo no moderado; comparado com a base no elevado e no crítico", porque o moderado dele
    não vem de comparação). O motor escreve "Limite fixo, pelo número de …", "Limite fixo: o mesmo para todos os territórios, e
    não uma comparação com a base.", "Limite fixo, pelas quedas seguidas…", "Moderado, por limite fixo e exploratório…", "Limite
    fixo e exploratório: a classe se repete há N anos.", "Moderado, por limite fixo: os 2 últimos registros…", "Os limites são
    fixos, iguais para todos…" e, no "Entenda" do Alerta, "“limite fixo”, o mesmo limite para todos os territórios";
  - **Simulador:** "**forma**", no feminino: "Forma de projetar: … (escolhida pela base)", "Continuar como vinha (a forma
    escolhida pela base)", "outras formas de projetar", "Dinâmica: segue a forma escolhida pela base", "Este cenário usa uma
    forma de projetar escolhida no modo avançado (…), e não a que a base escolheu." e, no painel do cenário, "Os limites são os
    limites fixos do Detector". O motor escreve "Usamos esta forma porque, nesta base, ela errou menos… quando refeita no
    passado.", "Esta forma foi escolhida por você: a que a base escolheu é a …", "nenhuma forma de projetar errou menos… quando
    conferida com o passado", "A faixa de 8 em cada 10 só existe para a forma de projetar e a janela… Com outra forma ou outra
    janela, não há faixa.", "a forma escolhida para os municípios" e as notas com "forma"; o perfil da base, "a forma de projetar
    que a base escolheu" e "Escolher a forma de projetar do Simulador…".
- **Permanece:** o campo `criterio` da resposta (no alerta, em cada sinal com nível e em `criterio_do_nivel`), com "por convenção"
  ou "comparado com a base"; a coluna "Tipo de critério" de "Exportar a lista (CSV)"; as notas da resposta do Detector, que vão em
  "Exportar o método (JSON)" e dizem os dois valores do campo; o campo `entenda.jeito` da resposta do Simulador e os
  identificadores `simulador-entenda-jeito` e `simulador-frase-do-jeito`; os números, os níveis, os critérios, a régua, a escolha
  da forma de projetar, as faixas e os avisos (com os mesmos códigos).
- **Motivo:** AJ-05 do comando de ajustes pré-publicação (18/11/2026) e a decisão do responsável, no mesmo dia, de trocar "por
  convenção" por "limite fixo" na tela e nas fichas.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` (o tipo de critério e a tabela dos 12 sinais),
  `Docs/SIMULADOR_DE_CENARIOS.md`, `Docs/PERFIL_DA_BASE_DETECTOR_SIMULADOR.md`, `Docs/PAINEL_INTEGRADO_INTERFACE.md` e
  `README.md`; `scripts/calibrar_simulador.py` (os títulos das tabelas). Testes: pytest novo
  `backend/tests/test_ajustes_pre_publicacao.py` (numa base sintética com os sinais de limite fixo com nível: os textos que a tela
  mostra dizem "limite fixo" e nunca "convenção" nem "jeito"; o campo `criterio` e as notas exportadas continuam com "por
  convenção"; o Simulador e o perfil dizem "forma de projetar", e o campo `entenda.jeito` continua); Node `detector.test.mjs` (o
  nome da tela do critério, os tipos de "Ajustar critérios" e, pela árvore de sintaxe, nenhum texto do Detector com "convenção"
  além da chave do valor do motor, nem com "jeito") e `simulador.test.mjs` (o mesmo nos textos do Simulador); navegador
  `ui_detector.py` (o critério da lista e do detalhe pelo nome da tela, com o campo do motor intacto; os sete campos do sinal 1–2
  com "Limite fixo"; nada de "convenção" nem "jeito" à vista, também em "Ajustar critérios") e `ui_simulador.py` (o motivo da faixa
  da persistência, escrito pelo motor, com "forma"; nada de "jeito" nem "convenção" à vista). **Valores que mudaram de propósito
  nos testes:** os textos acima em `test_simulador.py`, `test_ferramentas_qualquer_base.py`, `simulador.test.mjs`,
  `detector.test.mjs` (`textoDoAlerta` devolve "limite fixo"), `ui_simulador.py`, `ui_detector.py` e `ui_planilha_ficticia.py`.
  Nenhum teste foi afrouxado.

### 2026-11-18 · AJ-01: o botão de abrir e fechar da Seleção de Territórios, com fundo colorido e a seta para baixo (fechado) ou para cima (aberto)
- **Classificação (regra 1):** AJ-01 do comando de ajustes pré-publicação do responsável (18/11/2026, versão 6). Decorre do pedido
  (escopo) e não contraria a SPEC nem uma divergência aprovada (compatibilidade): muda a aparência do controle de abrir e fechar e
  o texto de ajuda; a mecânica da seleção e da expansão, os atributos de acessibilidade e os identificadores continuam. Nenhum
  nível é somado a outro (RQ-DAD-30). Nada vai ao provedor de IA. A SPEC e a base não foram editadas.
- **Antes:** nos três níveis da árvore que se abrem (na base do Brasil, o Brasil, as regiões e os estados; também na linha de um
  estado achado pela busca), o controle era um botão transparente de 32 px (40 px em tela estreita e no toque), com uma seta de 16
  px para a direita que girava para baixo quando o nível estava aberto. A seta não parecia clicável: a pessoa marcava a região sem
  perceber que podia abri-la. A orientação dizia "A seta abre a lista; a caixa marca …".
- **Agora:** o controle tem **cara de botão**: fundo na cor de destaque (`--cor-destaque`), cantos arredondados, 34 px (40 px até
  699 px de largura e no toque) e a **seta vertical**, de 20 px, **para baixo com o nível fechado e para cima com ele aberto**
  (`data-seta`, "baixo" ou "cima"). A seta usa a cor sobre o destaque (`--cor-sobre-tinta`): branca no claro e escura no escuro,
  onde o botão fica num tom claro. Sob o mouse, o fundo passa a `--cor-destaque-realce`; o foco tem o contorno de todos os botões.
  Contraste (WCAG 2.2, critério 1.4.11, que pede 3:1): no claro, o botão fica a 4,0:1 ou mais do fundo das linhas, e a seta, a
  4,3:1 do botão; no escuro, 6,5:1 e 8,0:1. A orientação diz "O botão com a seta abre e fecha a lista; a caixa marca …".
- **Permanece:** abrir nunca marca, marcar não abre e fechar não muda a seleção; `aria-expanded`, `aria-controls` e o nome
  ("Abrir …", "Fechar …", "Ver os … municípios do …", "Fechar a lista …"); Enter e Espaço; os identificadores `analise-raiz-ver`,
  `analise-regiao-ver`, `analise-grupo-ver` e `analise-busca-grupo-ver`; em tela estreita, a seta continua na linha da caixa; a
  caixa, "Só o estado" e "Só os estados".
- **Motivo:** AJ-01 do comando de ajustes pré-publicação (18/11/2026), para a versão usada na publicação do artigo: a seta não
  era reconhecida como a ação de abrir.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a árvore e o botão) e `README.md`. Testes: Node
  `frontend/tests/modoEscuro.test.mjs` (teste novo: o contraste do botão com o fundo das linhas e da seta com o botão, pelas
  variáveis dos dois esquemas; a seta para baixo e para cima na tela; os identificadores); navegador `backend/tests/ui_area_de_analise.py`
  (passo novo: o botão nos três níveis e na busca, com as cores lidas das variáveis, cantos arredondados e 32 px ou mais; Enter e
  Espaço alternando `aria-expanded` e a seta; abrir e fechar sem marcar nada nem pedir nada ao motor). O roteiro
  `ui_responsivo.py` continua conferindo os 40 px no celular, e `ui_modo_escuro.py`, a seta legível no escuro. Valor que mudou de
  propósito: em `backend/tests/ui_planilha_ficticia.py`, a orientação da árvore ("O botão com a seta abre e fecha a lista; …").

### 2026-11-15 · Revisão final do comando V23: as ferramentas com as coordenadas da camada oficial, o motivo na frase de todo sinal sem avaliação, a posição da distância em palavras simples, a cautela simples do cenário e as siglas dos estados sem sobreposição
- **Classificação (regra 1):** itens 1 e 3 a 7 do comando do responsável de 15/11/2026 ("Revisão final da etapa 7"). Decorrem do
  pedido (escopo) e não contrariam a SPEC nem uma divergência aprovada (compatibilidade): a camada geográfica complementar é a
  forma governada de ler as coordenadas da base do Brasil (SPEC, Adendo REF-20261022: "com a camada geográfica complementar no
  mesmo referencial"; README, "Política dos dados do Brasil", itens 5 a 10), e o item 1 só estende essa leitura ao Detector e ao
  Simulador, por decisão expressa do responsável — a opção (a) da consulta feita no relatório final, no lugar de corrigir o CSV.
  **A base não foi alterada**: `Dados_Municipios_Brasil.csv`, o manifesto e a camada são os mesmos. Os níveis, a régua, os
  critérios padrão e os códigos dos avisos não mudaram. Os endereços das rotas e os campos que as respostas já traziam não
  mudaram (há campos novos). Nada vai ao provedor de IA. A SPEC não foi editada.
- **Antes:**
  - **(1) coordenadas:** o Detector e o Simulador liam as coordenadas direto da fonte municipal. Em seis municípios (Ananás/TO,
    Águas de Lindóia/SP, Pescaria Brava/SC, Balneário Rincão/SC, Campestre da Serra/RS e Jaraguari/MS), a fonte traz a latitude ou
    a longitude sem a vírgula decimal, fora do intervalo válido: eles ficavam sem ponto no mapa do Detector (5.564 pontos), com a
    frase "Fora do mapa: …", sem distância no sinal 11, e não podiam ser o município mais próximo de ninguém. As análises já
    usavam, para eles, a sede municipal da camada oficial do IBGE;
  - **(3) frases sem o motivo:** vários sinais sem avaliação diziam só o estado — "Não calculável", "Sem referência", "Não se
    aplica", "Oscilação não calculável", "Sem registro para comparar", "Patamar em zero", "Sem a série anual para avaliar", "Sem
    coordenada válida", "… · comparação não habilitada" — ou só o número, sem dizer por que ele não era avaliado (os sinais 8 a
    10 só descritivos); e o sinal que a base não sustenta trazia "Indisponível nesta base" em `situacao`. O motivo ficava na
    explicação completa;
  - **(5) sinal 11:** "… o município mais próximo com pelo menos 100% da taxa do Brasil (2,36 médicos por 1.000 habitantes). Mais
    longe que 40% dos municípios abaixo desse critério";
  - **(6) cautela de quem mantém o último valor:** "Cautela: a data final fica a mais da metade do tempo de referência (2 anos à
    frente; a referência são 3 anos, porque manter o último valor não usa a história).";
  - **(4) siglas no mapa:** no mapa do Brasil inteiro, a sigla de Goiás e a do Distrito Federal ficavam uma sobre a outra, e as
    siglas que cobririam outra pela largura estimada (Rio Grande do Norte, Pernambuco e Alagoas) não apareciam;
  - **(7) exemplo no envio:** o campo "Quem são os trabalhadores contados?" trazia o exemplo "Por exemplo: médicos".
- **Agora:**
  - **(1)** as duas ferramentas leem as coordenadas **como as análises** (`series_brasil._montar`, com `geo_complement.overlay`):
    nos seis municípios, vale a sede municipal da camada oficial (`dados/brasil/complemento_coordenadas.json`), nas 22 datas, só
    onde o ponto original é inválido e só na versão da fonte a que a camada se refere. No Detector:
    - o mapa tem **os 5.570 pontos**, ninguém fica de fora, e a legenda diz quais pontos à vista vieram da camada
      (`detector-mapa-coordenadas-oficiais`);
    - o **sinal 11** desses municípios usa a coordenada da camada. Em jun/2024: Ananás fica a 30,9 km de Luzinópolis (TO), e
      Balneário Rincão, a 15,3 km de Içara (SC); os outros quatro estão acima do critério e passam a ser o município mais
      próximo de três vizinhos (Monte Sião/MG, Imaruí/SC e Bandeirantes/MS). A explicação completa diz quando o ponto do
      território ou da referência veio da camada;
    - com isso, mudam os números do contexto: em jun/2024, 3.568 municípios com distância (antes, 3.566) e percentil 90 de 112,1
      km (antes, 112,2); em jun/2021, 3.900 (antes, 3.895). A posição da distância dos demais municípios pode mudar na casa
      decimal (Manaus, em jun/2021: 99,013; antes, 99,012). Nenhum nível de alerta muda: o sinal 11 é só contexto;
    - a resposta traz o campo novo `complemento_geografico` (o estado, a identidade e a proveniência da camada, e
      `territorios_complementados`), na lista e no detalhe; `null` numa planilha, que nunca recebe a camada. Com outra versão da
      fonte municipal, a camada não é aplicada (`estado: incompativel`), e vale o comportamento de antes.
    O Simulador não usa coordenadas nos cálculos de hoje; ele lê a mesma base das ferramentas, já com a camada;
  - **(3)** sempre que um sinal não é avaliado, não é calculável ou está indisponível, **a frase diz o motivo**, em todas as
    bases (`detector._na_frase`): "Sem a série anual para avaliar: faltam registros de junho para comparar"; "Oscilação não
    calculável: média abaixo de 6 médicos na janela"; "Sem registro para comparar: falta o registro desta data"; "… com
    descontinuidade de registro (pico que volta)"; "Não calculável: o patamar anterior é zero"; "Sem registro em jan/2016";
    "Não calculável: sem população válida na data (o denominador não é estimado)"; "Índice 314,3 ante a referência em jun/2021 ·
    variação não calculável: sem taxa válida do território ou da referência no início ou no fim da janela"; "Sem referência: a
    UF deste município não tem outros municípios"; "−0,2% de médicos por habitante em 2 anos · só descritivo: menos de 20
    médicos no início da janela"; "… · comparação não habilitada: " com o motivo da população; "Não se aplica ao estado como
    unidade: ele não tem um ponto único"; "Sem coordenada válida em jun/2024: a distância não pode ser medida"; "Não calculável:
    sem a taxa do Brasil na data"; e "Indisponível nesta base: a base não tem população nem grupo de cima" (em `situacao`; a
    tela continua com o rótulo e os motivos por extenso ao lado);
  - **(5)** a frase do sinal 11 diz "… o município mais próximo **com taxa igual ou maior que a do Brasil** (2,36 médicos por
    1.000 habitantes). **De cada 100 municípios abaixo desse critério, 40 ficam mais perto de um município assim**". Com outro
    critério, continua "com pelo menos 70% da taxa do Brasil". Nas pontas, "menos de 1 fica" e "mais de 99 ficam"; o exemplo do
    "Entenda" acompanha;
  - **(6)** quando o cenário mantém o último valor: "**Cautela: quanto mais longe a data final, mais incerto o cenário (aqui, 2
    anos à frente).**"; mais longe, "Extrapolação: a data final fica longe do último registro, e o cenário é muito incerto (aqui,
    4 anos à frente)." e "Extrapolação extrema: … incerto demais para ser lido como um número (aqui, 7 anos à frente).". Os
    níveis e os códigos (`HORIZONTE_CAUTELA` e os demais) são os mesmos, e os outros métodos continuam com o texto de antes;
  - **(4)** os nomes dos grupos de cima (as siglas dos estados) **não se sobrepõem**: o grupo com mais pontos fica no centro
    dele, e o nome que cobriria outro se afasta para o lugar livre mais perto (`mapaModel.afastarNomesDosGrupos`,
    `data-deslocado`). No mapa do Brasil inteiro, as 27 siglas aparecem; a do Distrito Federal fica ao lado da de Goiás;
  - **(7)** o exemplo do campo dos trabalhadores passa a "Por exemplo: enfermeiros". A varredura com a planilha de teste (47
    paradas no Detector e no Simulador) não achou outro "junho" nem "médicos": onde a base do Brasil diz "Taxas de junho a
    junho", "Dos médicos acrescentados" e "Com 22 médicos no último registro", a planilha diz "Taxas de julho a julho", "Dos
    enfermeiros acrescentados" e "Com 22 enfermeiros no último registro".
- **Permanece:** o arquivo da base e a versão dela; os níveis, a régua, a calibração (o estudo refeito só muda a tabela do sinal
  11) e os critérios padrão; os textos dos sinais avaliados; a frase "Fora do mapa: …" para quem uma base traz sem coordenada
  válida (uma planilha, ou a base do Brasil sem a camada); as coordenadas dos oito municípios que mudam entre datas, cada data com
  a sua; os avisos de horizonte dos outros métodos; o mapa da área de análise.
- **Motivo:** decisões do responsável na revisão final da etapa 7 do comando V23 (15/11/2026): o mapa com os 5.570 pontos sem
  mexer na base, frases que digam por que um sinal não foi avaliado, e textos mais simples.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` (as notas dos sinais, o mapa, a rota, a calibração do sinal 11, as
  limitações e os testes), `Docs/SIMULADOR_DE_CENARIOS.md` (os avisos de horizonte), `Docs/PERFIL_DA_BASE_DETECTOR_SIMULADOR.md`
  (seção 7) e `README.md`. Testes novos: pytest `test_real_coordenadas_das_ferramentas_pela_camada_oficial` (job `dados-reais`:
  os seis municípios nas 22 datas, a fonte intacta, os 5.570 pontos, a distância de Ananás e de Balneário Rincão refeita por fora
  e os três vizinhos) e, em `test_geo_complement.py`, `test_detector_and_simulator_read_coordinates_through_the_layer` (a base das
  ferramentas com a camada ausente, válida e de outra versão da fonte, num repositório sintético); Node, em `mapa.test.mjs` (os nomes dos grupos afastados), `detector.test.mjs` (a nota das coordenadas
  oficiais) e `paginaUnica.test.mjs` (o exemplo do envio); navegador, o roteiro novo `backend/tests/ui_planilha_de_teste.py`
  (suíte `bloco1`: a varredura dos nomes), o passo novo de `ui_detector_mapa.py` (o Brasil inteiro: 5.570 pontos, a nota das
  seis coordenadas e as 27 siglas sem sobreposição) e, em `ui_planilha_ficticia.py`, o mapa com a comuna sem coordenada fora
  dele — a conferência de "Fora do mapa" que `ui_detector.py` fazia com a base do Brasil passou para lá. **Valores que mudaram de
  propósito:** em `test_detector.py`, as frases do sinal 11 (Rio Rufino, Manaus e o cenário sintético), os 5.570 pontos e a
  lista vazia de `sem_coordenada` (antes, 5.564 e os seis), 3.568 e 3.900 municípios com distância (antes, 3.566 e 3.895), a
  contagem dos estados do contexto (saíram os 2 "sem_coordenada") e a posição de Manaus (99,0128; antes, 99,012); em
  `test_simulador.py` e `test_ferramentas_qualquer_base.py`, o texto da cautela de quem mantém o último valor, "Não se aplica à
  zona como unidade: ela não tem um ponto único" e "Indisponível nesta base: …" com o motivo; em `ui_detector.py`, o mapa de
  Santa Catarina com 295 pontos e a nota das coordenadas oficiais (antes, 293 pontos e "Fora do mapa: 2 municípios"); em
  `ui_detector_mapa.py`, 295 pontos em Santa Catarina (antes, 293). Nenhuma conferência foi afrouxada.

### 2026-11-15 · Etapa 7 do comando V23, rodada 3: o mapa do Detector de Sinais com as divisas da malha municipal do IBGE, desenhado na largura da tela
- **Classificação (regra 1):** item 8 do comando do responsável de 15/11/2026 ("Mapa com divisas, na base do Brasil") e a parte
  do item 14 que faltava (o mapa do Detector no celular). Decorre do pedido (escopo) e não contraria a SPEC nem uma divergência
  aprovada (compatibilidade): a representação cartográfica admite polígonos (RQ-REP-07), a malha serve só ao desenho (nenhum
  valor é calculado com ela) e é um dado oficial público, versionado com a fonte, a data e o SHA-256, por pedido explícito do
  responsável (regra 2). O arquivo fica na interface (`frontend/public/malha/`): o contêiner do motor, as rotas, o Docker e o
  build não mudaram. A base do Brasil não foi alterada. Nada vai ao provedor de IA.
- **Antes:** o mapa do Detector mostrava só os pontos dos municípios, pintados pelo nível, e dizia "A base não tem as divisas:
  a sigla situa os pontos de cada estado". O desenho tinha 760 px de largura e encolhia para caber no celular (com as letras).
- **Agora:** na base do Brasil, o mapa do Detector tem **as divisas da malha municipal do IBGE** (qualidade mínima, 5.570
  municípios; consultada em 15/11/2026; SHA-256 `b509836495fa76a9…`):
  - as divisas dos **estados** ficam sempre à vista;
  - as dos **municípios** aparecem ao aproximar o mapa num estado ("Aproximar o mapa em", com os estados dos territórios à vista;
    o mapa enquadra o estado inteiro) ou quando os territórios à vista são de um estado só;
  - **correção do mesmo dia, vista nas capturas do fim da etapa 7:** no mapa aproximado, os municípios vizinhos que aparecem na
    faixa ao lado do estado tinham o ponto, mas não a área com a cor do nível nem as divisas dos estados (o desenho cortava
    pelo retângulo do estado, e o mapa mostra um pouco além dele, porque o retângulo não tem a proporção do mapa). Agora nada é
    cortado antes do desenho: toda área com nível e toda divisa de estado que aparecem no mapa são desenhadas;
  - a **área** de cada município à vista com nível leva a cor do nível, por baixo do ponto dele (também a dos municípios sem
    coordenada válida, que não têm ponto); quem não tem nível, e o que a malha tivesse a mais, fica sem cor;
  - a malha **só é pedida quando o mapa abre**, uma vez; enquanto carrega, o mapa mostra os pontos e diz "As divisas estão sendo
    carregadas."; se o arquivo não puder ser lido, segue só com os pontos e diz isso;
  - numa **planilha**, não há malha: o mapa segue sem divisas e diz "A base não tem as divisas", como antes;
  - o mapa é **desenhado na largura que tem na tela**: no celular, o texto mantém 12 px, e o mapa fica mais alto (380 px);
  - com uma planilha que tem a coluna de grupo, a legenda do mapa e o aviso do gráfico sem distância dizem que o grupo como
    unidade não tem ponto (antes, só na base do Brasil), porque o grupo agora entra como unidade.
- **Permanece:** os pontos, as cores, a legenda com as contagens, os conjuntos pelo contorno, a sigla junto aos pontos e a frase
  de quem fica fora do mapa (os 6 municípios sem coordenada válida continuam sem ponto: o item 4 do comando, sobre as
  coordenadas, aguarda a resposta do responsável); o mapa da área de análise e os mapas da Seleção de Territórios, que não
  mudaram; os níveis, a lista e os demais desenhos.
- **Motivo:** decisão do responsável na Pausa 2 do comando V23 (15/11/2026) e a Proposta V3 (seção B.3: "Mapa (cores dos níveis,
  com divisas)"): o produto não tinha a malha.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` (a visão Mapa, a seção nova "A malha das divisas", as limitações e os
  testes) e `README.md`; o arquivo `frontend/public/malha/municipios-ibge-qualidade-minima.json` e `fonte.json` (a fonte, a data, o
  tamanho e o SHA-256); Node `frontend/tests/malha.test.mjs` (novo: a leitura da malha, as divisas a desenhar, o pedido único, o
  arquivo versionado e a tela); pytest `backend/tests/test_detector.py`, no job `dados-reais` (cada município da base tem divisa,
  e a malha não tem geometria além deles); navegador `backend/tests/ui_detector.py` (as divisas dos estados, as dos municípios de
  Santa Catarina, as áreas com a cor do nível e o mapa no celular). Valor que mudou de propósito nos testes: em
  `ui_detector.py`, a legenda do mapa na base do Brasil deixa de dizer "A base não tem as divisas". Com a correção do mesmo dia:
  o roteiro novo `backend/tests/ui_detector_mapa.py`, registrado na suíte `base-versionada` (Santa Catarina e Roraima à vista:
  as divisas dos estados sem as dos municípios; "Aproximar o mapa em" enquadra o estado, com as divisas dos municípios e sem
  cortar as áreas com nível; um estado só à vista pela busca; a malha pedida uma vez só), e, em `malha.test.mjs`, o mapa
  aproximado em Santa Catarina com um município de Roraima à vista (as duas áreas com nível e as 1.669 divisas de estado vão ao
  desenho). No modelo, saíram o corte pelo retângulo (`caixasSeTocam`) e o retângulo de cada divisa de estado.

### 2026-11-15 · Etapa 7 do comando V23, rodada 2 (segunda parte): numa planilha, o grupo de cima entra como unidade no Detector e no Simulador
- **Classificação (regra 1):** o resto do item 7 do comando do responsável de 15/11/2026 ("Planilhas: o grupo de cima entra como
  unidade"). Decorre do pedido (escopo) e não contraria a SPEC nem uma divergência aprovada (compatibilidade): os níveis
  continuam sem se somar (RQ-DAD-30: o grupo inteiro e as unidades dele não entram juntos); a soma é rotulada como soma, e não
  como pessoas diferentes (RQ-REP-14); nas análises, o grupo de uma planilha já era a soma das unidades (decisão "Soma
  automática", de 06/11/2026, divergência aprovada de CAP-AGR-01). As rotas e os campos que as respostas já traziam não mudaram.
  Nada vai ao provedor de IA. A SPEC e a base não foram editadas.
- **Antes:** numa planilha, o grupo de cima não entrava nas ferramentas. O motor recusava `estados_unidade` ("Esta base não tem
  uma contagem própria da zona: a zona não entra como unidade. Use um conjunto com as áreas desse grupo."); a tela tirava o grupo
  da seleção levada às ferramentas, com um aviso, e, com "Só os condados" marcado, o Detector ficava sem seleção; a busca do
  Simulador não oferecia o grupo.
- **Agora:** numa planilha com a coluna de grupo, **o grupo de cima entra como unidade** no Detector de Sinais e no Simulador de
  Cenários:
  - a série do grupo é **a soma das unidades dele, nas datas em que todas têm registro** (como um conjunto com todas elas). Sem
    o registro de uma unidade numa data, o grupo fica sem valor nela (ausência de dado): uma soma sem uma das unidades pareceria
    uma queda que não houve. A contagem diz isso: "soma das contagens das áreas da zona, nas datas em que todas têm registro
    (não é o número de pessoas diferentes da zona)";
  - o território é `uf:<valor da coluna de grupo>`, com o nome do grupo e a palavra da base ("Norte (zona)", "Costa Ondina
    (condado)"); o pedido o leva em `estados_unidade`, e uma referência do Simulador, em `territorio: "uf:<valor>"`;
  - no Detector, o grupo tem a **régua própria dos grupos** (poucos territórios: os níveis mais graves costumam ficar "sem
    comparações suficientes", com os números), e os textos usam os nomes e a concordância da base ("A zona como unidade é
    comparada com a base das zonas", "Não se aplica à zona como unidade", "a das demais zonas (soma)");
  - no Simulador, a busca oferece o grupo nos territórios e nas referências ("Costa Ondina como condado (unidade)"), a retroprojeção
    dos grupos é própria, e acrescentar o grupo tira da seleção local as unidades dele (os motivos dizem "A zona desta área está
    na seleção como unidade: tire a zona para usar a área.");
  - o grupo inteiro e as unidades dele não entram juntos, com os nomes da base no motivo ("Áreas de Norte estão na seleção junto
    com a zona inteira (como unidade): a zona já está na análise e não é somada a elas (RQ-DAD-30).");
  - o perfil da base passa a dizer o que a régua e a retroprojeção sustentam "nas zonas como unidade" (na planilha fictícia dos
    roteiros, quatro linhas novas no "não dá para": os três níveis e a escolha do jeito de projetar nos condados como unidade);
  - a seleção levada às ferramentas deixa de tirar o grupo; só o nível acima dele (o papel `grupo_territorial_superior`) fica
    fora, com o aviso "Numa planilha, as ferramentas avaliam comunas, condados como unidade e os conjuntos: o nível acima dos
    condados fica fora.".
- **Permanece:** a base do Brasil (os estados pela contagem estadual, os mesmos textos e valores); as unidades e os conjuntos de
  uma planilha; **o todo da planilha**, que continua sendo a soma das unidades com registro em cada data, com o jeito escolhido
  para as unidades (a soma dos grupos não vira um nível para ele); a planilha sem a coluna de grupo (nada muda: `estados`
  continua vazio); um grupo que não existe continua recusado ("Zona sem registro na base: x."); os conjuntos de uma planilha
  continuam sendo de unidades.
- **Motivo:** decisão do responsável na Pausa 2 do comando V23 (15/11/2026): o grupo de cima entrava nas análises e ficava fora
  das ferramentas.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` ("Qualquer base", a rota e as limitações), `Docs/SIMULADOR_DE_CENARIOS.md`
  ("Qualquer base" e as limitações), `Docs/PERFIL_DA_BASE_DETECTOR_SIMULADOR.md` (seção 9) e `README.md`; pytest
  `backend/tests/test_ferramentas_qualquer_base.py` (teste novo: a série e a contagem do grupo, o Detector e o Simulador com a
  zona, a régua e o perfil das zonas, RQ-DAD-30, o grupo sem uma unidade numa data e o todo como antes); Node
  `frontend/tests/simulador.test.mjs` (a regra de acrescentar com uma planilha, o pedido e a tela); navegador
  `backend/tests/ui_planilha_ficticia.py` (o perfil com as linhas dos condados, a busca do Simulador com o condado, o pedido e o
  cenário dele). Valores que mudaram de propósito nos testes: em `test_ferramentas_qualquer_base.py`, `b.estados` da planilha com
  zonas (de vazio para as somas) e a recusa do grupo como unidade, que deu lugar ao teste novo; em `ui_planilha_ficticia.py`, as
  linhas "não dá para" do perfil (as três das comunas mais as quatro dos condados), os rótulos da busca ("comuna, condado ou a
  Solária"; "comuna ou condado") e o trecho que conferia que a busca nunca oferecia o grupo.

### 2026-11-15 · Correção do CI da rodada 2 da etapa 7: sem janela escolhida, a frase da janela do Simulador mostra a janela padrão, e não a do último cálculo (CI 43741096158)
- **Classificação (regra 1):** correção de uma falha do CI, dentro do item 6 do comando de 15/11/2026 (o "Voltar ao padrão" único).
  Decorre do pedido e não contraria a SPEC nem uma divergência aprovada. Só a tela muda: o pedido e os cálculos são os mesmos.
- **Antes:** no modo avançado, sem janela escolhida, os campos da janela (etapa 2) mostravam a janela do último cálculo, mesmo
  quando ele tinha sido feito com outra janela. Depois de um cálculo com os últimos 5 anos, "Voltar ao padrão" devolvia a janela
  ao padrão, mas a frase continuava dizendo "5 anos (desde jun/2019)", e o cálculo seguinte usava os 3 anos da janela padrão. O
  mesmo acontecia antes da rodada 2, com o atalho "Janela padrão (3 anos)"; nenhum teste conferia o campo depois dele.
- **Agora:** sem janela escolhida, a frase mostra **a janela padrão**, que é a do próximo cálculo: a do último cálculo só quando
  ele foi feito com a janela padrão; senão, a padrão lida das datas da base.
- **Permanece:** a janela escolhida pela pessoa, que continua à vista; o pedido ao motor; os resultados à vista (a linha das
  versões continua dizendo a janela com que cada cálculo foi feito); o modo simples.
- **Motivo:** o CI 43741096158 falhou em `backend/tests/ui_simulador.py` (job `ui-block1`): depois de "Voltar ao padrão", o roteiro
  esperava o início da janela em jun/2021 e encontrou jun/2019. O defeito era do produto, e o roteiro não mudou.
- **Documentação e testes:** `Docs/SIMULADOR_DE_CENARIOS.md` (a janela, na etapa 2) e `frontend/tests/simulador.test.mjs` (a regra da
  janela à vista); o passo do roteiro `backend/tests/ui_simulador.py` que falhou é o que cobre o comportamento.

### 2026-11-15 · Etapa 7 do comando V23, rodada 2: as premissas do Simulador em frases, a comparação pela razão e com a população crescendo, o "(Entenda)" geral, um "Voltar ao padrão" único e a recusa de projeção que indica o Simulador com qualquer base
- **Classificação (regra 1):** itens 5 e 6 do comando do responsável de 15/11/2026 (decisões da Pausa 2) e a parte do item 7
  que trata da conversa. Decorrem do pedido (escopo): a seção C.5 da Proposta V3 completa ("todas as premissas em frases com
  campos, inclusive “população crescendo x% ao ano” e a escolha entre diferença e razão"), o "(Entenda)" geral e um "Voltar ao
  padrão" único no Simulador, e a recusa de projeção que indica o Simulador. Compatibilidade: o Simulador continua sendo a
  exceção aprovada à exclusão de projeção da SPEC (AT-04), só nesta ferramenta, com cenários hipotéticos e condicionais e o
  texto fixo de cenário. A população crescendo x% ao ano é uma hipótese digitada pela pessoa, declarada na frase, na resposta e
  nas exportações, como a taxa informada por ela no método: o sistema não estima nem sugere população futura. O registro de
  11/11/2026 dizia, como limite daquela etapa, que "a comparação por taxa vale só com a população constante"; a seção C.5 da
  Proposta V3 (adotada pelo responsável em 13/11/2026) e o pedido de 15/11/2026 trazem a nova hipótese, que continua restrita ao
  Simulador. A conversa continua recusando previsões e não monta cenários; indicar a ferramenta é a alternativa distinta que a
  SPEC admite (RQ-GOV-11), já aprovada para a base do Brasil. Os endereços das rotas e os campos que as respostas já traziam não
  mudaram (há campos novos, opcionais no pedido). Nada vai ao provedor de IA. A SPEC e a base não foram editadas. Fica para a
  próxima rodada o resto do item 7: o grupo de cima de uma planilha como unidade.
- **Antes:**
  - **(5) premissas do modo avançado:** só a faixa estava em frase. A janela ("Janela histórica: de … até …"), o método ("Método
    da base do cenário"), a janela própria e a permanência ("Permanência (% ao ano)") eram campos com rótulo; a comparação era
    uma lista "Comparar por" com duas opções (a quantidade ou a taxa com a população constante). A frase de cada comparação
    destacava sempre a diferença, e a população era sempre a do último registro;
  - **(6) Simulador:** não havia "(Entenda)" no título, e a volta ao padrão estava em dois lugares, cada um para uma premissa: o
    atalho "Janela padrão (3 anos)", na etapa 2, e "Voltar ao jeito escolhido pela base", no aviso do modo simples;
  - **(7, conversa):** a recusa de projeção indicava o Simulador só com a base do Brasil.
- **Agora:**
  - **(5) as premissas ficam em frases, com os campos dentro delas**, como os critérios do Detector:
    - "Janela histórica: o crescimento é medido em [3 anos (desde jun/2021)] antes de [jun/2024], a origem do cenário." A lista do
      início diz quanto tempo antes da origem cada registro fica; a janela igual à que a base escolheu vale como o padrão;
    - "Jeito de projetar: [Continuar como vinha (o jeito escolhido pela base)], com [a janela geral]." (com a taxa da pessoa,
      "…, de [x]% ao ano (uma hipótese sua)"; com uma janela própria, "…, com [uma janela própria, desde jun/2019] até [jun/2024].");
    - "Dos médicos acrescentados, a cada ano permanecem [100]%.", em cada intervenção e no planejamento inverso (numa retirada,
      "Do efeito da retirada, a cada ano permanecem [100]%.");
    - "Comparar cada cenário com as referências por [diferença (em médicos) / razão (quantas vezes o valor da referência) /
      taxa por 1.000 habitantes]" e, na taxa, ", com a população [igual à do último registro (jun/2024) / crescendo] [x]% ao ano
      depois dele (uma hipótese sua).".
    **Pela razão**, a frase de cada comparação diz quantas vezes o valor da referência o território teria ("22 médicos, e a
    referência …, 50: 0,44 vezes o valor da referência (índice 44; 100 é a referência)"); a diferença, a razão e o índice de cada
    data são os mesmos nas duas formas. **Com a população crescendo**, a população de cada data é a do último registro × (1 +
    x/100) elevado aos anos passados desde ele (até o último registro, vale a dele), com a mesma taxa no território e na
    referência; x vai de −20 a 20 (um número negativo é uma população que diminui), e um valor informado como referência não
    muda. A frase termina com "Hipótese sua: população crescendo 2% ao ano depois de jun/2024, a mesma taxa no território e na
    referência.". Sem o número, a tela diz "Informe o crescimento da população: um número entre −20 e 20 (% ao ano)." e não pede
    nada ao motor. No pedido, `comparacao` aceita `forma` (`diferenca` ou `razao`) e `populacao_pct_ao_ano` (só com a métrica
    `taxa`); a resposta traz `comparacao.forma` e `comparacao.populacao_pct_ao_ano`, e cada comparação, `forma`. O cenário
    exportado leva `forma`, `populacao` e `populacao_pct`, quando não são o padrão;
  - **(6)** o título tem o **"(Entenda)" geral** (`simulador-entenda-ferramenta`), como no Detector: três frases simples e um
    exemplo com números ilustrativos; depois de um cálculo, "Ver explicação completa" abre "Como os métodos se saíram no
    passado". E há **um "Voltar ao padrão" só** (`simulador-voltar-ao-padrao`), sempre à vista nos dois modos: devolve de uma vez
    o jeito de projetar e a janela que a base escolheu (também a janela trazida do Detector), a faixa de 8 em cada 10, a
    permanência total e a comparação pela diferença, e fica desligado enquanto as premissas são as do padrão. O que testar, as
    datas, a meta, o território e as referências ficam. O atalho "Janela padrão (3 anos)" e o botão "Voltar ao jeito escolhido
    pela base" saíram; o aviso do modo simples diz que "Voltar ao padrão", no alto, desfaz a escolha;
  - **(7, conversa)** a recusa de projeção termina com "Para montar cenários hipotéticos, que não são previsão, há o Simulador
    de Cenários, na linha Ferramentas da área de análise: nele, você escolhe o método, as hipóteses e a data final." **também com
    uma planilha enviada**.
- **Permanece:** o modo simples (o pedido dele continua sem a janela geral, as referências, a permanência e a comparação); os
  métodos, a retroprojeção, as faixas e os valores de todos os cenários; o pedido sem `forma` e sem `populacao_pct_ao_ano`, que dá
  a mesma resposta de antes (com os dois campos novos, `diferenca` e `null`); os textos das comparações pela diferença e por taxa
  com a população constante; os atalhos "Últimos 5 anos" e "Série completa"; os identificadores dos campos
  (`simulador-janela-inicio`, `simulador-metodo`, `simulador-intervencao-permanencia` e os demais; `simulador-metrica` passa a
  valer `diferenca`, `razao` ou `taxa`); o CSV das comparações (as mesmas colunas; a coluna da hipótese de população diz a
  hipótese em uso); a conversa continua recusando previsões e projeções livres, sem nenhum número ou cenário.
- **Motivo:** decisões do responsável na Pausa 2 do comando V23 (15/11/2026): completar a seção C.5 da Proposta V3 e dar ao
  Simulador o "(Entenda)" geral e um "Voltar ao padrão" único, do mesmo jeito do Detector (seção A.4); e, com o Simulador
  valendo para qualquer base, a conversa passa a indicá-lo também com uma planilha.
- **Documentação e testes:** `Docs/SIMULADOR_DE_CENARIOS.md` ("Na tela", o modo avançado, "Referências e comparação", a rota, as
  exportações, as limitações e os testes), `Docs/DIALOGO_GOVERNADO.md` (a recusa de projeção) e `README.md`; pytest
  `backend/tests/test_simulador.py` (a comparação pela razão, com a referência em zero; a população crescendo e diminuindo; as
  recusas) e `test_dialogo.py` (a recusa com uma planilha); Node `frontend/tests/simulador.test.mjs` (o pedido, a leitura da
  resposta, o que falta para calcular, as premissas no padrão, o "Voltar ao padrão", a janela, o cenário exportado, o
  "(Entenda)" geral e as frases na tela); navegador `backend/tests/ui_simulador.py`. Valores que mudaram de propósito nos testes:
  o bloco `comparacao` da resposta (dois campos novos); `forma` em cada comparação lida pela tela; em `test_dialogo.py`, a recusa
  com uma planilha, que passa a ser igual à da base do Brasil; em `ui_simulador.py`, o valor de `simulador-metrica` ("quantidade"
  → "diferenca"), a volta à janela padrão (pelo "Voltar ao padrão") e a volta ao jeito escolhido pela base no modo simples
  (idem), com a ordem do passo 17b ajustada para isso.

### 2026-11-15 · Etapa 7 do comando V23, rodada 1: os motivos dos sinais não avaliados e indisponíveis, o nome dos trabalhadores da planilha, os gráficos no celular e o resultado que sai ao trocar de território (decisões da Pausa 2 e revisão das capturas 17 a 25)
- **Classificação (regra 1):** itens 9 a 15 do comando do responsável de 15/11/2026 (decisões da Pausa 2 e revisão das capturas
  17 a 25), mais a parte do item 7 que é só texto (sem população, a comparação por taxa no "não dá para") e o registro das
  decisões 1 a 3. Decorrem do pedido (escopo) e não contrariam a SPEC nem uma divergência aprovada (compatibilidade): o nível do
  alerta continua sendo a divergência aprovada D-A, e o Simulador, a exceção aprovada à exclusão de projeção (AT-04), só nesta
  ferramenta. Nenhuma regra, padrão ou dado mudou: os números do estudo de calibração, refeito, são os mesmos de 14/11/2026. Os
  endereços das rotas e os campos que as respostas já traziam não mudaram (há campos novos). Nada vai ao provedor de IA. A SPEC
  e a base não foram editadas. Ficam para as rodadas seguintes da etapa 7: as premissas em frases, o "(Entenda)" geral e o
  "Voltar ao padrão" único do Simulador, o grupo de cima como unidade nas planilhas, a recusa de projeção na conversa, o mapa
  com divisas (e o mapa do Detector no celular) e as coordenadas dos 6 municípios (item 4, em consulta ao responsável).
- **Antes:**
  - **(10) sinal 7 não avaliado:** a frase não dizia por quê ("No patamar ou acima dele (patamar de 7,25)", com "Não avaliado"
    ao lado);
  - **(11) sinal 11:** "A 3,2 km de MARATA (RS), em linha reta" não dizia o que era esse município;
  - **(12) perfil, sem grupo de cima:** "o Simulador usa o crescimento da base toda", e o cenário da mesma planilha mantinha o
    último valor (o que a retroprojeção escolheu);
  - **(13) motivos de "Indisponível nesta base":** cada sinal dizia só o primeiro motivo. No perfil, o sinal 10 faltava por não
    haver grupo de cima e o 11, por não haver coordenadas; no detalhe, os dois apareciam só como falta de população;
  - **(14) celular:** a série do território (Detector) e o gráfico do cenário (Simulador) eram desenhados com 640 e 760 px de
    largura e encolhidos para caber: no celular, os números dos eixos ficavam com cerca de 5 px;
  - **(15) textos:** "Acrescentar 1 profissionais"; no modo avançado do Simulador, um aviso amarelo repetia a frase do alto da etapa
    1; o gráfico da taxa (Detector) escrevia "01/2014"; a faixa indisponível dizia "esta base tem 88 em 1 ano", e o perfil da
    mesma base, 120; e, numa planilha de enfermeiros, os textos diziam "profissionais" ("19 profissionais", "Poucos
    profissionais");
  - **(9) observações menores:** ao trocar o território no modo simples, o resultado do território anterior ficava na tela, com
    "As escolhas mudaram depois deste cálculo"; o aviso de horizonte de um cenário que mantém o último valor dizia "com 3 anos de
    história usados no cálculo"; uma janela com um registro só aparecia como "janela de jun/2024 a jun/2024"; uma faixa inteira
    acima ou abaixo da linha do cenário não tinha explicação; `reguas.porte_de` deixava sem porte um valor com casas entre duas
    faixas (3,5 ou 9,5); o sinal 3 trazia a quantidade de registros anuais só em `junhos`; e a raiz do repositório tinha um
    arquivo solto (`pyflakes-4.0.3-py2.py3-none-any.whl`), fora do produto;
  - **(7, em parte) perfil, sem população:** uma linha só, "Sinais por habitante (8 a 11) e comparações por habitante no
    Simulador".
- **Agora:**
  - **(10)** a frase do sinal 7 não avaliado **diz o motivo**, como nos sinais 5 e 8 a 10: "No patamar ou acima dele (patamar
    de 7,25, abaixo do mínimo de 20)", "43% abaixo do que já teve (patamar de 1,75, abaixo do mínimo de 20)" ou "… (patamar de
    40) · descontinuidade de registro";
  - **(11)** a frase do sinal 11 **diz o que é o território de referência e a posição da distância**: "A 21,3 km, em linha reta,
    de BOCAINA DO SUL (SC): o município mais próximo com pelo menos 100% da taxa do Brasil (2,36 médicos por 1.000 habitantes).
    Mais longe que 40% dos municípios abaixo desse critério" (Rio Rufino/SC, jun/2024). O X é o que estiver em uso em "Ajustar
    critérios"; num conjunto, a frase não traz a posição;
  - **(12)** o perfil diz que, sem grupo de cima, o Simulador **testa** o crescimento da base toda no lugar do crescimento do
    grupo, e que o jeito de projetar sai da retroprojeção ("O sinal 10 fica indisponível. No Simulador, o crescimento da base
    toda é testado no lugar do crescimento do grupo; o jeito de projetar sai da retroprojeção.");
  - **(13)** cada sinal indisponível diz **todos os motivos**, e o perfil e o detalhe dizem o mesmo
    (`detector.motivos_da_falta`): o sinal 10 sem população e sem grupo de cima — "A base não tem população: sem ela, não há
    taxa por habitante. A base não tem grupo de cima: não há referência para comparar."; no perfil, "“Mais longe da referência”
    (sinal 10): a base não tem população nem grupo de cima." e "“Distância” (sinal 11): a base não tem população nem
    coordenadas com o referencial informado." Na resposta, `indisponiveis` traz todos os motivos de cada sinal, e as linhas de
    `perfil.nao_da_para` dos sinais ganharam o campo `sinais`;
  - **(14)** a série do território e o gráfico do cenário são **desenhados na largura que têm na tela** (`data-largura`): o
    texto dos eixos mantém 12 px também no celular, onde os gráficos ficam mais altos (220 px em vez de 170; 340 em vez de 300)
    e mostram menos datas no eixo; no gráfico do cenário, o nome do trecho simulado só aparece com o que cabe ("simulado
    (hipótese)", "simulado" ou nada). No computador, os desenhos passam a usar a largura inteira que já ocupavam (até 720 e 860
    px), com o texto em 12 px. O gráfico de bolhas e a série da taxa já eram desenhados assim; o mapa do Detector fica para a
    rodada do mapa com divisas;
  - **(15)** o nome concorda com o número ("Acrescentar 1 médico", "5 médicos"; `simulador-frase-do-teste`); no modo avançado,
    de onde vem a seleção é dito **numa mensagem só** (`simulador-origem-da-selecao`; quando a cópia deixa de acompanhar a
    seleção principal, a própria frase vira o aviso, e `simulador-nao-acompanha` passa a ser um trecho dela); o gráfico da taxa
    escreve "jan/2014"; a faixa indisponível diz **de quem são os casos** ("esta base tem 88 em 1 ano para o porte deste
    território, mesmo juntando os portes vizinhos e os menores"); e a contagem de uma planilha leva **o nome dos trabalhadores
    informado no envio** ("Quem são os trabalhadores contados?": "Enfermeiros" → "19 enfermeiros", "Poucos enfermeiros ou nenhum
    enfermeiro registrado", "Acrescentar 1 enfermeiro"), quando ele é um plural que os textos podem usar — só as palavras antes
    da primeira preposição vão para o singular ("Técnicos de enfermagem" → "técnico de enfermagem"). Um nome feminino (os textos
    concordam no masculino), dois nomes, uma sigla ou uma palavra que não está no plural ficam com "profissionais"; "vínculos" e
    "postos" continuam valendo pela unidade de contagem. A regra é a mesma no motor
    (`series_da_planilha.nome_dos_trabalhadores`) e na tela, antes da primeira resposta (`simuladorModel.nomeDosTrabalhadores`);
  - **(9)** trocar o território no modo simples **tira também o resultado anterior** (o aviso "As escolhas mudaram depois deste
    cálculo" fica para as mudanças no mesmo território); o aviso de horizonte de quem mantém o último valor diz "… do tempo de
    referência (2 anos à frente; a referência são 3 anos, porque manter o último valor não usa a história)"; a premissa diz
    "janela com um registro só (jun/2024)"; a frase da faixa diz quando ela fica inteira de um lado da linha ("A faixa fica
    inteira acima da linha do cenário: no passado da base, neste porte e neste prazo, o número observado ficou, na maior parte
    dos casos, acima do que este jeito de projetar dava."); `reguas.porte_de` e `reguas.portes` põem um valor com casas na faixa
    da parte inteira (3,5 → de 1 a 3), como o Detector já fazia com o patamar; o sinal 3 traz `registros_anuais` ao lado de
    `junhos` (o mesmo número, com um nome que vale para qualquer base); e o arquivo solto saiu da raiz;
  - **(7, em parte)** sem população, **a comparação por taxa (por 1.000 habitantes) do Simulador** tem linha própria no "não dá
    para", com o motivo, ao lado das linhas dos sinais 8 a 11;
  - **decisões da Pausa 2 (registro):** a Parte F de `Docs/DETECTOR_E_SIMULADOR_V3.md` e a seção "Calibração" de
    `Docs/DETECTOR_DE_SINAIS.md` registram que o limite de cerca de 20% vale para os alertas comparados com a base (9,9% em
    jun/2024; 26,1% no total) e o padrão continua 1 em 20; que o crítico do sinal 7 continua (0,04%: 11 alertas em 27.570
    avaliações em que o crítico podia sair, com 999 comparações ou mais — a tabela anterior dividia por todas as 30.358
    avaliações do sinal, e o resultado arredondado é o mesmo); e que o moderado dos estados continua em 1 em 20 (7,2% em 513
    avaliações).
- **Permanece:** os níveis, a régua e os critérios padrão do Detector (o estudo de calibração refeito dá os mesmos números, mais a
  tabela nova do sinal 7); o perfil da base do Brasil (as mesmas linhas); o jeito de projetar, as faixas e os valores do
  Simulador; `declinio.junhos`; os textos da base do Brasil fora das frases acima; as planilhas que não informam o nome dos
  trabalhadores, que continuam com "profissionais"; o gráfico de bolhas, a série da taxa (só o formato das datas mudou) e a
  Série temporal das análises (que continua com "01/2014"); trocar o território continua tirando a meta e não pede nada ao
  motor. Com contagens inteiras, o porte de um território não muda.
- **Motivo:** decisões do responsável na Pausa 2 do comando V23 e revisão das capturas 17 a 25 (15/11/2026): frases que diziam
  "não avaliado" ou "indisponível" sem o motivo inteiro, um perfil que contradizia o cenário, gráficos ilegíveis no celular e
  textos com concordância ou nomes errados.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` (as notas dos sinais 7 e 11, o detalhe e os gráficos, "Qualquer base",
  a rota, a calibração com a tabela do sinal 7 e as decisões, e os testes), `Docs/SIMULADOR_DE_CENARIOS.md` (o modo simples, a
  etapa 1 do avançado, os textos, a faixa, os avisos de horizonte, "Qualquer base" e os testes),
  `Docs/PERFIL_DA_BASE_DETECTOR_SIMULADOR.md` (seção 9: a tabela, o "não dá para" e a planilha de teste),
  `Docs/DETECTOR_E_SIMULADOR_V3.md` (nota na Parte F, por pedido do responsável) e `README.md`; `scripts/calibrar_detector.py` (a
  tabela do sinal 7 só entre as avaliações em que o elevado e o crítico podiam sair); pytest `backend/tests/test_detector.py`
  (as frases dos sinais 7 e 11, `registros_anuais` e, no job `dados-reais`, Rio Rufino e Manaus), `test_reguas.py` (o porte de um
  valor com casas), `test_simulador.py` (o aviso de horizonte, a janela com um registro só e o motivo da faixa) e
  `test_ferramentas_qualquer_base.py` (os motivos de cada sinal, o perfil, o nome dos trabalhadores e os textos da planilha de
  teste com "enfermeiros"); Node `frontend/tests/simulador.test.mjs` e `frontend/tests/detector.test.mjs`; navegador
  `backend/tests/ui_simulador.py` (o resultado que sai ao trocar de território, "Acrescentar 1 médico", o gráfico na largura da
  tela no computador e numa tela de celular, e o motivo da faixa) e `backend/tests/ui_detector.py` (as datas da série da taxa e a
  série do território no celular). Valores que mudaram de propósito nos testes: os textos acima (a frase do sinal 11, o sinal 7
  não avaliado, os motivos dos sinais indisponíveis, as linhas "não dá para" da planilha de teste, "enfermeiros" no lugar de
  "profissionais" na planilha de teste, o aviso de horizonte de quem mantém o último valor e o motivo da faixa indisponível).

### 2026-11-14 · Revisão das capturas do Detector e do Simulador: sinais 8 a 10 sem registro marcado nas pontas da janela, a régua usada de fato, quem fica fora do mapa, a meta inteira e o gráfico da meta (comando V23, antes da Pausa 2)
- **Classificação (regra 1):** oito correções pedidas pelo responsável em 14/11/2026, na revisão das capturas da etapa 6 do
  comando V23 (itens 1 a 3 e 5 do Detector; 6 a 8 do Simulador; o item 4 é só do relatório da Pausa 2). Decorrem do pedido
  (escopo) e não contrariam a SPEC nem uma divergência aprovada (compatibilidade): o nível do alerta continua sendo a
  divergência aprovada D-A, e o Simulador, a exceção aprovada à exclusão de projeção (AT-04), só nesta ferramenta. Os endereços
  das rotas e os campos que as respostas já traziam não mudaram (há campos novos). Nada vai ao provedor de IA. A SPEC e a base
  não foram editadas.
- **Antes:**
  - **(1) sinais 8 a 10:** a variação em 2 anos era comparada mesmo quando a janela começava ou terminava num registro marcado
    como pico que volta ou quebra de fonte. Brochier (RS) aparecia como **crítico** por "−74,4% de médicos por habitante em 2
    anos", e o registro de jun/2022 era o de um pico que voltou (7, 31, 11 e 8 médicos de jan/2022 a jun/2023);
  - **(2) "Como foi calculado":** a tabela da régua mostrava só as comparações do próprio porte ("10.000 ou mais: sem comparações
    suficientes (45 de 99)"), mas o motor junta as faixas vizinhas (e, no moderado, todas as faixas) quando o porte não basta —
    o detalhe de um território dizia outro número ("há 864, e ele pede 999");
  - **(3) mapa do Detector:** os municípios sem coordenada válida ficavam fora do desenho sem aviso: com o Brasil inteiro, o
    mapa somava 5.564 pontos, e a lista, 5.570;
  - **(5) textos:** a frase do sinal 10 era "−199,8 pontos no índice ante a referência em 2 anos"; o patamar aparecia
    arredondado ao inteiro ("43% abaixo do que já teve (patamar de 2)", para um patamar de 1,75); e a tabela da régua dizia
    "queda maior que 100,0%" quando nenhuma queda chega ao nível;
  - **(6) Simulador, modo simples:** ao trocar o território, a meta de "Chegar a uma meta" continuava a do território de antes
    (o Pará ficava com a meta de 30 do município anterior, e o resultado dizia "nada a acrescentar");
  - **(7) meta vinda do Detector:** a meta era o patamar com decimal ("78,25 médicos"), e o texto do cenário com o acréscimo
    dizia "teria 78 médicos", o que parecia ficar abaixo da meta;
  - **(8) gráfico de "Chegar a uma meta":** mostrava só o cenário sem o acréscimo; a meta e o caminho até ela não apareciam.
- **Agora:**
  - **(1)** a janela de 2 anos dos sinais 8 a 10 **não começa nem termina num registro marcado** como pico que volta ou quebra
    de fonte, sempre com o que era conhecido na data avaliada (o pico só conta depois que a volta foi observada). O número
    continua à vista, com "descontinuidade de registro" ("Não avaliado: descontinuidade de registro. O registro de jun/2022, no
    início da janela, faz parte de um pico que voltou: a variação em 2 anos não é comparada nem recebe nível."), e a janela sai
    das comparações dos outros territórios. Na resposta, o `estado` desses sinais pode ser `descontinuidade_de_registro`, com
    `marca` (`tipo`, `ponta`, `competencia`). Na base do Brasil, em jun/2024, só a janela de Brochier estava assim: ele fica
    **sem alerta**. Sem essas janelas no passado, a régua muda um pouco para os outros: 40 críticos, 436 elevados, 978
    moderados e 4.116 sem alerta (antes, 41, 434, 977 e 4.118); "Perda de posição" tem nível em 180 municípios (antes, 178).
    Em jun/2021, nada muda;
  - **(2)** a tabela mostra, em cada nível, **a régua usada de fato**: a coluna "Comparações do porte" e, em cada célula, de
    onde vieram as comparações quando não são só as do porte e quantas são — "queda maior que 44,4% (com as faixas vizinhas:
    2.720 comparações)", "sem comparações suficientes (864 de 999, com as faixas vizinhas)" e, só no moderado, "com todas as
    faixas" (com o corte nos dois extremos da faixa, porque ali a mudança é comparada já dividida pelo tamanho). Em jun/2024, nos
    municípios: de 1.000 a 2.999 médicos, o crítico é avaliado com as vizinhas (antes, a tabela dizia "sem comparações
    suficientes"); de 10.000 para cima, o elevado também. Na resposta, cada nível da régua ganhou `avaliado`, `origem`,
    `comparacoes` e, com todas as faixas, `queda_pct_ate`; `queda_pct`, `queda_incomum_pct`, `alta` e `critica` passam a seguir a
    régua usada. Os níveis dos territórios não mudam com este item: a conta do motor já era essa;
  - **(3)** a legenda do mapa diz **quem fica de fora e por quê** (`detector-mapa-fora`): "Fora do mapa: 6 municípios à vista (1
    em moderado e 5 sem nível). Em jun/2024, a base traz a latitude ou a longitude fora do intervalo válido em: …". A resposta da
    lista traz `sem_coordenada` (`id` e `motivo`: `ausente` ou `fora_do_intervalo`). Os 6 municípios não foram desenhados porque a
    base traz a coordenada deles fora do intervalo (por exemplo, latitude −63741), e a base só muda por pedido do responsável;
  - **(5)** o sinal 10 em palavras simples: "A taxa passou de 1,27 para 0,72 vezes a dos demais municípios de São Paulo em 2
    anos" (o índice e os pontos ficam na explicação completa); o patamar abaixo de 100 aparece com as casas ("patamar de 1,75",
    "patamar de 58,25"); e a tabela diz "nenhuma queda chega a esse nível" quando o corte é de 100% ou mais;
  - **(6)** trocar o território do modo simples **tira a meta**: o campo fica em branco, à espera da meta do novo território, e
    a data do acréscimo continua;
  - **(7)** a meta que vem do patamar é um **número inteiro, arredondado para cima** (79 para 78,25; 2 para 1,75), e a tela e o
    motor dizem de onde ela veio: no campo, 79, com "A meta veio do Detector de Sinais: o patamar anterior, de 78,25 médicos (a
    maior média de dois anos seguidos), arredondado para cima."; no resultado, "Meta hipotética: voltar ao patamar de 79 médicos
    em jun/2026 (patamar de 78,25, média de 4 registros, arredondado para cima)". Com isso, o menor acréscimo de Abelardo Luz
    (SC) passa de 13 para 14 médicos, e o texto diz "teria 79 médicos". Digitar outro número troca a meta por um número da
    pessoa (o pedido leva `tipo: valor`). Um valor de patamar que vem no pedido e não é o do território aparece como "patamar
    informado". Em `planejamento.meta` há `patamar`, `registros` e `arredondado`;
  - **(8)** o gráfico mostra **a meta** (uma linha pontilhada na altura dela, com "meta: N"), **o caminho do cenário com o
    acréscimo** calculado (linha contínua) e **a marca na data de cada acréscimo**, com a legenda; quando o cenário já chega à
    meta, só a linha dela. A resposta traz `planejamento.trajetoria`.
- **Permanece:** os outros sinais do Detector (1 a 7, 11 e 12), a régua da queda recente e do patamar (só a tabela que a mostra
  mudou), os níveis de jun/2021, os critérios padrão, as exportações, a lista de quatro colunas, o mapa de quem tem coordenada,
  "Abrir no Simulador"; no Simulador, o jeito de projetar, as faixas, os três números, o modo avançado (o campo "Patamar" continua
  aceitando o valor com decimal, e o motor o arredonda), as metas digitadas pela pessoa e a referência como meta. "Simular
  recuperação" continua abrindo o modo simples com "Chegar a uma meta" marcado, e o pedido continua levando o patamar com a
  precisão do Detector.
- **Motivo:** revisão das capturas pelo responsável (14/11/2026), antes da Pausa 2 do comando V23: um alerta crítico que vinha de
  um registro de pico, uma tabela que não dizia o que o motor fazia, um mapa com menos pontos que a lista sem explicação, textos
  difíceis de ler e, no Simulador, uma meta herdada de outro território, um resultado que parecia abaixo da meta e um gráfico que
  não mostrava o caminho até ela.
- **Documentação e testes:** `Docs/DETECTOR_DE_SINAIS.md` (a régua, as notas dos sinais 7 a 10, a qualidade do registro, o mapa,
  "Como foi calculado", a rota, a calibração refeita — com a tabela de municípios com alerta por sinal e por nível — e as
  limitações, onde uma frase sobre o elevado de 10.000 médicos para cima estava errada) e `Docs/SIMULADOR_DE_CENARIOS.md` (o modo
  simples, o planejamento inverso e a rota); `scripts/calibrar_detector.py` (a tabela por sinal e por nível, e os limites do sinal
  8 com a régua usada de fato); pytest `backend/tests/test_detector.py` (os sinais 8 a 10 com um registro marcado numa ponta da
  janela, a régua da data conferida com o motor território a território, o patamar com decimal, o sinal 10, quem fica fora do
  mapa e, no job `dados-reais`, Brochier, os níveis de jun/2024, a régua usada e os 6 municípios), `test_simulador.py` (a meta
  inteira, a origem dela e o caminho com o acréscimo) e `test_ferramentas_qualquer_base.py` (a régua e o patamar da planilha de
  teste); Node `frontend/tests/detector.test.mjs` e `frontend/tests/simulador.test.mjs`; navegador `backend/tests/ui_detector.py`
  e `backend/tests/ui_simulador.py`. Valores que mudaram de propósito nos testes: os níveis e as contagens de jun/2024, o
  acréscimo de Abelardo Luz (13 para 14), a meta de Abreulândia (1,75 para 2) e os textos acima.

### 2026-11-14 · Simulador de Cenários na Proposta V3: modo simples numa tela, o jeito de projetar escolhido pela base, a faixa de 8 em cada 10 conferida no tempo e qualquer base (comando V23, Parte C)
- **Classificação (regra 1):** mudança de comportamento pedida pelo responsável no comando V23 (13/11/2026, seções 0, 1 e 2;
  Proposta V3, Parte C, seções C.2 a C.9, e seção A.3 no que toca ao perfil). Decorre do pedido (escopo). Na compatibilidade, o
  Simulador continua sendo a exceção aprovada à exclusão de projeção da SPEC (AT-04; decisão 2 do comando V22), restrita a esta
  ferramenta determinística, agora também com uma planilha enviada, como o comando autoriza ("sem mudar o endereço das rotas nem
  os campos que as respostas já trazem"). Nada vai ao provedor de IA. A SPEC não foi editada.
- **Antes:**
  - o Simulador só existia na base do Brasil: com uma planilha, o botão ficava desligado ("O Simulador de Cenários ainda funciona
    só com a base que vem com o Agente. Com uma planilha enviada, use o Detector de Sinais."), e `POST /api/simulador` recusava um
    arquivo enviado ("O Simulador de Cenários Territoriais usa a base do Brasil (médicos, registros de janeiro e junho de 2014 a
    2024); com uma planilha enviada, ainda não está disponível.");
  - a ferramenta abria nas quatro etapas (territórios, base histórica e método, intervenções e horizonte, comparações e
    resultados), também no modo simples;
  - o método padrão era fixo e rotulado como "provisório": a persistência com o crescimento recente do estado (M0d) nos municípios
    e a taxa composta de 3 anos (M1) nos estados e no Brasil;
  - a "faixa de 80%" existia só para o M0d de municípios, em 6 portes, com pelo menos 100 casos, até 4 anos: 1 e 2 anos
    "conferidas fora da amostra" e 3 e 4 anos como "limite provisório";
  - a janela padrão eram os 7 últimos registros; o aviso do M1 valia para municípios com menos de 100 médicos;
  - a resposta trazia a versão `SIMULADOR-CENARIOS/V2.2/2` e `limitacoes` com `PADRAO_PROVISORIO`; o perfil da base não tinha
    linhas do Simulador.
- **Agora:**
  - **modo simples, numa tela só** (o modo em que o Simulador abre): o território, o que testar (só continuar como vinha,
    acrescentar N numa data, retirar N numa data ou chegar a uma meta) e até quando (atalhos de 1, 2 e 4 anos); o resultado traz o
    gráfico, a frase fixa do cenário, três números (no último registro, na data final e a diferença), o jeito de projetar e a
    faixa, cada um com o seu "Entenda" (duas ou três frases e um exemplo com os números do cenário, vindos do motor), e "Como os
    métodos se saíram no passado". As quatro etapas ficam em **"Avançado"**;
  - **o jeito de projetar é escolhido pela própria base** (regra C.3), por nível de território, uma vez por versão da base: na
    retroprojeção, o crescimento do próprio território (M1), o do grupo de cima (M0d) e o da base toda (**M0g, método novo**) são
    comparados com manter o último valor; só vale quem errou menos no total e em pelo menos metade das combinações de origem e
    prazo; entre os que valem, fica o mais próximo do território a até 5% do melhor; num porte em que o escolhido errou mais em
    todos os prazos, vale o último valor; sem 3 origens, sem série anual ou sem candidato que valha, o padrão é manter o último
    valor, com aviso. **Na base do Brasil, o resultado é o de antes** (M0d nos municípios, 0,714 do erro de manter o último valor;
    M1 nos estados, 0,398), e os valores dos cenários no método padrão não mudam;
  - o padrão dos municípios e o dos estados deixam de levar a marca "método provisório" (a base o escolheu pela regra); só o
    Brasil, que é uma série só, continua provisório. Em `limitacoes`, `PADRAO_PROVISORIO` deu lugar a
    `PADRAO_ESCOLHIDO_PELA_BASE`;
  - **a faixa passa a ser "de 8 em cada 10"** (opções 5 e 9, no modo avançado e na rota, opção `faixa`): por porte (as 10 faixas
    da régua comum) e prazo, com pelo menos 200 casos por prazo (80 para 5 em cada 10; 400 para 9), a retaguarda das faixas
    vizinhas e, depois, de portes menores, e a **conferência no tempo** (a faixa remontada só com o que já era conhecido em cada
    origem de teste): "conferida", "provisória" ou "indisponível", com o motivo e os números. A faixa de um cenário vai do
    primeiro ano até o maior prazo seguido que a base sustenta (sem "buracos" de prazo). Ela existe só para o jeito e a
    janela escolhidos pela base. Na base do Brasil: os limites dos portes que não mudaram são os mesmos de antes; "1 a 9" virou "1
    a 3" e "4 a 9", e "300 ou mais" virou quatro portes; 1 e 2 anos são conferidas, 3 e 4 anos são provisórias (como os 10.000
    médicos ou mais, em todos os prazos); nos estados como unidade, continua indisponível (189 casos em 1 ano, para 200);
  - **qualquer base:** `POST /api/simulador` aceita `file`, `sheet` e `mapping` (como `/api/painel` e `/api/detector`), no mesmo
    endereço e com os campos de antes; com uma planilha, o Simulador vale nos dois modos (o simples e o avançado), com os nomes
    dela em todos os textos (também no gráfico, nas tabelas e no CSV), e o detalhe do Detector oferece "Abrir no Simulador". Sem
    grupo de cima, o candidato é o crescimento da base toda; sem história bastante, o cenário mantém o último valor e a faixa é
    indisponível, com o motivo. No modo avançado com uma planilha, a busca oferece as unidades e o todo (a soma das unidades com
    registro, pelo nome que a pessoa deu); o grupo de cima não entra como unidade. Sem base nenhuma, a rota responde "Escolha a
    base do Brasil ou envie uma planilha: a ferramenta lê a base que estiver em uso.";
  - **planilha só com anos:** o Simulador abre com ela; as datas do cenário são anos (listas de anos no lugar dos campos de mês),
    e os calendários se repetem em anos inteiros (o motor recusa um intervalo que não seja de 12 meses ou um múltiplo). O botão
    do Simulador só fica desligado quando a planilha não tem datas que o Agente reconheça ("O Simulador de Cenários precisa de
    datas na planilha que o Agente reconheça (AAAAMM, AAAA-MM, AAAA-MM-DD ou só o ano).");
  - **o pedido do modo simples** leva só o território em análise, o que testar (uma quantidade ou uma meta, numa data, com
    permanência total) e a data final: a janela geral, as referências, o calendário, a permanência e as outras intervenções
    escolhidos no modo avançado ficam guardados e não vão ao motor (vai só a janela com que o Detector de Sinais abriu o
    Simulador, quando houve). Quando o cenário traz um jeito de projetar escolhido no modo avançado, o modo simples avisa e
    oferece "Voltar ao jeito escolhido pela base";
  - **perfil da base:** o resumo "dá para / não dá para" ganhou as linhas do Simulador (o jeito escolhido, até quantos anos há
    faixa e até quantos ela foi conferida, ou o motivo de não haver), e o perfil, o campo `simulador`. Na base do Brasil, "dá
    para" passou de 8 para 11 linhas, e "não dá para", de 1 para 2;
  - **janela padrão:** os 3 anos até o último registro, pelo tempo (na base do Brasil, os mesmos 7 registros; numa base com um
    registro por ano, 4);
  - o aviso do M1 pedido pela pessoa passa a valer para o porte em que esse método errou mais que manter o último valor na
    retroprojeção da base (o código do aviso continua `M1_ABAIXO_DE_100`);
  - **resposta:** `versao` `SIMULADOR-CENARIOS/V3/1`; campos novos `faixa` (`em_10`, `opcoes`, `padrao`), `retroprojecao.em_10`,
    `retroprojecao.escolha` e `retroprojecao.niveis`, `metodo.escolhido_pela_base` e `metodo.e_o_escolhido`, `entenda` em cada
    cenário calculado, e, na faixa de um cenário, `em_10`, `conferencia`, `como`, `ate_anos`, `casos`, `cobertura_pct` e
    `origens_de_teste`; `fonte` passa a ser a mesma do Detector (com a origem, o mês âncora, os nomes e o que a base tem);
    avisos novos `PADRAO_E_O_ULTIMO_VALOR`, `SEM_RETROPROJECAO`, `PORTE_USA_O_ULTIMO_VALOR`, `FAIXA_PROVISORIA` e
    `FAIXA_COM_PORTES_MENORES`. As faixas da retroprojeção têm agora 10 portes e o estado de cada uma;
  - **na tela avançada:** a escolha "Mostrar a faixa onde o valor real ficou em [8] de cada 10 retroprojeções de territórios do
    mesmo porte" (5, 8 ou 9); a legenda do gráfico diz "banda: faixa de 8 em cada 10"; o cartão da hipótese do cenário chama-se
    "Poucos médicos, no cenário" (antes, "Dependência de poucos médicos, no cenário"); a tabela de erros dos métodos ganhou a
    coluna do crescimento da base toda (M0g); no CSV dos resultados, as colunas da faixa
    levam o percentual pedido ("Faixa de 80%", como antes, por padrão; "Faixa de 50%" ou "Faixa de 90%");
  - **cenário exportado (JSON):** leva a base em uso (com uma planilha, "planilha enviada" e a categoria dela, em vez de "Brasil"
    e "MEDICINA"), o território em análise do modo simples, a faixa pedida, quando não é a de 8 em cada 10, e a janela com que o
    Detector abriu o Simulador; a importação os repõe.
- **Permanece:** as fórmulas dos métodos (M0, M0d, M1, M2, M3 e a taxa da pessoa), as intervenções e a permanência, o Brasil como
  território, as referências e a comparação, o planejamento inverso, a hipótese do cenário (só os sinais 1 e 2), os avisos de
  horizonte, as exportações (o cenário em JSON e os CSV, com as colunas de antes), o texto fixo "Cenário hipotético, não é
  previsão: …", a seleção local e "Aplicar à seleção principal", e a recusa de previsões livres pelo assistente de conversa (com
  uma planilha, a recusa ainda não cita o Simulador). O Detector de Sinais não muda.
- **Motivo:** comando V23 do responsável (13/11/2026), Parte C da Proposta V3: uma tela simples para a pergunta mais comum, um
  padrão que a própria base justifica em vez de um método fixo, uma faixa conferida com o que veio depois e as duas ferramentas
  com qualquer base.
- **Correção de 14/11/2026 (CI 43633601839):** no modo simples, marcar outra opção de "O que testar" depois de "Chegar a uma
  meta" não tirava a meta (a tela juntava o cenário novo com o de antes, e a opção marcada voltava para a meta). Passou a
  trocar o cenário inteiro: uma opção de cada vez, como descrito acima. O defeito só existiu entre os commits `04a4a4b0` e o
  desta correção, sem publicação.
- **Documentação e testes:** `Docs/SIMULADOR_DE_CENARIOS.md` (o modo simples, a regra de escolha, a faixa, "Qualquer base", a
  rota e as tabelas do estudo de retroprojeção, refeito por `scripts/calibrar_simulador.py`), `Docs/PERFIL_DA_BASE_DETECTOR_SIMULADOR.md`
  (seção 9), `Docs/DETECTOR_DE_SINAIS.md`, `Docs/PAINEL_INTEGRADO_INTERFACE.md` e `README.md`; pytest
  `backend/tests/test_simulador.py` (reescrito para a V3) e `backend/tests/test_ferramentas_qualquer_base.py` (o perfil com as
  linhas do Simulador e a rota do Simulador com a planilha de teste); Node `frontend/tests/simulador.test.mjs`; navegador
  `backend/tests/ui_simulador.py` (o modo simples e o avançado), `backend/tests/ui_detector.py` (o perfil) e
  `backend/tests/ui_planilha_ficticia.py` (o Simulador com a planilha fictícia).

### 2026-11-14 · Detector de Sinais com qualquer base: planilha enviada, perfil da base antes das ferramentas e "Indisponível nesta base" (comando V23, seção 2 e Parte A)
- **Classificação (regra 1):** mudança de comportamento pedida pelo responsável no comando V23 (13/11/2026, seções 0, 1 — decisão
  5 — e 2; Proposta V3, seções A.2.6 e A.3). Decorre do pedido (escopo): o comando autoriza as duas ferramentas com planilhas
  enviadas e as rotas a aceitar planilhas, "sem mudar o endereço das rotas nem os campos que as respostas já trazem". Na
  compatibilidade, não contraria a SPEC nem uma divergência aprovada: o nível do alerta continua sendo a divergência aprovada D-A
  (só no Detector), agora também com uma planilha. É a primeira parte da estrutura comum; o Simulador de Cenários ganha a mesma
  estrutura na etapa seguinte do comando (Parte C) e, até lá, continua só com a base do Brasil.
- **Antes:**
  - o Detector de Sinais e o Simulador de Cenários só existiam na base do Brasil: com uma planilha enviada, os dois botões ficavam
    desligados, com o motivo "O Detector e o Simulador funcionam só com a base de médicos que vem com o Agente (registros de
    janeiro e junho de 2014 a 2024). Com uma planilha enviada, não estão disponíveis.";
  - `POST /api/detector` recusava um arquivo enviado e o pedido sem `dataset=brazil` com "O Detector de Sinais Territoriais e o
    Simulador de Cenários Territoriais usam a base do Brasil (médicos, registros de janeiro e junho de 2014 a 2024); com uma
    planilha enviada, não estão disponíveis.";
  - o motor tinha fixos o mês da série anual (junho), os meses de registro (janeiro e junho), os intervalos de 5 e 7 meses, o
    estado como grupo de cima e os nomes "médicos", "município", "estado" e "Brasil";
  - não havia perfil da base na tela: o perfil era só o documento escrito à mão para a base do Brasil.
- **Agora:**
  - **o Detector de Sinais abre com qualquer base:** a do Brasil ou uma planilha enviada. A planilha é lida com o mesmo
    mapeamento de colunas, as mesmas premissas e os mesmos nomes das análises (`backend/series_da_planilha.py`, pelo portão de
    `/api/painel`); nada é gravado, e nada vai ao provedor de IA;
  - **rota:** `POST /api/detector` aceita `file`, `sheet` e `mapping` (como `/api/painel`), no mesmo endereço e com os campos de
    antes; a opção `perfil: true` devolve só o perfil da base; `rotulos`, `premissas` e `categoria` descrevem a planilha, como no
    pedido do painel. A resposta ganhou `fonte.origem`, `fonte.ancora`, `fonte.tem`, `fonte.formas` e `indisponiveis` (vazio na
    base do Brasil); no detalhe, `estado_do_nivel` pode ser `indisponivel`; e `comparacao.estado`, `indisponivel`, com o motivo;
  - **o que era fixo é lido da base:** as datas (`AAAAMM`, `AAAA-MM`, `AAAA-MM-DD` ou só o ano; com só o ano, um registro por
    ano, e as datas aparecem como "2023"), os intervalos (só se comparam mudanças com o mesmo tempo entre registros; durações com
    até 1 mês de diferença ficam juntas), o mês da série anual (o presente em todos os anos), o grupo de cima (a coluna
    escolhida), a população, as coordenadas, o que a contagem conta e os nomes, com a concordância ("a comuna mais próxima",
    "das demais comunas", "a base toda");
  - **perfil da base, antes da ferramenta** (`perfil-da-base`): o que o Agente leu da base e o resumo "Com esta base, dá para" /
    "Não dá para", com o motivo e os números ("Alertas críticos: eles pedem 999 comparações, e esta base chega a 360."). Numa
    planilha, aparece aberto; na base do Brasil, fechado, e só é pedido ao motor quando a pessoa o abre;
  - **o que a base não tem:** sem população, os sinais 8 a 11 dizem "Indisponível nesta base", com o motivo, em vez de "não
    calculável"; sem grupo de cima, o sinal 10; sem coordenadas, o sinal 11; sem série anual, os sinais 3, 4 e 8 a 10. O filtro
    "Sinal" e "Ajustar critérios" ficam só com os sinais que existem na base; o Mapa fica desligado sem coordenadas, e o
    Gráfico, sem a distância, com o motivo;
  - **seleção com uma planilha:** as unidades e os conjuntos delas. O grupo de cima como unidade não tem contagem própria na
    planilha: fica fora da ferramenta, com o aviso na tela, e a rota recusa `estados_unidade` com o motivo;
  - **o Simulador de Cenários** continua só com a base do Brasil: com uma planilha, o botão fica desligado, com o motivo "O
    Simulador de Cenários ainda funciona só com a base que vem com o Agente. Com uma planilha enviada, use o Detector de
    Sinais.", e o detalhe do Detector não oferece "Abrir no Simulador" nem "Simular recuperação". `POST /api/simulador` recusa
    a planilha com "O Simulador de Cenários Territoriais usa a base do Brasil (médicos, registros de janeiro e junho de 2014 a
    2024); com uma planilha enviada, ainda não está disponível.";
  - **sem base nenhuma**, `POST /api/detector` responde "Escolha a base do Brasil ou envie uma planilha: a ferramenta lê a base
    que estiver em uso." (antes, a mensagem das duas ferramentas);
  - o texto de ajuda do botão do Detector diz "sinal a sinal" (antes, "fenômeno a fenômeno").
- **Permanece:**
  - **na base do Brasil, os resultados do Detector são os mesmos:** conferidos por exploração somente leitura em jun/2024,
    jun/2021 e jan/2017, nos municípios e nos estados (níveis, régua e linhas idênticos aos do commit anterior). Os textos
    continuam dizendo "médicos", "município", "estado", "junho" e "Brasil";
  - os 12 sinais, os três níveis, os mínimos de 19, 99 e 999 comparações, a retaguarda, um nível por território, os critérios
    ajustáveis, o "Entenda" e as exportações;
  - o endereço das rotas e os campos que as respostas já traziam; os estados como unidade e a régua própria deles, na base do
    Brasil;
  - o Simulador de Cenários, na base do Brasil, como estava;
  - nada vai ao provedor de IA: o Detector e o perfil são calculados no motor.
- **Motivo:** decisão 5 do comando V23 ("Qualquer base. Nomes, mês âncora, grupo de cima, portes e trechos de população
  comparável vêm do perfil da base") e seção 2 ("Perfil da base (A.3). Antes de abrir as ferramentas, o Agente lê a base […]
  Mostra o resumo 'com esta base, dá para… / não dá para… (motivo)', na base do Brasil e em planilhas enviadas").
- **Documentação e testes:** [Detector de Sinais](DETECTOR_DE_SINAIS.md) (seção "Qualquer base", a rota, as limitações e os
  testes), [Perfil da base](PERFIL_DA_BASE_DETECTOR_SIMULADOR.md) (seção 9: o perfil que o Agente lê, com o da base do Brasil e
  o da planilha de teste), [interface](PAINEL_INTEGRADO_INTERFACE.md) (a linha das ferramentas e o perfil) e `README.md`. Testes
  novos: `backend/tests/test_ferramentas_qualquer_base.py`, com a planilha de teste `backend/tests/planilha_das_ferramentas.csv`
  (20 distritos fictícios, de seis em seis meses durante 10 anos, sem grupo e sem população), e um teste em
  `frontend/tests/detector.test.mjs`. **Testes que mudaram porque o comportamento mudou de propósito (regra 3):**
  `backend/tests/test_detector.py` e `backend/tests/test_simulador.py` (as mensagens de recusa: a planilha no Detector passa
  pelo portão das análises; o Simulador diz que ainda não aceita planilha), `backend/tests/ui_planilha_ficticia.py` (o trecho
  que conferia as duas ferramentas desligadas confere agora o Detector aberto com a planilha, o perfil antes dele e o Simulador
  desligado, com o motivo novo) e `backend/tests/ui_detector.py` (ganhou o perfil da base do Brasil, fechado até a pessoa pedir).
  Nenhum teste foi afrouxado.

### 2026-11-13 · Detector de Sinais na Proposta V3: níveis moderado, elevado e crítico pela régua comum, lista de quatro colunas, critérios em frases e "Entenda" (comando V23, Partes A e B)
- **Classificação (regra 1):** mudança de comportamento pedida pelo responsável no comando V23 (13/11/2026, seções 1 a 3, com o
  Anexo A salvo em [Detector e Simulador V3](DETECTOR_E_SIMULADOR_V3.md)). Decorre do pedido (escopo). Na compatibilidade, o nível
  do alerta continua sendo a **divergência aprovada D-A** da SPEC (CFG-NOR, 4.4.19), só no Detector, agora com os nomes da decisão
  2 de 13/11/2026: moderado, elevado e crítico; "alerta" para os três níveis, sempre com o tipo de critério (substitui, nesse
  ponto, a decisão 1 do V22); e "sem comparações suficientes" no lugar de "sem classificação" e de "não calibrado". **Mudança
  prevista, com a divergência aprovada estendida pelo responsável.** A SPEC não foi alterada.
- **Antes (V2.2):**
  - intensidade do sinal "atenção, alta, crítica", com "limites provisórios"; "alerta" só para a perda com magnitude e
    excepcionalidade; excepcionalidade = P(X ≤ x) ≤ 1% ou 0,1% entre as transições anteriores da célula porte × intervalo, com 100
    ou 1.000 transições no mínimo, em sete faixas de porte (a última, "300 ou mais");
  - sinal 3 com "forte" e "muito forte", sem intensidade; sinal 4 descritivo; sinal 5 descritivo; sinal 6 com alta e crítica; sinal
    7 com atenção e alta (crítica "não calibrável"); sinais 8 a 10 como "sinais observados" por limites fixos (queda de 10% e 20%
    da taxa; 10, 15 e 25 pontos de percentil; 15 e 25 pontos do índice), sem intensidade;
  - estados como unidade e conjuntos sem intensidade (a comparação era só municipal);
  - a tela era uma tabela de nove colunas (condição estrutural, trajetória, ritmo e instabilidade, comparação relativa, contexto
    geográfico, sinais combinados, qualidade do registro e última observação), com o resumo por fenômeno, os filtros por fenômeno,
    por porte e pelo nome, a ordem num seletor, a janela com início e fim na linha de controles, as bolhas como vista inicial e o
    mapa com os territórios do fenômeno em destaque e os municípios de referência do contexto vazados;
  - "Parâmetros" numa grade de campos com rótulos técnicos ("Alta: incomum até (% das transições)"); cada fenômeno abria os sete
    campos de uma vez.
- **Agora (V3):**
  - **níveis:** moderado (1 em cada 20, com pelo menos 19 comparações), elevado (1 em cada 100, com 99) e crítico (1 em cada
    1.000, com 999), sempre escritos e com o tipo de critério ("comparado com a base" ou "por convenção"); além deles, "sem
    alerta", "sem comparações suficientes" (com quantas comparações há e quantas o nível pede) e "sem nível" (conjunto);
  - **régua comum** (`backend/reguas.py`): raridade = (mudanças anteriores iguais ou piores + 1) ÷ (total + 1), só com o passado,
    por porte (dez faixas: as de antes até 299 e, acima, 300–999, 1.000–2.999, 3.000–9.999 e 10.000 ou mais) e com o mesmo tempo
    entre registros; quando faltam comparações, a faixa junta-se às vizinhas e, só no moderado, a todas as faixas, com a mudança
    padronizada pelo tamanho (θ estimado só com o passado);
  - **os 12 sinais com os padrões da tabela B.2:** 1–2 por convenção (1 ou zero, crítico; 2–3, elevado; 4–5, moderado), com a
    histerese de antes; 3 por convenção (2 quedas e 10%, 3 e 20%, 4 e 30%); 4 moderado quando a classe se repete em 2 anos
    (exploratório); 5 moderado pela raridade do índice; 6 pela raridade, com tamanho mínimo (2 e 10%; 2 e 20%; 3 e 30%); 7
    moderado por convenção, elevado e crítico também pela raridade (patamar de pelo menos 20); 8 a 10 pela raridade da variação
    em 2 anos (porte pelo número no início da janela; pelo menos 20 no início; população comparável); 11 só contexto; 12 sem soma;
  - **um nível por território** (o maior entre os sinais, sem soma nem índice), com o porquê; os sinais da mesma queda contam
    como um evento, e a tela diz isso; **aviso da base** quando as quedas raras de uma data passam do triplo do esperado;
  - **estados como unidade com régua própria** (a base dos estados); conjuntos sem nível, com os fatos e o motivo;
  - **tela:** lista de quatro colunas (Território · Alerta · Por quê · Último registro); resumo dos níveis, clicável como filtro;
    filtros numa linha (Até, Nível, Sinal e Buscar); visões Lista (padrão), Mapa (os pontos pelo nível, com a legenda escrita) e
    Gráfico (as bolhas da distância e da taxa, pelo nível); detalhe com a série e os 12 sinais em quatro grupos (Quantos há, Como
    mudou, Comparado com outros, Onde fica), mais Juntos, cada sinal com o nível, uma frase e o "Entenda"; a explicação completa
    (os sete campos) abre por sinal; no celular, a lista vira cartões;
  - **"Ajustar critérios":** os limites em frases, com os campos dentro delas; trocar um valor torna a configuração
    **exploratória** (aviso no alto, nota nos textos e coluna nas exportações), e "Voltar ao padrão" fica sempre à vista;
  - **"Entenda"** (componente novo, `frontend/src/Entenda.tsx`): escondido; abre com o mouse, com um toque ou pelo teclado; fecha
    ao sair; duas ou três frases e um exemplo com números, do motor; "Ver explicação completa";
  - **API (`POST /api/detector`, versão `DETECTOR-SINAIS/V3/1`):** o mesmo endereço; os campos que a resposta já trazia
    continuam, com os valores da V3 (as classes passam a `moderado`, `elevado` e `critico`; `sinal`, nos sinais 3 e 8 a 10,
    repete o nível); entram `alerta` em cada linha, `resumo.niveis` e `resumo.com_nivel`, `niveis`, `grupos`, `portes`, `entenda`,
    `aviso_da_base`, `calibracao_dos_estados`, `fonte.rotulos`, a régua por nível em `calibracao` e, no detalhe, `linha` e, em
    cada sinal, `nivel`, `estado_do_nivel`, `criterio_do_nivel`, `entenda`, `exploratorio` e `sem_comparacoes`. Os nomes dos
    critérios em `parametros` são os da tabela B.2 (por exemplo, `perda.elevado_um_em` no lugar de `perda.alta_alfa`): um pedido
    com um nome antigo é recusado em 422, como qualquer critério desconhecido;
  - **Simulador:** a hipótese do cenário usa os níveis novos ("o território seria Crítico em “Poucos médicos”"; "pode ficar entre
    elevado e crítico" quando a faixa cruza um limite), com o rótulo "hipótese do cenário"; o aviso de quem veio do Detector diz
    "Sinais com nível lá: …".
- **Saiu da tela, de propósito (seção B.3):** o filtro por porte e o seletor de ordem (a ordem ficou nos cabeçalhos da lista); o
  início da janela foi para "Ajustar critérios" ("Considerar os registros desde"); o resumo por fenômeno deu lugar ao resumo dos
  níveis (o filtro "Sinal" diz quantos territórios têm nível em cada sinal); no mapa, saíram os municípios de referência do
  contexto, vazados (a distância continua no Gráfico e no detalhe); os sinais sem nível deixaram de ter nome próprio ("sinal
  forte", "queda de posição").
- **Permanece:** o fato observado sempre à vista; zero confirmado e ausência de dado; a descontinuidade de registro (pico que
  volta, quebra de fonte e "verificar registro"); o patamar e o mínimo de 20; a classe do sinal 4 igual à da Análise de
  Tendência; o sinal 11 só como contexto, sem "isolamento" nem "desassistência"; a população comparável lida da base; o histórico
  de sinais (1 a 7); "Abrir no Simulador" e "Simular recuperação"; as exportações (CSV e JSON); o cálculo no motor, sem o
  provedor de IA; a ferramenta só na base do Brasil (as planilhas enviadas são a etapa seguinte do comando); o assistente
  recusando "crítico" sem critério, fora do Detector.
- **Pendente, por falta de dado:** a Proposta V3 pede o mapa "com divisas". O produto não tem a malha territorial (só as
  coordenadas dos municípios), e trazê-la é um arquivo de dados novo, fora da autorização do comando. O mapa mostra os pontos
  pelo nível e a sigla do grupo de cima junto aos pontos dele, e a tela diz que a base não tem as divisas.
- **Motivo:** decisões 1 a 3 e 7 do comando V23 (Proposta V3 aprovada em 13/11/2026).
- **Documentação e testes:** [Detector de Sinais](DETECTOR_DE_SINAIS.md) (reescrito, com o estudo de calibração refeito com a
  população nova), [README](../README.md), [interface](PAINEL_INTEGRADO_INTERFACE.md), [perfil da base](PERFIL_DA_BASE_DETECTOR_SIMULADOR.md)
  e `AGENTS.md` (o que `scripts/calibrar_detector.py` faz). Testes novos: `backend/tests/test_reguas.py`. **Testes reescritos
  porque o comportamento mudou de propósito (regra 3):** `backend/tests/test_detector.py`, `frontend/tests/detector.test.mjs` e
  `backend/tests/ui_detector.py` (agora também com a tela de celular e o toque); mudaram de valor `backend/tests/test_simulador.py`,
  `frontend/tests/simulador.test.mjs` e `backend/tests/ui_simulador.py` (os níveis e o rótulo da hipótese do cenário e o aviso de
  quem veio do Detector) e `frontend/tests/modoEscuro.test.mjs` (o contraste do nível elevado). Nenhum teste foi afrouxado: os
  valores foram refeitos com as regras novas, e os casos de antes continuam cobertos (a histerese, os empates, só o passado, o
  pico que volta, a quebra de fonte, a queda que persiste, a população comparável, os conjuntos e os estados).

### 2026-11-13 · Base do Brasil: a população passa a ser a série do Ministério da Saúde, 19 municípios têm o nome corrigido e a "comparação não habilitada" passa a ser lida da própria base (comando V23, Parte D)
- **Classificação (regra 1):** troca de dado versionado por pedido explícito do responsável (comando V23, seções 0, 1 e 5; decisão
  da pausa 1, em 13/11/2026, que também mandou usar os valores novos de Sergipe em 2024 e ampliou a autorização aos nomes de 19
  municípios). São mudanças de comportamento, dentro do escopo do pedido e compatíveis com a SPEC, que não fixa a fonte da
  população: define a densidade como a contagem dividida pela população do mesmo território. **Mudança prevista.** A SPEC não foi
  editada. Regra 2 (integridade dos dados): arquivos substituídos, manifesto regravado, diff revisto e mudança registrada; o
  passo 5 (os testes com dados reais no CI) depende do envio.
- **Antes:**
  - a coluna `população_estimada` da fonte municipal trazia uma série com um salto em 2018, os mesmos valores em 2021, 2022 e 2023
    e outra base em 2024; em 25 pares município × ano, janeiro e junho tinham valores diferentes;
  - 19 municípios tinham um nome diferente do oficial (por exemplo, PARATI, MOJI MIRIM e AUGUSTO SEVERO);
  - no Detector de Sinais, a variação em 2 anos dos fenômenos 8, 9 e 10 só era calculada em janelas dentro de 2014–2017 ou de
    2018–2021, anos fixos no motor; no último registro (jun/2024), "comparação não habilitada".
- **Agora, na base** (`Dados_Municipios_Brasil.csv`; 9.967.844 bytes, SHA-256 `4a81a28b7c1d…`; antes, 9.968.238 e
  `d244906e6d09…`; versão governada `faa54169c5b6…`; antes, `c4d82eeee4e4…`):
  - **população:** a série "Estudo de Estimativas Populacionais por Município, Idade e Sexo 2000-2025" (Ministério da Saúde,
    TabNet, acesso em 13/11/2026; arquivo exportado com SHA-256 `552841d5350e…`). O valor do ano vale para janeiro e junho, nos
    5.570 municípios; 111.292 das 122.534 linhas mudaram de valor;
  - **2024:** igual em 5.568 municípios. Canindé de São Francisco (33.491; antes, 27.885) e Poço Redondo (29.117; antes, 34.723),
    em Sergipe, ficam com os valores da série nova, que são os da tabela corrigida do IBGE de 30/12/2024 (POP2024_20241230); a
    base tinha os da tabela de 01/11/2024;
  - **nomes:** 19 municípios, nas 22 linhas de cada um, passam ao nome oficial atual do IBGE, no formato da base (a lista, com o
    código, o nome anterior e o atual, está em [DADOS_BRASIL_VALIDACAO.md](DADOS_BRASIL_VALIDACAO.md)). Em todos, o IBGE e o
    Ministério coincidem. A busca pelo nome anterior continua achando o município: "Parati" acha PARATY (RJ) nas buscas por nome das telas (a árvore da seleção, a seleção por critérios, o agrupar, a
    Escolha dos territórios, a tabela, o mapa, o Detector e o Simulador) e na conversa, e o que aparece é sempre o nome atual.
    Os nomes anteriores ficam numa tabela do motor (`backend/nomes_anteriores.py`), chegam às telas nos campos novos
    `former_names` (catálogo) e `nomes_anteriores` (itens do painel e linhas do Detector, só nesses 19 municípios) e nunca
    viram linhas da base; um nome anterior igual ao nome atual de outro município continua homônimo, como antes ("Santarém"
    traz o do Pará e JOCA CLAUDINO, na Paraíba);
  - **nada mais mudou no arquivo**, conferido linha a linha: região, UF, código, coordenadas, categoria, datas e quantidade;
  - a camada de coordenadas (`dados/brasil/complemento_coordenadas.json`) passa a se referir à nova versão (`aplica_se_a`), com
    os mesmos seis pontos (SHA-256 da camada, `1929129964a0…`; antes, `4fac87444778…`), como na correção de 25/10/2026: sem isso,
    ela ficaria `incompativel`, e os seis municípios de ponto inválido na fonte perderiam a coordenada.
- **Agora, nos números:**
  - as densidades de 2014 a 2023 mudam em todos os níveis; as de 2024, só nos dois municípios de Sergipe (Canindé de São
    Francisco, de 1,69 para 1,40 por 1.000; Poço Redondo, de 0,55 para 0,65). A taxa do Brasil sobe de 0,8% a 1,5% de 2014 a 2023
    (em jun/2021, de 1,98 para 2,01); por estado, a mudança vai de −7,4% (SC, 2023) a +11,0% (AP, 2021); em 2023, 3.122
    municípios mudam mais de 5%;
  - a densidade do Brasil cresce **17,4%** de junho de 2021 a junho de 2024 (antes, 19,2%), no painel e na navegação por níveis;
  - a população do Brasil soma 202.400.797 em junho de 2015 (5.569 municípios; antes, 204.450.315) e 203.871.925 em 2016 (antes,
    206.084.130); a da Paraíba em 2016, 3.957.455 (antes, 3.999.415);
  - **Análise de Tendência por densidade:** com as 22 competências, 12 municípios ficam em Crescimento (antes, 7), e 7 estados
    (antes, 6); na série anual de junho, 116 municípios em Crescimento e 3 em Declínio (antes, 118 e 2); no Amazonas, de junho de
    2021 a junho de 2024, 12 municípios com classe e 50 sem classificação por mudança de direção (antes, 24 e 38), porque a
    população deixou de se repetir.
- **Agora, no Detector de Sinais:**
  - os **trechos de população comparável vêm da própria base** (`comparativos.populacao_comparavel`): em cada passagem de ano, a
    base inteira é olhada, e o trecho termina quando a população se repete em metade da base ou mais, ou salta em 5% dela ou
    mais (pelo menos 3 territórios), e isso foge do comum nas outras passagens. Alguns territórios parados ou com salto não
    desligam a comparação (decisão do responsável de 13/11/2026);
  - com a população nova, **a base inteira é um trecho só (2014–2024)**: nenhuma data fica com "comparação não habilitada". Em
    jun/2024, a janela de jun/2022 a jun/2024 vale: 244 municípios com queda da taxa, 358 com queda de posição e 174 com
    defasagem ante a referência (sinais observados, sem intensidade), e os sinais combinados passam de 262 para 363. Com a
    população anterior, a mesma leitura reproduz 2014–2017 e 2018–2021;
  - o contexto geográfico de datas anteriores a 2024 muda com as taxas (em jun/2021, 1.670 municípios atendem ao critério;
    antes, 1.720; Manaus fica a 752 km de Porto Velho; antes, a 424 km de Jacareacanga); o de 2024 não muda;
  - quando a janela não cabe num trecho (outras bases), o motivo vem do motor, com os anos ("a população de 2024 muda de patamar
    em boa parte da base"); a resposta da rota traz `comparacao.trechos` lidos da base e o campo novo `comparacao.motivo`.
- **Permanece:** as contagens, os códigos, as coordenadas, as datas e as fontes estadual e nacional; tudo o que usa só a contagem
  (os fenômenos 1 a 7 do Detector, o Simulador de Cenários e as faixas dele); os números de junho de 2024 fora dos dois municípios
  de Sergipe (o Brasil com 2,36 por 1.000; os 2.002 municípios que atendem ao critério do contexto); as regras BR-POP-JUNHO-1 e
  UF-POP-MUNICIPIOS-1; os limites provisórios e a falta de intensidade dos fenômenos 8 a 10; os campos das respostas (o
  `comparacao.motivo` é acréscimo); nada vai ao provedor de IA. Quatro nomes que diferem do arquivo do Ministério só por hífen
  ou apóstrofo e onze que diferem só do IBGE ficaram como estavam (fora da autorização).
- **Motivo:** decisão 6 do comando V23 e decisão do responsável na pausa 1 (13/11/2026).
- **Documentação e testes:** [validação da base](DADOS_BRASIL_VALIDACAO.md) (a fonte, a conferência, o que mudou, a lista dos
  nomes e a identidade nova), [Detector](DETECTOR_DE_SINAIS.md) (os trechos lidos da base e a fotografia dos fenômenos 8 a 11
  refeita), [perfil da base](PERFIL_DA_BASE_DETECTOR_SIMULADOR.md), [Simulador](SIMULADOR_DE_CENARIOS.md),
  [V3](DETECTOR_E_SIMULADOR_V3.md) (o Anexo A do comando, salvo com a fonte corrigida), `README.md`, `PAINEL_INTEGRADO.md`,
  `ABRANGENCIA_TERRITORIAL.md` e `BLOCO2_ETAPA2_CRITERIOS_INTEGRACAO.md`. **Testes que mudaram de valor por causa da troca, de
  propósito (regra 3)**, todos com a base versionada, com os valores novos calculados em leitura com as funções do produto:
  - `test_real_data.py`: os nomes repetidos (11.462 registros em 5.280 grupos; antes, 11.528 e 5.324); as contagens de
    Crescimento e Declínio por densidade (12; 116 e 3); e a âncora de Anamã, cuja densidade em float chega agora à mesma classe
    (as velocidades deixaram de ser exatamente iguais; a aritmética exata segue coberta em `test_trend.py`);
  - `test_levels_real_data.py`: as densidades do Brasil em jan/2016, jan/2017 e jan/2020, as populações de 2015 e 2016, a do
    251365 em junho de 2016 (2.584) e a da Paraíba; a regra "nunca a população de janeiro" passa a ser conferida em 2015,
    porque em 2016 janeiro e junho somam o mesmo;
  - `test_painel_tendencia.py`: as velocidades de Manaus (18 e 3), os estados (7 e 20) e os junhos de 2021 a 2024 no Amazonas;
  - `test_painel_pagina.py` e `ui_navegacao.py`: a variação da densidade do Brasil desde jun/2021 (17,4%);
  - `test_detector.py`: os fenômenos 8 a 12 com a base versionada (jun/2024 com a comparação; os valores de jun/2021) e, nas
    séries sintéticas, os trechos lidos da base (o salto e a repetição na base inteira; um território parado ou com salto não
    desliga) e a rota com a população constante (um trecho só); `ui_detector.py` (jun/2024 com a comparação);
    `frontend/tests/detector.test.mjs` (os trechos e o motivo na leitura da resposta).
  Nenhum teste foi afrouxado. Testes novos da busca pelo nome anterior:
  `backend/tests/test_nomes_anteriores.py` (a tabela, o apelido que não repete o nome atual e os dois caminhos da conversa),
  `test_levels_real_data.py` (os 19 municípios com `former_names` no catálogo da base versionada),
  `frontend/tests/painel.test.mjs` e `detector.test.mjs` (o texto da busca) e `ui_simulador.py` ("Parati" na árvore).
- **Limites declarados:** os testes não foram executados (o CI é o único ambiente de verificação, e o envio aguarda autorização);
  os conjuntos de conversa adversarial (`test_dialogo_adversarial.py`), que têm metas de 90% por categoria e casos com classes
  de tendência por densidade, só serão conferidos no CI.

### 2026-11-13 · Textos do Detector e do Simulador: estados com a preposição certa, "+ Conjunto A" e o critério do contexto geográfico (comando V23, pendências do V22)
- **Classificação (regra 1):** os três ajustes de texto da revisão da etapa 5 do V22, pedidos pelo responsável na seção 0 do comando
  V23 (13/11/2026). São mudanças de comportamento (textos de tela e de resposta da API), dentro do escopo do pedido e compatíveis
  com a SPEC, que não trata desses textos. **Mudança prevista.**
- **Antes:**
  - a referência do fenômeno 10 saía como "demais municípios de Amazonas (soma municipal, sem MANAUS (AM))", e os textos a punham
    dentro de outros parênteses; no Simulador, as premissas diziam "crescimento do estado de +6,21% ao ano (Amazonas)", o estado
    como unidade aparecia como "Paraná (PR) (estado)", e a unidade da contagem vinha entre parênteses que já tinham parênteses;
  - o botão de referência de um conjunto dizia "+ Conjunto Conjunto A";
  - na tabela do Detector, a célula do contexto geográfico dizia "mais longe que 99% dos municípios que não atendem ao critério", e
    o critério só aparecia na nota acima do gráfico.
- **Agora:**
  - **estados:** "demais municípios do Amazonas (soma municipal)", "demais municípios do Acre e do Amazonas (soma municipal)" e
    "demais estados (soma das contagens estaduais)", com a preposição que o Agente já usa no nome dos grupos; os textos do fenômeno 10
    dizem "a dos demais municípios do Amazonas (soma municipal)", sem parênteses dentro de parênteses; no Simulador, "crescimento do
    Amazonas de +6,21% ao ano", "Paraná (estado)", o aviso "As contagens têm unidades diferentes: no território, …; na referência,
    …. A comparação é entre esses quantitativos." e, na lista das referências do cálculo, a unidade depois de "Contagem:";
  - **conjuntos:** "+ Conjunto A"; a referência chama-se "Conjunto A" (um nome próprio ganha a palavra na frente: "Conjunto Sul");
  - **contexto geográfico:** o cabeçalho da coluna traz "município mais próximo com 2,36 médicos por 1.000 habitantes ou mais", e
    a célula, "mais longe que 99% dos municípios abaixo de 2,36 médicos por 1.000 habitantes" (ou "taxa de 2,36 médicos por 1.000
    habitantes ou mais", para quem atende ao critério), com a taxa do critério na data avaliada.
- **Permanece:** os cálculos, os valores, os campos das respostas (só o conteúdo de `referencia.rotulo`, dos textos e dos avisos
  mudou), o campo `estado_da_deriva`, os nomes dos territórios ("MANAUS (AM)", "Amazonas (AM)") e o nome do grupo ("Municípios do
  Amazonas").
- **Motivo:** revisão das capturas da etapa 5 pelo responsável.
- **Documentação e testes:** [Detector](DETECTOR_DE_SINAIS.md) e [Simulador](SIMULADOR_DE_CENARIOS.md). **Testes que mudaram porque
  o texto mudou de propósito (regra 3):** `backend/tests/test_detector.py` (os rótulos da referência e a frase do índice),
  `test_simulador.py` (as premissas e o aviso das unidades), `ui_detector.py` (o cabeçalho da coluna e a célula), `ui_simulador.py`
  ("Paraná (estado)"), `frontend/tests/detector.test.mjs` (a célula e o cabeçalho com o critério) e `simulador.test.mjs` (o nome do
  conjunto). Nenhum teste foi afrouxado.

### 2026-11-11 · Comparativos e integração do Detector e do Simulador: fenômenos 8 a 12, referências, planejamento inverso e "Simular recuperação" (comando V22, etapa 5)
- **Classificação (regra 1):** implementa a etapa 5 do comando V22 (seções 9.2, fenômenos 8 a 12, 10.5 e planejamento inverso, e a
  ligação entre as ferramentas), mais os pedidos do responsável de 10/11/2026 (os fenômenos 8 a 12 e as referências também em
  gráfico ou mapa, com os componentes que o Agente já tem; o Brasil como referência e como território simulável). São mudanças de
  comportamento, dentro do escopo do comando e compatíveis com a SPEC e com as divergências já aprovadas: a intensidade do sinal
  só no Detector (decisão D-A: os fenômenos 8 a 10 **não** ganham intensidade, porque os limites deles não foram validados); a
  projeção só no Simulador (decisão 2 do comando); "Simular recuperação" com a meta como hipótese editável e sem palavras de
  recomendação (decisão D-B); e a linguagem simples (decisão D-C). **Mudança prevista.** A SPEC não foi editada.
- **Antes:**
  - o Detector de Sinais mostrava os fenômenos 1 a 7 (o núcleo), em tabela de seis colunas, com seis itens nos detalhes;
  - o Simulador de Cenários simulava municípios, estados como unidade e conjuntos, sem o Brasil, sem referências de comparação e
    sem planejamento inverso; as duas ferramentas não se ligavam;
  - o assistente de conversa recusava a projeção e sugeria a tendência e a série temporal.
- **Agora, no Detector de Sinais** (versão `DETECTOR-SINAIS/V2.2/2`):
  - os **fenômenos 8 a 12**: a taxa de médicos por 1.000 habitantes e a variação dela em 2 anos, com a decomposição (8); o
    percentil pela taxa num universo fixo na janela (9); o índice ante a referência na mesma unidade e sem o território (10); a
    distância em linha reta até o município mais próximo com taxa igual ou maior que o critério, a taxa do Brasil na data (11); e
    as combinações pré-definidas de sinais, sem índice geral (12). Os fenômenos 8, 9 e 10 são **sinais observados** (forte,
    muito forte, queda de posição), com limites provisórios e **sem intensidade**; abaixo de 20 médicos no início da janela,
    descritivos; o 11 é só contexto;
  - a variação em 2 anos só é calculada em janelas inteiras dentro de 2014–2017 ou de 2018–2021 (população comparável). Fora
    disso, **"comparação não habilitada"**, com o nível da data à vista: é o caso do último registro, jun/2024;
  - a tabela passa a ter **nove colunas** (entram "Comparação relativa", "Contexto geográfico" e "Sinais combinados"), quatro
    filtros de fenômeno novos e quatro contagens novas no resumo; os detalhes listam os 12 fenômenos (11 itens) e ganham a
    **série da taxa**, com a da referência tracejada;
  - acima da tabela, o **gráfico de bolhas** (a distância e a taxa; a vista inicial) e o **mapa dos sinais**, com os componentes
    do Agente e só com os valores e as coordenadas do motor; "Só a tabela" os esconde;
  - quatro grupos novos de parâmetros exploratórios (taxa por habitante, posição relativa, defasagem e o critério do contexto);
  - nos detalhes, **"Abrir no Simulador"** e, para quem está abaixo do patamar anterior, **"Simular recuperação"**;
  - a rota responde também com `comparacao`, `coordenadas`, os campos novos de cada linha e, no detalhe, `comparativo`; o CSV
    ganha 23 colunas, e o JSON do método, `comparacao_relativa`; a limitação `COMPARACAO_SO_COM_POPULACAO_COMPARAVEL` acompanha
    toda resposta.
- **Agora, no Simulador de Cenários** (versão `SIMULADOR-CENARIOS/V2.2/2`):
  - o **Brasil** entra como território, só no Simulador (a contagem nacional; padrão provisório: a taxa composta de 3 anos; sem
    faixa); "Aplicar à seleção principal" não o leva, e a tela diz isso;
  - **referências de comparação**, até 5: um município, um estado, o Brasil, um conjunto da seleção local ou um valor da pessoa;
    fixas ou dinâmicas; por quantidade ou por taxa com a população constante (hipótese declarada). Cada cenário traz a diferença,
    a razão, o índice e o alcance ("alcança em…", "já está no nível…" ou **"Não alcança no horizonte simulado"**, sem data
    inventada), com os avisos de sobreposição e de unidade; no gráfico, a curva de cada referência que cabe na escala;
  - **planejamento inverso** por cenário: a meta hipotética (um número de médicos, o patamar anterior ou uma referência) e o
    calendário; o motor devolve o menor número inteiro de médicos por evento, a conta sem arredondar e o cenário simulado com o
    acréscimo. O texto termina com "É uma conta condicional às hipóteses do cenário, não um plano." O acréscimo só entra no
    cenário por "Usar como intervenção deste cenário";
  - a **hipótese derivada da simulação**, num painel à parte e só quando é pertinente: a dependência de poucos médicos que o
    valor do cenário teria. Nenhum teste de evento observado é aplicado a curvas simuladas;
  - aberto pelo Detector, o Simulador fica só com aquele território na seleção local (que não acompanha a principal nem a
    altera), com o aviso da origem; em "Simular recuperação", abre na etapa das intervenções, com a meta de voltar ao patamar;
  - o CSV dos resultados ganha quatro colunas (a meta, os médicos por evento, os eventos e a intensidade da hipótese derivada);
    há um CSV das comparações; o cenário exportado leva o Brasil, as referências, a métrica e o planejamento.
- **Agora, na conversa:** a recusa de projeção continua (AT-04) e, na base do Brasil, indica o caminho: "Para montar cenários
  hipotéticos, que não são previsão, há o Simulador de Cenários, na linha Ferramentas da área de análise: nele, você escolhe o
  método, as hipóteses e a data final."
- **Permanece:** os fenômenos 1 a 7, a calibração, as marcas de registro e o histórico de sinais (que cobre só o núcleo); a
  intensidade só onde havia; os métodos M0 a M3, as intervenções, a retroprojeção e as faixas de 80% do Simulador; o texto fixo de
  cenário; a seleção principal, que só muda por "Aplicar à seleção principal"; as rotas existentes e os contratos delas (os
  campos novos são acréscimos); a recusa de previsões livres pela conversa e pela guarda de fidelidade; com uma planilha enviada,
  as ferramentas desligadas, e a recusa de projeção sem citar o Simulador; nenhum dado vai ao provedor de IA; a base não mudou.
- **Motivo:** etapa 5 do comando V22 e pedidos do responsável na pausa 2 (10/11/2026).
- **Limites declarados:** os limites dos fenômenos 8 a 10 não têm validação (a fotografia de 11/11/2026 mostra que a queda de 10%
  da taxa atinge de 9% a 21% dos municípios avaliados: é pouco seletiva); a regra da população comparável também foi aplicada à
  variação do fenômeno 10, por decisão conservadora; a comparação por taxa vale só com a população constante; a referência
  dinâmica usa o método padrão provisório do nível dela; o planejamento inverso é uma conta, não um plano.
- **Documentação e testes:** [Detector](DETECTOR_DE_SINAIS.md) (os 12 fenômenos, a população comparável, o gráfico e o mapa, a
  rota e a fotografia), [Simulador](SIMULADOR_DE_CENARIOS.md) (o Brasil, as referências, o planejamento inverso, a hipótese
  derivada, a rota e as exportações), [área de análise](PAINEL_INTEGRADO_INTERFACE.md), [diálogo governado](DIALOGO_GOVERNADO.md),
  [perfil da base](PERFIL_DA_BASE_DETECTOR_SIMULADOR.md) e `README.md`; `scripts/calibrar_detector.py` ganhou a fotografia dos
  fenômenos 8 a 11, e `scripts/capturar_telas.py`, as telas 25 a 39. Testes: `backend/tests/test_detector.py` (séries sintéticas
  com população e coordenadas, a rota e a base versionada), `test_simulador.py` (o Brasil, as referências, a taxa, o planejamento
  inverso reaplicado, a hipótese derivada, as recusas e a base versionada), `test_dialogo.py` (a indicação do Simulador só na
  base do Brasil), `frontend/tests/detector.test.mjs` e `simulador.test.mjs`, e os roteiros `ui_detector.py` e `ui_simulador.py`.
  **Testes que mudaram porque o comportamento mudou de propósito (regra 3):** as dimensões de uma avaliação passam a ter cinco
  chaves; a lista de fenômenos, 11 itens; as limitações da resposta, três; os cabeçalhos da tabela, nove; a lista de filtros,
  treze; e o CSV dos resultados do Simulador, quatro colunas a mais. Os catálogos sintéticos das rotas ganharam populações e
  coordenadas diferentes e outra contagem nacional, para a taxa e a distância terem o que conferir; nenhuma asserção anterior
  dependia desses valores. Nenhum teste foi afrouxado.

### 2026-11-11 · Correção do CI das etapas 3 e 4 do V22 (execução 42895759046)
- **Classificação (regra 1):** correção de três falhas da primeira execução no CI dos commits das etapas 3 e 4. Duas mudam o que a
  tela mostra (mudança de comportamento, dentro do escopo do comando V22 e sem contrariar a SPEC: prevista); a terceira é só de
  teste.
- **Antes (no envio de 10/11/2026):**
  - na série do Detector, o registro que sai de uma quebra de fonte levava a marca "verificar registro" (Brasília, jan/2018: 4.070
    → 8.851), embora o registro do território já tratasse esse salto como parte da quebra (job `dados-reais`,
    `test_real_distrito_federal_quebra_de_fonte`);
  - com uma planilha enviada, o motivo das ferramentas desligadas dizia "usam a base do Brasil", e a regra de 28/10/2026 não
    admite o vocabulário da base brasileira com uma planilha, que pode ser de outro país (`ui_planilha_ficticia.py`).
- **Agora:**
  - o registro que sai da quebra de fonte não leva "verificar registro" na série: o salto é a própria quebra; um salto fora dela
    continua marcado;
  - o motivo das ferramentas com uma planilha é "O Detector e o Simulador funcionam só com a base de médicos que vem com o Agente
    (registros de janeiro e junho de 2014 a 2024). Com uma planilha enviada, não estão disponíveis."
- **Permanece:** o registro do território ("descontinuidade de registro", com a quebra de jan/2014 a jun/2017), a janela que
  começa depois da quebra, as marcas do pico que volta e de "verificar registro" fora da quebra; os botões desligados com uma
  planilha; a mensagem da rota para quem a chama sem a base do Brasil.
- **Motivo:** falhas do CI. Conclusão sobre cada teste (regra 3): nos dois primeiros, o defeito era do produto, e os testes
  ficaram como estavam; no terceiro (`ui_pagina_unica.py`, em três suítes), o defeito era do teste novo de 10/11/2026, que lia como
  texto do botão redondo o anúncio para leitores de tela de um passo anterior ("Caixa da conversa movida."); a asserção passou a
  olhar o texto à vista do cabeçalho da caixa, sem afrouxar o que confere (o botão sem texto, redondo e arrastável).
- **Documentação e testes:** [Detector](DETECTOR_DE_SINAIS.md) e [área de análise](PAINEL_INTEGRADO_INTERFACE.md). Testes: o caso
  sintético da saída da quebra em `test_detector.py` (antes, só a base versionada o pegava); o motivo das ferramentas, por
  extenso, em `ui_planilha_ficticia.py`; a asserção corrigida em `ui_pagina_unica.py`.

### 2026-11-10 · Ajustes da conferência da pausa 2 do V22: caixa da conversa redonda, conjuntos e intervenções no Simulador e textos do Detector
- **Classificação (regra 1), pela leitura, antes de codar:** textos e uma forma de tela pedidos pelo responsável na conferência
  das capturas da pausa 2 (10/11/2026): mudança de comportamento. *Escopo:* decorre do pedido. *Compatibilidade:* não contraria a
  SPEC nem as divergências aprovadas (o Detector e o Simulador continuam nos limites das decisões D-A e 2; o rótulo da soma segue
  RQ-REP-14). Mudança prevista.
- **Antes:**
  - a caixa da conversa minimizada mostrava o rosto, "Assistente" e o botão que a abria, e cobria campos no canto da tela (o
    "Buscar" do Detector);
  - na tabela do Simulador, um conjunto aparecia com o método "último valor com o crescimento do estado", e a faixa dele não
    era marcada como aproximação na tabela;
  - a tela e o texto do cenário não diziam que a intervenção vale para cada território: cada um recebia a quantidade inteira,
    inclusive estados como unidade e conjuntos, sem aviso;
  - depois da primeira alteração na seleção do Simulador, só o texto do alto da etapa dizia que ela era só do Simulador;
  - no Detector, a linha do afastamento de patamar dizia "sem base para dizer se é muito incomum" logo abaixo de "Alta", e o
    fenômeno 4 dizia "Sem desaceleração do crescimento (declínio)".
- **Agora:**
  - **caixa da conversa minimizada:** só o botão redondo com o rosto do agente, sem texto ("Abrir a conversa"; com um pedido em
    curso, o nome do botão diz isso e ele ganha o anel do destaque). Arrastar o botão move a caixa; o clique a abre; o foco do
    teclado acompanha o botão ao abrir e ao minimizar;
  - **Simulador, conjuntos:** na tabela, o método do conjunto é "soma das projeções dos membros (cada um com o crescimento do seu
    estado)" (na persistência, "cada um no último valor"; nos demais métodos, "soma das contagens dos componentes · …"), e a
    faixa leva o rótulo "aproximação" na tabela, no texto da faixa e na legenda do gráfico;
  - **Simulador, intervenções:** a etapa 3 avisa que cada intervenção vale para cada território do cenário, não para o total, com
    o número de territórios; a tabela repete o aviso; as contas da data final dizem "neste território"; o texto fixo do cenário,
    com mais de um território no pedido, diz "acréscimo de 5 médicos em cada território do cenário, em jun/2025, …" (ou "só nos
    territórios indicados"); as notas da resposta ganharam a frase. O cálculo não mudou;
  - **Simulador, cópia local:** junto de "Copiar de novo a seleção principal", o aviso de que a cópia deixou de acompanhar a
    seleção principal depois da alteração feita no Simulador;
  - **Detector:** "crítica: sem base para avaliar", na linha do patamar com intensidade alta; no fenômeno 4, "Não se aplica: a
    série está em declínio", "Não se aplica: a série não tem classificação de tendência", "Sem desaceleração: a série está em
    crescimento" ou "Sem desaceleração: o crescimento está acelerando".
- **Permanece:** os cálculos do Detector e do Simulador, as rotas e os contratos (a resposta de `/api/simulador` só ganhou uma
  nota e a frase nas premissas do texto); a caixa aberta, o arrasto pelo cabeçalho, as setas e o Home; o espaço reservado no fim
  dos painéis (`--espaco-da-conversa`).
- **Motivo:** conferência das capturas da pausa 2 pelo responsável (10/11/2026).
- **Documentação e testes:** [área de análise](PAINEL_INTEGRADO_INTERFACE.md) (a caixa minimizada),
  [Simulador](SIMULADOR_DE_CENARIOS.md) e [Detector](DETECTOR_DE_SINAIS.md). Testes: pytest (`test_simulador.py`, o texto com
  vários territórios e a nota; `test_detector.py`, a situação do fenômeno 4 em todas as classes da Análise de Tendência), Node
  (`simulador.test.mjs`, `detector.test.mjs`) e os roteiros `ui_pagina_unica.py` (o botão redondo, sem texto, arrastável),
  `ui_simulador.py` (o aviso da cópia, a intervenção por território e um conjunto importado, com a soma e a aproximação) e
  `ui_detector.py` (a situação do fenômeno 4).

### 2026-11-10 · Simulador de Cenários Territoriais: o núcleo, como exceção aprovada à exclusão de projeção da SPEC
- **Classificação (regra 1), pela leitura, antes de codar:** a etapa 4 do comando V22 (seção 10, sem o planejamento inverso e a
  seção 10.5) cria uma ferramenta, uma rota e textos novos: mudança de comportamento. *Escopo:* decorre do comando (seções 10, 11
  e 12) e do Anexo A (seções 2.5, 7, 8, 8.8, 9 e 11). *Compatibilidade:* a ferramenta contraria a SPEC, que exclui "projeção ou
  previsão (Caso 4)" da FAM-08 e, no AT-04, manda não projetar. **Divergência aprovada pelo responsável em 9/11/2026 (decisão 2 do
  comando V22; seção 2.5 do anexo), só no Simulador:** a ferramenta determinística projeta cenários rotulados como hipotéticos e
  condicionais, com o texto fixo de cenário; o assistente de conversa continua recusando pedidos livres de projeção ou previsão; a
  SPEC não é editada. O restante não contraria a SPEC: os níveis não se somam (RQ-DAD-30); a soma de um conjunto é rotulada como
  soma (RQ-REP-14); ausência de dado não é zero; nada vai ao provedor de IA; nenhuma rota existente muda.
- **Antes:** não existia Simulador. Nenhuma tela mostrava valores depois do último registro.
- **Agora:**
  - o botão **Simulador de Cenários**, na linha "Ferramentas" da navegação principal, ao lado do Detector de Sinais, abre a
    ferramenta no lugar do painel da aba e do desenho; só existe na base do Brasil (com uma planilha, o botão fica desligado, com o
    motivo, que agora cita as duas ferramentas);
  - o Simulador trabalha numa **seleção local**: uma cópia da seleção principal (municípios, estados como unidade e conjuntos, com
    a composição e a versão), que acompanha a principal enquanto não for alterada no Simulador; a busca acrescenta um município ou
    um estado como unidade só ali, e o "×" tira; o estado inteiro e os municípios dele não entram juntos; o limite é de 100
    territórios; a seleção principal só muda por **"Aplicar à seleção principal"**, um passo do Desfazer;
  - o fluxo tem quatro etapas (territórios em análise; base histórica e método; intervenções e horizonte; comparações e
    resultados), com o modo simples (um cenário) e o avançado (até 5 cenários, cada um com nome, método, janela e intervenções); o
    motor só é chamado por "Calcular os cenários", e os resultados ficam marcados como desatualizados depois de uma mudança;
  - os métodos da base do cenário são os da seção 8.8 do anexo: M0 (persistência, sempre como referência); M0d (persistência com a
    deriva do estado, o padrão provisório dos municípios, que volta ao M0, com aviso, sem a deriva); M1 (taxa composta com o tempo
    real, o padrão provisório dos estados como unidade, em 3 anos); M2 (Theil–Sen, com a diferença para o último registro à
    vista); M3 (Poisson com ligação log); e a taxa informada pela pessoa, como hipótese dela. Os registros de pico que volta e de
    quebra de fonte ficam fora do ajuste, com aviso. A média aritmética das taxas aparece só nas estatísticas históricas, nunca
    como método, cenário ou sugestão;
  - as intervenções (acréscimo ou retirada, pontual ou periódica, com a permanência em % ao ano como hipótese) somam-se à base,
    sem crescer com ela; a retirada acima do estoque devolve o cenário para revisão, sem valor;
  - a data final é livre (qualquer mês depois do último registro); os atalhos de 1, 2, 4 e 10 anos são só atalhos; os avisos de
    horizonte dizem a distância em palavras;
  - a **faixa de 80%** só aparece para o método padrão dos municípios, de 1 a 4 anos, pela retroprojeção com origens móveis da
    própria base, e acompanha a intervenção; a de 3 e 4 anos é rotulada como limite provisório; fora disso, "indisponível", com o
    motivo;
  - os resultados separam o observado (linha contínua, só nas datas reais), a base do cenário (tracejada), a intervenção
    (marcadores) e a faixa (banda); cada cenário traz o texto do modelo fixo "Cenário hipotético, não é previsão: com o método …
    e as premissas …, … teria N médicos em …. Base: registros até …", montado no motor;
  - a tela mostra que o registro mais recente é jun/2024, há quanto tempo ele é e que tudo depois dele é simulado; usa linguagem
    simples (decisão D-C);
  - o cenário é exportado e importado em JSON (`ADT-CENARIO/1`), e os resultados saem em CSV, com as versões do método e da base;
  - a rota nova `POST /api/simulador` entra nas vagas das operações pesadas e na lista das rotas com limite da tela; nada é
    registrado na sessão.
- **Permanece:** as análises existentes, o Detector, as rotas e os contratos de `/api/painel` e `/api/detector`; a recusa de
  projeção e previsão na conversa e na guarda de fidelidade; a base e o manifesto (só leitura); o provedor de IA fora dos cálculos.
  O planejamento inverso, as referências, a ligação com o Detector ("Simular recuperação") e a indicação do Simulador pela conversa
  ficam para a etapa 5 do comando.
- **Motivo:** comando V22 do responsável (9/11/2026), Eixo II, etapa 4, com a decisão 2 do comando e as decisões D-B e D-C de
  10/11/2026.
- **Documentação e testes:** [Simulador de Cenários Territoriais](SIMULADOR_DE_CENARIOS.md) (a tela, os métodos, a rota e o estudo
  de retroprojeção de 10/11/2026, com as faixas recalculadas); [área de análise](PAINEL_INTEGRADO_INTERFACE.md#ferramentas-do-comando-v22);
  README (a seção do Simulador e as duas divergências do comando V22 na lista de divergências). Testes: pytest
  (`test_simulador.py`, com os casos da base versionada no job `dados-reais`), Node (`simulador.test.mjs`) e o roteiro
  `ui_simulador.py`, registrado na suíte `base-versionada`. `scripts/calibrar_simulador.py` refaz o estudo (fora do CI) e
  `scripts/capturar_telas.py` ganhou as telas do Simulador.

### 2026-11-10 · Detector de Sinais Territoriais: o núcleo (fenômenos 1 a 7), com a intensidade do sinal como divergência aprovada
- **Classificação (regra 1), pela leitura, antes de codar:** a etapa 3 do comando V22 (seção 9) cria uma ferramenta, uma rota e
  textos novos: mudança de comportamento. *Escopo:* decorre do comando (seções 8, 9 e 11) e do Anexo A (seções 2.4, 4, 4.2 e 5).
  *Compatibilidade:* um ponto contraria a SPEC e foi levado ao responsável na pausa 1: a **intensidade do sinal** (atenção, alta,
  crítica) com limites pré-configurados, quando CFG-NOR (4.4.19) não traz critério normativo pré-configurado e o diálogo recusa
  "crítico" sem critério. **Divergência aprovada pelo responsável em 10/11/2026 (decisão D-A), só no Detector:** as classes são
  sinal analítico do indicador, com limites provisórios, nunca juízo de desassistência, de suficiência ou de prioridade; onde
  falta comparação, não há classe; fora do Detector, o assistente continua recusando "crítico" sem critério. O restante não
  contraria a SPEC: a desaceleração usa a própria função de CAP-TEN-01; os níveis não se somam (RQ-DAD-30); a soma de um conjunto
  é rotulada como soma (RQ-REP-14); nada vai ao provedor de IA; nenhuma rota existente muda.
- **Antes:** não existia Detector. Os fatos por território estavam nas análises (Distribuição, Tendência), sem a leitura de perda
  entre registros, patamar, declínio ou qualidade do registro.
- **Agora:**
  - o botão **Detector de Sinais**, na linha "Ferramentas" da navegação principal (acima das abas), abre a ferramenta no lugar do
    painel da aba e do desenho; ela usa a seleção em uso (municípios, estados como unidade e conjuntos) e só existe na base do
    Brasil (com uma planilha, o botão fica desligado, com o motivo);
  - a tela mostra a situação mais recente da janela (início e fim entre as competências reais), com a data do registro mais recente
    à vista, numa tabela de 50 linhas por página: território; condição estrutural; trajetória; ritmo e instabilidade; qualidade do
    registro; última observação; filtros por fenômeno, porte e nome; ordem por intensidade, nome ou número de médicos;
  - os detalhes de cada território trazem a série observada (só os registros reais, com as marcas de registro), os seis fenômenos
    do núcleo com sete campos (o que foi observado, qual critério, quanto difere do habitual, o que significa, o que não
    significa, limitações do dado e qualidade do registro) e o histórico de sinais, em que cada data é avaliada só com o que era
    conhecido nela;
  - as regras são as da seção 4.2 do anexo: escala estrutural com a mais grave das duas últimas observações e o impacto 100/N;
    declínio na série de junho (sinal observado, sem intensidade); desaceleração pela classe da Análise de Tendência nos 4
    junhos (a repetição é exploratória); instabilidade descritiva; perda abrupta com o fato sempre à vista e o alerta só com
    magnitude (arredondada para cima) e excepcionalidade por porte e intervalo de 5 ou 7 meses, contando empates, só com
    transições anteriores e com o mínimo de 100 ou 1.000; afastamento de patamar com 15% por dois registros como atenção, alta com
    a cauda de 1%, crítica não calibrável e descritivo abaixo de 20 médicos; descontinuidade de registro só para o pico que volta
    e a quebra de fonte; a queda grande que persiste continua alertável, com "verificar registro";
  - estados como unidade e conjuntos recebem os fatos e os indicadores descritivos, "sem classificação neste nível";
  - a tela usa linguagem simples (decisão D-C): "sem classificação", com o motivo, e "limites provisórios"; os termos técnicos
    ficam em "Qual critério", em "Como foi calculado" e nas exportações;
  - os parâmetros podem ser trocados como **configuração personalizada — exploratória**, com "Voltar aos padrões";
  - a tabela sai em CSV e o método em JSON, com a janela, as versões e a configuração;
  - a rota nova `POST /api/detector` (tabela ou, com `detalhe`, um território) entra nas vagas das operações pesadas e na lista
    das rotas com limite da tela; nada é registrado na sessão.
- **Permanece:** as análises existentes, as rotas e os contratos de `/api/painel`; a recusa de "crítico" sem critério na
  conversa; a base e o manifesto (só leitura); o provedor de IA fora dos cálculos.
- **Motivo:** comando V22 do responsável (9/11/2026), Eixo II, etapa 3, com as decisões D-A e D-C de 10/11/2026.
- **Documentação e testes:** [Detector de Sinais Territoriais](DETECTOR_DE_SINAIS.md) (a tela, a rota, as regras e o estudo de
  calibração de 10/11/2026, com o modelo nulo); [área de análise](PAINEL_INTEGRADO_INTERFACE.md#ferramentas-do-comando-v22);
  README. Testes: pytest (`test_detector.py`, com os casos da base versionada no job `dados-reais`), Node (`detector.test.mjs`) e
  o roteiro `ui_detector.py`, registrado na suíte `base-versionada`. `scripts/calibrar_detector.py` refaz o estudo (fora do CI) e
  `scripts/capturar_telas.py` ganhou as telas do Detector.

### 2026-11-10 · Textos da seleção mista, nomes sem sobreposição e a caixa da conversa compacta (conferência da pausa 1 do V22)
- **Classificação (regra 1), pela leitura, antes de codar:** os dez ajustes vieram da conferência das capturas da etapa 2 pelo
  responsável (10/11/2026). Todos mudam o que a pessoa vê (textos, nomes no desenho, contadores e a caixa da conversa) e dois mudam
  textos da API (`resumo.texto` de uma seleção com níveis diferentes e a nota dos estados). Passam nos dois testes: escopo, o
  pedido do responsável; compatibilidade, nenhum contraria a SPEC nem uma divergência aprovada (os níveis continuam sem soma e sem
  mistura nas medidas de posição, RQ-DAD-30; a frase-resumo continua só com segmentos copiados e conferidos; nenhum número muda).
- **Antes:**
  - o subtítulo dizia "Cada bolha é um município" mesmo com conjuntos e estados como unidade no gráfico; na Análise Espacial,
    "de cada município" mesmo com conjuntos na base;
  - o título não citava os conjuntos quando havia municípios ou estados na seleção ("em 35 municípios do Amazonas, no Pará
    (estado) e na Bahia (estado)"; na Espacial, "35 municípios do Amazonas"); só com conjuntos, "nos conjuntos escolhidos";
  - as notas dos estados diziam "os dois níveis nunca aparecem juntos" (na tela) e "Estados e municípios não aparecem juntos no
    mesmo gráfico nem são somados entre si" (na API), o que deixou de ser verdade com os níveis na mesma seleção;
  - na legenda de uma seleção mista, a camada dos municípios era "Municípios (e conjuntos de municípios):", embora os conjuntos
    fiquem fora dos grupos por posição;
  - na Escolha dos territórios da Análise Espacial, "35 municípios" e "35 municípios restam" não contavam os conjuntos da base; na
    árvore, um estado com municípios em conjuntos mostrava só "35 de 62 municípios", e esses municípios pareciam fora da seleção;
  - sem seleção, o painel direito dizia "Nenhum município marcado" (ou "Nenhum estado marcado"), e a barra do alto, "Nenhum
    território selecionado";
  - o foco da Análise Espacial mostrava a distância duas vezes ("769,16 km (distância geodésica do motor, em linha reta:
    769,1610826612391 km)");
  - a frase-resumo de uma seleção mista repetia "Em junho de 2024, o gráfico tem …" a cada nível;
  - os nomes das bolhas sem lugar livre ("Conjunto X (soma) · valor", as referências) eram desenhados uns sobre os outros; nos
    mini mapas, o nome de um conjunto ficava atrás dos pontos e podia cobrir pontos em destaque;
  - a caixa da conversa, minimizada, mantinha a largura inteira (o nome do agente e "Arraste pelo cabeçalho para mover") e cobria
    textos e botões do fim do painel direito da Seleção, como "Agrupar territórios selecionados".
- **Agora:**
  - o subtítulo nomeia os tipos presentes no desenho: "Cada bolha é um município, um conjunto ou um estado (como unidade)" (só os
    que houver; só com municípios, como antes); na Espacial com conjuntos, "de cada território" (também na nota abaixo do
    gráfico); a explicação da conversa ("Como ler") segue a mesma regra;
  - o título inclui os conjuntos, numa lista só, como o resumo da seleção: "em 35 municípios do Amazonas, em 12 conjuntos, no
    Pará (estado) e na Bahia (estado)"; na Espacial, "35 municípios do Amazonas e 12 conjuntos"; só com conjuntos, "em 3
    conjuntos";
  - as notas dos estados dizem que os dois níveis "nunca são somados nem misturados nos mesmos grupos" (na tela, base do Brasil e
    planilha) e, na API, "Estados e municípios nunca são somados entre si nem misturados nos mesmos grupos por posição." (na
    planilha, com os nomes dela);
  - a camada dos municípios na legenda é só "Municípios:";
  - na Escolha dos territórios, a seleção em uso, o que resta depois dos filtros e o que entra na base contam os conjuntos, como o
    passo "Base" ("12 conjuntos e 35 territórios individuais", "… restam", "… entram na base"); na árvore e na lista dos
    selecionados, o estado diz quantos municípios dele estão em conjuntos ("35 de 62 municípios · 27 em conjuntos"), a lista do
    estado repete a contagem, e cada um desses municípios leva a marca "em conjunto" (com o nome do conjunto no título);
  - sem seleção, o painel direito diz "Nenhum território selecionado", como a barra do alto;
  - o foco mostra a distância uma vez, no formato da tela ("769,16 km"): é a distância do motor, sem recálculo para o desenho; a
    precisão integral continua no CSV;
  - a frase-resumo de uma seleção mista abre com uma frase só ("Em junho de 2024, o gráfico tem 35 municípios, 12 conjuntos e 2
    estados como unidade.") e segue por nível, sem repetir a competência nem a contagem ("Entre os municípios, a densidade vai de
    …"; "Entre os estados como unidade, …"; com um estado só, "Estado como unidade: Pará (PA), densidade de …");
  - o nome de uma bolha que cobriria outro, à direita e à esquerda dela, não é desenhado: fica na dica (a bolha sob o mouse ou o
    foco, as marcadas, as referências e os conjuntos, nessa ordem, garantem o lugar antes), e a nota dos símbolos diz isso; nos
    mini mapas, o nome de um conjunto fica por cima dos pontos, com halo, acima do contorno ou, sem lugar, abaixo dele, e não
    cobre outro nome nem pontos em destaque (sem lugar, só na dica do contorno, com o aviso na legenda);
  - a caixa da conversa minimizada é compacta (o rosto, "Assistente" e o botão que a abre) e, no canto de sempre, o painel direito
    da Seleção e o painel lateral das análises terminam acima dela.
- **Permanece:** os números do motor (nada é recalculado na tela); a frase-resumo de um nível só; os grupos por posição só com as
  unidades de cada nível; a caixa da conversa aberta (o nome do agente, o arraste e a posição guardada); as dicas com todos os
  integrantes de um conjunto.
- **Motivo:** conferência das capturas da etapa 2 pelo responsável (10/11/2026), antes da etapa 3 do comando V22.
- **Documentação e testes:** [área de análise](PAINEL_INTEGRADO_INTERFACE.md#ajustes-de-10112026-conferência-da-pausa-1);
  [Painel integrado](PAINEL_INTEGRADO.md#níveis-na-mesma-seleção-comando-v22) (a frase-resumo e a nota);
  [Interface conversacional](INTERFACE_CONVERSACIONAL_INTEGRADA.md) (a caixa minimizada). Testes: Node (`painel.test.mjs`: o lugar
  com os conjuntos, o subtítulo com os tipos, os nomes omitidos e a prioridade; "Nenhum território selecionado" nos três testes
  que esperavam o texto antigo, que mudam de propósito), pytest (`test_painel_pagina.py`: a frase de abertura única) e os roteiros
  `ui_area_de_analise.py` ("Nenhum território selecionado") e `ui_navegacao.py` ("142 de 144 municípios · 2 em conjuntos").

### 2026-11-09 · Ajustes da Seleção V22 na conferência das capturas (Eixo I)
- **Classificação (regra 1), pela leitura, antes de codar:** os ajustes vieram da conferência das capturas da etapa 2 e decorrem
  das seções 2, 3, 6 e 7 do comando V22 (legendas, dicas, responsividade e contraste revistos; o foco numa base; "2 conjuntos e
  4 territórios individuais"; o painel direito sincronizado). Todos mudam o que a pessoa vê e passam nos dois testes (escopo: o
  comando; compatibilidade: nenhum contraria a SPEC nem uma divergência aprovada; nenhum número muda).
- **Antes** (no commit da Seleção V22, logo antes deste):
  - o mapa da seleção era esticado à largura do painel (letras e pontos grandes) e podia apertar a lista; os nomes dos conjuntos
    podiam sair do mapa ou se sobrepor;
  - as regiões abertas fechavam a cada volta à Seleção, e recolher a região de um estado com a lista aberta não a fechava;
  - o resumo e o título encadeavam "e … e …" ("35 municípios do Amazonas e 12 conjuntos e Pará (estado) e Bahia (estado)");
  - os critérios e o agrupamento, no painel direito, usavam o rodapé preso à página, que cobria campos;
  - no celular, a seta de um estado podia ficar sozinha numa linha;
  - na Análise Espacial, os conjuntos da base não eram territórios-base (sem ligação no gráfico, sem foco, "Base: 35" sem os
    conjuntos), o motivo dos estados de fora começava em minúscula, o título citava os estados que ficaram de fora, e a dica de
    uma base dizia "Abrir";
  - os estados como unidade de uma seleção mista não tinham o nome no gráfico;
  - o painel "Agrupar territórios selecionados" usava o test id `analise-agrupar`, o mesmo do seletor de grupos da Distribuição.
- **Agora:**
  - o mapa da seleção fica no tamanho dele (420 × 210), a lista guarda ao menos algumas linhas, e o painel rola por inteiro se
    faltar altura; um nome que cobriria outro fica só no título do contorno ou do ponto, e o nome do conjunto não sai do mapa;
  - as regiões abertas continuam abertas ao voltar à Seleção; recolher a região fecha também a lista aberta de um estado dela;
  - uma lista só: "35 municípios do Amazonas, 12 conjuntos, Pará (estado) e Bahia (estado)", também no título;
  - os critérios e o agrupamento rolam dentro do painel, com o mini mapa no alto e o rodapé no fim dele;
  - no celular, o nome fica ao lado da seta, e "Só o estado" vai para a linha de baixo, alinhado ao nome;
  - na Análise Espacial, os conjuntos da base são territórios-base (a referência e a distância pelo membro mais próximo, do motor,
    com a ligação no gráfico e no mapa e o foco), a linha acima do desenho diz "Base: 35 territórios individuais e 12 conjuntos ·
    … (o conjunto, pelo membro mais próximo)", o motivo começa em maiúscula, o título fala só do que a análise mede (também na
    Rotatividade), e a dica de uma base diz "Destacar a referência e a distância";
  - os estados como unidade de uma seleção mista levam o nome no gráfico, pela ordem do nível deles;
  - o painel de agrupar usa `analise-agrupamento` (o seletor da Distribuição continua `analise-agrupar`).
- **Permanece:** os números do motor e os pedidos (nada é recalculado na tela); o restante da Seleção V22.
- **Motivo:** conferência das capturas da etapa 2 do comando V22, antes da pausa 1.
- **Documentação e testes:** [área de análise](PAINEL_INTEGRADO_INTERFACE.md#seleção-do-comando-v22-09112026) (a árvore, o mini mapa
  e a Análise Espacial); Node (`painel.test.mjs`: o resumo e o lugar numa lista só; `areaDeAnalise.test.mjs`: o conjunto como
  território-base e a contagem da base); os roteiros `ui_criterios.py`, `ui_area_de_analise.py` e `ui_navegacao.py` com o test id
  `analise-agrupamento`; `scripts/capturar_telas.py` (a Distribuição com os quintis de cada nível, o Pará e a Bahia como unidade).

### 2026-11-09 · A Seleção do comando V22: árvore, estado como unidade, painel direito e níveis juntos (Eixo I)
- **Classificação (regra 1), pela leitura, antes de codar:** os itens das seções 2 a 7 e 11 do comando V22 foram classificados
  de uma vez. Todos mudam comportamento (telas, textos, fluxos, contratos da API e remoções) e passam nos dois testes:
  - *escopo:* decorrem do comando e das decisões 3, 4 e 5 do responsável (9/11/2026);
  - *compatibilidade:* nenhum contraria a SPEC nem uma divergência aprovada:
    - estados como unidade e municípios na mesma seleção preservam os níveis diferentes, cada um pela própria fonte e nunca
      somado ao outro (RQ-DAD-30); quantis, ordenação e grupos por posição ficam dentro de cada nível (CAP-DIS-02, CAP-SUB-02);
    - o conjunto reúne membros do mesmo nível (CAP-AGR-01); o conjunto de estados soma as fontes estaduais, rotulado como soma,
      com a possível dupla contagem (RQ-REP-14 e a divergência aprovada "Soma automática");
    - a remoção do "Ver por", dos modos e dos avisos coletivos e o "Confirmar seleção" são decisões do comando; o Desfazer
      continua;
    - as competências na ordem da data não contrariam nada (a função `chronological` da tela já ordenava assim).
  - Surgiram na implementação e passam nos mesmos testes (seção 2 do comando): o mapa com os estados como unidade numa seleção
    mista; o aviso dos estados que ficam fora da Rotatividade; os municípios de um estado dentro de um conjunto de estados
    bloqueados como os do estado como unidade (o motor recusa os dois juntos); `estados_unidade` recusado fora do nível
    municípios; os alvos de toque de 40 px na árvore; os textos que citavam "Agrupar territórios" passam a "Agrupar territórios
    selecionados".
- **Antes:**
  - A Seleção tinha os modos "Marcar na lista", "Por critérios" e "Agrupar territórios" no alto da coluna da esquerda; a árvore
    tinha a raiz Brasil ("todos os 5.570 municípios, em 27 estados") e as regiões abertas, com os estados em colunas; marcar o
    Brasil inteiro levava a ver por estado.
  - O "Ver por" (Estado | Município; numa planilha, Zona | Condado | Comuna) ficava à direita e na faixa do lugar; os estados
    como unidade eram uma escolha do Ver por, nunca junto com municípios.
  - Os avisos coletivos ("Todos os municípios da Região Norte marcados.") e o botão "Ver a Análise de Distribuição" ficavam à
    direita, com "Agrupar os marcados" na lista.
  - "Por critérios" procurava de início no lugar em uso e podia agrupar por proximidade, com "Usar cada conjunto como um
    território" e a caixa "Levar também os N sem conjunto".
  - Agrupar oferecia qualquer território da base; no nível estados, conjuntos eram recusados ("Conjuntos de estados não estão
    disponíveis no gráfico").
  - As competências de `/api/inspect` vinham na ordem do arquivo (na base do Brasil, jun/2018, jan/2021 e jan/2023 depois de
    jun/2023).
- **Agora:**
  - A árvore Brasil → região → estado → município, em linhas compactas e recolhidas: a seta abre, a caixa marca (os municípios),
    com a marcação parcial; a linha do Brasil traz "5.570 municípios | 27 UFs" (da base carregada).
  - "Só o estado" põe o estado como unidade (uma bolha, com a fonte estadual) e esmaece e bloqueia os municípios dele, num passo do
    Desfazer; "Só os estados" faz isso com todos os estados de uma região ou do Brasil; numa planilha, "Só o condado", "Só os
    condados" e "Só a zona".
  - À direita, "Territórios selecionados": o mapa da seleção, a lista (os territórios individuais, "Pará (estado)" e os conjuntos,
    com a composição completa) e três ações: Confirmar seleção (vai à análise aberta), Aplicar critérios de seleção e Agrupar
    territórios selecionados.
  - Os critérios procuram de início no país todo, sem agrupar; o resultado entra no lugar da seleção (padrão) ou junto, e, junto,
    o aviso diz quantos ficaram de fora e por quê.
  - Agrupar, por escolha livre ou por proximidade, só com os selecionados; os não agrupados continuam individuais; um conjunto de
    estados soma as fontes estaduais; cada conjunto guarda a versão da composição.
  - Estados como unidade, municípios e conjuntos na mesma seleção: o pedido leva `estados_unidade`, e o motor responde com
    `niveis`, `por_nivel` e, na Análise Espacial, `fora_da_analise`; a Distribuição mostra uma legenda por nível.
  - A dica de um conjunto lista todos os integrantes; a Análise Espacial conta "2 conjuntos e 4 territórios individuais", diz
    "Territórios da seleção prévia" e foca uma base (a referência, a ligação e a distância exata), esmaecendo as demais, com
    "Limpar o foco".
  - As competências de `/api/inspect` (`periods` e `preflight.values.periods`) vêm na ordem da data.
- **Permanece:** os números do motor e as fórmulas (nada é calculado na tela); a soma dos conjuntos de municípios; a geodesia e
  os conjuntos todos a até X km entre si; os totais individualizados; a trilha e a faixa do lugar; o toque nas bolhas; o
  Desfazer e o Limpar seleção; o formato do pedido sem `estados_unidade`; a resposta de um pedido de um nível só; as análises
  guardadas no Histórico (lidas no formato novo).
- **Motivo:** comando V22 do responsável (9/11/2026), Eixo I, e as decisões 3, 4 e 5.
- **Documentação e testes:** README; [área de análise](PAINEL_INTEGRADO_INTERFACE.md#seleção-do-comando-v22-09112026) (a seção
  nova e a de 05 a 09/11/2026 marcada como histórico); [Painel integrado](PAINEL_INTEGRADO.md#níveis-na-mesma-seleção-comando-v22)
  (`estados_unidade`, os conjuntos de estados, `niveis`, `por_nivel`, `fora_da_analise` e as competências por data);
  [Mapa](MAPA_DA_PAGINA_UNICA.md), [Abrangência territorial](ABRANGENCIA_TERRITORIAL.md),
  [Interface conversacional](INTERFACE_CONVERSACIONAL_INTEGRADA.md) e [Conversa no gráfico](CONVERSACAO_INCREMENTO_FN.md).
  Testes: pytest (`test_painel_pagina.py`, `test_split_period.py`, `test_conversa_grafico.py`), Node (`areaDeAnalise.test.mjs` e
  `painel.test.mjs`) e os roteiros de navegador que mudam de propósito (`ui_criterios.py`, `ui_area_de_analise.py`,
  `ui_navegacao.py`, `ui_planilha_ficticia.py`, `ui_modo_escuro.py`, `ui_mapa.py`, `ui_pagina_unica.py`, `ui_responsivo.py`,
  `ui_conexao.py` e `ui_hospedagem.py`), listados na seção "Testes" da área de análise. O teste pytest que esperava a recusa
  dos conjuntos no nível estados muda de propósito: o defeito não estava no teste, o comportamento mudou pelo comando.

### 2026-11-08 · Os conjuntos entram nas comparações (comando de 08/11/2026)
- **Classificação (regra 1), pela leitura, antes de codar:** os seis itens do comando foram classificados de uma vez. Todos mudam
  comportamento e passam nos dois testes:
  - *escopo:* decorrem do comando, e o item 1 vem da decisão do responsável na rodada de 07/11/2026, no fim do item 6.6;
  - *compatibilidade:* nenhum contraria a SPEC nem uma divergência aprovada:
    - CAP-SUB-01, CAP-SUB-02/03, CAP-DIS-03 e CAP-ESP-03 não restringem o universo a um nível;
    - F-05b trata da comparação do mesmo agregado ao longo do tempo (AT-80);
    - a soma segue rotulada como soma, com a dupla contagem (RQ-REP-14; a divergência aprovada "Soma automática" de
      CAP-AGR-01);
    - os quantis (CAP-DIS-02) continuam só com as unidades.
  - Na mesma rodada, o responsável respondeu às três dúvidas:
    1. um push no fim, com o CI até PASS;
    2. os conjuntos entram também em "qual tem a maior (ou a menor) densidade?", "compare os dois maiores" e nas perguntas
       equivalentes, com a marca e a ressalva; a proximidade pela conversa ("o de menor densidade e o mais próximo dele") fica só
       com as unidades nesta rodada;
    3. a faixa de valores da frase-resumo continua só com as unidades e diz isso.
  - Esclarecimento do responsável: as duas respostas valem só para o que dizem, e nada do que já funciona com conjuntos na tela
    é retirado ou restringido.
- **Antes:**
  - Os conjuntos ficavam fora do universo das análises, nos dois modos de referência: nas condições, na ordenação, nas faixas, nas
    faixas de distância e nas contagens da tendência, os campos deles vinham `null`, e as contagens eram só das unidades.
  - A régua deixava os conjuntos sempre à vista.
  - As ordens da conversa ("qual tem a maior densidade?", "compare os dois maiores") deixavam os conjuntos de fora.
  - A frase-resumo dizia "A densidade vai de X a Y", mesmo com conjuntos no gráfico.
- **Agora:**
  - **No motor:** cada conjunto entra como um território a mais nas condições (CAP-SUB-01), na ordenação (CAP-SUB-02/03), nas
    faixas da pessoa (CAP-DIS-03), nas faixas de distância (CAP-ESP-03) e nas contagens da tendência, com o valor dele:
    - no indicador e na variação, o da soma dos membros (CAP-AGR-01, o mesmo do gráfico);
    - na distância, a menor, a do membro mais próximo da referência, nos dois modos.
  - **Sem valor avaliável:** o conjunto é não avaliável, nunca zero.
  - **Os quantis** e os grupos do mapa continuam só com as unidades, e os cortes não mudam com um conjunto a mais.
  - **As contagens por tipo:** com conjuntos, cada bloco traz `por_tipo`, e as notas dizem como os conjuntos entram e avisam a
    possível dupla contagem quando os membros também estão na análise (`com_membros_na_analise`).
  - **Na frase-resumo:** as contagens das condições, das faixas e da tendência dizem quantos são municípios e quantos são
    conjuntos ("atendem, 3 (2 municípios e 1 conjunto)"). A faixa de valores diz "Entre os municípios, a densidade vai de X (A)
    a Y (B)". Com membros na análise, a frase avisa a dupla contagem.
  - **Na tela:**
    - a régua filtra os conjuntos pelo valor;
    - as Condições, a lista de Ordenar e a legenda das cores separam municípios e conjuntos ("(2 municípios e 1 conjunto)"),
      com a ressalva da soma e o aviso da dupla contagem;
    - a lista de Ordenar marca cada conjunto ("· conjunto") e diz quantos entram ("Na ordem: …");
    - os Detalhes mostram a posição, as condições e as faixas dos conjuntos.
  - **Na conversa:**
    - "ordene por densidade" e as Condições dizem que os conjuntos entram (a tela manda só o número, `painel_conjuntos`, que
      não vai ao provedor);
    - "qual tem a maior (ou a menor) densidade?" e "compare os dois maiores" põem os conjuntos pelo valor, com a marca
      "(conjunto)" e a ressalva;
    - um conjunto e um membro dele não ficam lado a lado, porque o motor recusa itens relacionados;
    - a proximidade continua só com as unidades.
- **Permanece:**
  - os números do motor para unidades e conjuntos;
  - a soma (CAP-AGR-01) e a ressalva dela;
  - os quantis só com as unidades;
  - sem conjuntos, as respostas de antes (sem `por_tipo`, com a frase de antes);
  - a distância e a referência dos conjuntos na Escolha dos territórios (item 6 da rodada de 07/11/2026);
  - nada vai ao provedor de IA além do que já ia.
- **Motivo:** comando do responsável de 08/11/2026 e as respostas dele na mesma rodada.
- **Documentação e testes:**
  - **Documentação:**
    - `Docs/PAINEL_INTEGRADO.md`: o universo das análises com os conjuntos, `por_tipo` na resposta e a frase-resumo;
    - `Docs/PAINEL_INTEGRADO_INTERFACE.md`: a régua, as Condições, Ordenar, a Análise Espacial, as limitações e os testes;
    - `Docs/DIALOGO_GOVERNADO.md`: a comparação pelos extremos com os conjuntos;
    - `Docs/CONVERSACAO_INCREMENTO_FN.md`: a ordenação e as Condições pela conversa.
  - **Testes novos:**
    - `test_painel_pagina.py`: os conjuntos em todas as comparações, com o conjunto não avaliável, a dupla contagem, os quantis
      e a resposta sem conjuntos;
    - `test_painel_resumo.py`: as respostas de maior e menor com a marca e a ressalva;
    - `test_dialogo.py`: "compare os dois maiores" com conjuntos, que usa os conjuntos do simulador `conversa_simulada.py`;
    - `test_conversa_grafico.py`: as respostas com conjuntos;
    - `painel.test.mjs` e `conversaGrafico.test.mjs`;
    - o passo 12 de `ui_criterios.py`.
  - **Testes que mudam de propósito** (o comportamento mudou, não o teste):
    - em `test_painel_pagina.py`, a tendência com conjuntos: as contagens das unidades passam a `por_tipo`, e o universo passa de
      5 para 7;
    - em `test_painel_resumo.py`, a frase com conjuntos ("Entre os municípios, …") e as ordens da conversa com o conjunto "e";
    - em `painel.test.mjs`, a régua, em que o conjunto sai pelo valor, e a resposta normalizada, em que `ordenacao` ganha
      `porTipo`;
    - em `areaDeAnalise.test.mjs`, os filtros do mapa: o conjunto sai da régua de 11 a 20 pelo valor dele (10 por mil).

### 2026-11-07 · Seleção por critérios de ponta a ponta, parte B (comando de 07/11/2026, itens 1 a 3, 4.1 a 4.3, 5, 6.4, 6.6, 7, 8 e 9): a tela
- **Classificação (regra 1):** a mesma da parte A (abaixo), feita pela leitura no início, para os nove itens: todos mudam
  comportamento, decorrem do comando e não contrariam a SPEC nem uma divergência aprovada.
  - O fim do item 6.6 continua como está, pela premissa que não vale (parte A); a dúvida vai ao responsável no fim da rodada.
  - A imagem de referência do mini mapa (item 7.6, `modelo_mapa_previa_conjuntos.png`) não veio: o caminho ficou em branco no
    comando, e o arquivo não está na área de trabalho, em Downloads, Imagens nem Documentos. O estilo segue a descrição do item
    7.6, e a imagem vai ao responsável no fim da rodada.
  - Surgidas na implementação, também previstas: o `data-testid` das caixas de "Onde procurar" (`analise-criterios-onde-estado`
    e `analise-criterios-onde-regiao`), separado da linha de estado (`analise-criterios-estado`), e o nome de reserva de um
    conjunto sem nome, que segue as letras do item 8.2.
- **Antes:**
  - **A Seleção de Territórios** tinha as Ferramentas Buscar, Agregar territórios e Selecionar por critérios. Os painéis abriam
    empilhados acima da árvore e podiam ficar abertos juntos.
  - **Onde procurar**, aberto direto, mostrava só o todo: "o lugar em uso" dependia da trilha, e "a seleção atual" dependia de
    haver marcados e de o "Ver por" ser Município. Não havia regiões, nem na árvore do Brasil.
  - **O campo de km** ficava dentro do rótulo da caixa "Agrupar…" e pegava a regra das caixas de marcar (16 px de largura: o
    número digitado não aparecia).
  - **A prévia** só saía com "Ver a prévia", embaixo, num mapa de 220 × 150 px, e listava só quantos eram, os estados e a
    extensão. O resultado sempre substituía a seleção, inclusive os conjuntos criados antes. Com mais de 50 conjuntos, o botão
    aparecia, e o clique dizia "A análise já tem 50 grupos…", sem nada acontecer.
  - **No mapa da análise**, todos os membros de todos os conjuntos ganhavam o mesmo anel escuro.
  - **Na Escolha dos territórios**, o conjunto não tinha distância, e a aba Base não o mostrava.
  - **O vocabulário** era "agregar", "grupo" e "território agregado": "Criar grupo", "Salvar grupo", "Nome do grupo" ("Grupo
    1"), "O grupo fica no lugar dos membros", "Desfazer o grupo …", "Carajás · grupo · 2 municípios", "Como seleção", "Cada
    grupo como território agregado", "Agreguei …" na conversa e, no motor, "Grupos de condados … use Agregar territórios".
- **Agora:**
  - **Uma ferramenta por vez** (item 1): no alto da coluna da esquerda, os modos "Marcar na lista" (o de início: a busca e a
    árvore, sem o botão Buscar), "Por critérios" e "Agrupar territórios". Só o modo escolhido aparece; "Na análise" fica sempre
    à vista. Trocar de modo não apaga o rascunho; só "Cancelar" apaga. Concluir ou cancelar volta à lista, com o resultado já
    marcado. A conversa, "Usar como seleção" das Condições e "Reaplicar em outra competência" abrem "Por critérios"; o ✎ abre
    "Agrupar territórios".
  - **Onde procurar sempre completo** (item 2), com os nomes da base:
    - o todo; as regiões (o grupo de cima); os estados (os grupos); e "Os marcados na lista (N)";
    - sem marcados, a opção fica inativa, com o botão "Marcar na lista", que troca de modo sem perder o rascunho; vendo por
      estado, valem os estados marcados;
    - o lugar em uso na trilha vem pré-escolhido (o estado ou a região).
  - **As regiões na árvore do Brasil** (item 3): Brasil › região › estado › município. Marcar a região marca os estados dela
    ("Todos os municípios da Região Norte marcados."). O "Ver por", a trilha e a faixa do lugar continuam como antes.
  - **Os passos** (item 4): o formulário vira os passos 1. Onde procurar, 2. Critérios (com a competência) e 3. Agrupar por
    proximidade (opcional), com "Não agrupar" (o padrão) ou "Agrupar os que ficam perto uns dos outros".
    - Agrupando, aparece o campo "Distância máxima entre os membros do conjunto (km)": vazio, fora de qualquer rótulo e da
      largura dos outros campos. Abaixo dele, a linha "Todos os territórios de um conjunto ficam a até essa distância uns dos
      outros.". A regra das caixas de marcar (`.analise-caixa input`) vale só para caixas e botões de opção.
    - Com mais de 50 conjuntos (contando, junto, os da análise), a linha de estado avisa, e "Usar cada conjunto como um
      território" fica inativo, com o motivo.
  - **O resultado na análise** (item 5):
    - o rodapé fixo tem "Usar como seleção (N)", "Usar cada conjunto como um território" e "Cancelar";
    - com algo na análise, a pessoa escolhe "No lugar da seleção atual" (o padrão) ou "Junto com a seleção atual" (os conjuntos
      novos se somam aos que já existem, e as unidades às marcadas);
    - com conjuntos, a caixa "Levar também os N sem conjunto" vem marcada.
  - **A prévia ao vivo e o mini mapa** (item 7):
    - **No alto de "Por critérios":** a linha-resumo ("40 atendem · 9 conjuntos · o maior com 90 km · 16 sem conjunto") e o mini
      mapa ficam fixos ao rolar (em tela estreita, só a linha-resumo).
    - **A prévia se atualiza sozinha** a cada ajuste, com espera de 300 ms e o pedido anterior cancelado; "Ver a prévia" saiu.
      Com algo faltando ou um valor incompleto, o último resultado fica esmaecido, e a linha de estado diz o que falta ("Falta
      o valor do critério 1.", "Falta a distância do agrupamento.", "Escolha ao menos uma região.").
    - **O desenho do mini mapa:** onde procurar em cinza claro, os que atendem em destaque, os membros cheios dentro do
      contorno tracejado de cada conjunto, com o nome, e os sem conjunto vazados, com o nome. Há a barra de escala da distância,
      a legenda "tracejado: conjunto · vazados: sem conjunto" e o nome ao passar o mouse.
    - **A lista "Ver os N conjuntos"** mostra o nome editável e os nomes dos membros.
    - **Em "Agrupar territórios"** (também pelo ✎), o mini mapa escolhe: tocar num ponto cinza põe; num cheio, tira. A
      linha-resumo diz "5 municípios · 42 km de ponta a ponta" (a extensão vem do motor) e o que mudou ("Moju entrou no
      conjunto.").
    - **Em "Na análise",** "Ver os conjuntos no mapa" mostra todos os conjuntos da seleção.
    - **No mapa da análise,** cada conjunto tem o próprio contorno tracejado com o nome, sem as cores das classes. Tocar
      dentro dele destaca o conjunto, e a legenda dos símbolos explica o contorno.
  - **A distância dos conjuntos na tela** (itens 6.4 e 6.6):
    - a aba Base da Escolha dos territórios mostra os conjuntos da seleção (eles entram inteiros, e os filtros valem só para as
      unidades), e uma seleção só com conjuntos vale como base;
    - a dica mostra "Referência mais próxima" e "Membro mais próximo da referência";
    - no mapa, a ligação até a referência sai do membro mais próximo;
    - nos Detalhes, a distância "X a Y" e a referência.
  - **Agrupar e conjunto** (item 8), na tela e na conversa:
    - os textos da tela: "Agrupar territórios", "Nome do conjunto", "Criar conjunto", "Salvar conjunto", "Editar o conjunto",
      "O conjunto fica no lugar dos membros", "Desfazer o conjunto …", "Usar cada conjunto como um território" e "Carajás ·
      conjunto · 2 municípios · …";
    - na conversa: "Agrupei …", "agrupe … como …", "Uma função por vez: comparar lado a lado ou agrupar num conjunto?" com
      "Agrupar", "Para agrupar, diga os nomes; todos de uma vez não formam um conjunto útil." e "A análise já tem 50 conjuntos,
      o máximo: desfaça um deles para agrupar outro.";
    - no motor: "Conjuntos de condados não estão disponíveis no gráfico; use Agrupar territórios com comunas.";
    - **os nomes:** "Conjunto" e a próxima letra livre (A…Z, AA…), também o nome de reserva de um conjunto sem nome (antes,
      "Conjunto 2"). Em "Por critérios", as letras recomeçam no lugar da seleção e continuam junto com ela. O nome é editável e
      não pode repetir o de outro conjunto da análise, sem distinguir maiúsculas ("Já existe um conjunto com esse nome na
      análise.").
  - **Agrupar os marcados** (item 9.2): em "Marcar na lista", com dois a 500 marcados, o botão "Agrupar os marcados (N)" abre
    "Agrupar territórios" com eles escolhidos. Agrupando, os critérios de valor são opcionais também na tela (item 9.1).
- **Permanece:**
  - a soma do motor (CAP-AGR-01) e a ressalva da soma;
  - os números das unidades e dos conjuntos;
  - o limite de 2.000 para agrupar;
  - "Grupo" no nível da base (o estado, o grupo de cima, o grupo da planilha);
  - o "Ver por", a trilha e a faixa do lugar;
  - a regra na trilha, no método e nos Detalhes;
  - nada é sugerido e nada vai ao provedor de IA;
  - os conjuntos fora das faixas, da ordenação e das condições de distância.
- **Motivo:** comando do responsável de 07/11/2026; a parte A trouxe o motor e a conversa.
- **Documentação e testes:**
  - **Documentação:**
    - `Docs/PAINEL_INTEGRADO_INTERFACE.md`: a Seleção (os modos, o mini mapa, "Por critérios", "Agrupar territórios", "Agrupar
      os marcados", "Na análise" e a árvore com as regiões), a trilha, o Desfazer, a Análise Espacial com os conjuntos, o mapa,
      as Funções, os Detalhes, as limitações e os testes;
    - `Docs/MAPA_DA_PAGINA_UNICA.md`: o contorno tracejado;
    - `Docs/CONVERSACAO_INCREMENTO_FN.md` e `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`: o vocabulário da conversa;
    - `README.md`: os modos da Seleção.
  - **Testes novos:**
    - `frontend/tests/painel.test.mjs`: as letras e os nomes livres dos conjuntos, o nome repetido e o texto do limite;
    - `frontend/tests/areaDeAnalise.test.mjs`: a referência do conjunto na leitura da resposta, na dica e na ligação do mapa;
    - `backend/tests/test_conversa_grafico.py`: "agrupe … como …", a pergunta "comparar ou agrupar" e "agrupe todos";
    - `backend/tests/ui_criterios.py`, reescrito para o comando, com a base versionada: os três modos, a prévia ao vivo, o
      valor incompleto, o campo de km, os contornos, 0,5 → 0,7 sem clicar, as saídas no lugar e junto, as letras, o Pará a 100 km
      e a 50 km, a conversa, as regiões na árvore, o lugar pré-escolhido, "Agrupar os marcados" com o mini mapa que escolhe, os
      nomes únicos, o contorno no mapa da análise e o exemplo do objetivo (Norte, a 100 km entre si, só os conjuntos, Análise
      Espacial com a Referência a partir de 1: a distância e a referência de cada conjunto, também nos Detalhes).
  - **Testes que mudam de propósito** (o comportamento mudou, não o teste):
    - `ui_navegacao.py`, passo 14: os modos no lugar das Ferramentas, "Conjunto A", "· conjunto ·", "Salvar conjunto",
      "Desfazer o conjunto …" e "Agrupei …";
    - `ui_area_de_analise.py`, passo 12: o modo "Agrupar territórios", "Conjunto A" e "· conjunto ·";
    - `ui_execucao_conversa.py` e `conversaGrafico.test.mjs`: "Agrupei" entre as frases que só valem com a execução
      confirmada;
    - `ui_planilha_ficticia.py` e `conversaGrafico.test.mjs`: "comparar, agrupar, usar como referência";
    - `painel.test.mjs`: "Conjunto A" no lugar de "Grupo 1" e de "Conjunto 2", e "Para agrupar, use Agrupar territórios…";
    - `test_conversa_grafico.py`: "Agrupei … num conjunto";
    - `test_contexto_conversa.py`: "Agrupar territórios" entre as funções da página.

### 2026-11-07 · Seleção por critérios de ponta a ponta, parte A (comando de 07/11/2026, itens 4.4, 6, 8.2 e 9.1): o motor e a conversa
- **Classificação (regra 1), pela leitura, antes de codar:** os nove itens do comando de 07/11/2026 ("seleção por critérios de
  ponta a ponta e navegação da Seleção de Territórios") foram classificados de uma vez, no início. Todos mudam comportamento e
  passam nos dois testes: *escopo:* decorrem do comando; *compatibilidade:* nenhum contraria a SPEC nem uma divergência
  aprovada.
  - 4.4: o agrupamento continua um método só, versionado (RQ-CAP-13: versão 2.0), com a distância dita pela pessoa (EXC-11) e
    sem "cluster" (EXC-05); o comando do responsável troca a cadeia, escolhida na decisão 4, por "todos a até X km entre si".
  - 6: o conjunto passa a ter, na Escolha dos territórios, o que já tinha com a referência fixa: a menor e a maior distância dos
    membros, cada membro até a sua referência mais próxima (CAP-ESP-02, mínimo do conjunto completo, com os empates), sem
    ponto único nem centroide.
  - O fim do item 6.6 ("nas faixas, na ordenação e nas condições de distância, o conjunto entra pela distância dele, como no
    modo de referência fixa") parte de uma premissa que não vale hoje: os conjuntos ficam fora do universo dessas análises
    também com a referência fixa (`Docs/PAINEL_INTEGRADO.md`, "Universo das análises"). Fica como está, e a dúvida vai ao
    responsável no fim da rodada.
- **Antes:**
  - `POST /api/painel/criterios` agrupava em cadeia (dois territórios no mesmo grupo quando há uma sequência deles, cada um a até
    X km do seguinte), com os nomes "Grupo 1", "Grupo 2"… e a regra "…, agrupados a até X km uns dos outros". No Pará, com
    densidade abaixo de 0,5 e X = 100, saía um grupo de 12 municípios com 309 km de ponta a ponta.
  - Sem critério de valor e sem a distância até um território, a rota e a conversa recusavam ("Escolha ao menos um critério").
  - Na Escolha dos territórios, todo conjunto saía com "Distância não se aplica ao conjunto", sem distância nem referência.
  - A conversa abria "Selecionar por critérios" e falava em "grupos por proximidade", "uns dos outros", "Como seleção" e "Cada
    grupo como território agregado".
- **Agora:**
  - **Conjuntos todos a até X km entre si** (`METODO_AGRUPAMENTO`, versão 2.0): cada território começa sozinho; a cada passo,
    juntam-se os dois conjuntos cujo par mais distante (um de cada conjunto) é o menor, enquanto esse par ficar a até X km;
    empate, pela ordem do código; quem não entra em nenhum conjunto fica sem conjunto (`isolados`). Nenhum par de um conjunto
    passa de X km, e a extensão de ponta a ponta fica sempre até X. O cálculo se faz dentro de cada componente da cadeia, sem
    dependência nova. A regra diz "…, agrupados a até X km entre si", e as notas, "Conjuntos por proximidade, todos a até X km
    entre si (RQ-CAP-13, versão 2.0)…", sem "cadeia".
  - **Os nomes padrão** são "Conjunto A", "Conjunto B"… e, depois de Z, AA, AB… (item 8.2).
  - **Só pela distância** (item 9.1): com `agrupar`, os critérios de valor são opcionais. A regra diz "todos os municípios" e
    "todos os municípios, agrupados a até 50 km entre si". Sem critério e sem agrupamento, a recusa diz "Escolha ao menos um
    critério (…) ou agrupe por proximidade.". O limite de 2.000 para agrupar continua.
  - **A distância dos conjuntos na Escolha dos territórios** (item 6): cada membro tem a distância até a sua referência mais
    próxima, mesmo fora da base. O conjunto mostra a menor (`distancia_km`) e a maior (`distancia_km_max`), e a referência dele
    é a do membro mais próximo, com o membro (`referencia_do_item.membro`, de onde sai a ligação no mapa); no empate entre
    membros, o de menor código. Um membro sem distância deixa as duas `null`, com o motivo e o dos membros, como na referência
    fixa. As referências usadas pelos conjuntos entram em `referencia.membros`, e uma nota explica a regra. Uma seleção só com
    conjuntos vale como base.
  - **A conversa** abre "Por critérios", na Seleção, e fala em conjuntos "a até X km entre si", "Usar como seleção" e "Usar
    cada conjunto como um território". Com o agrupamento, o critério de valor é opcional: "agrupe os municípios do Pará a até
    50 km entre si" abre o modo com todos os municípios do Pará. Faltando a distância, a conversa pergunta "Para agrupar por
    proximidade, diga a distância máxima entre os membros do conjunto, em km…"; faltando o critério sem agrupamento, "Para
    selecionar por critérios, diga os critérios…".
- **Permanece:** os números que o motor já calcula para unidades e conjuntos (as somas, as densidades, as distâncias das
  unidades); os filtros de CAP-SUB-01, a distância "a até X km de …", onde procurar e as recusas; a referência fixa; os
  conjuntos fora do universo das faixas, da ordenação e das condições; nada vai ao provedor de IA.
- **Motivo:** comando do responsável de 07/11/2026, itens 4.4, 6, 8.2 e 9.1. A tela vem nas partes seguintes.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (a Rota 6 e o conjunto com a Escolha dos territórios) e
    `Docs/CONVERSACAO_INCREMENTO_FN.md` (Selecionar por critérios pela conversa).
  - **Testes novos:** em `test_painel_pagina.py`, os conjuntos todos a até X km numa linha do equador (A, B e C a 89 km um do
    outro: a 100 km só A e B, pelo empate na ordem; a 200 km os três) e a distância dos conjuntos na Escolha dos territórios
    (pelo membro mais próximo; um membro sem coordenada; uma seleção só com conjuntos); com a base versionada (job
    dados-reais), a referência do comando no Pará a 100 km e, a 200 km, nenhum par acima de 200 km, conferido com o pyproj; em
    `test_conversa_grafico.py`, "agrupe os municípios do Pará a até 50 km entre si".
  - **Testes que mudam de propósito:** em `test_painel_pagina.py`, o teste da rota (o nome "Conjunto A", "entre si", a versão
    2.0 e o agrupamento sem critério de valor), o aceite com a base versionada (a cadeia de 6 grupos e 8 isolados dá lugar à
    conferência dos pares) e a Escolha dos territórios com um conjunto (esperava "Distância não se aplica ao conjunto"); em
    `test_conversa_grafico.py`, as respostas e as perguntas do pedido por critérios.

### 2026-11-07 · Hospedagem: o CORS do serviço passa a aceitar só https://diagnostico-territorial.github.io (D-2)
- **Classificação (regra 1), pela leitura, antes de mudar:** uma página na origem antiga deixa de receber o cabeçalho do CORS, o
  que muda o que um consumidor da API observa. A mudança decorre do pedido da responsável, que autorizou a D-2 junto com a
  publicação do `590bf8b`, depois de confirmada a origem atual do Pages (escopo). Também não contraria a SPEC, que não fixa as
  origens, nem uma divergência aprovada (compatibilidade). Mudança prevista.
- **Antes:** `ADT_ALLOWED_ORIGINS=https://gustavohoff1987.github.io,https://diagnostico-territorial.github.io`; as duas origens
  recebiam o próprio `Access-Control-Allow-Origin`.
- **Agora:** `ADT_ALLOWED_ORIGINS=https://diagnostico-territorial.github.io`, na revisão `agente-diagnostico-territorial-00005-js5`
  do Cloud Run, que também traz a imagem do `590bf8b`.
  - Só essa origem recebe o cabeçalho, inclusive na pré-verificação.
  - A origem antiga e uma origem estranha não recebem o cabeçalho.
  - A pré-verificação da origem antiga responde 400.
- **Permanece:**
  - o código do CORS, que aceita uma lista de origens;
  - os métodos e os cabeçalhos aceitos (`Content-Type` e `X-ADT-Session`) e a validade de 2 h da pré-verificação;
  - os recursos e os limites do serviço;
  - o endereço antigo, que já respondia 404 desde a D-1 (05/11/2026);
  - o CORS continua não sendo autenticação.
- **Motivo:** a D-2 do procedimento de despublicação do endereço antigo (relatório de implantação, seção O).
- **Documentação e testes:**
  - `README.md` (hospedagem: "Configuração" e "Segunda publicação");
  - `Docs/implantacao/RELATORIO_IMPLANTACAO.md` (seção O);
  - `Docs/implantacao/ROTEIRO_FASE2.md` (a origem nas variáveis e na F2-8);
  - o teste da lista de origens, em `test_hospedagem.py`, continua valendo, porque o código não mudou;
  - a conferência do serviço depois da publicação confere a origem antiga como recusada.

### 2026-11-07 · Correção do CI do item 6 (partes B a D): dois roteiros de navegador
- **Antes:** a execução 486 (`972405c`) foi a primeira com o roteiro novo `ui_criterios.py` passando da prévia: os passos 1 a 4b
  passaram (89; 6 grupos e 8 isolados; o maior com 46, PI 33, TO 11, e 1.235 km; o segundo, 24 do PA e 907 km; "Como seleção"
  com a trilha e os Detalhes; "Usar como seleção" nas Condições). Falharam dois roteiros, por defeitos deles: em
  `ui_navegacao.py`, a conferência das Ferramentas da Seleção (item 5) esperava só "Buscar" e "Agregar territórios" e ficou
  desatualizada de propósito pela parte B, que acrescentou "Selecionar por critérios"; em `ui_criterios.py` (passo 5), o
  localizador de dentro de um `has=` partia do painel, e o Playwright o procura relativo ao rótulo: não achava nada.
- **Agora:** o comportamento do produto não muda. `ui_navegacao.py` espera as três ferramentas; `ui_criterios.py` usa o
  localizador relativo (a partir da página).
- **Permanece:** o produto e as demais conferências.
- **Motivo:** CI vermelho na execução 486; correção só do que falhou.
- **Documentação e testes:** `backend/tests/ui_navegacao.py` e `backend/tests/ui_criterios.py`.

### 2026-11-07 · Correção do CI do item 6 (parte A): "a seleção atual" no motor dos critérios
- **Classificação (regra 1):** mudança de comportamento (o que a rota aceita), prevista: é o contrato da parte A como
  documentado em `Docs/PAINEL_INTEGRADO.md` ("Rota 6": `selecao` para a seleção atual), que o motor não cumpria; não contraria
  a SPEC nem divergência aprovada.
- **Antes:** a execução 485 (`b12a86e`) mostrou, no teste sintético do motor, um defeito do produto: `POST /api/painel/criterios`
  com `partir_de` `{"tipo": "selecao"}` respondia 422 ("Base da consulta: partir_de inválido …"), porque a rota reaproveita a
  leitura da Escolha dos territórios, que chama a seleção em uso de `selecao_previa`. A tela (o painel e "Usar como seleção") e
  a conversa mandam `selecao`, como no contrato: "A seleção atual" não funcionava.
- **Agora:** `selecao` é lida como a seleção prévia (a base enviada em `base`), e a regra devolve `partir_de` como veio
  (`selecao`).
- **Permanece:** os demais `partir_de` (`pais`, `ufs`, `regioes`), a Escolha dos territórios e o restante da rota.
- **Motivo:** CI vermelho na execução 485; correção só do que falhou.
- **Documentação e testes:** `backend/tests/test_painel_pagina.py` (a seleção em uso, agora também com o `partir_de` da regra);
  `Docs/PAINEL_INTEGRADO.md` já descrevia o comportamento.

### 2026-11-07 · Selecionar por critérios, parte D (etapa 9D do comando, item 6.10): "Usar como seleção" nas Condições
- **Classificação (regra 1), pela leitura, antes de codar:** a mesma do item 6 (partes A a C, abaixo), com a decisão 4 do
  responsável. Mudança prevista: *escopo:* item 6.10 ("Nas análises, as Condições continuam para destacar e ganham "Usar como
  seleção", que leva o critério para cá"); *compatibilidade:* as Condições não mudam (continuam destacando, com o filtro visual);
  o botão só leva o critério ao painel, que pede a prévia ao motor; nada muda na análise sem a escolha da pessoa.
- **Antes:** as Condições só destacavam (quem atende, quem não atende e quem não tem dado); para virar seleção, era preciso
  escrever os mesmos critérios no painel da Seleção.
- **Agora:** vendo por município, com condições de indicador aplicadas, "Usar como seleção" abre "Selecionar por critérios", na
  Seleção, com as condições como critérios, "a seleção atual" como onde procurar (no todo, sem seleção) e a prévia já pedida; a
  distância até a referência fica nas Condições, com o aviso no painel ("A distância até a referência ficou nas Condições: aqui,
  a distância é até um município (“a até … km de”)."). A análise só muda com "Como seleção" ou "Cada grupo como território
  agregado".
- **Permanece:** as Condições, o filtro visual "Mostrar só quem atende" e o painel das partes B e C.
- **Motivo:** comando do responsável de 06/11/2026, item 6, com a decisão 4.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (as Funções, "Selecionar por critérios", as limitações e os testes).
  - **Testes novos:** `areaDeAnalise.test.mjs` (`criteriosDasCondicoes`) e o passo 4b de `ui_criterios.py`.

### 2026-11-07 · Selecionar por critérios, parte C (etapa 9C do comando, item 6): o pedido pela conversa
- **Classificação (regra 1), pela leitura, antes de codar:** a mesma do item 6 (partes A e B, abaixo), com a decisão 4 do
  responsável. Mudança prevista: *escopo:* itens 6.5 ("No chat, um pedido com critérios e distância dados pela pessoa é
  agrupamento por regra: se aparecer um sinal de EXC-05 (ex.: a palavra "cluster"), a leitura o descarta pelo contexto;
  faltando critério ou distância, a conversa pergunta, sem sugerir"; "nunca "cluster" nem "padrão espacial"") e 6.9 ("abre o
  mesmo painel preenchido, com a prévia, e só aplica com a confirmação da pessoa"); *compatibilidade:* a conversa não calcula nem
  aplica nada (o painel e o motor fazem a prévia; a pessoa escolhe); correlação, regressão e Moran continuam fora (EXC-05).
- **Antes:** "municípios com menos de 0,5 médico por mil habitantes a até 200 km uns dos outros" virava as Condições, com a
  pergunta pela referência da distância; "clusters espaciais" era recusado (EXC-05), com a recusa falando em "padrão
  espacial".
- **Agora:** com o agrupamento ("a até X km uns dos outros", "grupos por proximidade", "cluster") ou com "selecione" e os
  critérios, a conversa abre o painel "Selecionar por critérios" da Seleção preenchido, com a prévia do motor, e diz o que abriu
  ("Abri Selecionar por critérios, na Seleção, com densidade abaixo de 0,5 em todo o país, agrupando os que ficam a até 200 km
  uns dos outros. … nada muda na análise até você escolher “Como seleção” ou “Cada grupo como território agregado”."); a análise
  só muda com a escolha no painel. Faltando o critério ou a distância dos grupos, a pergunta, sem sugerir valor; "a mais de X km
  uns dos outros" também vira pergunta. Com o critério e a distância da pessoa, o sinal de EXC-05 do agrupamento é descartado
  (também quando vem do intérprete com o provedor), e a resposta não usa "cluster". A recusa EXC-05 fala em "agrupamento
  automático dos territórios" e oferece os grupos por proximidade com os critérios e a distância da pessoa. Na tela, o painel
  aberto pela conversa (ou reaberto pelo "Reaplicar") procura onde o pedido disse, pelo nome do estado, mesmo que o lugar em
  uso seja outro.
- **Permanece:** as Condições ("mostre … com densidade abaixo de …", "separe", "marque"), Agregar territórios ("agregue Marabá e
  Parauapebas como Carajás"), a recusa de correlação, regressão e Moran e o painel da parte B.
- **Motivo:** comando do responsável de 06/11/2026, item 6, com a decisão 4.
- **Documentação e testes:**
  - **Documentação:** `Docs/CONVERSACAO_INCREMENTO_FN.md` ("Selecionar por critérios") e `Docs/PAINEL_INTEGRADO_INTERFACE.md`
    (o painel pela conversa, as limitações e os testes).
  - **Testes novos:** `test_conversa_grafico.py` (o pedido do comando e com "cluster", o estado citado, a distância até Manaus,
    as perguntas sem sugestão, as Condições de sempre, o descarte do sinal no gestor e no intérprete e a recusa EXC-05 sem
    "padrão espacial"); `conversaGrafico.test.mjs` (o campo `criterios` conferido campo a campo); `ui_criterios.py` (o pedido
    pela conversa abre o painel preenchido, com a prévia de 6 grupos e 8 isolados, sem mudar a análise, e "Como seleção" aplica).

### 2026-11-07 · Selecionar por critérios, parte B (etapa 9B do comando, item 6): a ferramenta na Seleção, a prévia e a regra
- **Classificação (regra 1), pela leitura, antes de codar:** a mesma do item 6 (parte A, abaixo), com a decisão 4 do responsável.
  Mudança prevista: *escopo:* itens 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7 e 6.8 do comando (a ferramenta na Seleção; onde procurar;
  os critérios com o mesmo construtor e a distância; o agrupamento opcional, em cadeia; tudo dito pela pessoa; a prévia do motor
  com o mapa pequeno; "Como seleção" e "Cada grupo como território agregado"; a trilha, o método, os Detalhes e "Reaplicar em
  outra competência"); *compatibilidade:* os números são os da rota da parte A (G2); os grupos viram territórios agregados como
  os de Agregar territórios (CAP-AGR-01, com a ressalva da soma); nada é sugerido (EXC-11) nem chamado de "cluster" (EXC-05).
- **Antes:** a Seleção tinha Buscar e Agregar territórios; selecionar por critério não existia na tela (a rota da parte A ainda
  não era usada).
- **Agora:** "Selecionar por critérios" nas Ferramentas da Seleção abre o painel: onde procurar (o todo, o lugar em uso ou a
  seleção atual), a competência, os critérios (indicador, comparação e valor, que valem juntos; o valor começa vazio), a distância
  opcional "a até X km de" um município e, se a pessoa quiser, "Agrupar os que ficam a até X km uns dos outros". "Ver a prévia"
  mostra, sem mudar a análise, quantos atendem, os grupos (quantos, de quais estados e a extensão de ponta a ponta), os isolados e
  o mapa pequeno. "Como seleção (N)" torna os que atendem a seleção (vendo por município); "Cada grupo como território agregado"
  cria um território agregado por grupo, no lugar dos membros ("Grupo 1"…), com os isolados como municípios. Cada saída é um
  passo do Desfazer. Enquanto a seleção for a que a regra produziu, a trilha diz "Brasil › Seleção: densidade abaixo de 0,5 em
  jun/2024 (89)", e a regra aparece em "Na análise" (com "Reaplicar em outra competência", que reabre o painel com ela e com
  onde ela procurou: o estado ou a seleção de então), nos Detalhes e no arquivo de método (Procedência); mudar a seleção à mão, inclusive os membros de um grupo, tira a regra de vista.
- **Permanece:** as demais ferramentas da Seleção, as Condições e a Escolha dos territórios; a conversa ainda não abre este
  painel, e as Condições ainda não têm "Usar como seleção" (partes seguintes do item 6).
- **Motivo:** comando do responsável de 06/11/2026, item 6, com a decisão 4.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (Ferramentas da Seleção, "Selecionar por critérios", a trilha, os
    Detalhes, as limitações e os testes).
  - **Testes novos:** Node, `areaDeAnalise.test.mjs` (a regra na trilha enquanto a seleção for a dela, com os grupos e os membros
    deles; o nome do grupo pode mudar); navegador, `ui_criterios.py`, registrado em `run_ui_checks.py` (suíte base-versionada: o
    aceite do comando na tela, com as respostas do motor conferidas).

### 2026-11-07 · Selecionar por critérios, parte A (etapa 9A do comando, item 6): a prévia no motor, com os grupos por proximidade em cadeia
- **Classificação (regra 1), pela leitura, antes de codar:** item 6 do comando de 06/11/2026, classificado de uma vez com os
  demais (entrada da navegação por níveis, abaixo), com a decisão 4 do responsável ("Selecionar por critérios" é capacidade nova
  da Seleção: subconjunto por critério, CAP-SUB-01, e, se a pessoa quiser, grupos por proximidade com critérios e distância
  dela e um método só, em cadeia, RQ-CAP-13; não é detecção autônoma de padrões espaciais, EXC-05, e o sistema não escolhe
  critério nem distância, EXC-11). Mudança prevista: *escopo:* decorre do comando; *compatibilidade:* os filtros são os de
  CAP-SUB-01 já usados nas Condições e na Escolha dos territórios; a distância é a geodésica do motor (TPL-11, a mesma da
  Análise Espacial); nada é sugerido nem estimado; todo número vem do motor (G2).
- **Antes:** não havia como selecionar por critério: a Seleção escolhia por nome e estado, e os filtros ficavam nas Condições e na
  Escolha dos territórios, sem virar seleção nem formar grupos.
- **Agora:** `POST /api/painel/criterios` dá a prévia: os que atendem (no todo, num grupo ou na seleção em uso; os filtros e o
  critério opcional "a até X km de …"), e, com `agrupar`, os grupos por proximidade em cadeia (os membros, os estados ou grupos
  deles e a extensão de ponta a ponta), os isolados, os sem coordenada e os pontos do mapa pequeno, com a regra em palavras
  ("densidade abaixo de 0,5", "…, agrupados a até 200 km uns dos outros"). A tela usa a rota na parte seguinte.
- **Permanece:** as demais rotas e a tela; as Condições e a Escolha dos territórios. Nota de transparência: o começo da tela
  desta capacidade entrou por engano, sem efeito, no commit `7cf5204` (correção do CI): o cliente da rota (`pedirCriterios`, em
  `painelApi.ts`), o tipo da regra e o texto dela na trilha (`RegraDaSelecao`, `textoDaRegra`, `regraConfere`, em
  `painelModel.ts`, inativos sem uma regra) e o componente `SelecionarPorCriterios.tsx`, que nada usa ainda; a parte B o completa
  e o liga à Seleção.
- **Motivo:** comando do responsável de 06/11/2026, item 6, com a decisão 4.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` ("Rota 6").
  - **Testes novos:** em `test_painel_pagina.py`, a planilha de distritos (os quatro que atendem, o grupo Alto Rio e Baixo Rio com
    a extensão conferida pelo pyproj, Campina isolada, Serra sem coordenada, a cadeia a 100 km sem grupos, a distância "a até
    150 km de Alto Rio", a seleção em uso, a província e as recusas) e, com a base versionada (job dados-reais), o aceite do
    comando (89; 6 grupos e 8 isolados; 46 municípios e 1.235 km; 24 do PA e 907 km; a cadeia conferida à parte com as
    geodésicas de todos os pares; nenhum "cluster").
### 2026-11-07 · Correção do CI da parte C1 (etapa 8 do comando, item 1): as zonas pelos nomes delas no gráfico
- **Classificação (regra 1):** mudança de comportamento (o que a tela mostra no nível de cima), prevista: é a parte C1 como
  registrada e descrita em `Docs/PAINEL_INTEGRADO_INTERFACE.md`, que o código não cumpria; não contraria a SPEC nem divergência
  aprovada.
- **Antes:** a execução 483 (`7cf5204`) foi a primeira com os roteiros de navegador das partes C1, C2 e D (na 482 o build parou no
  teste Node) e mostrou, em `ui_planilha_ficticia.py`, um defeito do produto: vendo por zona, o gráfico dizia "Cada condado vem
  das comunas dele: a soma.". A resposta do motor vinha com o nível `regioes`, mas a leitura dela na tela (`normalizarResposta`,
  `frontend/src/painelApi.ts`) só aceitava `estados`, `municipios` e `brasil` e, como os itens das zonas também são do tipo
  "estado", lia a resposta como `estados`: a nota, a bolha (que deve levar às comunas da zona) e os demais textos do nível de
  cima usavam os nomes do grupo de baixo.
- **Agora:** a resposta do nível de cima continua `regioes`; o gráfico diz "Cada zona vem das comunas dela: a soma." com a
  ressalva da soma, e a bolha de uma zona leva às comunas dela, como descrito na parte C1. Nível desconhecido continua lido pelos
  itens (só estados: `estados`).
- **Permanece:** os valores do motor, os demais níveis e a base do Brasil. Na mesma execução, `ui_mapa.py` (base versionada)
  falhou na proporção da legenda de tamanho do gráfico (os raios lidos, 22,18, 11,09 e 5,36 para 200 mil, 50 mil e 20 mil, não
  saem de uma mesma legenda); nada da legenda nem do caminho dele mudou desde a execução 481, em que o roteiro passou: tratado
  como instável e repetido neste envio (regra 5).
- **Motivo:** CI vermelho na execução 483; correção só do que falhou.
- **Documentação e testes:** `frontend/tests/painel.test.mjs` (o nível `regioes` mantido e um nível desconhecido lido pelos
  itens) e `backend/tests/ui_planilha_ficticia.py` (já conferia a nota das zonas); `Docs/PAINEL_INTEGRADO_INTERFACE.md` já
  descrevia o comportamento.

### 2026-11-07 · Correção do CI das partes C1, C2 e D (etapa 8 do comando, item 1): três testes novos
- **Antes:** a execução 482 (`71b7019`) falhou em três testes escritos nas próprias partes: em `areaDeAnalise.test.mjs`, o "Ver
  por" com o Norte inteiro esperava "Região | Distrito | Concelho"; em `test_painel_pagina.py`, o nível de cima conferia
  `rotulo_itens` na Tendência, e o total informado usava uma coluna "pessoa" como identificador individual. Como o build parou no
  teste Node, os roteiros de navegador não rodaram.
- **Agora:** o comportamento do produto não muda. Conclusão do diagnóstico: os três defeitos eram dos testes. O primeiro ficou
  desatualizado pela própria parte C2 (o Norte inteiro é o lugar em uso na trilha, e o "Ver por" dentro dele tem o distrito e
  o concelho, como confere o teste da C2); o segundo conferia na Tendência o rótulo que é da Série temporal (agora confere a
  Série e, na Tendência, a classe de cada item); o terceiro usava um nome de coluna que não é reconhecido como identificador
  individual sem a escolha da pessoa (agora "id_pessoa", como no teste das pessoas únicas).
- **Permanece:** o produto e as demais conferências.
- **Motivo:** CI vermelho na execução 482; correção só do que falhou.
- **Documentação e testes:** `frontend/tests/areaDeAnalise.test.mjs` e `backend/tests/test_painel_pagina.py`.

### 2026-11-07 · Nomes da base, parte D (etapa 8D do comando, item 1.4c): o total do todo informado pela pessoa, com a fonte
- **Classificação (regra 1), pela leitura, antes de codar:** item 1.4 do comando de 06/11/2026 ("o total do todo … vêm, nesta
  ordem: (a) de pessoas únicas …; (b) senão, da soma das unidades, com a ressalva; (c) ou de um total informado pela pessoa, com
  a fonte que ela indicar. A faixa diz qual dos três está em uso."), classificado de uma vez com os demais (entrada da navegação
  por níveis, abaixo). Mudança prevista: *escopo:* decorre do comando; *compatibilidade:* o valor fornecido pelo usuário é
  admitido pela SPEC (RQ-GOV-22), validado quanto à forma, sem validação externa de veracidade, registrado com a origem, o escopo
  (o todo, a competência), o conteúdo e o impacto, e com a limitação VALOR_FORNECIDO_PELO_USUARIO; não se propaga (só esta
  fonte, só o todo). Decisão tomada na implementação, para conferência do responsável: pela ordem do comando, com o
  identificador individual valem as pessoas únicas, e o total informado só fica no lugar da soma.
- **Antes:** numa planilha, o total do todo era as pessoas únicas (com o identificador) ou a soma das unidades; não havia como
  informar um total.
- **Agora:** o painel Colunas tem "Total do todo (opcional)": o total, a competência a que ele se refere e a fonte. Sem o
  identificador individual, o todo usa esse total na competência indicada (a faixa: "Total: informado por você (fonte: …), sem
  validação externa; a população é a soma das comunas."; a linha do todo, o mesmo total), com `origem: "informado"`,
  `contagem` e limitação VALOR_FORNECIDO_PELO_USUARIO no motor (`total_informado` em `/api/painel` e `/api/painel/lugar`).
- **Permanece:** os grupos e as zonas (pelas unidades); as outras competências (a soma); a planilha com o identificador (as
  pessoas únicas); a base do Brasil (recusa `total_informado`).
- **Motivo:** comando do responsável de 06/11/2026, item 1.4c.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (`total_informado`), `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a faixa) e
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (o painel Colunas).
  - **Testes novos:** em `test_painel_pagina.py`, o total informado no todo (50 no lugar de 45, a densidade, a limitação, a fonte,
    a variação não avaliável, os grupos pela soma, a linha do todo, outra competência, o identificador com precedência, as formas
    recusadas e a base do Brasil); em `paginaUnica.test.mjs`, as pendências e o total pronto; em `areaDeAnalise.test.mjs`, o
    total no pedido; em `ui_planilha_ficticia.py`, o painel Colunas reaberto com o total (999), o pedido e a faixa.

### 2026-11-07 · Nomes da base, parte C2 (etapa 8C do comando, item 1): a árvore de dois níveis, a trilha com o grupo de cima, a faixa dele e a conversa
- **Classificação (regra 1), pela leitura, antes de codar:** item 1 do comando de 06/11/2026 (aceite: "trilha "Portugal › Norte
  › Braga › Barcelos" e "Ver por: Região | Distrito | Concelho""), classificado de uma vez com os demais (entrada da navegação por
  níveis, abaixo). Mudança prevista: *escopo:* decorre do comando (a parte C1 trouxe o nível; esta, a árvore e a trilha);
  *compatibilidade:* a trilha e a árvore só leem a seleção (nada é calculado na tela); os números do grupo de cima vêm do motor,
  pelas unidades dele (a soma rotulada, com a ressalva, ou as pessoas únicas; INV-02, RQ-REP-14), nunca pela soma dos grupos.
- **Antes:** com o grupo de cima (parte C1), a árvore listava só os condados, a trilha ia do todo ao condado ("Solária › Alto
  Vésper › Vesperina"), `/api/painel/lugar` recusava `regiao` (parâmetro desconhecido) e a conversa não pedia o nível de cima.
- **Agora:** a árvore tem uma seção por zona, com a caixa de três estados (marcar a zona marca os condados dela) e as contagens
  ("2 condados · 8 comunas"), e os condados dentro. A trilha passa pela zona: "Solária › Zona Serrana › Alto Vésper ›
  Vesperina"; a zona inteira ou tudo dentro dela, "Solária › Zona Serrana" (em parte, tocável); tocar na zona leva às comunas
  dela ("Zona Serrana: todas as comunas dela."), e o "Ver por" dentro dela tem o condado e a comuna. A faixa da zona mostra os
  números dela, pelas comunas, com a origem e o todo como referência (`POST /api/painel/lugar` com `regiao`; só quando pedido).
  Na conversa, "mostre as zonas" mostra o nível de cima ("Mostrei as zonas: cada bolha é uma zona, pelas comunas dela, com a
  densidade."), só com os rótulos do grupo de cima.
- **Permanece:** a base do Brasil (a trilha, a árvore e o lugar de sempre; `regiao` recusado no lugar); uma planilha com um nível
  de grupo (a árvore e a trilha de antes).
- **Motivo:** comando do responsável de 06/11/2026, item 1.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a árvore e a trilha com o grupo de cima), `Docs/PAINEL_INTEGRADO.md`
    (`regiao` no lugar) e `Docs/CONVERSACAO_INCREMENTO_FN.md` ("mostre as macrorregiões").
  - **Testes novos:** em `areaDeAnalise.test.mjs`, a trilha "Portugal › Norte › Braga › Barcelos", o distrito, o Norte inteiro e em
    parte, regiões diferentes, o nível de cima e o de grupo dentro do Norte, "Toda a base", o "Ver por" dentro da região e o
    pedido da conversa; em `test_painel_pagina.py`, o lugar da Macro Leste (21, 1.500, 14, a soma) e as recusas (desconhecida,
    sem a coluna de cima, base do Brasil); em `test_conversa_grafico.py`, "mostre as macrorregiões"; em `ui_planilha_ficticia.py`,
    as seções das zonas, marcar a Zona Serrana (a trilha e a faixa da zona), Vesperina com os quatro níveis e "Mostre as zonas".
  - **Teste que muda de propósito:** em `ui_planilha_ficticia.py`, a trilha depois de "Mostre só o condado Costa Ondina" (antes,
    "Solária › Costa Ondina"; agora, com a zona da planilha fictícia, "Solária › Zona Marítima › Costa Ondina").

### 2026-11-07 · Nomes da base, parte C1 (etapa 8C do comando, item 1): o segundo nível de grupo de uma planilha, no painel Colunas, no motor e no "Ver por"
- **Classificação (regra 1), pela leitura, antes de codar:** item 1 do comando de 06/11/2026 ("os níveis de grupo (até dois, do
  mais alto ao mais baixo)"; "Os níveis de grupo vêm das colunas que a pessoa indicar (até duas); nada é presumido"; aceite
  "Ver por: Região | Distrito | Concelho"), classificado de uma vez com os demais (entrada da navegação por níveis, abaixo), com a
  decisão "Soma automática" (divergência aprovada de CAP-AGR-01). Mudança prevista: *escopo:* decorre do comando;
  *compatibilidade:* a hierarquia de dois níveis é a do modelo de planilha (`territorio_superior_1` e `_2`) e a de
  `describe_hierarchy`; os valores do nível de cima vêm do motor, pelas unidades de cada um (pessoas únicas com o identificador;
  senão, a soma rotulada como soma, com a ressalva; INV-02, V-14, RQ-REP-14), nunca pela soma dos grupos; níveis diferentes nunca
  no mesmo gráfico (RQ-DAD-30); nada é presumido (a coluna é a que a pessoa escolhe, e a hierarquia inconsistente fica sem o
  nível, com o motivo). A árvore de dois níveis e a trilha com o grupo de cima ficam para a parte C2.
- **Antes:** o painel Colunas tinha um nível de grupo (o grupo territorial); o motor recusava qualquer outro nível
  ("Nível do gráfico inválido: use "municipios", "estados" ou "brasil".") e papel ("Papel de campo desconhecido no
  mapeamento: …"); o "Ver por" de uma planilha tinha duas opções ("Condado | Comuna").
- **Agora:** o painel Colunas tem o **grupo de cima** (papel `grupo_territorial_superior`, opcional, só com o grupo territorial
  escolhido) e os nomes dele (singular, plural e gênero; sem resposta, "região"); o pré-exame o recebe como o nível superior 2.
  O motor aceita `nivel: "regioes"` numa planilha com essa coluna e a hierarquia consistente (cada grupo num valor só da coluna de
  cima): cada valor de cima é um item, com os valores pelas unidades dele, a Tendência e a Série pelas mesmas somas, a ordem do
  indicador e a linha do todo; `rotulos.grupo_superior` vai e volta; numa planilha, `disponibilidade.regioes` diz se o nível existe
  (falsa, com o motivo, sem a coluna ou com a hierarquia inconsistente; na base do Brasil, a chave não vem, e o nível é recusado). Na tela, o "Ver por" oferece os três níveis
  ("Zona | Condado | Comuna"), e vendo por zona: uma bolha por zona, a nota "Cada zona vem das comunas dela: a soma." com a
  ressalva, o aviso "Ver por zona: cada ponto é uma zona inteira, pelas comunas dela.", o resumo "Todas as zonas (2)", o mapa
  indisponível com o atalho às comunas e a bolha que abre as comunas da zona. Na conversa, vendo por grupo numa planilha, a
  ordenação e a descrição da seleção dizem o nível pelo nome da base ("Ordenei as províncias …", "A seleção está no nível das
  províncias"; no nível de cima, "as macrorregiões"; antes, "os estados" também numa planilha, desde que o nível de grupo da
  planilha passou a existir), e as respostas verificadas sobre o nível de cima o chamam pelo nome dele; pedidos de distância,
  de condições e de agregação vendo por zona levam às unidades, como vendo por grupo.
- **Permanece:** a base do Brasil (nenhum nível novo; o papel novo é recusado; "os estados" na conversa); uma planilha sem a
  coluna de cima (o "Ver por" com duas opções); a árvore da Seleção e a trilha com um nível de grupo (parte C2); a conversa não
  recebe o papel novo nem pede o nível de cima.
- **Motivo:** comando do responsável de 06/11/2026, item 1, com a decisão "Soma automática".
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (o papel, o nível `regioes`, os rótulos e a disponibilidade),
    `Docs/PAINEL_INTEGRADO_INTERFACE.md` (o "Ver por" com três níveis), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (o painel
    Colunas) e `Docs/CONVERSACAO_INCREMENTO_FN.md` (os níveis de grupo pelo nome na conversa).
  - **Testes novos:** em `test_painel_pagina.py`, as macrorregiões pela soma das unidades (Leste 21 e 1.500, 14; Oeste 24 e 2.400,
    10), a escolha, a Tendência, a disponibilidade, a hierarquia inconsistente, a coluna sem o grupo ou repetida e a base do
    Brasil; em `areaDeAnalise.test.mjs`, os grupos de cima pelo catálogo (Norte e Alentejo; a hierarquia quebrada e sem o segundo
    valor, nenhum), o "Ver por" "Região | Distrito | Concelho", a escolha do nível de cima, a árvore, a trilha, os textos e o mapa;
    em `ui_planilha_ficticia.py`, a coluna de cima (zona), o gênero sugerido, o "Ver por" "Zona | Condado | Comuna" e as 2 zonas;
    em `test_conversa_grafico.py`, os níveis de grupo pelo nome (`os_do_nivel`, `explicacao.unidades`).
  - **Teste que muda de propósito:** em `test_painel_pagina.py`, a conferência das chaves estritas usava `nivel: "regioes"` como
    exemplo de nível inválido; "regioes" passou a ser o nível de cima de uma planilha, e na base do Brasil a recusa diz isso.
    O exemplo de nível inválido passou a ser "paises" (a mesma mensagem de antes), e a recusa nova é conferida.
### 2026-11-07 · Correção do CI da parte B2 (etapa 8B do comando, item 1): dois roteiros de navegador
- **Antes:** a execução 480 (`b1058bb`) falhou em três roteiros: `ui_pagina_unica.py` (no catálogo sintético e na base
  versionada) esperava que uma planilha não tivesse o "Ver por" (`analise-nivel` ausente), e `ui_planilha_ficticia.py` esperava
  um pedido novo ao motor ao voltar de "Ver por Condado" para as comunas.
- **Agora:** o comportamento do produto não muda. Conclusão do diagnóstico: no primeiro, o teste ficou desatualizado pela
  mudança de propósito da parte B2 (com a coluna-mãe, o "Ver por" de uma planilha tem a província e o distrito), e a
  conferência passa a esperar "Província | Distrito"; no segundo, o defeito era do roteiro: as comunas já tinham sido calculadas,
  e a tela as mostra da memória das últimas respostas, sem pedido novo; o roteiro passa a conferir pela tela (o "Comuna"
  marcado e "Todas as comunas (16)"), como já fazia em outros pontos.
- **Permanece:** o produto e as demais conferências dos dois roteiros.
- **Motivo:** CI vermelho na execução 480; correção só do que falhou.
- **Documentação e testes:** os dois roteiros (`backend/tests/ui_pagina_unica.py` e `backend/tests/ui_planilha_ficticia.py`).
  A descrição do "Ver por" numa planilha já estava em `Docs/PAINEL_INTEGRADO_INTERFACE.md` (parte B2).

### 2026-11-07 · Nomes da base, parte B2 (etapa 8B do comando, item 1): o "Ver por" com os grupos de uma planilha
- **Classificação (regra 1), pela leitura, antes de codar:** itens 1 e 2.1 do comando de 06/11/2026 (o "Ver por" com os níveis da
  base, também numa planilha), classificados de uma vez com os demais (entrada da navegação por níveis, abaixo), com a decisão
  "Soma automática" (divergência aprovada de CAP-AGR-01). Mudança prevista: *escopo:* decorre do comando; *compatibilidade:* os
  valores de cada grupo vêm do motor, pelas unidades (pessoas únicas por deduplicação, com o identificador individual, ou a
  soma rotulada como soma, com a ressalva; INV-02, V-14, RQ-REP-14); grupos e unidades nunca no mesmo gráfico (RQ-DAD-30).
  Decisão tomada na implementação, para conferência do responsável: numa planilha, marcar o todo continua mostrando as unidades
  (na base do Brasil, o todo vê por estado desde 06/11/2026); os grupos aparecem pelo "Ver por".
- **Antes:** numa planilha, o nível de grupo não existia: `nivel: "estados"` → 422 "O nível estados existe só na base do
  Brasil…", e a disponibilidade dizia "não há bolha de província: somar os distritos seria uma agregação (CAP-AGR-01)…"; o
  "Ver por" não aparecia.
- **Agora:** numa planilha com a coluna-mãe, `nivel: "estados"` traz os grupos como itens (`id: "uf:<valor>"`, o nome do grupo),
  com os valores pelas unidades de cada um (as pessoas únicas, com o identificador; senão, a soma, com a limitação da soma no
  item e no topo), a Tendência e a Série pelas mesmas somas, a ordem do indicador (a lista em tela estreita) e a linha do todo;
  a disponibilidade do nível é verdadeira. Na tela, o "Ver por" oferece "Condado | Comuna"; vendo por condado, uma bolha por
  condado, com a nota "Cada condado vem das comunas dele: a soma." e a ressalva da soma, e o aviso "Ver por condado: cada ponto
  é um condado inteiro, pelas comunas dele." (o motivo de quando o nível não vale termina em "cada condado vem de todas as
  comunas dele.", sem a contagem estadual de médicos únicos da base do Brasil). A trilha de uma planilha com a coluna-mãe
  passa pelo grupo ("Solária › Norte › comuna"; antes, "Solária › comuna"), e tocar no todo leva a todas as unidades, com o
  aviso "Solária: todas as comunas.". Sem a coluna-mãe, `nivel: "estados"` → 422 "Sem a coluna d… (papel grupo_territorial),
  não há nível acima …".
  Na conversa, "mostre os condados" (e "volte aos condados") mostra os condados: "Mostrei os condados: cada bolha é um condado,
  pelas comunas dele, com a densidade." (antes, "Esta base não tem um nível acima das comunas no gráfico…", que deixou de ser
  verdade); "volte aos estados" numa planilha com a coluna-mãe recebe "Nesta base, o nível acima das comunas são os condados.
  Nada mudou no gráfico.", com o botão "Mostrar os condados".
- **Permanece:** a base do Brasil (o nível estados pela fonte estadual); numa planilha, marcar o todo mostra as unidades, e o
  mapa do nível de grupo não existe ainda (o atalho leva às unidades no mapa); sem a coluna-mãe, a conversa continua dizendo
  que não há nível acima das unidades.
- **Motivo:** comando do responsável de 06/11/2026, itens 1 e 2.1, com a decisão "Soma automática".
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (`nivel: "estados"` numa planilha), `Docs/PAINEL_INTEGRADO_INTERFACE.md` (o
    "Ver por" e a trilha numa planilha) e `Docs/CONVERSACAO_INCREMENTO_FN.md` (o nível acima das unidades na conversa).
  - **Testes novos:** em `test_painel_pagina.py`, as províncias pela soma (Norte 21 e 1.500, densidade 14; Sul 24 e 2.400, 10),
    a limitação da soma, a ordem do indicador, a linha do todo, a recusa de uma província inexistente e a da planilha sem a
    coluna-mãe; em `ui_planilha_ficticia.py`, "Ver por Condado" (4 bolhas, a nota com a ressalva, o aviso) e a volta às
    comunas; em `areaDeAnalise.test.mjs`, o motivo do nível de grupo numa planilha (`motivoDaUnidade` com a base).
  - **Testes que mudam de propósito:** em `test_painel_pagina.py`, a disponibilidade do nível de grupo numa planilha (antes
    falsa, com o motivo da agregação; agora verdadeira) e o nível estados na planilha (antes recusado); em
    `test_conversa_grafico.py`, "volte aos estados" numa planilha com a coluna-mãe (antes, "Esta base não tem um nível acima
    dos distritos"; agora, a pergunta com o botão "Mostrar as províncias"), com "mostre as províncias" e a planilha sem a
    coluna-mãe; em `ui_planilha_ficticia.py`, "Mostre os condados" (antes, a recusa; agora, as 4 bolhas e a trilha no todo).

### 2026-11-07 · Nomes da base, parte B1 (etapa 8B do comando, item 1.4): o total do todo e do grupo de uma planilha na faixa, com a origem, e a linha do todo
- **Classificação (regra 1), pela leitura, antes de codar:** item 1.4 do comando de 06/11/2026, classificado de uma vez com os
  demais (entrada da navegação por níveis, abaixo), com a decisão aprovada na consulta da mesma data: **"Soma automática"**, com
  a ressalva sempre à vista — divergência aprovada de CAP-AGR-01. Mudança prevista: *escopo:* decorre do comando (1.4, e 2.2 e
  2.3 em qualquer base); *compatibilidade:* com o identificador individual, as pessoas únicas por deduplicação sobre a união são
  previstas em CAP-AGR-01 (UNIDADES_DISTINTAS, "sem pergunta"; AT-54, variante com identificador); a soma é rotulada como soma,
  com a limitação SOMA_COM_POSSIVEL_DUPLA_CONTAGEM (V-14, RQ-REP-14); todo número vem do motor (INV-02). O total informado pela
  pessoa (1.4c) e os níveis de grupo no "Ver por" ficam para as partes seguintes.
- **Antes:** numa planilha, `POST /api/painel/lugar` recusava ("… vêm das fontes nacional e estadual da base do Brasil."); a
  faixa do lugar e a linha do todo no gráfico só existiam na base do Brasil (`contexto` era `{"brasil": null}`).
- **Agora:** numa planilha, o lugar traz o todo (o nome do todo ou "Toda a base") e o grupo da coluna-mãe, pelas unidades: com
  o identificador individual em todas as linhas, as pessoas únicas da união; sem ele, a soma das unidades, com a limitação da
  soma; a população é a soma das unidades, cada uma uma vez (sem a de alguma, a densidade não é avaliável). A resposta do
  gráfico traz `contexto.todo`, e a tela mostra a faixa no alto das análises, com a linha `analise-faixa-origem` que diz a origem
  ("Total: a soma das comunas." com a ressalva da soma, ou "Total: pessoas únicas, pelo identificador individual…"), e a linha
  tracejada do todo no gráfico ("Solária 1,52"). Sem as premissas temporais, a variação e a série saem, com o motivo.
- **Permanece:** a base do Brasil (as fontes nacional e estadual, nunca a soma dos municípios); os itens do gráfico; o "Ver por" e
  as bolhas de grupo, que numa planilha ainda não existem; nenhum identificador sai do motor, e nada vai ao provedor de IA.
- **Motivo:** comando do responsável de 06/11/2026, itens 1.4, 2.2 e 2.3, com a decisão "Soma automática".
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (rota 5 numa planilha e `contexto.todo`) e `Docs/PAINEL_INTEGRADO_INTERFACE.md`
    (a faixa numa planilha).
  - **Testes novos:** `test_lugar_da_planilha_com_o_identificador_conta_pessoas_unicas` (7 pessoas únicas, onde a soma daria 8;
    o grupo; nenhum identificador na resposta) e, em `ui_planilha_ficticia.py`, a faixa da Solária (a origem, a ressalva, o número
    do motor) e a linha do todo.
  - **Testes que mudam de propósito:** em `test_painel_pagina.py`, a planilha no lugar (antes recusada; agora a soma da Solária,
    45 e 3.900, e a Província Norte, 21 e 1.500, e a recusa de um grupo inexistente) e o `contexto` da planilha (antes só
    `{"brasil": null}`; agora com `todo`).

### 2026-11-07 · Nomes da base, parte A (etapa 8A do comando, item 1): o nome do todo, "Toda a base", o gênero no painel Colunas e os textos que seguem o nível
- **Classificação (regra 1), pela leitura, antes de codar:** item 1 do comando de 06/11/2026, classificado de uma vez com os demais
  (entrada da navegação por níveis, abaixo). Esta parte cobre os itens 1.1 (os três papéis dos nomes, com o gênero onde couber),
  1.2 (o nome do todo no painel Colunas; sem resposta, "Toda a base") e 1.3 (os textos que nomeiam o nível seguem o nível em uso).
  Mudança prevista: *escopo:* decorre do comando; *compatibilidade:* só nomes e textos (G1: nenhuma palavra territorial fixa),
  sem cálculo novo; o contrato da API ganha um campo aditivo (`rotulos.todo`). Os níveis de grupo (até dois) e os totais da
  planilha (1.4) ficam para as partes seguintes.
- **Antes:** numa planilha, o todo se chamava sempre "Toda a planilha" (a raiz da Seleção, a trilha, os títulos, a Escolha dos
  territórios: "Partir de: Toda a planilha", "entre as comunas de toda a planilha"), e o motor e a conversa diziam "em toda a
  planilha" ("Procurar em toda a planilha"); o painel Colunas não perguntava o nome do todo nem o gênero (a tela e o motor o
  deduziam pela terminação, com regras diferentes). Vendo por estado, a nota da Tendência sem classificação dizia "Nenhum
  município recebeu classe", a Série temporal vazia, "Escolha até 10 municípios", e a linha de método dos Detalhes, "Municípios ·
  competência …".
- **Agora:**
  - **Painel Colunas:** "Nome do todo (opcional)" e, com ele, "Como se diz" (sem artigo, "de Portugal"; "o"; "a", "da Solária";
    "os"; "as"); "Gênero da unidade" e "Gênero do grupo" ("Masculino (o, os)", "Feminino (a, as)"), sugeridos pela terminação. O
    gênero vai sempre ao motor, para a tela e o motor concordarem igual.
  - **O todo pelo nome:** a raiz da Seleção, a trilha ("Solária › …"), os títulos ("nas comunas da Solária", "· Solária ·"),
    "Todos os distritos da Solária (40)", a Escolha dos territórios ("Partir de: Solária"; "entre as comunas da Solária"), a
    proteção ("Esta análise ainda é da Solária") e os avisos da raiz ("Solária inteira marcada"); sem o nome, "Toda a base",
    "da base", "de toda a base" e "Toda a base marcada".
  - **Motor e conversa:** `rotulos.todo` (`{"nome", "artigo"}`) nas opções de uma planilha, validado (422 para outro artigo ou
    nome que não seja texto) e devolvido na resposta; a origem da referência diz "na Solária" (ou "em toda a base"); a conversa
    diz "na Solária"/"em toda a base" e oferece "Procurar na Solária", com o rascunho "procure a referência em toda a base", que
    a gramática passa a reconhecer (com "em toda a planilha", como antes).
  - **Os textos que nomeiam o nível** seguem o nível em uso: vendo por estado, "Nenhum estado recebeu classe…", "Escolha até 10
    estados…" e "Estados · competência…".
- **Permanece:** a base do Brasil (o todo é o Brasil; "de todo o país"; nenhum `rotulos` vai ao motor); os cálculos; as
  mensagens que falam do arquivo ("A planilha não tem a coluna…"); os exemplos do painel Colunas; um nível de grupo (o segundo,
  na parte C).
- **Motivo:** comando do responsável de 06/11/2026, item 1.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` ("Os nomes de uma planilha", a Seleção, a trilha, a Escolha dos
    territórios e os títulos), `Docs/PAINEL_INTEGRADO.md` (`rotulos.todo` no contrato) e o `README.md`.
  - **Testes novos:** `test_painel_pagina.py` (o nome do todo na origem da referência e na resposta; as recusas), Node
    (`nomeDoTodo`, `doTodo`, `deTodoOTodo`, `todoMarcado`, a trilha com o nome, `deOndeEhOResultado` com o nome, `rotulosDe`
    com o todo, `editarTodo`, `editarGenero` e o todo que continua ao trocar a coluna) e, em `ui_planilha_ficticia.py`, o gênero
    sugerido e o nome "Solária" com o artigo no painel Colunas.
  - **Testes que mudam de propósito:** `test_painel_pagina.py` ("em toda a base" na origem), `painel.test.mjs` ("da base",
    "Toda a base"), `areaDeAnalise.test.mjs` ("de toda a base", "toda a base, uma ou mais províncias", a trilha "Toda a base",
    "de toda a base" na proteção), `ui_planilha_ficticia.py` (a raiz, os títulos e a frase com "Solária") e `ui_pagina_unica.py`
    (a raiz "Toda a base", sem o nome do todo).

### 2026-11-07 · Resposta digitada a uma alternativa: o mês pela palavra inteira, e o pedido de outra função não é resposta
- **Classificação (regra 1), pela leitura, antes de codar:** mudança surgida na correção de uma falha do CI (execução 476, o passo
  14 de `ui_navegacao.py`, o aceite do item 5): com "Ir para MARABA (PA)" e "Adicionar à seleção" pendentes (a pergunta de valor
  fora da análise em uso, item 4), "agregue Marabá e Parauapebas como Carajás" era tomado como a escolha "Ir para MARABA (PA)", e
  o grupo não era criado. Mudança prevista: *escopo:* decorre do item 5 (o pedido de agregar pela conversa) e corrige um defeito
  do reconhecimento; *compatibilidade:* o gestor continua escolhendo só entre as alternativas da pergunta, sem o provedor, e nada
  muda nos números nem no motor.
- **Antes:** a pontuação da resposta digitada contava o mês pelo começo de qualquer palavra: "mar" (março) casava com "Marabá"
  na mensagem e no rótulo "Ir para MARABA (PA)", e somava 4 pontos, o bastante para a escolha valer como "forte"; e um nome em
  comum com a alternativa bastava, numa mensagem de até 6 palavras, mesmo com o verbo de outra função.
- **Agora:** o mês conta pela palavra inteira, por extenso ou abreviado ("mar", "março", "jan", "junho"); e, com uma coincidência
  fraca, uma mensagem que cita outra função (agregar, comparar, ordenar, exportar) que a alternativa não cita segue como pedido
  novo ("agregue Marabá e Parauapebas como Carajás", "compare Marabá e Tucuruí").
- **Permanece:** as respostas digitadas de antes ("Município.", "a do Pará", "PB", "o primeiro", "junho", "a de janeiro", "jan")
  e as novas que escolhem pelo nome ("ir para Marabá", "Marabá", "adicionar à seleção"); "deixa pra lá" cancela; a pergunta se
  repete sem escolha clara.
- **Motivo:** defeito achado no CI do aceite do item 5 (o pedido de agregar pela conversa, com a confirmação conferida).
- **Documentação e testes:** `Docs/DIALOGO_GOVERNADO.md` (resposta a esclarecimento); `backend/tests/test_dialogo.py`, teste novo
  `test_pedido_de_outra_funcao_com_um_nome_da_alternativa_nao_e_resposta` (a oferta de Marabá, as respostas que continuam e o mês
  pela palavra inteira, com "Março de 2024").

### 2026-11-07 · Agregar territórios (etapa 7 do comando, item 5): o Juntar sai das Ferramentas e vira um painel da Seleção, com o grupo no lugar dos membros
- **Classificação (regra 1), pela leitura, antes de codar:** item 5 do comando de 06/11/2026, classificado de uma vez com os demais
  (entrada da navegação por níveis, abaixo): decisão 3 do próprio comando (o Juntar vira "Agregar territórios", na Seleção).
  Mudança prevista: *escopo:* decorre do comando; *compatibilidade:* a soma continua do motor (CAP-AGR-01, o campo `conjuntos` de
  `/api/painel`, sem mudança no contrato), com a ressalva da soma (RQ-REP-14; G3 do comando); a tela não calcula (INV-02) e só tira
  da seleção, pela mesma exclusão da árvore, os membros que estavam nela. Surgidas na implementação e também previstas (decorrem do
  item e não contrariam a SPEC): o grupo guarda os membros que saíram da seleção, para o desfazer devolver só esses; as perguntas e
  as orientações da conversa dizem "agregar"; a agregação escolhida sem nomes diz o caminho (a gaveta que ela abria saiu); o limite
  de 50 grupos passa a ser dito (antes, o pedido além dele era ignorado em silêncio).
- **Antes:**
  - O Juntar ficava nas Ferramentas de cada análise (a gaveta `analise-juntar`): os membros eram escolhidos pelas bolhas do gráfico
    ou pela tabela dos Detalhes, sem busca (no Pará, 144 bolhas pequenas); o conjunto tinha "Nome do conjunto" (sem nome, os nomes
    dos membros), e os membros continuavam no gráfico ao lado dele.
  - Em "Na análise", o conjunto era uma etiqueta com o nome e o × ("Desfazer o conjunto …"), sem números nem ressalva; o estado em
    parte dizia "Pará · 142 de 144".
  - A conversa: "junte Manaus, Iranduba e Manacapuru" criava o conjunto com os nomes dos membros no rótulo, abria a gaveta Juntar e
    respondia "Juntei … num conjunto", com os membros ao lado; "… como Carajás" não dava nome; comparar e juntar no mesmo pedido
    perguntavam "Uma função por vez: comparar lado a lado ou juntar num conjunto?", com "Comparar" e "Juntar"; a orientação da
    caixa dizia "comparar, juntar, usar como referência".
  - A tabela dos Detalhes não tinha busca. O cartão de contexto da conversa listava o Juntar entre as funções das análises;
    "Entenda esta análise" da Distribuição citava "Comparar e Juntar"; a gaveta Comparar dizia "Com mais, use Juntar.".
- **Agora:**
  - **As ferramentas da Seleção** são Buscar e Agregar territórios (Selecionar por critérios vem no item 6). O painel
    (`AgregarTerritorios.tsx`) tem a mesma busca da Seleção (digitar e marcar; cada resultado com a caixa e o estado, "PARAUAPEBAS
    (PA) · Pará"), a lista de um estado para marcar ("Ou marque na lista de um estado"), os escolhidos em etiquetas com o ×
    ("Escolhidos"), "Nome do grupo" (a sugestão "Grupo 1", editável), "O grupo fica no lugar dos membros" (marcada) e "Criar
    grupo". Vale juntar municípios de estados diferentes.
  - **Em "Na análise",** o grupo com a marca "grupo", o número de unidades, os profissionais e a densidade que o motor devolveu
    ("Carajás · grupo · 2 municípios · 894 médicos · 1,52 por mil"), o ✎ (o mesmo painel, com "Salvar grupo": o nome e os membros)
    e o × (desfaz), e a ressalva da soma abaixo; o estado em parte diz "Pará · 142 de 144 municípios", e muitas etiquetas de
    municípios rolam numa caixa baixa, para o grupo continuar à vista.
  - **Com a opção marcada,** os membros que estavam na seleção saem dela, e o grupo fica no lugar deles: ninguém aparece duas vezes
    no mesmo gráfico; desmarcada, aparecem os dois. O grupo guarda quais membros saíram: só esses voltam ao desfazê-lo ou editá-lo
    (um membro de outro estado, que não estava na seleção, não entra nela). Criar um grupo leva a análise aos municípios. Na
    trilha, membros de um estado ficam dentro dele ("Brasil › Pará"); de estados diferentes, em "Brasil › Seleção".
  - **A conversa:** "agregue Marabá e Parauapebas como Carajás" (também "com o nome …" e "chamado …") cria o mesmo grupo, no lugar
    dos membros, com o nome (campo aditivo `nome_do_grupo` no `painel` da resposta; sem ele, "Grupo N"), sem abrir gaveta; a
    resposta diz "Agreguei MARABA (PA) e PARAUAPEBAS (PA) como Carajás, no lugar deles: a bolha soma as contagens dos componentes,
    com possível dupla contagem (…)." e só aparece com a confirmação conferida da área (o selo "conferido: está na tela"). Os dois
    pedidos juntos perguntam "Uma função por vez: comparar lado a lado ou agregar num grupo?", com "Comparar" e "Agregar"; "Para
    agregar, diga …"; a orientação da caixa diz "comparar, agregar, usar como referência". A agregação escolhida sem nomes (numa
    alternativa) diz "Para agregar, use Agregar territórios, na Seleção de Territórios, ou diga os nomes no pedido."; além de 50
    grupos, "A análise já tem 50 grupos, o máximo: desfaça um deles para agregar outro." (também no painel).
  - **A tabela dos Detalhes** ganha a busca ("Buscar na tabela", `analise-tabela-busca`), que só filtra as linhas pelo nome; sem
    linha, "Nenhuma linha com esse nome.".
  - **Os textos** que citavam o Juntar (o cartão de contexto da conversa, "Entenda esta análise" da Distribuição e a gaveta
    Comparar) indicam Agregar territórios, na Seleção.
- **Permanece:** o motor e o contrato de `/api/painel` (`conjuntos` com `id`, `rotulo` e `membros`; as marcas da tela, `substitui`
  e `retirados`, não vão ao motor); a soma das contagens e das populações, com possível dupla contagem e a ressalva; o anel e o
  rótulo do grupo no gráfico; a Comparar (a gaveta e a marcação pelas bolhas com ela aberta); na Análise Espacial, o grupo sem
  distância; o pedido da conversa continua `funcao: "juntar"` (nome interno); nada novo vai ao provedor de IA.
- **Motivo:** comando do responsável de 06/11/2026, item 5 (decisão 3 do comando).
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (as ferramentas da Seleção, Agregar territórios, "Na análise", Funções,
    Desfazer, Detalhes e testes), `Docs/CONVERSACAO_INCREMENTO_FN.md` (comparar e agregar; a orientação),
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (a agregação escolhida), `Docs/MAPA_DA_PAGINA_UNICA.md` (o clique com a
    Comparar) e o `README.md`.
  - **Testes novos:** `frontend/tests/painel.test.mjs` ("Agregar territórios …": `baseSemUnidades`, `baseComUnidades` e
    `membrosNaSelecao`; a agregação sem nomes e o limite), `frontend/tests/conversaGrafico.test.mjs` (o nome do grupo no pedido),
    `backend/tests/test_conversa_grafico.py` ("agregue Manaus e Tefé como Médio Solimões") e o passo 14 de
    `backend/tests/ui_navegacao.py` (o aceite com a base versionada: "Pará · 142 de 144 municípios", Carajás com 894 médicos e
    1,52 por mil e a ressalva, no lugar das duas no gráfico; o ✎ com MACAPA (AP) e "Brasil › Seleção"; o × que devolve só o
    Pará; a busca da tabela; "agregue Marabá e Parauapebas como Carajás" com o selo).
  - **Testes que mudam de propósito:** `test_conversa_grafico.py` (o "junte" responde "Agreguei …, no lugar deles"),
    `painel.test.mjs` (o juntar da conversa: "Grupo 1", no lugar dos membros, com `retirados`, sem gaveta; o que vai ao motor sem
    as marcas da tela), `conversaGrafico.test.mjs` e `ui_planilha_ficticia.py` (a orientação diz "comparar, agregar"),
    `test_contexto_conversa.py` (Agregar territórios entre as funções da página, sem o Juntar) e `ui_area_de_analise.py` (o passo
    12: o Juntar fora das Ferramentas, o grupo criado na Seleção pela busca e pela lista do estado, a linha em "Na análise" e a
    busca na tabela; a descrição e o resumo final). As listas dos verbos que só aparecem com a confirmação (`AFIRMA_EXECUCAO`, em
    `conversaGrafico.test.mjs` e `ui_execucao_conversa.py`) ganham "Agreguei": ficam mais estritas.

### 2026-11-06 · Os estados em tela estreita (etapa 6 do comando, item 7): a lista na ordem do motor e, nas bolhas, os nomes só dos destaques
- **Classificação (regra 1), pela leitura, antes de codar:** item 7 do comando de 06/11/2026, classificado de uma vez com os demais
  (entrada da navegação por níveis, abaixo). A ordem da lista foi consultada e aprovada na mesma data: **"Ordem do motor"**
  (CAP-SUB-02, sem mostrar as posições). Mudança prevista: *escopo:* decorre do comando; *compatibilidade:* a ordem vem do motor
  (CAP-SUB-02, empates na mesma posição, sem desempate artificial; INV-02), a tela só posiciona e desenha, e o contrato de
  `/api/painel` ganha um campo aditivo.
- **Antes:** vendo por estado, o gráfico de bolhas mostrava as 27 siglas ao mesmo tempo, também no celular (cerca de 300 px de
  desenho, com rótulos sobrepostos e longe das bolhas); o contorno dos rótulos tinha 3 px opacos, que no escuro apagavam as bolhas.
- **Agora:**
  - **A lista ordenada** (`ListaDosGrupos.tsx`): no celular (até 639 px), vendo por estado, a Distribuição abre na lista, uma linha
    por estado na ordem do motor (do DF, 4,41, ao MA, 1,13, em junho de 2024), com a sigla, o ponto na escala do indicador, o valor
    e a marca do todo ("Brasil 2,36"); tocar numa linha desce até o estado; "Lista | Bolhas" troca para as bolhas.
  - **Nas bolhas dos estados** (no computador e no celular), os nomes só dos 3 maiores e dos 3 menores pela ordem do motor (com os
    empates no corte), dos marcados e do tocado; o nome deslocado ganha a linha guia até a bolha; o contorno dos rótulos é fino
    (2 px) e translúcido nos modos claro e escuro.
  - **O motor** devolve, no nível estados, `ordem_do_indicador` (os estados do maior para o menor, com as posições de CAP-SUB-02;
    os não avaliáveis no fim, sem posição).
- **Permanece:** os valores, os pedidos ao motor e a chave do cálculo; o mapa dos estados; o gráfico dos municípios (os nomes dos
  municípios continuam como antes: os marcados, as bases da Escolha dos territórios e os primeiros da ordenação); no computador, o
  padrão continua o gráfico de bolhas.
- **Motivo:** comando do responsável de 06/11/2026, item 7, com a resposta da consulta ("Ordem do motor").
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (`ordem_do_indicador`), `Docs/PAINEL_INTEGRADO_INTERFACE.md` ("Os estados em tela
    estreita" e os testes) e o `README.md`.
  - **Testes novos:** `frontend/tests/areaDeAnalise.test.mjs` (`ordemDoIndicadorDe` e `destaquesDaOrdem`), o passo 13 de
    `backend/tests/ui_navegacao.py` (360 px, claro e escuro) e, em `backend/tests/test_painel_pagina.py`, a ordem do motor nos
    estados (catálogo sintético, com o não avaliável no fim e a ordem da quantidade, e a base versionada, do DF ao MA).
  - **Teste que muda de propósito:** `test_states_level_uses_the_state_source_and_the_state_population` (as chaves do topo dos
    estados ganham `ordem_do_indicador`).

### 2026-11-06 · Pergunta não é comando (etapa 5 do comando, parte B): os números do motor, o destaque, "Abrir"/"Ir para" e a confirmação conferida com o lugar na tela
- **Classificação (regra 1), pela leitura, antes de codar:** itens 4.2 a 4.5 do comando de 06/11/2026, classificados de uma vez com
  os demais (entrada da navegação por níveis, abaixo). Mudança prevista: *escopo:* decorre do comando (item 4); *compatibilidade:*
  todo número da resposta vem do motor, copiado como segmento conferido (INV-02, RQ-SIN-02/03; o lugar fora da análise em uso é
  calculado pelo próprio motor, sem nada calculado na conversa), a distância é "em linha reta" (V-06), a ação de tela não muda a
  análise, e nada novo vai ao provedor de IA (a resposta é a determinística do gestor).
- **Antes:**
  - "Quantos médicos tem em Marabá?", com a Análise Espacial do Pará na tela, virava o comando da gramática: a seleção ia a
    Marabá, sem a Análise Espacial acompanhar até a parte A, e a resposta dizia "Mostrei a quantidade e a distância até a referência
    em 1 município: MARABA (PA)".
  - "abra Marabá" respondia "Mostrei a densidade em 1 município: MARABA (PA)."; "acrescente Marabá", com o Pará na seleção,
    respondia "Acrescentei MARABA (PA) ao gráfico; agora são 144 municípios.", sem mudar nada.
  - A confirmação de um pedido da conversa conferia só que o motor tinha calculado a definição em uso; a mensagem concluída não
    tinha selo.
- **Agora:**
  - **A pergunta de valor** (ato `valor_do_lugar`, `dialogo.py`): com o lugar no gráfico em uso, os números do resultado em
    exibição — "MARABA (PA): 472 médicos em junho de 2024 (1,64 por 1.000 habitantes), a 140,… km em linha reta da referência mais
    próxima (…). Destaquei no gráfico." —, o destaque do lugar no gráfico (o anel, o nome e as demais esmaecidas; `data-realce`) e
    no mapa, sem mudar a análise, e os botões "Abrir MARABA (PA)" e "Adicionar à seleção". Fora da análise em uso, o motor calcula o
    lugar à parte (na competência do resultado e, com a Escolha dos territórios, com a mesma consulta), a resposta termina com "Não
    está na análise em uso.", e os botões são "Ir para MARABA (PA)" e "Adicionar à seleção"; um estado, pela contagem estadual
    ("Ir para o Pará"). O destaque é um pedido da conversa como os outros: sem o lugar no gráfico, nada é destacado, e a resposta diz
    que o pedido não pôde ser aplicado.
  - **"abra X"** responde "Abri MARABA (PA)." (ou "Abri o Pará.") e leva a seleção e a trilha ao lugar, com a mesma referência na
    Análise Espacial; "mostre X" continua a responder "Mostrei …".
  - **Acrescentar quem já está na seleção em uso** responde "MARABA (PA) já está na seleção em uso." (ou "Os municípios do
    Amazonas já estão na seleção em uso."), sem mudar nada. O botão "Adicionar à seleção" é oferecido como o comando pede, também
    com o lugar já na seleção (Marabá dentro do Pará), e então a resposta diz isso.
  - **A confirmação conferida** (item 4.4): o pedido que leva a um lugar só é `concluido` com o lugar atual da trilha igual ao
    pedido e os itens do gráfico dentro dele (`lugarConfere`); senão, `parcial`, com o que faltou ("A área de análise não está em
    MARABA (PA): a trilha mostra Brasil › Pará."). A mensagem concluída leva o selo "conferido: está na tela".
- **Permanece:** os outros comandos da gramática e do gestor, a redação pelo Gemini nas perguntas de conversa (a pergunta de valor
  não passa por ela), os contratos do motor, o Desfazer (o destaque não é um passo dele: some quando a análise muda) e o contexto
  que vai ao provedor de IA.
- **Motivo:** comando do responsável de 06/11/2026, item 4 (partes 4.2 a 4.5).
- **Documentação e testes:**
  - **Documentação:** `Docs/DIALOGO_GOVERNADO.md` (o ato na tabela e "Pergunta não é comando"),
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (o lugar conferido, o selo e o destaque entre os pedidos confirmados),
    `Docs/PAINEL_INTEGRADO_INTERFACE.md` (o destaque da resposta de valor e os testes) e o `README.md`.
  - **Testes novos:** `backend/tests/test_dialogo.py` (o reconhecimento com e sem gráfico e o que não é a pergunta de valor; os
    números, o destaque e os botões; a distância na Análise Espacial; o lugar e o estado fora da análise em uso; "acrescente" e
    "abra"), `backend/tests/test_conversa_grafico.py` ("abra X", "abra o Pará", "mostre X" e "acrescente" quem já está),
    `frontend/tests/areaDeAnalise.test.mjs` (`lugarConfere`), `frontend/tests/conversaGrafico.test.mjs` (a ação `destacar`) e o
    passo 12 de `backend/tests/ui_navegacao.py` (o aceite do item 4 no navegador, com a base versionada).

### 2026-11-06 · Uma seleção só (etapa 5 do comando, parte A): a base da Análise Espacial é a seleção em uso, e a proteção "Esta análise ainda é de…"
- **Classificação (regra 1), pela leitura, antes de codar:** itens 4.1 e 4.6 do comando de 06/11/2026, classificados de uma vez
  com os demais (entrada da navegação por níveis, abaixo). Mudança prevista: *escopo:* decorre do comando (decisão 2, a Análise
  Espacial perde a base própria, e o item 4.6); *compatibilidade:* a SPEC não pede uma base da Análise Espacial à parte da
  seleção (a base com o seletor em três etapas foi pedido do próprio responsável, no comando de 27/10/2026, que a decisão 2
  substitui), e todo número continua vindo do motor (INV-02). As partes 4.2 a 4.5 (pergunta não é comando, "Abrir", a
  confirmação conferida com a tela e "Ir para") ficam para a parte B da etapa 5.
- **Antes:**
  - A janela "Escolha dos territórios" escolhia a base e a referência com o mesmo seletor em três etapas (Partir de: todo o país,
    regiões, estados ou a seleção prévia; Filtrar por; Escolher: todos ou só os marcados). A Análise Espacial podia calcular com
    uma base diferente da seleção: com a base "Um estado: Pará", a seleção trocada para Marabá (pela conversa ou na Seleção)
    deixava o título e o gráfico no Pará, com 144 bolhas. Sem seleção, a base partia de todo o país.
  - A conversa ("o de menor densidade e o mais próximo dele…") punha o extremo na base da consulta, sem mudar a seleção nem a
    trilha.
  - Enquanto o cálculo da seleção nova não chegava, ou quando falhava, o resultado de antes ficava à vista como atual, só com
    "Atualizando o gráfico…" ou com o erro.
- **Agora:**
  - **A base é a seleção em uso**, a da trilha e da Seleção de Territórios, para todas as abas e para a conversa. A aba Base da
    janela mostra a seleção ("A base é a seleção em uso, a da Seleção de Territórios: …", `territorios-base-selecao-texto`), com
    "Alterar a seleção" (`territorios-base-alterar`, que leva à Seleção de Territórios), os filtros sobre ela (densidade,
    população, quantidade) e quantos entram, sem "Partir de" nem "Escolher". A frase da base: "Municípios da seleção prévia com
    {filtros}". A referência continua com as três etapas.
  - **Sem seleção**, a base fica incompleta ("Base incompleta: escolha os municípios na Seleção de Territórios."), "Calcular" fica
    desligado e nada é pedido ao motor.
  - **Uma consulta que chega com outra base** (a da conversa, a de uma análise guardada) tem a base levada à seleção: o extremo, os
    citados pelo nome, um estado, regiões (pelos estados delas) ou o país viram a seleção, e a trilha os acompanha; a referência
    que partia da seleção passa a nomear a de antes (o estado inteiro, o país ou os municípios dela), para continuar a mesma. Uma
    análise guardada com outra base reabre com a seleção dela, recalculada. Com a seleção de antes vazia, a consulta pedida que
    parte dela é aplicada com o aviso "A Escolha dos territórios parte da seleção prévia: escolha os territórios na Seleção de
    Territórios.", e a referência continua na seleção (a primeira versão deste mesmo dia, antes do CI verde, a levava ao país
    inteiro, em silêncio). A troca do recorte pela conversa ("Procurar em todo o país") relê a referência mais próxima também com a
    base na seleção, com até 5 municípios nela e sem filtros na base (a segunda versão deste mesmo dia, antes do CI verde, deixava
    de reler, porque a releitura dependia dos marcados da base).
  - **A proteção** (item 4.6): quando o resultado à vista é de outra seleção — o cálculo da seleção em uso não chegou em 0,7 s ou
    falhou —, a aba diz de que lugar ele é ("Esta análise ainda é do Pará: o cálculo da seleção em uso ainda não chegou.", ou
    "… não deu certo."), com "Atualizar" (`analise-desatualizada`, `analise-atualizar`), e o desenho fica esmaecido
    (`data-desatualizada` em `analise-quadro`).
- **Permanece:** a referência (as três etapas, os filtros, a distância e as faixas de distância); os contratos de `/api/painel` e
  de `POST /api/painel/territorios` (a partida `selecao_previa` já existia, e o motor continua aceitando as demais na base, pela
  API); a Distribuição e a Tendência, que já acompanhavam a seleção; o Desfazer de cada passo; o termo "seleção prévia" nas frases
  e no motor; e o contexto que vai ao provedor de IA.
- **Motivo:** comando do responsável de 06/11/2026, item 4 (o caso reproduzido: a seleção em Marabá e a Análise Espacial no
  Pará).
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a janela, a tabela de estados, a proteção e os testes),
    `Docs/DIALOGO_GOVERNADO.md` (a proximidade pela conversa) e o `README.md`.
  - **Testes novos:** `frontend/tests/areaDeAnalise.test.mjs` ("uma seleção só", com `baseNaSelecao`, `selecaoDaBase` e
    `consultaNaSelecao`; "proteção", com `deOndeEhOResultado`), o passo 11 de `backend/tests/ui_navegacao.py` (o pedido retido e
    a falha simulada, com "Atualizar") e, em `backend/tests/test_conversa_grafico.py`, a troca do recorte com a base na seleção.
  - **Testes que mudam de propósito, pelo comportamento novo:** `frontend/tests/areaDeAnalise.test.mjs` (a consulta inicial com a
    base na seleção, as pendências com a seleção vazia, o texto de apresentação da Análise Espacial, o estado guardado com outra
    base, a referência pelo nome com filtros, a consulta da conversa que muda a seleção e o pedido da Análise Espacial sem seleção,
    que deixa de ir ao motor também com a consulta); `frontend/tests/painel.test.mjs` (a
    base da referência pelo nome é a seleção, com os filtros); os roteiros `ui_area_de_analise.py` (a janela sem seleção, com a
    base incompleta; a aba Base com a seleção e os filtros, sem Partir de nem Escolher; o Desfazer do cálculo; a proximidade pela
    conversa, com o extremo como seleção e a trilha), `ui_mapa.py` (BOA VISTA pelo toque na bolha, com a mesma referência) e
    `ui_planilha_ficticia.py` (o texto da base e a concordância de "Só as que eu marcar" na referência).

### 2026-11-06 · Navegação por níveis (etapas 1 a 4 do comando): o todo como referência, o "Ver por", a faixa do lugar, a trilha, o mapa dos estados e o cartão do município
- **Classificação (regra 1), pela leitura, antes de codar:** comando do responsável de 06/11/2026 ("navegação por níveis, uma
  seleção só e as ferramentas da Seleção de Territórios", sete itens em nove etapas), classificado de uma vez, no início. Todos os
  itens são mudança de comportamento (telas, textos, fluxos, contrato da API, aditivo). Este commit implementa os itens 2 (o todo
  como referência e o "Ver por", etapa 1) e 3 (a navegação por níveis, etapas 2 a 4); os itens 4, 7, 5, 1 e 6 ficam para as
  etapas seguintes, com a classificação já feita:
  - **Decisões do próprio comando** (o responsável as tomou no comando; elas substituem pedidos anteriores dele, não a SPEC): (1) o
    todo deixa de ser unidade de análise e vira a referência fixa (o "Brasil como unidade" de 24/10/2026 foi pedido dele, D3 e
    D4, que continuam no motor e na API); (2) a Análise Espacial perde a base própria (etapa 5); (3) o Juntar vira "Agregar
    territórios", na Seleção (etapa 7); (4) "Selecionar por critérios" é capacidade nova, com um só método de agrupamento por
    proximidade em cadeia, sem EXC-05 e sem critérios escolhidos pelo sistema (EXC-11; etapa 9).
  - **Consultados e aprovados pelo responsável na mesma data** (a compatibilidade pedia a consulta): item 3.2, o mapa vendo por
    estado, que RQ-REP-07 só admite com geometria autorizada: aprovado **"Só a bolha no centro"**, cada estado como uma bolha no
    ponto de desenho calculado pelo motor (a média das sedes), sem ladrilhos nem grade — **divergência aprovada de RQ-REP-07, só
    para isto**; item 7, a lista em tela estreita: **"Ordem do motor"** (CAP-SUB-02, sem mostrar posições; etapa 6); item 1.4(b),
    o total da planilha pela soma das unidades: **"Soma automática"**, com a ressalva sempre à vista — **divergência aprovada de
    CAP-AGR-01** (etapa 8).
  - **Previstos** (escopo: decorrem do comando; compatibilidade: INV-02 e a Parte 13, porque todo número da faixa, das linhas de
    referência e do cartão vem do motor e a tela só mostra, sem somar nem estimar; D3, D4 e D5, o Brasil pela fonte nacional e
    BR-POP-JUNHO-1; UF-CONTAGEM-ESTADUAL-1 e UF-POP-MUNICIPIOS-1, o estado pela contagem estadual de médicos únicos; RQ-DAD-30, os
    níveis continuam universos separados e o estado não é somado ao Brasil; CAP-TMP-01, a variação; RQ-REP-06, navegar e trocar
    de vista são estado visual): a trilha, a faixa, o "Ver por", a descida pelo toque, o cartão, as linhas de referência, a Análise
    Espacial vendo por estado e a conversa que move a trilha.
- **Antes:**
  - **A unidade de análise** ("Cada ponto da análise é", na Seleção) tinha Municípios, Estados e **Brasil**: o país inteiro como
    uma unidade, com um ponto só, as funções desligadas (exceto Exportar), o mapa e a Análise Espacial desligados ("O Brasil, como
    unidade, não tem um ponto no mapa…"). A opção que a seleção não permitia ficava tracejada, com o motivo.
  - **O lugar em uso** só aparecia no título e no resumo da seleção; não havia trilha nem números do lugar à parte do gráfico. A
    linha do Brasil no gráfico era sólida, "Brasil · 2,36"; não havia a linha do estado nem as referências na Série temporal.
  - **Nos estados**, o mapa ficava desligado ("Os estados não têm um ponto no mapa: cada ponto do mapa é um município.", com o
    atalho para os municípios), e a conversa dizia o mesmo ("Os estados não têm um ponto no mapa; a análise fica no gráfico.");
    a Análise Espacial mostrava o desenho da distribuição, com o aviso de que esperava os municípios.
  - **Tocar numa bolha de município** marcava e desmarcava; voltar dos municípios de um estado era pelo Desfazer ("Para voltar aos
    estados, use Desfazer, no alto.").
- **Agora:**
  - **"Ver por"** (`analise-nivel`, os mesmos `analise-nivel-estados` e `analise-nivel-municipios`; `opcoesVerPor`): só os níveis
    abaixo do lugar em uso; no todo, sem nada marcado e numa seleção só de estados inteiros, Estado e Município; num estado, num
    município ou numa seleção livre, uma opção só, e o controle some. O Brasil deixou de ser opção. Chegar ao Brasil inteiro pela
    raiz da árvore leva a ver por estado ("Brasil inteiro: ver por estado. Para ver os municípios, use o Ver por."). Uma análise
    guardada com o Brasil como unidade reabre no todo, vendo por estado; o pedido da conversa pelo Brasil leva ao mesmo lugar.
  - **A trilha** (`analise-trilha`, `FaixaDoLugar.tsx`; `lugarDaTrilha`), abaixo de Desfazer e Limpar seleção, igual em todas as
    abas: "Brasil", "Brasil › Pará", "Brasil › Pará › MARABA (PA)" ou "Brasil › Seleção"; cada parte leva àquele nível, a atual com
    `aria-current="location"`. Ir pela trilha é um passo do Desfazer ("Desfazer: ir para Brasil na trilha"): tocar em Brasil volta
    ao todo sem o Desfazer, e um Desfazer, depois, volta ao lugar de antes. Voltar é pela trilha: "Mostrando os municípios do
    Amazonas. Para voltar, toque em Brasil na trilha, no alto.".
  - **A faixa do lugar** (`analise-faixa`), no alto de todas as abas de análise: no todo, 502.495 médicos, "212,6 milhões" de
    habitantes (com o número inteiro), 2,36 por 1.000 e a variação da densidade desde o primeiro dos últimos 4 períodos anuais
    ("Desde jun/2021", cerca de +19,2%); num estado, os números dele (o Pará: 10.307 médicos, 1,19) e "Pará 1,19 · Brasil 2,36";
    numa seleção livre, só a referência do Brasil, sem soma. Os números vêm prontos da rota nova `POST /api/painel/lugar`
    (`painel.lugar`, também na proteção de carga e em `ROTAS_COM_LIMITE`).
  - **O cartão do território** (`analise-cartao`): tocar num município abre o lugar dele, com a quantidade, a população e as barras
    da densidade do município, do estado e do Brasil (Marabá: 472 médicos, 1,64); com um território só, a Distribuição mostra o
    cartão no lugar do gráfico. Com a Comparar ou a Juntar abertas, tocar marca e desmarca, como antes; a caixa da tabela também.
  - **As linhas de referência:** a do Brasil, tracejada, "Brasil 2,36"; dentro de um estado, também a dele ("Pará 1,19",
    `analise-linha-grupo`); na Série temporal, as do Brasil e do estado, tracejadas (`analise-serie-referencia`), com os valores
    de cada competência do motor.
  - **O mapa vendo por estado:** uma bolha por estado no ponto de desenho do motor (`POST /api/painel/mapa` com `grupos: true`;
    `CENTRO-DE-DESENHO-1`, a média das coordenadas das sedes válidas, só para desenhar, com a nota do método), as sedes ao fundo e
    os quintis do motor entre os estados (o pedido dos estados leva `grupos_mapa`); tocar num estado desce até ele. A conversa, na
    base do Brasil, leva a vista ao mapa nos estados ("Voltei aos estados: … Passei para o mapa."); numa planilha, os grupos
    continuam sem ponto.
  - **A Análise Espacial vendo por estado:** só "A Análise Espacial mede distâncias entre municípios." e o botão "Ver os
    municípios destes estados", que troca o Ver por e abre a Escolha dos territórios.
  - **Também:** os textos do cartão e da faixa quebram como blocos (nenhum texto por cima de outro em 320 px), e os nomes das
    linhas de referência da Série temporal entram no posicionamento dos rótulos das linhas. A faixa e o cartão escrevem a
    competência no formato curto do resumo da fonte ("jun/2024", "Desde jun/2021"), como no comando; a primeira versão deste
    mesmo dia, antes do CI verde, escrevia "06/2021".
- **Permanece:** o nível `brasil` no motor e na API (o mesmo contrato), os totais individualizados (o Brasil inteiro pela fonte
  nacional e cada estado inteiro pela estadual), a árvore da Seleção, o Desfazer de cada passo, a Comparar e a Juntar, a Escolha
  dos territórios da Análise Espacial vendo por município, as planilhas (sem faixa nem cartão nesta etapa; a trilha começa em
  "Toda a planilha") e o contexto que vai ao provedor de IA (nenhum número da faixa, do mapa ou da base).
- **Motivo:** comando do responsável de 06/11/2026 (itens 2 e 3), com as decisões e as respostas da consulta acima.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (Ver por, "Navegação por níveis", a vista do desenho, as funções, as
    limitações e os testes), `Docs/MAPA_DA_PAGINA_UNICA.md` ("Os estados no mapa", navegação, RQ-REP-07 e testes),
    `Docs/PAINEL_INTEGRADO.md` (a rota 5 e `grupos` na rota 3), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`,
    `Docs/CONVERSACAO_INCREMENTO_FN.md`, `Docs/ABRANGENCIA_TERRITORIAL.md` e o `README.md`.
  - **Testes novos:** `frontend/tests/areaDeAnalise.test.mjs` (a trilha, o Ver por, a faixa, o mapa vendo por estado, o Brasil que
    deixa de ser unidade e o cliente da rota 5), `frontend/tests/mapa.test.mjs` (a cena vendo por estado),
    `backend/tests/test_painel_pagina.py` (a rota 5, com o catálogo sintético e os números de aceite com a base versionada),
    `backend/tests/test_painel_mapa.py` (os pontos de desenho dos estados) e o roteiro `backend/tests/ui_navegacao.py` (suíte
    `base-versionada`, com os aceites dos itens 2 e 3).
  - **Testes que mudam de propósito, pelo comportamento novo:** `frontend/tests/painel.test.mjs` e `areaDeAnalise.test.mjs` (o
    texto da Análise Espacial vendo por estado, o mapa disponível nos estados, os quintis no pedido dos estados e, em
    `painel.test.mjs`, o pedido da conversa pelo Brasil, que leva ao todo vendo por estado; numa planilha, o aviso passa a ser
    "O Brasil existe só nos dados do Brasil.", no lugar de "O Brasil como unidade existe só nos dados do Brasil.");
    `backend/tests/test_conversa_grafico.py` ("volte aos estados no mapa" leva a vista ao mapa na base do Brasil); e os roteiros
    `ui_area_de_analise.py` (o Ver por sem o Brasil, a trilha, a faixa, voltar pela trilha, a Comparar aberta para marcar, o
    Brasil inteiro vendo por estado), `ui_mapa.py` (o mapa dos estados no lugar do motivo, o Ver por Município e o clique que
    marca com a Comparar aberta), `ui_responsivo.py` (no celular, a dica pelo foco e o toque que abre o cartão),
    `ui_modo_escuro.py` (a trilha e a faixa no escuro, no lugar do motivo do mapa desligado) e `ui_conversa_grafico.py` ("ver no
    mapa" nos estados troca a vista).

### 2026-11-06 · A verificação prévia (F2-0) com a saída redirecionada no Windows
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável de 06/11/2026. O script é uma ferramenta de
  implantação, fora do produto, mas o que ele escreve é lido pelo responsável, então foi tratado como mudança (na dúvida, a regra
  manda assim). Mudança prevista: *escopo:* decorre do pedido; *compatibilidade:* a SPEC não trata de implantação, e nenhuma
  divergência aprovada é contrariada.
- **Antes:** redirecionada no Windows, por `>`, tubo ou `Out-File`, a saída de `scripts/implantacao/verificacao_previa.py` usava o
  cp1252, que não tem a seta do item da trava. O script caía com `UnicodeEncodeError` no meio da tabela: 5 das 20 linhas, sem o
  resumo e com a saída 1 em vez da 2. Um erro do gcloud com caractere fora do cp1252 teria o mesmo efeito. No console, funcionava.
- **Agora:** a saída é sempre em UTF-8, e nenhum caractere encerra o script. Redirecionada no Windows, ela começa com a marca BOM,
  porque sem a marca o PowerShell 5.1 relê o texto no cp850 do console e troca `→` por `ÔåÆ`. No console e fora do Windows não há
  marca; com `>>`, ela fica só no início do arquivo.
- **Permanece:** o script só lê; os itens, as situações e os códigos de saída (1 com falha, 2 com item MANUAL) são os mesmos. O
  script não entra na imagem nem na interface: não houve publicação, e o Cloud Run, as imagens, as APIs e as configurações
  financeiras não mudaram.
- **Motivo:** a queda no meio da tabela escondia os itens seguintes e trocava a saída 2 pela 1. Sem o resultado inteiro, a
  verificação não serve como conferência.
- **Documentação e testes:** `Docs/implantacao/ROTEIRO_FASE2.md` (Execução no Windows) e `Docs/implantacao/RELATORIO_IMPLANTACAO.md`
  (seção O); testes novos em `backend/tests/test_implantacao.py`, sem alterar os que existiam. Eles falham no script anterior e
  passam no corrigido.

### 2026-11-05 · A verificação prévia (F2-0) sem travar e sem tomar a falta de resposta por aprovação
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável de 05/11/2026, depois de a F2-0 parar num
  `subprocess.TimeoutExpired`. O script é uma ferramenta de implantação, fora do produto; muda mensagens e validações que o
  responsável lê, então foi tratado como mudança (na dúvida, a regra manda assim). Mudança prevista: *escopo:* decorre do pedido;
  *compatibilidade:* a SPEC não trata de implantação, e nenhuma divergência aprovada é contrariada.
- **Antes:** `scripts/implantacao/verificacao_previa.py` encerrava com a exceção quando uma consulta estourava o tempo. Com a API de
  orçamentos desligada e sem `CLOUDSDK_CORE_DISABLE_PROMPTS=1`, o gcloud ficava parado perguntando se devia habilitá-la. No
  Windows, o limite de 120 s não era real: o `subprocess.run` esperava o Python aberto pelo `gcloud.cmd`. A falha das listagens de
  contas de serviço e de pools de identidade passava calada, a falta de resposta do faturamento aparecia como "sem faturamento
  vinculado", uma lista de APIs vazia passava por "API desligada", e o script saía com 0 mesmo com itens MANUAL pendentes.
- **Agora:**
  - o gcloud roda sem entrada e sem a oferta de habilitar APIs, com limite real de 30 s nos orçamentos e 120 s nas demais consultas,
    que encerra também o Python aberto pelo `gcloud.cmd`; o estouro do limite não encerra o script;
  - a consulta de orçamentos que falha ou não responde fica MANUAL, com a conferência no Console; sem a conta de faturamento, o
    item aparece como MANUAL em vez de sumir;
  - qualquer outra verificação obrigatória que não se conclui é FALHA, com o motivo no detalhe;
  - cada listagem concluída aparece com OK, para que o silêncio não pareça aprovação;
  - a saída é 1 com falha e 2 quando, sem falhas, resta item MANUAL, com a mensagem de que nada segue sem a conferência. A trava é
    sempre MANUAL, então a saída 0 não ocorre.
- **Permanece:** o script só lê. Nenhuma API foi habilitada e nenhuma configuração do Google Cloud, recurso financeiro ou credencial
  foi alterado. Com a API do Cloud Run, do Artifact Registry ou do Secret Manager desligada, o item segue dizendo isso; um orçamento
  lido e fora do previsto segue FALHA; a trava segue MANUAL. O limite de 120 s das demais consultas é o de antes.
- **Motivo:** ausência de resposta não pode valer como aprovação de uma verificação obrigatória.
- **Documentação e testes:** `Docs/implantacao/ROTEIRO_FASE2.md` (F2-0) e `Docs/implantacao/RELATORIO_IMPLANTACAO.md` (seção O);
  testes novos em `backend/tests/test_implantacao.py`, sem alterar os que existiam.

### 2026-11-05 · Seleção de Territórios unificada (árvore com o Brasil, estados e municípios), unidade de análise explícita, totais individualizados das fontes nacional e estadual e a ressalva das somas
- **Classificação (regra 1), pela leitura, antes de codar:** comando integrado do responsável de 05/11/2026 (itens 6, 7 e 8: a
  seleção territorial unificada, a visualização municipal nas abrangências nacional e estadual, as contagens individualizadas e a
  ressalva das agregações). Todos os itens são mudança de comportamento (tela, fluxo, textos, contrato da API, aditivo) e previstos:
  - **A árvore única e a unidade de análise:**
    - *escopo:* seções 6.2 a 6.5 do comando;
    - *compatibilidade:* RQ-DAD-30 continua (os níveis seguem universos separados e nunca são somados: a árvore só escolhe
      municípios, e os estados ou o Brasil como unidades são uma escolha explícita, só com estados inteiros ou o Brasil inteiro, o
      que também evita a ambiguidade entre o estado como unidade e como agrupamento de municípios); a D3 continua (o Brasil pela
      fonte nacional, cada estado pela fonte estadual); o agrupamento por estado é a correspondência autorizada
      `brasil-cod-uf-prefix-1`, a mesma das expansões `mun:uf:NN` (CFG-TER: nenhuma hierarquia presumida); as equivalências (todos
      os municípios de um estado = o estado inteiro; todos os estados = o Brasil inteiro) são lidas dos códigos da versão, nunca
      de nomes. Os três níveis, um por vez, e "cada nível guarda a sua escolha" (24/10/2026) e o Limpar só do nível em uso
      (decisão 5, 25/10/2026) foram pedidos do responsável, não divergências aprovadas da SPEC; o comando de 05/11/2026 os
      substitui.
  - **A visualização municipal com o Brasil ou um estado selecionado:** *escopo:* seção 7; *compatibilidade:* é a análise
    municipal de sempre; o total nacional continua da fonte nacional e não é a soma dos municípios (D3, D4 e D5).
  - **Os totais individualizados (`contexto.brasil_completo` e `contexto.estados`):** *escopo:* seções 7.1, 7.2 e 8.2;
    *compatibilidade:* INV-02 (os números vêm do motor, pelo mesmo cálculo do nível estados e da linha de contexto do Brasil);
    UF-CONTAGEM-ESTADUAL-1, UF-POP-MUNICIPIOS-1 e BR-POP-JUNHO-1 sem mudança; nada é somado nem inferido (Parte 13); a extensão da
    resposta é aditiva, e os pedidos de antes recebem as mesmas chaves e os mesmos valores.
  - **A ressalva das somas:** *escopo:* seção 8.3, com o texto do comando; *compatibilidade:* RQ-REP-14 (a soma das contagens dos
    componentes continua rotulada como tal, com a possível dupla contagem; o texto novo se soma ao rótulo).
- **Antes:**
  - **A Seleção de Territórios** tinha três níveis, um por vez (`analise-nivel`: Brasil, Estados e Municípios), cada um com a sua
    escolha guardada: marcar o Brasil mostrava uma unidade só (o país); marcar estados mostrava só os estados; os municípios eram
    escolhidos por estado, numa lista que tomava o lugar da lista dos estados ("Ver os N municípios ›" e "Voltar aos estados"), com
    "Marcar todos os municípios do Brasil (5.570)" e "Desmarcar todos os municípios" no alto. No celular estreito (320 px), o botão
    "Ver os N municípios" espremia o nome do estado ("Ro (RO)") e o nome do nível "Municípios" saía cortado.
  - **Totais:** com os municípios em análise, a tela não mostrava a contagem individualizada do estado inteiro (a fonte estadual)
    nem dizia que a contagem nacional era o total do Brasil inteiro selecionado; a contagem do Brasil aparecia só como a linha de
    contexto da densidade.
  - **Limpar seleção** tirava só a escolha do nível em uso (no nível Brasil, ficava desligado).
  - **Os conjuntos do Juntar** diziam "soma das contagens dos componentes, com possível dupla contagem: quem atua em mais de uma
    unidade do conjunto pode ser contado mais de uma vez".
- **Agora:**
  - **Uma árvore única** (`PainelTerritorios.tsx`; `analise-arvore`): a raiz **Brasil** (todos os 5.570 municípios, `analise-raiz`),
    os estados com a caixa de três estados (inteiro, em parte ou nada), o nome inteiro e a contagem ("3 de 144 municípios"), e a
    lista dos municípios de cada estado, que abre no lugar, um estado por vez, com "Fechar a lista dos municípios do Pará" no fim.
    Marcar o Brasil marca todos os municípios; um estado, todos os dele; desmarcar um município de um estado ou do Brasil marcado
    deixa os demais (a exclusão); estados inteiros e municípios de estados diferentes se combinam; as equivalências completas são
    reconhecidas (`normalizarArvore`). A busca, no alto, traz estados e municípios. No celular, a caixa e o botão da lista têm 40
    px, e o botão fica só com a seta abaixo de 480 px.
  - **A unidade de análise** ("Cada ponto da análise é", no que está na análise, com os mesmos `analise-nivel-*`): Municípios,
    sempre (o padrão: o Brasil ou um estado selecionado mostram os municípios no gráfico, no mapa e nos Detalhes); Estados, só com
    estados inteiros; Brasil, só com o Brasil inteiro. A que a seleção não permite fica tracejada e, escolhida, mostra o motivo
    sem mudar nada; sem nada marcado, Estados e Brasil são atalhos (todos os estados, como unidades, e o Brasil inteiro). Uma
    mudança na árvore mantém a unidade enquanto ela vale; senão, volta a Municípios, com o aviso. Os pedidos da conversa e a
    reabertura do Histórico deixam a árvore igual ao que está na análise.
  - **Os totais individualizados** (`PainelAbrangencia.tsx`, `analise-abrangencia`, na Seleção e no alto do resultado): com o
    Brasil inteiro, a contagem nacional (fonte nacional); com estados inteiros, a contagem estadual de cada um (fonte estadual),
    com a densidade; a nota diz que o total não é a soma dos municípios e, com mais de um estado, que os totais dos estados não são
    somados; um estado em parte fica sem total ("Sem total individualizado, porque não está inteiro: Pará (1 de 144); cada município
    mostra o próprio quantitativo."). No motor (`painel.py`), o nível municípios da base do Brasil, sem a Escolha dos territórios,
    responde também `contexto.brasil_completo` e `contexto.estados`, reconhecidos pelos códigos da base (`_complete_scope`), com o
    mesmo cálculo do nível estados (`_state_measures`).
  - **Limpar seleção** tira a seleção inteira (a árvore, a unidade, os conjuntos), e a unidade volta a Municípios
    (`limparEscolha`).
  - **A ressalva das somas** (`RESSALVA_DA_SOMA`): "O total corresponde à soma dos quantitativos dos territórios selecionados.
    Profissionais que atuam em mais de um território podem ser contabilizados mais de uma vez.", na dica do conjunto, na limitação
    dos conjuntos e na gaveta Juntar (`analise-juntar-ressalva`), junto do rótulo da RQ-REP-14; nunca nos totais individualizados.
  - **Também:** a memória das respostas da tela renova a entrada a cada reaproveitamento e descarta a usada há mais tempo (antes,
    a inserida há mais tempo); nenhum resultado muda, e um pedido repetido ao motor deixa de acontecer quando a resposta acabou de
    ser reaproveitada.
- **Permanece:** os níveis no motor e na API (`nivel` municípios, estados e Brasil, com as mesmas chaves e os mesmos valores), as
  regras D3, D4 e D5, RQ-DAD-30, os conjuntos do Juntar (CAP-AGR-01), a Escolha dos territórios da Análise Espacial (a seleção
  prévia continua a da árvore), o Desfazer de cada mudança, a busca, o que está marcado com o × de cada território, as planilhas
  (sem a unidade de análise; com a raiz "Toda a planilha" quando há coluna-mãe), a disposição em duas áreas no computador e o
  contexto que vai ao provedor de IA (nada da base nem dos totais).
- **Motivo:** comando do responsável de 05/11/2026 (a separação entre Brasil, estados e municípios era pouco intuitiva: selecionar o
  Brasil ou um estado não mostrava os municípios; as contagens individualizadas e as somas com possível dupla contagem precisavam
  ficar claras).
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (Seleção de Territórios, Limpar seleção, Brasil como unidade e
    testes), `Docs/PAINEL_INTEGRADO.md` (o contrato de `contexto`), `Docs/ABRANGENCIA_TERRITORIAL.md` (a nota da página única) e o
    `README.md`.
  - **Testes:** `frontend/tests/areaDeAnalise.test.mjs` (a seleção unificada e o Limpar da seleção inteira, que muda de propósito
    o teste da decisão 5); `frontend/tests/painel.test.mjs` (a ressalva das somas); `backend/tests/test_painel_pagina.py`
    (`contexto.estados` e `contexto.brasil_completo`, com o catálogo sintético e com a base versionada); o roteiro novo
    `backend/tests/ui_responsivo.py` (suíte `base-versionada`: 320 a 1.440 px, claro e escuro, toque); e mudam de propósito, pela
    seleção unificada, `ui_area_de_analise.py` (a unidade Estados como atalho, a lista do estado aberta no lugar com o botão que a
    fecha, a unidade recusada com o motivo, o Limpar da seleção inteira, o Brasil inteiro pela raiz com o total nacional e o
    Brasil e o Amazonas como unidades), `ui_pagina_unica.py` e `ui_planilha_ficticia.py` (a raiz da árvore), `ui_modo_escuro.py`
    (a raiz e os totais legíveis no escuro), `ui_mapa.py`, `ui_conexao.py` e `ui_hospedagem.py` (a unidade Estados como atalho).

### 2026-11-05 · Interface: o personagem sem esmaecer no escurecimento forçado, legendas de tamanho e rótulos sem sobreposição no celular e "Ritmo de variação" no lugar de "Velocidades"
- **Classificação (regra 1), pela leitura, antes de codar:** comando integrado do responsável de 05/11/2026 (itens 4, 5 e 9 do
  comando: modo claro e escuro, responsividade e a troca de "Velocidades" por "Ritmo de variação"). Todos os itens são mudança de
  comportamento (o que se vê na tela e o nome de uma coluna do CSV) e previstos:
  - *escopo:* decorrem do comando (seções 4.3, 5.4 e 9);
  - *compatibilidade:* a SPEC não fixa o modo de embutir o personagem, a geometria das legendas nem o título do painel das
    velocidades; o modo escuro segue a decisão de 23/10/2026 (o esquema do aparelho, sem botão, e a impressão clara), que não muda.
    CAP-TEN-01 (DA-15) continua com o método, os valores, as classes e a unidade de tempo; a Parte 13 continua (o intervalo em meses
    é lido das datas das competências, e nenhum valor do indicador é calculado na tela). Nenhuma divergência aprovada trata disso.
- **Antes:**
  - **O personagem** era um SVG embutido (`BrandAvatar.tsx`). Nos navegadores que escurecem a página sozinhos com o aparelho no claro
    (o escurecimento automático do Chrome, o modo escuro forçado das WebViews de alguns aplicativos e de alguns navegadores de
    celular), o SVG era recolorido: o cabelo ficava claro e a pele, pálida, e o personagem parecia esmaecido. A declaração de
    exclusão (`color-scheme: only light`, no elemento ou na raiz, e o `<meta name="color-scheme" content="only light">`) não muda
    isso no Chromium (conferido em 05/11/2026), nem um SVG como imagem.
  - **A legenda de tamanho** do gráfico e do mapa tinha a largura dos rótulos fixa (78 e 60 px): "500 mil hab." passava do desenho,
    o desenho encolhia na linha flexível, e, em 320 e 390 px, os rótulos ficavam por cima do texto "Área proporcional à população…".
  - **O nome da bolha** sob o mouse ou o toque que não cabia à direita ia sempre para a esquerda, e, no gráfico estreito do celular,
    cobria o título do eixo vertical.
  - **O painel das velocidades** da Análise de Tendência dizia "Velocidades de {nome} · {classe}", "Variação absoluta por mês entre
    períodos vizinhos. …" e "+0,05 por 1.000 habitantes por mês · 06/2023 a 06/2024", sem dizer que, entre observações anuais, o
    valor por mês é uma média; a dica do painel dizia "Clique numa linha do quadro para ver as velocidades dela aqui."; a coluna
    do CSV se chamava "Velocidades".
- **Agora:**
  - **O personagem** é uma imagem rasterizada do mesmo desenho (`frontend/src/assets/agente.png`, 192 × 192 px, renderizada do SVG
    original, guardado em `frontend/src/assets/agente.svg`, sem mudar cor nem traço), com o mesmo texto alternativo e
    `data-testid="marca-personagem"`. Esses navegadores não recolorem a imagem rasterizada: as cores originais aparecem no claro, no
    escuro e no escurecimento forçado (conferido com o escurecimento automático do Chrome).
  - **A legenda de tamanho** (gráfico e mapa) tem a largura do rótulo mais longo (`geometriaDaLegendaDeTamanho`), o desenho não
    encolhe, e o texto desce para a linha de baixo quando não cabe ao lado. Cada parte da legenda do gráfico fica dentro da largura
    do quadro.
  - **O nome da bolha** que não cabe nem à direita nem à esquerda fica centrado acima dela, dentro da área de desenho
    (`posicionarRotulos` com o início da área).
  - **O ritmo de variação:** "Ritmo de variação — {nome da linha}" (o município, o estado ou o conjunto escolhido no quadro; nunca
    um nome fixo), "Classe da tendência: {classe}", a explicação "Mostra quanto o indicador aumentou ou diminuiu, em média, por
    unidade de tempo entre os períodos observados. A comparação entre os intervalos permite identificar aceleração, desaceleração
    ou mudança de direção.", as barras e a lista das velocidades do motor, cada uma com o intervalo efetivo ("+0,05 por 1.000
    habitantes por mês, em média, de 06/2023 a 06/2024 (12 meses entre as observações)") e, com observações a mais de um mês uma da
    outra, a nota "As observações não são mensais: cada valor é a variação média por mês dentro do intervalo entre duas
    observações, e não uma variação observada mês a mês."; a dica do painel, "Clique numa linha do quadro para ver o ritmo de
    variação dela aqui."; a coluna do CSV, "Ritmo de variação (variação média por unidade de tempo em cada intervalo)", com os
    mesmos valores.
- **Permanece:** o tema próprio da página no claro e no escuro (a auditoria de contraste de 05/11/2026, em todos os textos visíveis
  da abertura, da Seleção, da distribuição, da tendência e da análise espacial, não achou texto abaixo de 4,5:1 no escuro), a
  impressão clara, o tamanho do personagem em cada lugar, os raios e os valores da legenda de tamanho, a disposição no computador,
  o método da tendência (CAP-TEN-01), os valores, as classes, a unidade de tempo e os campos internos `velocidades` (motor, API,
  conversa e explicação).
- **Motivo:** comando do responsável de 05/11/2026 (o personagem esmaecido no modo escuro, as legendas das bolhas comprimidas e os
  textos sobrepostos no celular, e o nome "Velocidades").
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (modo escuro, tamanho, rótulos, quadro de setas e testes) e
    `Docs/MAPA_DA_PAGINA_UNICA.md` (legenda de tamanho do mapa).
  - **Testes:** `frontend/tests/painel.test.mjs` (a geometria da legenda de tamanho, o nome centrado acima da bolha, o título, a
    explicação, o intervalo e a coluna do CSV do ritmo de variação); `backend/tests/ui_modo_escuro.py` (o personagem como imagem
    rasterizada, com o cabelo escuro no escuro e num navegador à parte com o escurecimento forçado do Chrome, com o controle de que
    a página escureceu); `backend/tests/ui_area_de_analise.py` muda de propósito: o painel da linha escolhida passa a ser conferido
    pelo título "Ritmo de variação — {nome}", pela explicação, pelos valores do motor na ordem e pelo intervalo de cada um, e a dica
    do painel, pelo texto novo.

### 2026-11-05 · Conversa: a base do Brasil escolhida pelo pedido e a confirmação de execução dos pedidos na área de análise
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável (05/11/2026). O relato: o agente chegava a
  afirmar que tinha selecionado ou ordenado territórios, mas a interface ficava igual, sobretudo sem a base ou sem os
  territórios escolhidos. Todos os itens são mudança de comportamento e previstos:
  - **A base do Brasil escolhida pelo pedido que cita um estado, uma região ou o Brasil:**
    - *escopo:* requisito 1 do pedido;
    - *compatibilidade:* a SPEC não rege a escolha da base do Brasil, que é uma entrada do produto. RQ-DEG-02 e AT-101, citados
      na entrada de 28/10/2026, tratam da indisponibilidade do LLM e de capacidade analítica acionada por intenção presumida.
      Aqui, o pedido é explícito, e o lugar é reconhecido só pelas listas governadas `STATES` e `REGIONS` (CFG-TER preservado:
      nenhum nome de município antes da base). A escolha é o mesmo exame habilitador do botão, e o cálculo só vem do pedido
      explícito, pelo motor. RQ-DAD-22 (CONFIRMACAO_DE_USO_DA_BASE) vale para campos potencialmente individualizantes, que a base
      agregada do Brasil não tem. A oferta de 28/10/2026 foi um pedido do responsável, não uma divergência aprovada da SPEC.
  - **A confirmação de execução (as respostas só com o desfecho da área, os textos dos outros desfechos, o prazo da tela e a
    mensagem tardia, os atributos verificáveis, a falha do preparo dos dados dita na conversa, a continuação só depois do
    pedido concluído e o painel Ordenar sincronizado):**
    - *escopo:* requisitos 3 a 7;
    - *compatibilidade:* alinha a tela a INV-02 (resultado só do motor) e a INV-03 (o LLM não é origem de elemento factual): o
      estado de execução vem da área, informação operacional do sistema; nada é calculado na conversa, e nenhum estado de
      execução vem do LLM. Nenhuma divergência aprovada trata disso.
- **Antes:**
  - **O texto antes da execução:** a tela mostrava o texto do intérprete ("Mostrei a densidade nos 22 municípios do Acre.
    Ordenei os municípios pela densidade…", "Mostrei o mapa…", "Reabri a análise anterior…") no mesmo instante em que entregava o
    comando à área, sem saber se a área o aplicaria e se o motor o calcularia.
  - **O que a área recusava não chegava à conversa:** a recusa (competência inexistente, família indisponível, ordenação não
    reconhecida, mapa sem pontos), a falta de territórios e a falha do motor apareciam só no aviso da área, e a conversa dava o
    pedido como feito. Com a base pronta e nenhum território escolhido, "ordene os municípios pela densidade, do maior para o
    menor" recebia "Ordenei os municípios pela densidade…", e nada era calculado.
  - **Sem base, o lugar do Brasil só recebia a oferta:** o pedido que citava um estado, uma região ou o Brasil (por exemplo, "os
    cinco municípios do Acre com maior densidade médica") recebia "Para analisar o Acre, posso usar os dados do Brasil:
    escolha “Usar dados do Brasil” ou responda “sim”. …" (`fonte_sugerida: "brasil"`), e o pedido esperava o "sim" ou o botão.
  - **A falha do preparo dos dados do Brasil não era dita na conversa:** "usar dados do Brasil" respondia "Estou preparando os
    dados do Brasil.", e o pedido guardado esperava sem aviso.
  - **A continuação saía sem o pedido aplicado:** a continuação de uma resposta (`continuar`) saía com o gráfico novo ou depois
    de 8 s, mesmo que o pedido não tivesse sido aplicado.
  - **Dois pedidos no mesmo instante:** o comando e a ação de tela da mesma resposta iam em dois pedidos seguidos à área, que
    via só o último.
  - **O painel Ordenar aberto não acompanhava a conversa:** os campos dele ficavam com a escolha anterior quando a conversa ou o
    Desfazer mudavam a ordenação.
- **Agora:**
  - **O pedido e o desfecho:** cada pedido da conversa para a área tem um id (`App.tsx`). A área informa o desfecho dele
    (`onDesfecho`; `DesfechoDoPedido` em `paginaUnica.ts`) quando de fato o mostra. Ela confere depois do render com as
    mudanças do pedido e com a área estável. A situação:
    - `concluido`: o motor calculou a definição que resultou do pedido (com a vista do mapa, também os pontos do mapa);
    - `parcial`: parte foi recusada pela área;
    - `pendente`: falta algo para o cálculo, como os territórios;
    - `recusado`: nada pôde ser aplicado;
    - `falhou`: o motor (ou o mapa) não respondeu com o resultado, depois das novas tentativas do ocupado;
    - `substituido`: uma mudança na área ou um pedido novo tomou o lugar dele;
    - `interrompido`: Nova análise, Histórico ou troca de dados antes do fim.

    Com o cálculo, o desfecho traz o título da tela e o resultado do motor: `sessao.result_id` e `chave_execucao`.
  - **A resposta:** só com `concluido` a conversa mostra o texto do intérprete. Nos demais desfechos, mostra o que de fato
    aconteceu:
    - "O pedido foi feito só em parte. Não foi possível: … Na área de análise está agora: …";
    - "O pedido não foi concluído: ainda não há territórios escolhidos, e nada foi calculado. Escolha os territórios na Seleção
      de Territórios ou me diga quais quer ver…";
    - "O pedido ainda não pode ser calculado: …";
    - "O pedido não pôde ser aplicado: … Nada mudou na área de análise.";
    - "O pedido não foi concluído: … O gráfico não foi atualizado.";
    - "O pedido não chegou a ser concluído: …".
  - **A espera e o desfecho tardio:** enquanto a área calcula, "Aplicando o pedido na área de análise…" (`chat-processando`
    com `data-fase="aplicando"`). Depois de 20 s sem desfecho, "O pedido foi enviado à área de análise, mas ainda não
    terminou. Aviso aqui assim que ele for concluído ou se não for possível concluí-lo.", e a conversa volta a aceitar
    mensagens. O desfecho, quando chega, entra numa mensagem nova ("Pronto, o pedido anterior foi concluído. …" ou "O pedido
    anterior não foi concluído: …").
  - **A associação verificável:**
    - a mensagem do agente leva `data-pedido`, `data-execucao` ("aguardando" na resposta que ainda espera) e `data-resultado`;
    - a raiz da área leva `data-pedido-da-conversa`, `data-desfecho` e `data-resultado`.
  - **Também confirmados:**
    - a vista ("ver no mapa", com os pontos do mapa recebidos; quando o motor recusa os pontos, como no catálogo sintético sem o
      referencial geodésico governado, o mapa fica à vista com o alerta da área, e a resposta diz que o pedido foi feito só em
      parte, com "Mapa: <motivo>", em vez de "Mostrei o mapa no lugar do gráfico…");
    - "Entenda esta análise" aberto pela conversa (o comando e a ação de tela vão num pedido só, `juntarPedidos`);
    - "volte ao resultado anterior", com a reabertura confirmada pela área (`onRestaurado`); o estado guardado sem a forma
      esperada recebe "Não consegui reabrir a análise anterior …".
  - **A continuação** só segue com o pedido concluído, logo que a conversa fica livre.
  - **Sem base, com um estado, uma região ou o Brasil citados num pedido** (`conversa_grafico.pedido_antes_dos_dados`): a
    escolha dos dados do Brasil, como o botão (`fonte_escolhida: "brasil"`), com "Para analisar o Acre, vou usar os dados do
    Brasil. Estou preparando os dados e, em seguida, sigo com o seu pedido. Se preferir analisar os seus dados, use “Trocar”, no
    alto da página, e escolha “Enviar meus dados”." ("Para esse pedido, …" quando só o Brasil é citado). Os dados do Brasil
    citados sem a preposição de uso ("Pernambuco, dados do Brasil") também são escolhidos. Quando a base fica pronta, o pedido
    guardado segue: os 22 municípios do Acre ordenados pela densidade, com os 5 primeiros em destaque.
  - **A falha do preparo dos dados do Brasil:** escolhidos pela conversa, ou com um pedido guardado, a falha é dita na conversa
    ("Não consegui preparar os dados do Brasil: … O seu pedido continua guardado. …"), e "usar dados do Brasil" tenta de novo.
  - **O painel Ordenar aberto** mostra a ordenação aplicada pela conversa ou pelo Desfazer.
- **Permanece:**
  - **A dúvida sobre a fonte continua pedindo a escolha:**
    - os dados da pessoa citados recebem a oferta do envio, e "sim" abre a janela;
    - sem lugar do Brasil, ou só com o nome de um município, o lembrete de escolher os dados;
    - a fonte negada ou numa pergunta, as perguntas de conceito e a conversa seguem o caminho de antes;
    - a escolha nos botões enquanto a resposta chega continua valendo.
  - **O que a conversa e a área fazem:** os textos do intérprete, as gramáticas, o gestor de diálogo e as rotas.
  - **Os controles da área**, o Desfazer (o pedido da conversa continua um passo dele), o Histórico, a memória da conversa (a
    pilha do "desfaz" volta ao que era quando a área não ficou com o pedido), a governança da fidelidade (o LLM não informa
    estados de execução; ações ditas pelo modelo sem comando já eram recusadas) e a proteção dos dados: nada novo vai ao
    provedor de IA.
  - **Os pedidos que não mudam a área:** perguntas, esclarecimentos em botões, a tabela e o resumo.
  - **Os dados versionados**, o motor e o contrato da API.
- **Motivo:** pedido do responsável de 05/11/2026 (correção funcional da interação conversacional, requisitos 1 a 7 e os testes
  obrigatórios).
- **Documentação e testes:**
  - **Documentação:** `README.md` (a conversa, a continuidade e os jobs), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (a
    seção nova "Confirmação de execução (05/11/2026)", a fonte escolhida pelo pedido, os estados da caixa e os componentes),
    `Docs/PAINEL_INTEGRADO_INTERFACE.md` (o desfecho e os atributos da área) e `Docs/CONVERSACAO_INCREMENTO_FN.md` (a
    resposta e os testes).
  - **pytest:** em `backend/tests/test_conversa_tempo.py`, o teste da oferta com lugares do Brasil passou a conferir a escolha
    (a mudança é proposital), com os pedidos do Acre e de Rondônia. O lembrete sem lugar, a oferta do envio, a fonte citada e os
    casos sem falso positivo continuam.
  - **Unidade da tela:** `frontend/tests/conversaGrafico.test.mjs` confere o pedido único (`juntarPedidos`), o texto de cada
    desfecho, sem afirmar execução fora do `concluido`, e o texto sem confirmação. `frontend/tests/paginaUnica.test.mjs`
    confere `desfechoSemArea`.
  - **Navegador:**
    - roteiro novo `backend/tests/ui_execucao_conversa.py`, na suíte `base-versionada` (job `ui-block1`). Ele percorre: o Acre
      sem base (a base escolhida pelo pedido, os 22 municípios e os 5 primeiros no painel Ordenar e nas bolhas); Rondônia sem
      territórios (os 52 municípios e a análise); a ordenação pela alternativa da direção; as ambiguidades ("ordene pela
      quantidade", "mostre São Paulo") sem mudar a área; o motor lento antes e depois do prazo; a falha do motor; a recusa da
      área com a resposta do intérprete simulada dizendo "Ordenei…"; e o pedido sem territórios. Em cada um, a associação entre
      a mensagem e o resultado da área;
    - `backend/tests/ui_conversa_grafico.py`: no passo 2, a oferta que fica, a do envio; no passo 5, "ver no mapa" no catálogo
      sintético, cujos pontos o motor recusa, com o desfecho "parcial" (antes, o roteiro conferia "Mostrei o mapa…" com o mapa
      sem pontos); no passo 7b, a referência por critério
      no catálogo sintético, sem a Análise Espacial, agora com o desfecho "parcial"; no passo 14, a escolha pelo pedido numa
      sessão nova, com o "sim" à oferta do envio e a associação conferida; no passo 15, a resposta retida com a escolha.

### 2026-11-04 · Caixa da conversa: inteira na janela com zoom de 100%, com o campo de envio sempre à vista
- **Classificação (regra 1), pela leitura, antes de codar:** é uma mudança no que se vê na tela, pedida pelo responsável
  ("o painel deve caber integralmente na janela, com campo de envio sempre acessível, rolagem interna e posicionamento
  adaptativo"), dentro do escopo. A SPEC não fixa o tamanho da caixa, e nenhuma divergência aprovada trata dele
  (compatibilidade). Mudança prevista.
- **Antes:** a caixa tinha até `min(84dvh, 800px)` de altura. A orientação não encolhia (o mínimo de um item flex é o próprio
  conteúdo), e o histórico tinha 220 px de mínimo. Numa janela baixa com zoom de 100% (como 1366 × 768), a soma passava da
  altura da caixa, e o corpo, sem rolagem, cortava o rodapé com o campo de envio. A 90%, cabia. A posição guardada só
  voltava para dentro da janela ao abrir, minimizar, trocar de largura ou redimensionar a janela.
- **Agora:**
  - a caixa nunca passa de `calc(100dvh - 16px)`;
  - a orientação encolhe com rolagem própria;
  - o histórico tem um mínimo proporcional à janela (`clamp(96px, 28dvh, 220px)`; no celular, `clamp(88px, 22dvh, 160px)`)
    e rola por dentro;
  - o campo de envio não encolhe;
  - em janelas baixas no computador (até 760 px de altura), o cabeçalho e o campo de envio ficam mais enxutos;
  - um `ResizeObserver` traz a caixa para dentro da janela sempre que o tamanho dela muda.
- **Permanece:**
  - arrastar pelo cabeçalho (mouse, toque e teclado; Shift acelera; Home volta ao canto);
  - minimizar e a posição guardada;
  - a caixa ampla na abertura e a largura;
  - no celular, a caixa ancorada embaixo;
  - o conteúdo: a orientação, as duas entradas dos dados, o histórico, as alternativas, o campo de envio e a privacidade da
    conversa;
  - os identificadores (`#assistente`, `#assistant-input`, `latest-reply`).
- **Motivo:** o relato do responsável (o painel cortado a 100% e correto a 90%).
- **Documentação e testes:** `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (Conversa) e `README.md`. O roteiro novo
  `ui_caixa_conversa.py`, da suíte `bloco1`, roda com zoom de 100% (`device_scale_factor` 1) em 1366 × 768, 1280 × 720,
  1280 × 600, 1024 × 768, 1440 × 900, 1920 × 1080 e 390 × 844. Em cada uma, ele confere: a caixa inteira na janela; o campo
  de envio e o botão de enviar inteiros e sem nada por cima; a rolagem interna do histórico; o arraste até além dos quatro
  cantos; minimizar e abrir; a janela encolhendo; e Home.

### 2026-11-04 · Hospedagem: o CORS do serviço passa a aceitar também https://diagnostico-territorial.github.io
- **Classificação (regra 1), pela leitura, antes de mudar:** o navegador numa página daquela origem passa a poder chamar
  o serviço, o que muda o que um consumidor da API observa. A mudança decorre do pedido do responsável de publicar a
  interface em https://diagnostico-territorial.github.io/, preservando a publicação atual (escopo). Também não contraria a
  SPEC, que não fixa as origens, nem uma divergência aprovada (compatibilidade). Mudança prevista.
- **Antes:** na hospedagem, `ADT_ALLOWED_ORIGINS=https://gustavohoff1987.github.io`, a única origem com
  `Access-Control-Allow-Origin`.
- **Agora:** `ADT_ALLOWED_ORIGINS=https://gustavohoff1987.github.io,https://diagnostico-territorial.github.io`, na revisão
  `agente-diagnostico-territorial-00002-wgk` do Cloud Run, com o mesmo digest da imagem. As duas origens recebem o próprio
  `Access-Control-Allow-Origin`, inclusive na pré-verificação, e uma origem estranha não recebe nenhum.
- **Permanece:** o código, os métodos e os cabeçalhos aceitos (`Content-Type` e `X-ADT-Session`), a validade da
  pré-verificação de 2 h, a imagem, os recursos e os limites do serviço; o CORS não é autenticação.
- **Motivo:** a M-3 do roteiro da segunda publicação (`Docs/implantacao/ROTEIRO_FASE2.md`), com "AUTORIZO M-3".
- **Documentação e testes:** `README.md` (hospedagem: "Configuração" e "Segunda publicação"),
  `Docs/implantacao/RELATORIO_IMPLANTACAO.md` (seção O). O teste da lista de duas origens, em `test_hospedagem.py`, veio na
  M-1 (`40574da`).

### 2026-11-02 · Sessão de 30 minutos na hospedagem: divergência aprovada da RQ-FLX-17, registrada sem alteração do código
- **Classificação (regra 1), pela leitura:** com as sessões em memória e o Cloud Run com mínimo 0 e máximo 1 instância, uma
  sessão pode se perder antes dos 1.800 s (instância encerrada por ociosidade ou trocada pela plataforma, nova revisão, falta
  de memória, suspensão pela trava de gastos), o que contraria a RQ-FLX-17: "Reconexão tecnicamente possível antes da
  expiração mantém a mesma sessão e snapshot" (falha no teste de compatibilidade). A divergência foi apresentada ao
  responsável pelo produto no relatório da Fase 1 (`Docs/implantacao/RELATORIO_IMPLANTACAO.md`, seção F), com as
  alternativas; em 02/11/2026, ele adotou a opção (a), registrar a divergência sem alterar o código (comando de ajustes antes
  da Fase 2, seção 1). Divergência aprovada.
- **Antes:** a divergência estava descrita e aguardava a decisão (README, "Sessões"; relatório, seção F).
- **Agora:** na hospedagem (Cloud Run com mínimo 0 instâncias, sessões em memória, sem banco), a perda da sessão antes dos 30
  minutos é aceita: a interface mostra "A sessão anterior expirou ou ficou indisponível no servidor." e começa outra, sem
  confundir com a indisponibilidade do serviço. As análises não exportadas e a conversa da sessão perdida não são recuperadas.
- **Permanece:** o código, a TPL-09 e a SPEC; o prazo de 1.800 s, o que o renova e o que não o renova, o encerramento
  imediato, a consulta da sessão a cada 30 s (que mantém a instância ativa enquanto a aba consulta), o mínimo 0 instâncias e
  a decisão de não usar banco.
- **Motivo:** decisão do responsável pelo produto em 02/11/2026. As demais alternativas não foram adotadas: (b) complementar
  o aviso, que exigiria alterar a TPL-09; (c) mínimo de 1 instância, cerca de US$ 20 por mês, acima da trava de R$ 11; (d)
  persistir as sessões, contrária à decisão de não usar banco.
- **Documentação e testes:** `README.md` ("Sessões", na hospedagem), `Docs/implantacao/RELATORIO_IMPLANTACAO.md` (seção F) e
  `Docs/implantacao/PROVIDENCIAS_DO_RESPONSAVEL.md` (providência 1, resolvida). Sem mudança de código nem de testes:
  `ui_sessao.py` (aba congelada) e `ui_conexao.py` (reinício do contêiner) já reproduzem a perda e o aviso.

### 2026-11-01 · Sessões: o teto total dos resultados guardados passa de 256 para 128 MiB (memória da hospedagem)
- **Classificação (regra 1), pela leitura, antes de codar:** a medição do job `conteiner` (execução 41372746893, commit
  `41b97bb`) encheu as sessões até o teto total de 256 MiB em JSON (104 gráficos de todos os municípios em 13 sessões; o
  primeiro da 14ª já não coube) e achou 812,9 MiB de memória real nas sessões (3,18 vezes o JSON); com elas cheias, dois XLSX de 15.000.000 bytes enviados
  ao mesmo tempo levaram o contêiner a 1.834,8 MiB, 89,6% dos 2 GiB, a 0,4 ponto do alerta de 90% da medição. Com uma
  instância só, a falta de memória reinicia o serviço e perde todas as sessões. É mudança de comportamento e prevista:
  decorre do item 7 da seção 4 do comando de implantação ("ajuste dos limites de memória já existentes das sessões, se a
  medição mostrar necessidade"; escopo) e não contraria a SPEC, que não fixa esses tetos, nem divergência aprovada
  (compatibilidade).
- **Antes:** os resultados guardados nas sessões iam até 256 MiB no total (em JSON), além dos 32 MiB e 64 resultados por
  sessão e dos 8 gráficos mais recentes de cada sessão.
- **Agora:** o teto total é de **128 MiB** (`TETO_TOTAL_DOS_RESULTADOS` em `backend/conversation_session.py`); na execução
  41375485808 do mesmo job, o mesmo pior caso ficou em 1.488,5 MiB (72,7% dos 2 GiB). No teto, como antes, o gráfico
  é calculado e mostrado, sem a referência para a conversa (`sessao.registrado` falso), o gráfico novo de uma sessão tira o
  mais antigo dela, e nenhuma sessão é encerrada.
- **Permanece:** os 32 MiB e 64 resultados por sessão, os 8 gráficos por sessão, as 128 sessões, o prazo de 1.800 s e o que o
  renova, as vagas e a fila das operações pesadas e o limite de 15 MB por arquivo.
- **Motivo:** medição nas condições do Cloud Run (seção 8 do comando; `Docs/implantacao/RELATORIO_IMPLANTACAO.md`, seção C).
- **Documentação e testes:** `README.md` ("Sessões", na hospedagem), `Docs/ANALISE_EXPLORATORIA_INTEGRADA.md`,
  `Docs/EVOLUCAO_CONVERSACIONAL_20261016.md`; `test_hospedagem.py` (os tetos, o resultado novo de outra sessão sem gravar no
  teto total, o gráfico mais antigo da própria sessão dando lugar e nenhuma sessão encerrada); a medição do job `conteiner`
  usa o teto do código e falha se não o atingir ou se o pico passar de 90% dos 2 GiB.

### 2026-11-01 · Estados da conexão: o aviso de ocupado não some com as respostas que não esperam vaga
- **Classificação (regra 1), pela leitura, antes de codar:** falha do roteiro `ui_conexao.py` no job `conteiner` (execução
  41369463989, commit `2863e47`): o exame da base respondido como ocupado mostrou a mensagem na barra da fonte, mas o aviso de
  ocupado não ficou à vista. O defeito é do produto: a resposta da interação da sessão, que sai junto com o exame e não espera
  vaga, tirava o aviso no mesmo instante. A correção é mudança de comportamento e prevista: decorre do estado C (ocupado) do
  item 2 da seção 4 do comando de implantação, em implementação (escopo), e não contraria a SPEC nem divergência aprovada, que
  não tratam desse aviso (compatibilidade).
- **Antes:** (desde a entrada abaixo, ainda só no ramo `implantacao/cloud-run-pages`) qualquer resposta legível do serviço
  tirava o aviso de ocupado, inclusive a consulta da sessão a cada 30 s, a interação da sessão e o estado do Gemini, que
  respondem mesmo com o serviço no limite; o aviso podia sumir no instante em que aparecia.
- **Agora:** o aviso de ocupado sai quando responde, sem ocupado, uma rota que espera vaga ou conta nos pedidos da sessão
  (exame, pré-exame, análise, gráfico, mapa, contagens da escolha dos territórios, descrição da base e as três rotas da
  conversa: a lista de `backend/carga.py`), ou 20 s depois do último ocupado. As demais respostas não o tiram e continuam a
  tirar os avisos de partida e de indisponibilidade.
- **Permanece:** o texto do aviso, a nova tentativa sozinha do gráfico e do mapa, o aviso na conversa, os demais estados (A, B
  e D a G) e a proteção de carga do serviço.
- **Motivo:** defeito encontrado pelo roteiro de navegador na primeira execução do job `conteiner`.
- **Documentação e testes:** `README.md` ("Estados da conexão", C); `conexao.test.mjs` (a sessão e a saúde não tiram o aviso,
  a rota com limite tira; o caminho da URL com consulta e o relativo); `test_hospedagem.py` (a lista das rotas com limite na
  interface é a de `carga.py`); `ui_conexao.py` sem mudança (o roteiro já esperava o aviso à vista).

### 2026-11-01 · Hospedagem no Cloud Run e no GitHub Pages (Fase 1): 15 MB, proteção de carga, estados da conexão e configuração de produção
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável de 01/11/2026 (comando de implantação,
  Fase 1, seção 4, itens 1 a 9, e seções 6 a 10). Todos os itens abaixo são mudança de comportamento e previstos: decorrem do
  pedido (escopo) e não contrariam a SPEC nem divergência aprovada (compatibilidade). A SPEC não fixa o tamanho máximo do
  arquivo (o README chamava os 30 MB de limite experimental), não trata da indisponibilidade do serviço inteiro, da
  documentação da API, do CORS nem do aquecimento. A recusa nova de planilhas desproporcionais usa o texto da TPL-13, como
  a RQ-DAD-43 pede para a impossibilidade técnica de materialização integral (sem truncar nem analisar parte). O prazo da
  sessão (1.800 s), o que a renova e a TPL-09 não mudam. Ficou de fora, para decisão do responsável, a divergência da
  RQ-FLX-17 com as sessões em memória e mínimo 0 instâncias (Docs/implantacao/RELATORIO_IMPLANTACAO.md, seção F).
- **Antes:**
  - o arquivo enviado ia até 30 MiB (31.457.280 bytes), com "30 MB" nos textos e nas recusas, e o pedido inteiro era lido antes
    de qualquer conferência do tamanho;
  - um XLSX pequeno que se expandisse muito ao ser aberto, ou um CSV com milhões de células minúsculas, era lido inteiro;
  - as rotas pesadas (exame, pré-exame, análise, gráfico, mapa, contagens da escolha dos territórios) corriam no próprio laço
    de eventos: enquanto uma calculava, `/api/health`, a consulta da sessão e a conversa esperavam; não havia limite de
    operações pesadas simultâneas nem por sessão, e nenhuma resposta de ocupado;
  - o CORS aceitava qualquer cabeçalho pedido, com a pré-verificação válida por 10 min; `/docs`, `/redoc` e `/openapi.json`
    ficavam sempre abertos;
  - o aquecimento da partida corria em segundo plano, depois de a porta abrir;
  - a chave do Gemini recusada como inválida (HTTP 400, `API_KEY_INVALID`) contava como falha interna, sem a espera de
    configuração; o endereço do provedor era só o do Google;
  - a interface verificava `/api/health` uma vez ao abrir, sem nova tentativa, e mostrava "Serviço de análise temporariamente
    indisponível." numa faixa pequena; as falhas de rede no gráfico apareciam com o texto técnico do navegador ("Failed to
    fetch"), e as mensagens de erro terminavam com o código, como "(HTTP 422)";
  - o título da página e o rodapé diziam "Agente Diagnóstico Territorial".
- **Agora:**
  - **15 MB (15.000.000 bytes) por arquivo**, conferidos na tela antes do envio ("Arquivo acima de 15 MB, o limite desta
    versão; a planilha não foi processada.") e pelo backend, independentemente da tela: o pedido acima de 15 MB mais 2 MiB de
    formulário recebe 413 antes de qualquer leitura, e o arquivo acima de 15.000.000 bytes, 413 com "Arquivo acima do limite de
    15 MB; nenhum dado foi analisado." As fontes versionadas da base do Brasil mantêm o limite próprio (30 MiB);
  - **planilhas desproporcionais recusadas antes da leitura:** o XLSX cujo conteúdo descompactado passa de 100 vezes o arquivo
    (com um piso de 10 MB) ou de 150 MB ("A planilha cresce demais quando é aberta: …") e o CSV com mais de 6 milhões de células
    ("A planilha tem células demais para esta versão: …"), ambos seguidos do texto da TPL-13; a malformada continua com "Não
    foi possível interpretar este arquivo Excel…";
  - **proteção de carga** (`backend/carga.py`): as rotas pesadas são síncronas e correm fora do laço de eventos, em vagas (2 ao
    mesmo tempo, fila de 8, espera de até 20 s); nas rotas da conversa, a leitura da base ocupa uma vaga só enquanto dura; cada
    sessão tem até 6 pedidos pesados ou da conversa em andamento. Sem vaga, 503 com `{"detail", "ocupado": true, "tente_em":
    5}` e `Retry-After`, legível pelo navegador; o pedido abandonado na fila sai sem calcular. Nenhum limite encerra a sessão.
    O resultado de cada rota é o mesmo de antes;
  - **CORS** só com `Content-Type` e `X-ADT-Session`, pré-verificação válida por 2 h; `ADT_ALLOWED_ORIGINS` ignora espaços e
    itens vazios; **`ADT_DOCUMENTACAO_DA_API=0`** desliga `/docs`, `/redoc` e `/openapi.json` (a imagem de produção já vem
    assim);
  - **o aquecimento termina antes de a porta abrir**, com a duração no log do servidor;
  - **a chave inválida (400 `API_KEY_INVALID`) é problema de configuração**, como 401 e 403; **`ADT_GEMINI_ENDERECO_DE_TESTE`**
    aponta o provedor para um servidor simulado na própria máquina (só `http` em 127.0.0.1, localhost ou ::1; qualquer outro
    endereço é ignorado);
  - **estados da conexão na interface** (`conexao.ts`, `AvisoDaConexao.tsx`): A, "Serviço temporariamente indisponível" com o
    texto institucional ("O Agente Diagnóstico Territorial da Força de Trabalho na Saúde está temporariamente indisponível. Por
    favor, tente acessar novamente mais tarde. Agradecemos sua compreensão."), depois de uma tentativa curta, no diálogo de
    abertura ou no alto da página; B, "O serviço está iniciando…" quando a verificação demora mais de 3 s ou falha a primeira
    vez; C, o aviso de ocupado com o texto do serviço, e o gráfico e o mapa repetem o pedido sozinhos até 2 vezes (a conversa
    mostra o aviso "Serviço ocupado" na própria conversa); G, novas tentativas a 5, 10, 20, 40, 60 e 120 s, em pausa com a aba
    oculta, o botão "Tentar novamente" e "Conexão restabelecida." D (a conversa sem o Gemini) e E (a sessão expirada ou perdida)
    continuam como antes. F: as mensagens de erro não trazem mais o código HTTP, e a falha de rede no gráfico, no mapa e na
    escolha dos territórios diz "Não foi possível acessar o serviço de análise. Tente novamente em instantes.";
  - o título da página e o rodapé trazem o nome oficial completo, "Agente Diagnóstico Territorial da Força de Trabalho na
    Saúde"; o `base` do Vite é configurável (`ADT_BASE_DA_PAGINA`, "/" por padrão, "/Teste-Agente/" no Pages).
- **Permanece:** os cálculos, as respostas do motor e o contrato analítico de cada rota (as mesmas respostas, byte a byte, sem
  as recusas novas); a sessão em memória, com o prazo de 1.800 s, o catálogo de interações que o renova e a consulta a cada
  30 s, que não renova; os limites de 32 MiB por sessão e 256 MiB no total (em JSON) dos resultados guardados; o tratamento
  da conversa sem o Gemini; os dados versionados; a SPEC; o teto local de chamadas continua inexistente (decisão de
  26/10/2026).
- **Motivo:** pedido do responsável de 01/11/2026 (preparação da implantação no Cloud Run, com 1 vCPU e 2 GiB, e da interface
  no GitHub Pages).
- **Documentação e testes:**
  - **Documentação:** `README.md` (seção "Hospedagem: Cloud Run e GitHub Pages", o limite de 15 MB, o aquecimento, a
    documentação da API, a chave inválida e o job `conteiner`), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`,
    `Docs/PAINEL_INTEGRADO.md` e `Docs/PAINEL_INTEGRADO_INTERFACE.md` (15 MB), `Docs/OTIMIZACAO_LATENCIA.md` (U11), a nota da
    trajetória de dados da biblioteca conversacional (15 MB) e `Docs/implantacao/`.
  - **pytest:** `test_hospedagem.py` (novo: os 15.000.000 e 15.000.001 bytes, o pedido grande recusado antes da leitura, o
    XLSX desproporcional, o malformado e o truncado, as células demais, as vagas com fila e desistência, o ocupado legível com a
    saúde respondendo, os pedidos por sessão sem encerrar a sessão, o pedido abandonado na fila, o CORS, a documentação
    desligada, o endereço de teste e o provedor simulado por HTTP no formato real: sucesso, 429 por minuto e por dia, chave
    inválida e recusada, 503 e saída fora do contrato) e `test_brazil_cache.py` (o aquecimento já terminou antes do primeiro
    pedido; o teste mudou porque o comportamento mudou de propósito).
  - **Node:** `conexao.test.mjs` (novo), `paginaUnica.test.mjs` (o limite de 15 MB) e `historicoConversa.test.mjs` (o aviso de
    ocupado).
  - **Navegador:** `ui_conexao.py`, `ui_hospedagem.py` e `ui_sessao.py` (novos, suítes `conteiner` e `sessao`, job
    `conteiner`); `ui_pagina_unica.py` passa também pela hospedagem simulada (a resposta simulada do encerramento leva o CORS).

### 2026-10-29 · Revisão dos commits de 28/10/2026: as regressões da conversa e dos nomes da planilha corrigidas
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável (29/10/2026): "Analise o repositório e
  verifique se os últimos commits não causaram algum prejuízo". A revisão de `3636244`, `ee9789d`, `e71cda5`, `02eacda`,
  `61ff073`, `b1090df` e `3d749be` (checagens objetivas e três revisões independentes, cada achado confirmado por sonda
  própria antes da correção) achou regressões em `b1090df`, `02eacda`/`61ff073` e `3636244` e lacunas que o registro de
  `3636244` dava como corrigidas. Cada correção devolve o comportamento de antes do commit que o mudou sem querer, ou cumpre
  o que o registro do próprio commit prometia. Todas são mudança de comportamento e previstas: decorrem do pedido de
  verificação e dos pedidos de 28/10/2026 (escopo) e não contrariam a SPEC nem divergência aprovada (compatibilidade).
  Sem prejuízo: a tipografia (`ee9789d`, `e71cda5`), `3d749be`, os dados versionados, a SPEC, o workflow do CI, os testes
  (nenhum enfraquecido) e o tempo de resposta da conversa (o mesmo antes e depois, na média do mesmo roteiro).
- **Antes:**
  - **Antes da escolha dos dados (`b1090df`):**
    - a fonte citada numa negação ou numa pergunta era escolhida sozinha: "quero analisar Pernambuco sem os dados do Brasil"
      e "Pernambuco está nos dados do Brasil?" escolhiam os dados do Brasil;
    - a pergunta de conceito, a conversa e o adjetivo com um lugar recebiam a oferta ("O que é densidade em Pernambuco?",
      "Moro no estado de São Paulo", "Você é brasileiro?"), e as siglas também ("Os dados são do MS?", "O que é RN?"), que
      colidem com as da saúde;
    - o substantivo "análise" valia como pedido ("Obrigado pela análise!", "A análise é feita pelo Gemini?" recebiam o
      lembrete), e o pedido educado ("Você pode mostrar a densidade dos municípios?") tinha perdido o lembrete de 26/10/2026
      e ia ao provedor;
    - "sim, claro", "Sim, pode usar os dados do Brasil" e "ok, pode ser" não aceitavam a oferta, e "não, prefiro enviar os
      meus" não a recusava;
    - com a fonte citada, o resto da mensagem perdia os acentos, e "quero ver o Pará com os dados do Brasil" ia ao provedor;
      a região de um estado ("região sul do Pará") virava a Região Sul do país, e "regiões Norte e Sul" só citava o Norte;
    - a resposta que chegava depois de um clique nos botões da escolha oferecia a fonte de novo, com o botão (um "sim" a
      ela tomaria o lugar do pedido guardado), ou a escolhia outra vez.
  - **Proximidade pela conversa (`02eacda`, `61ff073`):**
    - com a Escolha dos territórios em exibição, a proximidade e a troca do recorte liam os nomes ao procurar e não os
      devolviam: "use Tefé como referência" e "a referência é Tefé" só abriam a análise espacial, "os 3 mais próximos de
      Manaus" ordenava sem Manaus como referência e "compare Tefé com o mais próximo" perdia Tefé;
    - "região Sul" e "os municípios da região Norte" trocavam o recorte da referência, e a escolhida pelo nome ficava vazia
      (Manaus fora do Sul); "procure no Pará" também;
    - com "o mais próximo" e uma condição, os limites ("… é suficiente?", "a distância de carro até …"), a explicação ("como
      é calculada a distância até …"), o estado da tela ("por que … não aparece?") e incluir abriam a Escolha dos territórios;
    - "os 3 mais próximos de Tefé" lia a referência de cada um, e, com a referência escolhida pelo nome, "qual o mais
      próximo?" dizia a própria referência como a mais próxima de cada um, com o botão "Só no mesmo estado de cada um", que a
      deixaria vazia;
    - "para", a preposição, virava o Pará ("para o município de menor densidade, qual o mais próximo…"; já acontecia na
      comparação pelos extremos);
    - "densidade maior ou igual a 2 ou menor que 1" aplicava só a primeira condição, em silêncio (com "maior que 2 ou menor
      que 1", já antes de 28/10/2026), e, na proximidade, o "ou" entre as condições da referência virava "e";
    - "desfaz" pela conversa depois de "e em todo o país?" deixava a referência no país: o estado guardado não levava a
      Escolha dos territórios;
    - a troca do recorte mantinha só os 8 primeiros filtros de cada lado (a tela e o motor aceitam 12);
    - o mapa de funcionalidades do cartão do contexto trazia "1,5" e "50 mil", que a conferência de fidelidade aceitava como
      números verificados numa redação.
  - **Nomes da planilha (`3636244`):**
    - na base do Brasil, no gráfico dos estados, três exemplos de pedido diziam "estado(s)" ("use como referência o estado de
      maior densidade", "mostre a tendência desses estados", "mostre os estados com densidade menor que 1"), contra o
      "Permanece: a base do Brasil (os mesmos textos…)" do registro de 28/10/2026;
    - numa planilha de comunas, "mostre todas" respondia "Mostrei todos os comunas da base" (o registro de 28/10/2026 o dava
      como corrigido); a comparação pelos extremos com menos de dois territórios dizia "diga o nome de um estado"; uma
      planilha de municípios por região de saúde recebia o exemplo da base do Brasil;
    - com os nomes que o modelo de planilha sugere (unidade e grupo "território"), o CSV tinha duas colunas "Território", e a
      orientação oferecia "mostrar os territórios de um território";
    - o README dizia que, com uma planilha, nenhum texto diz "município", "estado", "UF" ou "Brasil", sem as exceções que o
      próprio registro listava.
- **Agora:**
  - **Antes da escolha dos dados:** a fonte citada só é escolhida num pedido afirmativo, com a preposição de uso ("com os
    dados do Brasil", "usando a base do Brasil"); sem ela ("Pernambuco, dados do Brasil"), a oferta; negada ou numa
    pergunta, nada é escolhido nem oferecido. Um lugar só conta num pedido: com um verbo de ver ou de analisar, um objeto da
    análise, o pedido dos dados ("dados de Pernambuco") ou numa menção curta ("e a Bahia?", "agora Pernambuco"). Siglas,
    "brasileiro" e o substantivo "análise" sozinho não contam ("analise" e "analisa", só no começo da mensagem). As
    mensagens que não são pedido seguem o caminho de antes de 28/10/2026 (o catálogo ou o provedor), e o pedido educado
    recebe o lembrete. O "sim" com complemento aceita a oferta, e "não, prefiro enviar os meus (dados)" a recusa. O Pará
    acentuado fica, a região de um estado conta como o estado, e "regiões Norte e Sul" citam as duas. Com a fonte escolhida
    nos botões enquanto a resposta chegava, a escolha da pessoa vale: "Assim que a base estiver pronta, sigo com o seu
    pedido.", sem outra escolha nem a oferta de novo.
  - **Proximidade:** os comandos seguintes leem o pedido inteiro quando a proximidade e a troca do recorte não o atendem
    ("use Tefé como referência" escolhe Tefé; "os 3 mais próximos de Manaus" ordena pela distância até Manaus; "compare Tefé
    com o mais próximo" pergunta o outro). Um lugar só troca o recorte da referência com a palavra dela ("procure a
    referência na Região Sul", "procure no Pará"); sem ela, mostra os municípios do lugar, como "e no Pará?". Com a
    referência escolhida pelo nome, a troca do recorte vira pergunta: "A referência é MANAUS (AM), escolhida pelo nome. Para a
    referência partir do Pará, diga a condição dela, por exemplo, “o mais próximo com densidade acima de 2”. Nada mudou no
    gráfico.". Os limites, a explicação, o estado da tela, trocar, incluir e tirar vencem o pedido de proximidade; "os 3
    mais próximos de Tefé" é a ordenação; com a referência escolhida pelo nome, "qual o mais próximo?" é a comparação das
    distâncias até ela ("A menor distância até a referência … é a de …"), sem os botões das trocas do recorte. O Pará só
    com o acento ou depois de "do" ou "no". O "ou" antes de uma condição sem o indicador vira a pergunta do "e" nas
    Condições ("No gráfico, as condições se combinam com “e”…") e, na proximidade, "Na Escolha dos territórios, as
    condições de cada lado se combinam com “e”…". O estado guardado para desfazer leva a Escolha dos territórios em uso
    (`pedidoDoContexto`), e "desfaz" devolve a referência de antes. A troca do recorte mantém os até 12 filtros de cada
    lado. O mapa de funcionalidades descreve a proximidade sem números ("com densidade de no mínimo um valor").
  - **Nomes da planilha:** no gráfico dos estados da base do Brasil, os exemplos voltam a citar os municípios ("use como
    referência o município de maior densidade"), como antes de 28/10/2026. Numa planilha, "Mostrei todas as comunas da
    base, na mesma análise."; a comparação pelos extremos sugere "diga o nome de um condado" (sem coluna de grupo, só a
    Seleção de Territórios); a planilha de municípios por região de saúde recebe "o nome de uma região de saúde ou de
    municípios, ou “todos os municípios”."; com o mesmo nome para unidade e grupo, a coluna do grupo no CSV é "Território
    (grupo)", e a orientação não oferece "os territórios de um território". O README lista as exceções.
- **Permanece:** os cálculos, as respostas do motor, o contrato da API, os dados versionados e a SPEC; o que os commits de
  28/10/2026 trouxeram de propósito (a oferta dos dados do Brasil para os pedidos com lugares, o "sim" e o botão dela; a
  proximidade a partir do extremo, com uma condição e pelo nome; a troca do recorte da referência por critério; os nomes da
  planilha nos demais lugares); nomes de municípios continuam sem reconhecimento antes da escolha dos dados.
- **Motivo:** pedido do responsável de 29/10/2026.
- **Documentação e testes:**
  - **Documentação:** `README.md` (o pedido antes dos dados; as exceções dos nomes da planilha e a coluna do grupo no CSV),
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` ("A fonte oferecida antes dos dados"), `Docs/DIALOGO_GOVERNADO.md`
    (Desfazer, a referência mais próxima e as correções da proximidade), `Docs/CONVERSACAO_INCREMENTO_FN.md` (Condições, a
    referência mais próxima com condição, a troca do recorte e as planilhas) e `Docs/PAINEL_INTEGRADO_INTERFACE.md` (o CSV).
  - **pytest:**
    - `test_conversa_tempo.py`: o pedido educado com o lembrete; "dados de Pernambuco", "agora Pernambuco", a região de um
      estado e "regiões Norte e Sul" com a oferta; o Pará acentuado com a fonte citada; e um teste novo com 29 mensagens que
      seguem o caminho de antes (a fonte negada ou numa pergunta, conceito, conversa, adjetivo, siglas e o substantivo
      "análise"). Por mudança proposital: "quero ver SP e RJ" saiu do teste da oferta e foi para o novo (as siglas deixaram
      de contar), e o teste dos lugares passou a esperar nenhuma sigla e nenhum adjetivo.
    - `test_conversa_grafico.py`: a referência pelo nome em exibição com os pedidos de antes, os lugares com e sem a palavra
      da referência, os 12 filtros e o "ou" antes de uma condição incompleta, nas Condições e na proximidade.
    - `test_dialogo.py`: as perguntas governadas com "o mais próximo" e uma condição, "os 3 mais próximos", o "para" sem
      acento, as trocas do recorte sem a referência pelo nome, a comparação das distâncias com a referência pelo nome e o
      "desfaz" com a Escolha dos territórios; `conversa_simulada.py` guarda a consulta no estado, como a tela.
    - `test_contexto_conversa.py`: o mapa de funcionalidades sem números de exemplo.
    - `test_rotulos_da_planilha.py`: os exemplos no gráfico dos estados, "todas as comunas", a comparação pelos extremos com
      e sem grupo e a planilha de municípios por região de saúde.
  - **Unidade da tela:** `conversaGrafico.test.mjs` (o "sim" e o "não" com complemento; a orientação com o mesmo nome para
    unidade e grupo; `pedidoDoContexto` com a consulta) e `areaDeAnalise.test.mjs` (a coluna "Território (grupo)").
  - **Navegador:** `ui_conversa_grafico.py`, passo 15: a resposta retida até o clique em "Usar dados do Brasil" não oferece
    a fonte de novo, e o pedido guardado segue até o gráfico.

### 2026-10-29 · `3636244` · Registro posterior: numa planilha enviada, os nomes dos grupos ficam na mensagem triada
- **Classificação (regra 1):** mudança de comportamento de `3636244` (28/10/2026) que o registro daquele dia não citou,
  achada na revisão de 29/10/2026 e registrada como pede o item 3 de "Como cumprir a regra". Prevista: decorre do pedido
  daquele dia (escopo) e segue a triagem de RQ-DAD-20, em que os territórios, os grupos territoriais, as regiões e as
  categorias da base carregada ficam na mensagem triada (compatibilidade), como na base do Brasil.
- **Antes:** a página não mandava a coluna do grupo no mapeamento da conversa, e o nome de um grupo digitado na conversa
  chegava ao provedor como marcador ("Mostre só o condado [IDENTIFICADOR_1] e compare Vesperina e Lumbral").
- **Agora:** com o grupo no mapeamento da conversa (`mapeamentoDaConversa`), a triagem reconhece os nomes dos grupos como
  territórios da base, e eles ficam na mensagem triada que pode ir ao provedor ("Mostre só o condado Alto Vésper …"), como
  os nomes das unidades.
- **Permanece:** arquivos, linhas, registros individuais, identificadores, nomes de campo e credenciais não vão ao provedor;
  nomes sem evidência na base continuam marcadores.
- **Motivo:** completar o registro de `3636244`.
- **Documentação e testes:** `Docs/CONVERSACAO_INCREMENTO_FN.md` (o grupo no mapeamento da conversa, agora com a triagem).
  Nenhum código muda com este registro.

### 2026-10-28 · Conversa antes da escolha dos dados: a oferta da fonte que o pedido indica, na hora e sem o provedor
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável (28/10/2026, com duas capturas): antes de
  escolher os dados, "quero analisar o acre" e "quero analisar pernambuco" demoravam e voltavam "Não identifiquei uma análise
  inequívoca. Qual análise deseja realizar sobre a força de trabalho na saúde?". A conversa deve perceber que o pedido é sobre
  os dados do Brasil e oferecê-los como opção; sem termos do Brasil, pedir que se escolham os dados ou se envie o arquivo, sem
  demora. Todos os itens são mudança de comportamento e previstos:
  - **Escopo:** decorrem do pedido.
  - **Compatibilidade:**
    - CFG-TER (nenhum catálogo de cidades ou territórios): só os nomes da regra governada da fonte municipal do Brasil
      (`STATES` e `REGIONS`), que a conversa já usa com a base escolhida; nenhum nome de município, nenhuma hierarquia nova.
    - RQ-DEG-02 e AT-101 (nenhuma capacidade acionada por intenção presumida): nada é calculado; a fonte só é escolhida
      quando a pessoa a cita ou aceita a oferta, e o pedido segue pelo caminho completo quando a base fica pronta.
    - Nada da mensagem vai ao provedor nesse caminho.
- **Antes:**
  - o pedido antes da escolha só era reconhecido com um verbo de análise e um objeto da lista (densidade, municípios,
    estados, gráfico…). "Quero analisar o acre", "e a Bahia?" e "quero analisar Recife" iam ao intérprete com o provedor e
    à redação, e a resposta podia levar dezenas de segundos;
  - "quero analisar Pernambuco com os dados do Brasil" e "quero analisar minha planilha" também iam ao provedor;
  - o lembrete era o mesmo para todo pedido, com os dois botões em destaque;
  - escolhidos os dados do Brasil pela conversa com um pedido guardado, a resposta mandava escolher os territórios, e o pedido
    seguia mesmo assim.
- **Agora** (`conversa_grafico.pedido_antes_dos_dados`, na rota `/api/llm/interpret` com `lembrar_base`, sem o provedor):
  - **Lugares do Brasil** (um estado pelo nome, uma região, o próprio Brasil; a sigla em maiúsculas só diz que o pedido é
    sobre o Brasil, sem nomear o estado, porque com a base a conversa procura os estados pelo nome): "Para analisar o
    Acre, posso usar os dados do Brasil: escolha “Usar dados do Brasil” ou responda “sim”. Se preferir, envie os seus, em CSV
    ou Excel. Assim que a base estiver pronta, sigo com o seu pedido." (`fonte_sugerida: "brasil"`). O botão aparece na
    resposta, e no alto só ele fica em destaque. "Sim" ou o botão escolhem os dados do Brasil, e "não" destaca "Enviar meus
    dados".
  - **Os dados da pessoa citados:** a oferta do envio, com o botão "Enviar meus dados" (`fonte_sugerida: "arquivo"`).
  - **Os dados do Brasil citados como fonte:** a escolha deles, como o botão (`fonte_escolhida: "brasil"`), com "Dados do
    Brasil escolhidos. Vou prepará-los e, em seguida, sigo com o seu pedido.". O mesmo texto vale para a escolha pela
    conversa com um pedido guardado.
  - **Sem nada disso:** o lembrete de 26/10/2026. "Quero analisar X" vale com qualquer objeto, e a pergunta sobre o que o
    agente faz não vale.
- **Permanece:**
  - perguntas de conceito, agradecimentos, a descrição dos dados do Brasil e a conversa livre seguem como antes;
  - o pedido guardado segue pelo caminho completo quando a base fica pronta;
  - sem `lembrar_base`, a interpretação preliminar continua;
  - nomes de municípios, inclusive capitais, não são reconhecidos antes da escolha, e o pedido recebe o lembrete.
- **Motivo:** pedido do responsável de 28/10/2026.
- **Documentação e testes:**
  - **Documentação:** `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` ("A fonte oferecida antes dos dados") e `README.md`.
  - **pytest:** `backend/tests/test_conversa_tempo.py` confere a oferta com lugares do Brasil, o lembrete sem eles, a fonte
    citada e os casos sem falso positivo ("para", a preposição; siglas numa mensagem em maiúsculas; "sul" sem "região"; um
    município). Dois pedidos com estados saíram do teste do lembrete e foram para o da oferta: a mudança é proposital.
  - **Unidade da tela:** `frontend/tests/conversaGrafico.test.mjs` confere a resposta à oferta.
  - **Navegador:** `backend/tests/ui_conversa_grafico.py` confere a oferta e o destaque (passo 2), o texto da escolha com o
    pedido guardado (passo 3) e, em duas sessões novas, "sim" e o botão da resposta, com o pedido guardado seguindo até o
    gráfico (passo 14).

### 2026-10-28 · Conversa: a proximidade confere se a Análise Espacial existe, e o valor do extremo leva as casas que o separam do vizinho
- **Classificação (regra 1), pela leitura, antes de codar:** dois achados da conferência da mudança anterior (`02eacda`); ambos
  são mudança de comportamento (o texto e o caminho da resposta) e previstos: decorrem do pedido de 28/10/2026, que pede
  correlacionar a intenção com as funcionalidades disponíveis (escopo), e não contrariam a SPEC (compatibilidade).
  - **Disponibilidade:** no CI, com o catálogo sintético (sem o referencial geodésico governado), a conversa respondia "Abri a
    Análise Espacial…", e a tela voltava à Distribuição com o aviso, porque essa base não tem a análise. Prometer uma
    funcionalidade indisponível contraria o próprio pedido.
  - **Casas decimais:** no Tocantins, o de menor densidade (SANTA MARIA DO TOCANTINS, 0,3668 por 1.000 habitantes) e o seguinte
    (ABREULANDIA, 0,3748) apareciam os dois como "0,37": quem lesse poderia achar que houve empate e que um foi escolhido em
    silêncio. RQ-REP-05 pede preservar a relação entre valores comparados.
- **Antes:**
  - o pedido de proximidade abria a Escolha dos territórios mesmo numa base sem a Análise Espacial;
  - com um nome e o gráfico calculado ("o mais próximo de X com …"), o pedido ia direto à gramática;
  - "qual é o mais próximo?" numa base sem a análise comparava distâncias que não existem;
  - o extremo saía sempre com duas casas.
- **Agora:**
  - **Disponibilidade:** com o gráfico calculado, todo pedido de proximidade passa pelo gestor de diálogo, que confere a
    disponibilidade da Análise Espacial informada pelo motor no resultado em exibição (no nível dos municípios). Sem ela, a
    resposta diz o motivo ("A Análise Espacial não está disponível nesta base: …. Nada mudou no gráfico."), também na leitura
    da referência mais próxima. Com ela, o caminho é o mesmo: o extremo ou a gramática. O ato `nearest_reference` do
    intérprete com o provedor, quando a frase traz a condição da referência, segue o mesmo caminho (antes, ia à gramática).
  - **Casas decimais:** o valor do extremo leva as casas que o separam do seguinte na ordem do motor ("com 0,367 por 1.000
    habitantes"); sem colisão, continuam duas.
- **Permanece:** quem é o extremo (as ordens do motor, com os empates), a consulta, a leitura da referência mais próxima e,
  sem o gráfico calculado, a gramática direto.
- **Motivo:** o pedido de 28/10/2026; RQ-REP-05; a falha do roteiro de navegador da conversa no CI 417 (o passo pedia a
  Análise Espacial ao motor numa base que não a tem).
- **Documentação e testes:**
  - **Documentação:** `Docs/DIALOGO_GOVERNADO.md` e `Docs/CONVERSACAO_INCREMENTO_FN.md`.
  - **pytest:** `backend/tests/test_dialogo.py` confere o motivo sem a análise (com o extremo, com um nome e na leitura), o
    pedido pelo nome pelo gestor e as casas com valores vizinhos que colidiriam em duas casas.
  - **Navegador:**
    - `backend/tests/ui_conversa_grafico.py` (passo 7c, catálogo sintético): o motivo, sem pedido ao motor;
    - `backend/tests/ui_area_de_analise.py`, com a base versionada: o caso do responsável de ponta a ponta (a consulta pedida
      ao motor, a continuação com a leitura e "Procurar em todo o país").

### 2026-10-28 · Conversa: o pedido de proximidade vira a Escolha dos territórios, com o extremo do gráfico na base, a leitura da referência mais próxima e mais contexto da tela
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável (28/10/2026). Depois de "quero analisar a
  força de trabalho do estado de Tocantins", a frase "quero identificar o município de menor densidade e o mais próximo a ele
  com densidade de no mínimo 1,5 médicos por mil habitantes" aplicava a condição nas Condições do gráfico, na Análise de
  Distribuição. O agente precisa interpretar a intenção, correlacioná-la com as funcionalidades da tela e ter mais contexto de
  interface. Todos os itens são mudança de comportamento e previstos: decorrem do pedido (escopo) e não contrariam a SPEC nem
  divergência aprovada (compatibilidade).
  - **Proximidade com condição → Escolha dos territórios:**
    - a referência sai do critério de CAP-SUB-01 ancorado na mensagem, com a relação e o corte da pessoa (CAP-REF-01; AT-02:
      nenhum critério, limiar ou referência criado pelo LLM);
    - a mais próxima vem com os empates, sem a própria (CAP-ESP-02).
  - **Extremo do gráfico na base:**
    - as ordens do motor, com os empates (CAP-SUB-02, DA-18), a pedido explícito e dito na resposta com o valor, como na
      comparação indireta aprovada em 26/10/2026;
    - a regra "nada escolhido pela posição na ordem" é da referência, que continua por critério.
  - **De onde a referência parte:**
    - o que a pessoa disser ou, sem dizer, a seleção em análise (o universo já estabelecido na conversa, como CAP-CMP-01 usa o
      universo inequívoco da linha);
    - isso é dito na resposta, com a troca em botão; a delimitação continua da pessoa (registro de 26/10/2026).
  - **Leitura da referência mais próxima e explicação do território com ela:** cópias verificadas da resposta do motor, com a
    ressalva TPL-11 (V-06).
  - **Contexto da tela:**
    - a consulta em exibição (`painel_consulta`) fica no backend local, como as demais chaves `painel_*`;
    - o cartão do Gemini e as orientações passam a descrever a Escolha dos territórios e os pedidos que a conversa entende;
    - nenhum dado novo vai ao provedor: a referência mais próxima já fazia parte do resultado em exibição, que o cartão leva
      desde 26/10/2026.
  - **"Pelo menos" e "igual ou superior a" como o mínimo**, e o "ou" da própria condição fora da pergunta do "e" (correção:
    "maior ou igual a 2" virava a pergunta).
  - **Textos de capacidade sem o "carrossel"**, que saiu da tela em 22/10/2026.
- **Antes:**
  - **Proximidade:** "o mais próximo … com densidade de no mínimo 1,5" ia às Condições ("Apliquei a condição densidade ≥ 1,5 …:
    o gráfico separa quem atende a ela …"). Com um nome ("qual o município mais próximo de X com densidade acima de 2?"), o
    gestor respondia a menor densidade do gráfico. O comando da conversa não descrevia a Escolha dos territórios: só abria a
    janela, com o critério sem valor, ou marcava a referência pelo nome.
  - **Leitura:** "qual é o mais próximo?" comparava as distâncias da base. A referência mais próxima de cada item na Escolha
    dos territórios (`referencia_do_item`) não aparecia na explicação do território nem no cartão do Gemini.
  - **Tela e textos:** a tela não informava à conversa a consulta em exibição. "Pelo menos 1,5" não era condição, e "maior ou
    igual a" virava a pergunta do "e". As orientações falavam em "carrossel" e em "Importar seus dados".
- **Agora:**
  - **Extremo do gráfico + proximidade** (gestor de diálogo, ato `proximidade`): o extremo vem das ordens do motor sobre o
    gráfico em exibição, com os empates, e vai para a base da Escolha dos territórios; a condição vai para a referência. A
    resposta diz o extremo, com o valor ("Entre os 139 municípios do gráfico, em junho de 2024, o de menor densidade é …"), e o
    que abriu.
    - Com até 5 na base, a continuação ("qual a referência mais próxima?") lê, quando o motor calcula, a referência mais
      próxima, a distância em linha reta e a densidade dela, com os botões "Procurar em todo o país" e "Só no mesmo estado de
      cada um".
    - Com um estado citado fora do gráfico, primeiro os municípios dele.
    - Com uma condição antes do pedido de proximidade, ou sem o gráfico calculado, a conversa explica, sem escolher.
  - **Proximidade sem o extremo** (gramática, antes das Condições): "o mais próximo de X com …", "para cada município, o mais
    próximo com …" e "os municípios com densidade abaixo de 1 e o mais próximo de cada um com densidade acima de 2" viram a
    Escolha dos territórios.
    - A referência parte de onde a pessoa disser ("em todo o país", "no mesmo estado", "na mesma região", uma região, um
      estado, "na seleção"); sem dizer, da seleção quando ela tem outros municípios além da base; senão, do país.
    - "Os 3 mais próximos" continua na ordenação, e "a mais de 150 km", nas Condições.
    - Um número que nenhuma condição levou vira pergunta.
  - **Troca do recorte:** com a Escolha dos territórios em exibição, "e em todo o país?", "procure a referência no mesmo estado",
    "e na mesma região?" e "só na seleção" trocam só de onde a referência parte.
  - **Contrato:** o comando da conversa ganha o campo `consulta`, que a área confere (`lerConsulta`) e aplica na Análise
    Espacial; a comparação de antes sai, porque o motor recusa itens da comparação fora do gráfico. A tela envia
    `painel_consulta`. O intérprete com o provedor ganha a enumeração `nearest_reference`, e a biblioteca conversacional, a
    trajetória F-0321 (`F_combinacoes.jsonl`), que a usa (a biblioteca cobre todas as enumerações do contrato).
  - **Leitura e explicação:** "qual é o mais próximo?", com a Escolha dos territórios em exibição, é a leitura verificada; a
    explicação do território e o cartão do Gemini trazem a referência mais próxima de cada item, com os empates.
  - **Condições e textos:** "pelo menos", "igual ou superior a" e "igual ou maior que" são ≥; "igual ou inferior a" e "igual ou
    menor que" são ≤. As orientações de capacidade, de dados e de fluxo descrevem a página única ("Enviar meus dados", Seleção
    de Territórios, abas, a conversa), com um exemplo de proximidade.
- **Permanece:**
  - **Referência:** pelo nome, por conjunto e por critério sem valor (a janela com o filtro e o valor da pessoa); nada é
    escolhido pela posição na ordem.
  - **Outras funções:** a comparação pelos extremos, a ordenação, as Condições (inclusive a distância), o OU recusado entre
    condições.
  - **Motor e provedor:** o motor e os cálculos; nada da base vai ao provedor.
- **Motivo:** pedido do responsável de 28/10/2026: o agente deve compreender a intenção e correlacioná-la com todas as
  funcionalidades disponíveis e com o contexto da interface.
- **Documentação e testes:**
  - **Documentação:** `Docs/DIALOGO_GOVERNADO.md` ("Atos do diálogo", "Proximidade pela conversa"),
    `Docs/CONVERSACAO_INCREMENTO_FN.md` (`painel_consulta`, campo `consulta`, Condições, proximidade e troca do recorte),
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`, `Docs/PAINEL_INTEGRADO_INTERFACE.md` (Análise Espacial) e `README.md`.
  - **pytest:**
    - `backend/tests/test_conversa_grafico.py`: a proximidade com condição, de onde a referência parte, a base e a referência
      com condições, a ordenação intocada, o número sem condição, o extremo sem o gestor, a troca do recorte, "pelo menos" e
      "igual ou superior a", e `painel_consulta` que não chega ao provedor;
    - `backend/tests/test_dialogo.py`: o reconhecimento, o caso do responsável de ponta a ponta com a leitura copiada do motor,
      as trocas do recorte, o empate, o estado fora do gráfico e a explicação do território;
    - `backend/tests/test_contexto_conversa.py`: o cartão com a referência mais próxima e os empates.
  - **Unidade:** `frontend/tests/areaDeAnalise.test.mjs` e `frontend/tests/conversaGrafico.test.mjs` (a consulta pedida, a
    inválida, sem seleção e o contexto); em `frontend/tests/painel.test.mjs`, o contexto do gráfico passa a esperar a chave
    `consulta` (mudança proposital, deste registro).
  - **Navegador:** `backend/tests/ui_conversa_grafico.py` (passo 7c). Desde a entrada seguinte, o passo confere o motivo no
    catálogo sintético, e o fluxo completo fica em `backend/tests/ui_area_de_analise.py`, com a base versionada.

### 2026-10-28 · Tipografia: campos dos ajustes alinhados e a gaveta Condições sem cortar o texto
- **Classificação (regra 1), pela leitura, antes de codar:** ajuste da mudança anterior (`ee9789d`), achado na conferência visual
  depois dela: com a letra maior, a gaveta Condições cortava o Indicador ("Densi…") e a Condição ("< menor qu…"), como já acontecia
  em parte antes, e os campos dos ajustes ficavam 4 px abaixo do seletor segmentado vizinho (36 contra 40 px), com os rótulos
  desalinhados. Mudança de comportamento (o que se vê na tela) prevista: decorre do pedido de estética do responsável (escopo) e não
  contraria a SPEC (compatibilidade). Nenhum texto, valor ou fluxo muda.
- **Antes:** na gaveta Condições, os três campos numa linha (o Indicador com o que sobrava, 76 px na gaveta de 312 px); nos ajustes,
  os campos com 36 px de altura mínima.
- **Agora:** o Indicador ocupa a linha toda, e a Condição e o Valor dividem a linha seguinte; os campos dos ajustes têm 40 px, a altura
  do seletor segmentado, e os rótulos ficam na mesma linha.
- **Permanece:** os campos, as opções, a validação, o pedido ao motor e a letra da escala tipográfica.
- **Motivo:** conferência visual da mudança de tipografia (28/10/2026).
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (seção "Tipografia"); `frontend/tests/tipografia.test.mjs` confere a
  altura dos campos dos ajustes e o arranjo dos campos da gaveta Condições.

### 2026-10-28 · Tipografia: a Inter embutida, a escala com piso, a marca em destaque e os balões do agente inteiros
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável (28/10/2026): "da Força de Trabalho na Saúde"
  muito miúdo, que pode aumentar "um pouquinho", continuar menor que "Agente Diagnóstico Territorial" e ganhar uma estética
  diferenciada ("parecendo uma simples digitação de máquina de escrever"); o mesmo para as letras pequenas em geral, em todas as
  camadas, inclusive a conversa, sem prejuízo ao motor nem às funcionalidades e sem latência nova. Itens (todos mudança de
  comportamento, o que se vê na tela, e previstos: decorrem do pedido, escopo, e não contrariam a SPEC nem divergência aprovada,
  compatibilidade): a fonte; a escala; a marca; a conversa; e, achados na auditoria independente de um agente especialista em
  interface, os balões do agente cortados e os textos pequenos abaixo de 4,5:1 no modo claro, que a legibilidade pedida inclui. A
  SPEC não fixa tipografia; a "ampliação experimental da tipografia operacional" de 18/10/2026 (`3575484`) saiu na reversão em bloco
  da tentativa de simplificação, não por decisão sobre a letra; a letra das mensagens da conversa (15/14 px, 26/10/2026) continua e
  passa a valer também nos balões do agente. Nenhum texto, valor, cálculo, fluxo ou contrato muda.
- **Antes:** as folhas pediam a fonte "Inter" sem carregá-la: cada aparelho mostrava a fonte do sistema (no Windows, a Segoe UI), e
  os pesos 650 e 750 viravam 600, 700 ou 900. Cerca de 150 declarações de tamanho de letra entre 9 e 12 px (sobretítulo do banner a
  10 px, "Privacidade da conversa" a 10 px, notas, legendas, rótulos de campos, aviso de serviço e cabeçalho da conversa a 11 e
  11,5 px; `text-xs` a 12 px). A marca: "Agente Diagnóstico Territorial" a 19 px e "da Força de Trabalho na Saúde" a 12 px, em cinza.
  Os balões do agente herdavam a classe da antiga "última resposta" (`latest-reply`): letra de 13 px (a da pessoa, 15 px), resposta
  longa cortada em 140 px (90 px no celular), com rolagem dentro do balão, e a hora numa coluna ao lado do texto. No claro, textos em
  turquesa a 4,3:1 no branco, cabeçalhos de tabela em #6b8494 (3,9:1), rodapé em slate-400 (2,4:1) e texto de exemplo dos campos a
  2,5:1.
- **Agora:** a Inter 4 variável (peso e tamanho óptico) vem embutida no app (`frontend/src/tipografia/`, subconjuntos latino e
  latino estendido, licença OFL), com `font-display: swap` e nenhuma requisição externa; sem a suavização que afina o texto no Mac.
  Escala por papéis, em pixels inteiros: legenda 12 px, apoio 13, corpo 14, leitura 15 (a frase-resumo); piso de 12 px, com 11,5 px só
  em rótulos em caixa alta e nos números dos eixos e da rampa do mapa; rótulos de campos em 13 px seminegrito; `text-xs` do Tailwind
  12 → 13 px. A marca: o nome em 20 px e "da Força de Trabalho na Saúde" em 14 px, seminegrito, no turquesa de texto da identidade,
  com o "da" mais leve, no tom de apoio (17 e 13 px no celular); o rosto do agente em 44 px. No desenho, rótulos das bolhas e títulos
  dos eixos em 12,5 px, com a largura estimada dos rótulos ajustada; nomes no mapa em 12 px na Inter, medidos de novo quando a fonte
  chega. Na conversa, os balões do agente mostram a resposta inteira, em 15 px, com a hora embaixo; sobem o cabeçalho da caixa
  (15 px), a linha de apoio (12 px), o aviso de serviço (13 px; 12 no celular), a hora (12 px), "Enter para enviar" e "Privacidade da
  conversa" (12 px) e o campo de mensagem (15 px; 16 no celular, sem zoom ao focar). No claro, os textos pequenos em turquesa usam o
  turquesa de texto (`text-teal-texto`), o cinza de apoio passa a #587080, o rodapé usa o tom de apoio e o texto de exemplo dos
  campos, esse cinza.
- **Permanece:** os textos, os valores, os cálculos do motor, os fluxos, as cores da identidade nas bordas e fundos, o modo escuro
  (variáveis e contraste), a letra das mensagens da conversa, a impressão clara, o celular sem rolagem horizontal e os contratos da
  API.
- **Motivo:** pedido do responsável (28/10/2026), com a preocupação de não perder desempenho: só CSS e um arquivo de fonte do próprio
  app, carregado uma vez.
- **Documentação e testes:** `README.md` (interface), `Docs/PAINEL_INTEGRADO_INTERFACE.md` (seção nova "Tipografia" e os testes) e
  `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (a tipografia da conversa e os balões). Testes novos:
  `frontend/tests/tipografia.test.mjs` (a fonte embutida e sem URL externa, o piso e os inteiros nas folhas e no Tailwind, a marca, a
  conversa, os balões, a largura estimada dos rótulos, a nova medida dos nomes do mapa e o contraste no claro dos textos pequenos) e,
  em `backend/tests/ui_pagina_unica.py`, a Inter carregada do próprio servidor, a marca e nenhuma letra à vista abaixo do piso
  (auxiliares `fonte_embutida_carregada` e `letras_miudas` em `ui_support.py`). Nenhum teste afrouxado.

### 2026-10-28 · Planilha enviada: os nomes dela em todos os lugares, com a concordância, e o grupo reconhecido na conversa
- **Classificação (regra 1), pela leitura, antes de codar:** pedido do responsável (28/10/2026): testar com dados fictícios,
  preenchendo o modelo de planilha, enviando-o e navegando como usuário, se onde a base do Brasil diz município, estado e
  Brasil a planilha mostra os nomes dela, "mantendo a organização natural semântica das frases". A navegação simulada
  (16 comunas inventadas em 4 condados, nenhum nome do Brasil) achou textos que não seguiam os nomes ou a concordância da
  planilha, um recurso da conversa que não funcionava numa planilha enviada pela página e textos próprios da base do Brasil.
  Todas as correções são mudanças previstas: decorrem do pedido (escopo) e não contrariam a SPEC nem divergência aprovada
  (compatibilidade): a SPEC não fixa esses textos, a CAP-REP-06 não exige uma coluna "UF" e o reconhecimento do grupo pelo
  nome já estava descrito em `Docs/CONVERSACAO_INCREMENTO_FN.md` ("mostre a província X"). Ficaram como estão, de propósito:
  os exemplos explicativos do painel "Colunas", a escolha "Usar dados do Brasil", as chaves do contrato da API no JSON dos
  parâmetros (agora explicadas por uma linha), os "três estados" da CAP-SUB-01, o "estado atual do gráfico" e o masculino
  genérico de "os dois" e "os três" dos itens.
- **Antes:** numa planilha de comunas (feminino), a ajuda das Condições dizia "os que não atendem"; a Escolha dos territórios,
  "Todos que atendem (N)" e "Só os que eu marcar"; a linha da base, "cada um ligado à sua referência mais próxima"; "Entenda
  esta análise" da Análise Espacial, "a referência mais próxima delea" e "todos os que atendem"; os títulos, "· Planilha ·"; o
  CSV tinha a coluna "UF", vazia; o método mostrava as chaves "municipios" e "estados" sem explicação. Na conversa, a
  orientação oferecia "voltar ao nível de condados", que a conversa recusa; "Mostre só o condado Costa Ondina" respondia
  "Não encontrei “Costa e Ondina” entre as comunas da base.", porque a página não mandava o papel `grupo_territorial` no
  mapeamento da conversa; as respostas verificadas diziam "Empatados", "Os demais", "Todos os comunas com valor", "todos os
  comunas da base", "os comunas de Alto Vésper" e "2 comunas escolhidas um a um"; no mapa, "cada ponto é um município, na coordenada da sede municipal"; sem gráfico, o exemplo "o nome de um estado ou de
  municípios"; nos exemplos, "o município de maior densidade", "desses municípios", "os municípios com densidade menor que 1"
  e, nas recusas de juízo, de classe nova e de escolha delegada e no "desfaz" sem mudança, "os municípios"/"os 5 municípios";
  a pergunta de volta de uma escolha pedia "a sigla do estado".
- **Agora:** a ajuda das Condições diz "Separa as comunas que atendem a todas as condições escolhidas, as que não atendem e as
  que não têm dado para avaliar."; a Escolha dos territórios, "Todas que atendem (N)" e "Só as que eu marcar"; a linha da
  base, "cada uma ligada"; "Entenda esta análise", "a referência mais próxima dela" e "a escolha de todas as que atendem ou só
  das marcadas"; o lugar de uma planilha inteira é "Toda a planilha" ("Tendência da densidade de médicos · Toda a planilha ·
  …"); o CSV tem a coluna do grupo com o nome dele ("Condado") e o valor da coluna-mãe (o motor já devolvia
  `grupo_territorial`), sem coluna quando a planilha não tem grupo; o método traz, antes dos parâmetros, "Os nomes das chaves
  abaixo são os do contrato da API, iguais em toda fonte: nesta planilha, “municipios” são as comunas, e “estados”, os
  condados.". Na conversa, a orientação diz "… ou mostrar as comunas de um condado."; a página manda `grupo_territorial` no
  mapeamento da conversa (`mapeamentoDaConversa`), e "mostre só o condado Costa Ondina" mostra as 4 comunas dele; as respostas
  usam os nomes e o gênero da planilha ("Empatadas", "As demais", "Todas as comunas com valor", "todas as comunas da base",
  "as comunas de Alto Vésper", "2 comunas escolhidas uma a uma"); no mapa, "cada ponto é uma comuna, na coordenada informada na planilha"; sem gráfico, "o nome de um
  condado ou de comunas, ou “todas as comunas”."; os exemplos, "a comuna de maior densidade", "dessas comunas", "as comunas
  com densidade menor que 1" e "as 5 comunas com maior densidade"; a pergunta de volta pede "o nome ou “o primeiro”, “o
  segundo”".
- **Permanece:** a base do Brasil (os mesmos textos, "UF" no CSV e a sede municipal no mapa); os cálculos, as contagens e as
  respostas do motor; o pré-exame (o grupo continua em `hierarchy_columns`, fora do mapeamento); o contrato da API; os dados e
  a SPEC.
- **Motivo:** pedido do responsável (28/10/2026): numa planilha de outro lugar, município, estado e Brasil são nomes da
  organização brasileira e devem dar lugar aos nomes da planilha, com o mesmo sentido das frases.
- **Documentação e testes:** `README.md` (os nomes da planilha em todos os lugares, o CSV e o job `ui-block1`),
  `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a Escolha dos territórios, a linha da base, o título, a exportação, a seção nova "Os
  nomes de uma planilha" e o roteiro novo) e `Docs/CONVERSACAO_INCREMENTO_FN.md` (o grupo no mapeamento da conversa, a
  orientação e as respostas). Testes novos: `backend/tests/test_rotulos_da_planilha.py` (uma planilha fictícia de comunas e
  condados no motor: os extremos, a seleção e o mapa, os exemplos sem gráfico e com ele, as recusas e a pergunta de volta, com
  comunas, distritos e a base do Brasil) e o roteiro de navegador `backend/tests/ui_planilha_ficticia.py`, registrado na suíte
  `bloco1` (baixa o modelo pela tela, preenche-o com 16 comunas inventadas, envia e percorre a página, conferindo que nada à
  vista traz município, UF, IBGE, Brasil ou as concordâncias de antes). No frontend, testes novos em
  `areaDeAnalise.test.mjs` (a nota das chaves no método, "dela" e "todas as que atendem", "cada uma ligada", a coluna
  "Condado" no CSV e nenhuma coluna sem grupo), em `conversaGrafico.test.mjs` (a orientação de uma planilha) e em
  `paginaUnica.test.mjs` (`mapeamentoDaConversa`). Alterados por mudança intencional de texto, nenhum afrouxado:
  `painel.test.mjs` ("Planilha" passou a "Toda a planilha") e `conversaGrafico.test.mjs` (a orientação de uma planilha de
  distritos: "… ou mostrar os distritos de uma província.").

### 2026-10-27 · Escolha dos territórios: a referência diz de quem é a mais próxima, e a Referência mostra candidatos e usadas
- **Classificação (regra 1), pela leitura, antes de codar:** relato do responsável na navegação (27/10/2026): base "municípios
  da Bahia com densidade abaixo de 0,5 e população acima de 10 mil" (só PILAO ARCADO (BA)) e referência "densidade acima de 1,5"
  na Bahia. A frase "o mais próximo da Bahia com densidade acima de 1,5" deixou a dúvida "é o mais próximo da Bahia ou do
  município base?", e a aba Referência dizia "175 municípios" quando só um (ITAGUACU DA BAHIA (BA), a 112,20 km) é a
  referência. Duas mudanças de texto, previstas: decorrem do relato (escopo) e não contrariam a SPEC (compatibilidade): a SPEC
  não fixa a frase (o exemplo "o mais próximo do Acre com densidade acima de 2" veio do comando do próprio responsável) e
  distingue o conjunto de referência (CAP-REF-01) da referência mais próxima de cada unidade-alvo (CAP-ESP-02), que a tela
  passa a mostrar separados. O motor já calculava certo (um só membro usado); nenhum cálculo muda. Terceiro ponto do relato, a
  bolha de PILAO ARCADO esmaecida: a leitura do código não achou regra que esmaeça a única bolha da base sem Condições
  ("não atende"), Ordenação ("demais") ou, no mapa, a régua ou os filtros visuais; fica em consulta ao responsável, sem
  mudança neste commit.
- **Antes:** na referência, "o mais próximo do Acre com densidade acima de 2" (território fixo), "o mais próximo com densidade
  acima de 1,5, na mesma UF", "o mais próximo, na mesma região", "o mais próximo, em qualquer estado" (numa planilha, "em toda
  a planilha" e "na mesma {grupo}") e, com marcados, "o mais próximo entre MANAUS (AM) e BELEM (PA)" ou "MANAUS (AM), na mesma
  UF". Na aba Referência, o status "175 municípios" e a prévia "175 municípios podem ser referência: …".
- **Agora:** a referência diz de quem é a mais próxima e entre quais: "o mais próximo de cada um, entre os municípios da Bahia
  com densidade acima de 1,5"; "… entre os municípios de todo o país" (numa planilha, "de toda a planilha"); conforme a base,
  "… entre os municípios do mesmo estado …" ou "da mesma região" (numa planilha, "da mesma {grupo}"); com marcados, "o mais
  próximo de cada um, entre MANAUS (AM) e BELEM (PA)" (conforme a base, com ", no mesmo estado" ou ", na mesma região") e, com
  um só, "MANAUS (AM)" ou "MANAUS (AM), para os municípios do mesmo estado". Na aba Referência, o conjunto é dito como
  candidatos: o status "175 candidatos" e a prévia "175 candidatos a referência: …"; embaixo da prévia, a linha
  `territorios-referencia-usadas` diz a regra antes do cálculo ("Para cada município da base, só o candidato mais próximo fica
  como referência.") e, com o resultado em dia, quais o motor usou (`referencia.membros`): "Ficou como referência 1 dos 175
  candidatos: ITAGUACU DA BAHIA (BA), o mais próximo de PILAO ARCADO (BA)." ou, no exemplo do comando, "Ficaram como
  referência 2 dos 3 candidatos: CRUZEIRO DO SUL (AC) e RIO BRANCO (AC), cada um o mais próximo de algum município da base."
  (sem candidatos, "Sem candidatos, nenhum município da base tem referência."). A frase nova aparece também no resumo dos ajustes
  (`analise-referencia-resumo`).
- **Permanece:** o cálculo (a referência mais próxima de cada município da base, nunca ele mesmo, com os empates), as
  contagens do motor em cada etapa ("22 municípios", "3 municípios restam"), a base na frase, o resultado, a linha da base e da
  referência acima do desenho, as notas do motor nos Detalhes, os dados e a SPEC.
- **Motivo:** relato do responsável (27/10/2026): a frase e a contagem da Referência levavam a ler o conjunto de candidatos
  como a referência.
- **Documentação e testes:** `README.md` (referência geográfica mais próxima) e `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a frase,
  o status das abas, a prévia, candidatos e referências usadas). Testes alterados por mudança intencional de texto (nenhum
  afrouxado): no frontend, o teste "escolha dos territórios" (as frases novas, o caso da Bahia, os marcados conforme a base,
  `quantosCandidatos` e `textoDasReferenciasUsadas` em todos os casos); no navegador, `ui_area_de_analise.py` (as frases, o
  status e a prévia da Referência como candidatos, a regra antes do cálculo, as referências usadas depois dele e "Sem
  candidatos" na referência vazia) e `ui_mapa.py` (as frases conforme a base e de todo o país).

### 2026-10-27 · Análise Espacial: sai o filtro de distância da Escolha dos territórios
- **Classificação (regra 1), pela leitura, antes de codar:** remoção de função pedida pelo responsável (27/10/2026: a distância
  maior ou menor "a gente vai acabar vendo no próprio gráfico", no eixo X). Mudança prevista: decorre do pedido (escopo) e não
  contraria a SPEC (compatibilidade). A SPEC não exige o filtro na janela; a distância até a referência mais próxima continua
  calculada para cada município da base (CAP-ESP-02), à vista no eixo X, e filtrável pelas Condições (CAP-SUB-01, `distancia_km`),
  pela Ordenação e pelas faixas de distância (CAP-ESP-03). A decisão "seguir a SPEC" de 27/10/2026, sobre o município sem
  referência no recorte com o filtro (fora da base, listado), perde o objeto; vale a regra sem filtro: ele entra com a distância
  não avaliável e o motivo.
- **Antes** (desde `63d492c`): a aba Base tinha "+ Distância" ("Distância até a referência mais próxima", "acima de" ou "até", em
  km, com o aviso "depende da Referência"); com a referência incompleta, a base ficava pendente ("complete a referência para usar
  o filtro de distância"); a frase dizia "a mais de N km da referência" ou "a até N km da referência". O motor aceitava
  `indicador: "distancia"` na base, cortava a base pela distância nas contagens da janela (`/api/painel/territorios`, onde o
  referencial que faltava virava pendência da base) e no cálculo, e listava em `referencia.sem_referencia` quem ficava de fora
  porque a distância não era avaliável (na tela, o aviso `analise-sem-referencia-no-recorte`; nas notas, "N municípios ficaram
  fora da base porque o filtro de distância não é avaliável …"); as contagens da base traziam `sem_referencia`.
- **Agora:** a aba Base tem os mesmos filtros da Referência (densidade, população e quantidade), e a frase da base não fala de
  distância; cada lado depende só das próprias etapas. O motor recusa `indicador: "distancia"` com "O filtro de distância saiu da
  Escolha dos territórios: a distância até a referência mais próxima de cada município da base aparece no eixo X do resultado;
  para filtrar por ela, use as Condições."; as contagens da janela não medem distância (sem `sem_referencia` e sem a pendência do
  referencial, que continua pedido no cálculo); a resposta não traz `sem_referencia`; o aviso e a nota de quem ficava fora da
  base saíram. O município sem referência no próprio recorte continua na base, com a distância não avaliável e o motivo ("Sem
  referência no recorte: …"), fora do gráfico e no mapa. "Entenda esta análise" não cita mais o filtro.
- **Permanece:** a distância de cada município da base até a referência mais próxima (geodésica, nunca ele mesmo, com os empates),
  o eixo X, a dica, a tabela, o CSV, o mapa e as ligações; as Condições com a distância (no exemplo do comando, com a base
  versionada: dos 40 municípios do Norte com densidade abaixo de 0,5, os 38 a mais de 300 km da referência do Acre atendem a
  "distância à referência mais próxima > 300 km"); a Ordenação e as faixas de distância; o resto da janela; os dados; a SPEC.
- **Motivo:** pedido do responsável (27/10/2026): a distância maior ou menor aparece no próprio gráfico, no eixo X, e o filtro
  na janela não tinha por que existir.
- **Documentação e testes:** `README.md` (referência geográfica mais próxima), `Docs/PAINEL_INTEGRADO_INTERFACE.md` (o seletor,
  a frase, o que a janela não tem, o município sem referência no recorte, o pedido e os testes) e `Docs/PAINEL_INTEGRADO.md`
  (os filtros, as pendências, a seleção, a distância, a resposta e a rota 4). Testes alterados por mudança intencional (o
  comportamento mudou de propósito; nenhum foi afrouxado): em `test_painel_pagina.py`, as conferências do filtro de distância
  deram lugar à recusa com a mensagem nova (na validação, na rota das contagens e no teste da referência conforme a base), às
  Condições com `distancia_km` sobre a consulta (os três estados: quem não tem distância fica `NAO_AVALIAVEL`) e às contagens sem
  `sem_referencia`; `test_consulta_reference_follows_the_base_and_the_distance_filter_never_hides_a_municipality` passou a se
  chamar `test_consulta_reference_follows_the_base_and_never_hides_a_municipality` (a mesma cobertura da referência conforme a
  base, com as Condições no lugar do filtro); o teste do exemplo do comando com a base versionada confere, sem o filtro, que os
  de mais de 300 km aparecem pela distância do resultado e pelas Condições; o da planilha confere que as contagens não dependem
  do referencial. No frontend, o teste "escolha dos territórios" (o exemplo sem o filtro, a distância recusada nos dois lados,
  os filtros só de densidade, população e quantidade, as respostas sem `semReferencia`). No navegador, o passo 9 de
  `ui_area_de_analise.py` (sem o botão "+ Distância"; a referência incompleta sem prender a base; a referência vazia com todos
  os da base sem distância e o aviso `analise-ref-sem-resultado`).

### 2026-10-27 · Conversa: o pedido guardado antes dos dados sai com a revisão de contexto da fonte nova
- **Classificação (regra 1):** correção de um defeito achado pelo CI (execução 409, roteiro `ui_conversa_grafico.py` nas suítes
  `conversa` e `gemini-simulado`). Mudança prevista: o que o sistema deve fazer continua o documentado em 26/10/2026 (o pedido
  feito antes dos dados segue sozinho quando a base fica pronta; AT-64, pedido preservado sem repetição); a correção faz a tela
  cumpri-lo sempre.
- **Antes:** a revisão de contexto da sessão mudava num efeito da página, que o React roda depois dos efeitos da conversa e da
  área. O pedido guardado, retomado no mesmo ciclo em que a fonte ficava pronta, saía com a revisão antiga, e a nova revisão
  chegava antes ao servidor: a conversa respondia "A seleção mudou. Envie o pedido no contexto atual." em vez de seguir com o
  pedido (dependia da ordem de chegada dos dois pedidos; em 26/10/2026 passou no CI, em 27/10/2026 falhou nas duas suítes).
- **Agora:** a revisão muda no momento em que a fonte é aplicada (`ativar`, em `App.tsx`), antes de a página desenhar a nova
  fonte: o pedido guardado e os primeiros pedidos com a fonte já saem com a revisão nova, e as respostas em trânsito da fonte
  anterior continuam descartadas.
- **Permanece:** a regra da revisão (uma por fonte em uso), o descarte das respostas tardias, os textos da conversa, o
  lembrete da base e a sessão temporária.
- **Motivo:** o CI da execução 409 (passo 3 de `ui_conversa_grafico.py`: "Com os dados prontos, sigo com o seu pedido." não
  aparecia).
- **Documentação e testes:** a regra documentada não mudou (`README.md`, ajustes da conversa de 26/10/2026); o roteiro
  `ui_conversa_grafico.py` (passo 3), sem alteração, confere a retomada nas duas suítes.

### 2026-10-27 · Análise Espacial: Escolha dos territórios (base e referência irmãs, seletor em três etapas, contagens do motor) no lugar do Território de referência e dos territórios base
- **Classificação (regra 1), pela leitura, antes de codar:** os itens decorrem do comando do responsável "Seleção de
  Territórios" (27/10/2026).
  - **Janela, frase-resumo, abas e rodapé (mudança 1):** mudança prevista. A referência continua definida pelo usuário, por
    lista ou por critério (CAP-REF-01), e a distância continua a geodésica até a referência mais próxima do conjunto completo
    (CAP-ESP-01 e CAP-ESP-02), com a nota TPL-11; a SPEC não fixa a forma da janela.
  - **Seletor em três etapas com contagens do motor (mudança 2):** mudança prevista. Partir de é o recorte do universo
    (CAP-UNI-01); os filtros são condições atômicas combinadas por E, em três estados (CAP-SUB-01); toda contagem vem do motor
    (RQ-REP-09); a escolha pelos marcados é a lista de CAP-REF-01.
  - **"Conforme a base" só na referência, sem ranking, sem OU/NÃO, só a geodésica (mudança 3):** mudança prevista (a regra
    "no mesmo estado de cada município" de 24/10/2026 continua, com o rótulo novo).
  - **Duas dúvidas levadas ao responsável antes de implementar:** (1) o comando dizia que o município sem referência no
    próprio recorte "atende a 'acima de' e não atende a 'até'" no filtro de distância, o que contraria CAP-ESP-02 e CAP-SUB-01
    (conjunto de referências vazio é `NAO_AVALIAVEL`, e o não avaliável nunca vira "atende" nem "não atende"). Decisão:
    **seguir a SPEC**: com o filtro de distância, o município fica fora da base (o filtro não é avaliável para ele) e aparece
    no resultado, pelo nome, como "sem referência no recorte", com o motivo; sem o filtro, entra com a distância não
    avaliável. A SPEC não mudou. (2) A distância vai sempre até a referência mais próxima, e o "mais distante" de 24/10/2026
    não cabia na janela. Decisão: **tirar o "mais distante"** da janela e do contrato da página (remoção registrada aqui).
  - **Consequências classificadas junto:** a escolha dos territórios base um a um (só estado visual, 25/10/2026) dá lugar à
    etapa Escolher da base, que o motor calcula; o esmaecimento das bolhas fora deles (26/10/2026) sai com eles; a referência
    pelo nome vinda da conversa vira os marcados da Referência; o critério da conversa vira o filtro da Referência (decisão 4
    de 25/10/2026, mantida). Todas previstas: decorrem do comando e não contrariam a SPEC nem as decisões aprovadas.
- **Antes:**
  - **Tela:** o painel "Território de referência" (`GavetaReferencia`): a relação (mais próximo ou mais distante), a
    delimitação ("No mesmo estado de cada município", estados ou regiões escolhidos, Brasil inteiro), uma condição (um
    atributo, "Maior que" ou "Menor que" e o valor de corte), o que faltava escolher, a prévia em palavras e "Aplicar o
    território de referência"; no início do painel, os **Territórios base** ("Todos os selecionados" ou alguns, cumulativos,
    só estado visual), com o anel "· território base" e, com alguns escolhidos, as demais bolhas esmaecidas. A base era
    sempre a Seleção de Territórios; sem territórios selecionados, a análise espacial esperava a seleção.
  - **Motor:** `referencia` com `{relacao, delimitacao, condicao}` (resposta `tipo: "elegiveis"`): os elegíveis eram as
    unidades da base que atendiam à condição; para cada município, o mais próximo ou o mais distante deles.
  - **Conversa:** o critério ("use como referência o município de maior densidade") abria o painel com o atributo e "Maior
    que"/"Menor que" ("Abri o Território de referência com a condição Densidade “Maior que”: escolha a relação …"); a
    referência pelo nome era a referência por membros (o membro entrava no gráfico, com distância zero e a mira).
  - **Textos:** título "Densidade de médicos e distância até o território de referência · …"; CSV com "Distância até o
    território de referência (km)"; frase-resumo "Distância em linha reta até o território de referência de cada município
    (o mais próximo entre os municípios …)"; "Abri a análise espacial: defina o Território de referência (a relação, a
    delimitação e a condição) ou diga o nome dele, …".
- **Agora:**
  - **Janela "Escolha dos territórios"** (`EscolhaDosTerritorios.tsx`; o botão dos ajustes tem o mesmo nome e, ao lado, a
    frase da consulta calculada ou "nenhuma ainda"): abre sozinha ao entrar na análise sem consulta calculada; embaixo do
    título, o contexto ("Categoria profissional: Médicos · Competência: junho de 2024"); a frase-resumo fixa "{Base} →
    referência: {Referência}", montada por modelo (cada trecho abre a aba dele; o incompleto vira "base incompleta" ou
    "referência incompleta", destacado); as abas "1 Base" e "2 Referência", com o status curto (a contagem do motor ou
    "incompleta"), só a ativa à vista, sem aba Distância; o rodapé com "Calcular" e a linha de estado ("A consulta mudou.
    Calcule para atualizar.", o motivo da pendência com "Calcular" desligado ou "Resultado em dia com a consulta."). Na aba
    Referência, "Distância em linha reta (geodésica) até a referência mais próxima de cada município da base.", a nota TPL-11
    e as faixas de distância.
  - **Seletor igual nos dois lados:** Partir de (Todo o país; uma ou mais regiões; um ou mais estados, com botões; Seleção
    prévia, com a quantidade e os nomes; só na referência, "Conforme a base": "Mesma UF de cada município da base" e "Mesma
    região de cada município da base", com a explicação); Filtrar por (opcional, E: "+ Densidade", "+ População", "+
    Quantidade" e, só na base, "+ Distância", "Distância até a referência mais próxima", "acima de" ou "até", em km, com
    "depende da Referência"; operadores "abaixo de", "até", "acima de" e "a partir de"; faixas repetindo o indicador; o texto
    "Densidade é profissionais por 1.000 habitantes. Os filtros valem juntos (E); OU e NÃO ficam em Critérios combinados.");
    Escolher ("Todos que atendem (N)" ou "Só os que eu marcar", com a busca pelo nome e a lista só de quem passou pelas etapas
    1 e 2, com o estado e a densidade; os marcados viram botões removíveis); a contagem do motor depois de cada etapa e a
    prévia ("N municípios entram na base" ou "N municípios podem ser referência", com os primeiros nomes). As pendências usam
    os textos do comando: "escolha ao menos uma região", "escolha ao menos um estado", "preencha o valor do filtro", "marque
    ao menos um município", "complete a referência para usar o filtro de distância".
  - **Motor:** `options.consulta` (`{base, referencia, distancia}`, um objeto serializável, a fonte de verdade da janela e do
    estado salvo) no lugar de `referencia` na página; a base pode partir do país, de regiões ou de estados, sem depender da
    Seleção de Territórios (que vai em `base`, como a seleção prévia). Os itens são só os municípios da base; cada um com a
    distância até a referência mais próxima, nunca ele mesmo, com os empates (`referencia_do_item`); `referencia` com
    `tipo: "consulta"` (a consulta normalizada, os textos, as contagens, `sem_referencia`, os `membros` usados e a origem).
    Com "Conforme a base", só contam as referências do estado (ou da região) de cada município. Sem referência no recorte: o
    motivo "Sem referência no recorte: nenhum outro município da referência no mesmo estado (Roraima) em junho de 2024
    (DEPENDENCIA_NAO_AVALIAVEL, CONJUNTO_REFERENCIAS_VAZIO)"; com o filtro de distância, fora da base e listado (na tela,
    `analise-sem-referencia-no-recorte`, pelo nome). Rota nova `POST /api/painel/territorios`: as contagens de cada etapa, as
    pendências, as prévias, os marcados e a lista para marcar, sem iniciar a análise. Validações com mensagem ("Consulta
    inválida: …", "A base não tem as opções relativas …", "A referência não tem o filtro de distância …", "Base incompleta:
    …", "Com a Escolha dos territórios, a referência vem da consulta: …"); o pedido antigo por elegibilidade recebe 422 "O
    território de referência por elegibilidade foi substituído pela Escolha dos territórios: …". O **"mais distante" saiu**.
  - **Conversa:** o critério abre a janela na aba Referência com o filtro do atributo e "acima de" ou "abaixo de", sem valor
    ("Abri a Escolha dos territórios com o filtro Densidade “acima de” na Referência: preencha o valor e calcule, …"); a
    referência pelo nome vira os marcados da Referência, a partir do país (a referência não é mais item do gráfico; um
    município da base que também é marcado na Referência fica com o mais próximo entre os demais, nunca ele mesmo); "Abri a
    análise espacial: faça a Escolha dos territórios (a base e a referência) ou diga o nome da referência, …". A explicação
    sem referência diz "Faça a Escolha dos territórios na Análise Espacial …"; a descrição da plataforma no contexto da
    conversa fala da distância de cada município da base até a referência mais próxima.
  - **Textos e desenho:** título "Densidade de médicos e distância até a referência mais próxima · {lugar da base} · …"; CSV
    com "Distância até a referência mais próxima (km)" e "Referência mais próxima"; frase-resumo "Distância em linha reta até
    a referência mais próxima de cada município (o mais próximo entre os municípios {referência em palavras}): …" e, com a
    base vazia, "nenhum município na base."; acima do desenho, "Base: 15 · cada um ligado à sua referência mais próxima por
    linha tracejada: …" ou "Base: BOA VISTA (RR) · referência mais próxima: …, a … km em linha reta."; legendas "círculo claro
    com mira: referência fora da base, no início do eixo (0 km)", "mira: referência mais próxima". "Calcular" é um passo do
    Desfazer ("Calcular a escolha dos territórios") e tira a comparação de antes. O estado salvo de antes vira a consulta
    equivalente (a referência por elegibilidade, a por membros e os territórios base como marcados da base); com o "mais
    distante", fica sem consulta. Destaque da análise: só a comparação esmaece as demais bolhas.
- **Permanece:** as geodésicas de Karney no elipsoide do referencial (`extreme_exact`, empates exatos); o próprio município
  nunca é a sua referência (24/10/2026); a referência do recorte sem coordenada válida deixa a distância não avaliável, sem
  trocar pela mais próxima entre as demais; nenhuma distância vira zero; as faixas de distância (CAP-ESP-03), as Condições e a
  Ordenação pela distância; a referência como bolha de contexto no 0 km, as linhas tracejadas (até 30) e a referência no
  quadro do mapa, com o nome; a rota 2 (`/api/painel/referencias`) e a referência por membros no contrato da API; a análise
  espacial de `/api/analyze`; os dados versionados; nada da base vai ao provedor de IA; a SPEC.
- **Motivo:** comando do responsável "Seleção de Territórios" (27/10/2026): a base aceitava só a escolha por nome, e a
  referência, só por delimitação e condição; base e referência passam a ser escolhidas do mesmo jeito. Decisões do responsável
  na consulta de 27/10/2026: seguir a SPEC para o município sem referência no recorte e tirar o "mais distante".
- **Documentação e testes:** `README.md` (referência geográfica mais próxima, destaque, mapa), `Docs/PAINEL_INTEGRADO_INTERFACE.md`
  (a análise espacial reescrita, a seção da Seleção de Territórios com o nome dela, os ajustes, o Desfazer, o mapa, o destaque,
  o título, o pedido e os testes), `Docs/PAINEL_INTEGRADO.md` (seção "Escolha dos territórios" no lugar da referência por
  elegibilidade, a rota 4, as chaves e a resposta), `Docs/MAPA_DA_PAGINA_UNICA.md` (mira, ligações, anéis, nomes, testes),
  `Docs/CONVERSACAO_INCREMENTO_FN.md` e `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (a referência pela conversa). Testes
  novos: em `test_painel_pagina.py`, `test_consulta_steps_start_from_filters_and_choice_as_in_the_command`,
  `test_consulta_reference_follows_the_base_and_the_distance_filter_never_hides_a_municipality`,
  `test_consulta_is_validated_and_incomplete_parts_block_the_calculation`,
  `test_territories_route_counts_each_step_for_the_window_without_starting_the_analysis` e, com a base versionada,
  `test_real_consulta_of_the_command_north_far_from_acre`. Testes substituídos, com a cobertura transferida:
  `test_eligible_reference_filters_first_then_takes_the_nearest_without_the_territory_itself` →
  `test_consulta_selects_the_base_and_measures_the_nearest_reference_without_the_territory_itself`;
  `test_eligible_reference_takes_the_farthest_and_follows_the_delimitation` → o recorte em
  `test_consulta_reference_follows_the_base_…` e em `test_consulta_steps_…` (o "mais distante" saiu do produto, e com ele a
  conferência dele; a recusa do pedido antigo, também com `mais_distante`, fica em `test_consulta_is_validated_…`);
  `test_eligible_reference_without_eligibles_or_with_an_eligible_without_coordinates` → `test_consulta_reference_follows_the_base_…`
  (sem referência no recorte e a referência sem coordenada válida); `test_eligible_reference_is_validated_and_has_no_default` →
  `test_consulta_is_validated_…`; `test_uploaded_eligible_reference_uses_the_spreadsheet_levels` →
  `test_uploaded_consulta_uses_the_spreadsheet_levels`; `test_real_eligible_reference_matches_every_geodesic_…` →
  `test_real_consulta_matches_every_geodesic_…`. Nos testes do frontend, "território de referência" →
  "escolha dos territórios (27/10/2026)" (a consulta inicial, a leitura sem perda, as pendências, a frase por modelo, o pedido
  e a migração), "territórios base" → "base e referência" (os pares e os textos novos) e o destaque só da comparação.
  Alterados por mudança intencional (o comportamento mudou de propósito; nenhum teste foi afrouxado): os textos da conversa
  em `test_conversa_grafico.py`; nos roteiros de navegador, o passo 9 de `ui_area_de_analise.py` (a janela nova, com as
  contagens conferidas com o motor), os passos 11, 11b e 11c de `ui_mapa.py` (a janela nova; só BOA VISTA na base pela etapa
  Escolher, agora um novo cálculo, e o Desfazer sem recalcular, no lugar da escolha visual sem pedido) e o passo 7b de
  `ui_conversa_grafico.py` (o filtro da Referência no lugar do painel antigo).

### 2026-10-26 · Conversa: lembrete da base sem esperar o provedor, comparação indireta pelos extremos, exemplos sem lugares, histórico legível com o novo visual, destaque da comparação no gráfico e menos latência
- **Classificação (regra 1), pela leitura, antes de codar:** todos os itens decorrem do pedido do responsável de 26/10/2026
  (ajustes depois da navegação com o Gemini) e passaram nos dois testes.
  - **Lembrete da base:** mudança prevista. A SPEC pede o pedido preservado sem repetição pela pessoa (AT-64): ele fica
    guardado e segue quando a base fica pronta; nada na SPEC exige interpretar pelo provedor um pedido de análise feito antes
    dos dados. O lembrete é da página única (campo `lembrar_base`); sem o campo, a rota responde como antes.
  - **Comparação indireta:** mudança prevista. A comparação continua CAP-CMP-01 (2 ou 3 itens, maior, menor e diferença do
    motor); quem entra vem das ordens do motor, com os empates (CAP-SUB-02, DA-18), a pedido explícito da pessoa e dito na
    resposta, com os valores. A regra de CAP-REF-01 (nada escolhido em silêncio pela posição na ordem) é da referência, que
    continua por critério, com a relação, a delimitação e o corte escolhidos pela pessoa.
  - **Exemplos sem lugares, histórico e visual, prazos da tela:** mudanças previstas (textos e apresentação; nenhuma regra
    da SPEC fixa esses textos; o histórico continua sem armazenamento persistente).
  - **Destaque da comparação:** mudança prevista. É estado visual (RQ-REP-06); a decisão de 25/10/2026 (marcar não esmaece)
    continua para a marcação sozinha; o esmaecimento passa a valer só para a análise em foco (comparação em exibição ou
    territórios base escolhidos), como o responsável pediu.
  - **Orçamento de 20 s:** mudança prevista. RQ-SIN-05 admite até 2 regenerações; menos chamadas, com a resposta verificada
    (e TPL-08 quando um texto foi recusado), continuam dentro da regra; o prazo de 75 s por chamada (21/10/2026) não mudou.
  - **Ganho de desempenho** (casas decimais, triagem, proteção, contexto e competências guardados): sem mudança de
    comportamento, com equivalência conferida.
- **Antes:**
  - **Começo sem base:** "Quero analisar a densidade" ou "compare os municípios do Pará" iam ao intérprete com o provedor,
    seguido da redação, cada chamada com até 75 s e até 3 tentativas de cada; a caixa podia ficar em "Interpretando o pedido…"
    por minutos. Quando a base ficava pronta, o pedido guardado ia só ao intérprete local; sem resposta local, se perdia.
  - **Comparação indireta:** "comparar os municípios de maior e menor densidade" e "qual a diferença entre o de maior e o de
    menor?" pediam os nomes ("Diga quais, por exemplo “compare Manaus e Tefé”"); "compare os mais populosos" também.
  - **Exemplos:** a orientação da caixa trazia exemplos fixos com lugares ("mostre o Pará", "use Belém como referência",
    "compare Manaus e Tefé"), e as respostas do gestor e da gramática citavam Manaus, Tefé, Belém, Anápolis e o Pará.
  - **Histórico e visual:** letra de 13 px, a resposta do agente sem balão, um parágrafo corrido; a chegada de uma resposta
    longa levava a rolagem ao fim, e a pergunta da pessoa sumia acima da área visível; caixa de até 400 px e 74% da altura.
  - **Gráfico:** com uma comparação em exibição ou territórios base escolhidos, todas as bolhas ficavam com a cor inteira; o
    painel Comparar ainda dizia "os demais esmaecem" ao marcar.
  - **Tempo:** a parte local de uma pergunta levava 130–800 ms (com 144 municípios, até 800 ms).
- **Agora:**
  - **Começo sem base:** o pedido de análise antes da escolha dos dados recebe na hora, sem o provedor, "Para fazer essa
    análise, primeiro escolha os dados: use os dados do Brasil ou envie os seus, em CSV ou Excel. Assim que a base estiver
    pronta, sigo com o seu pedido." (`aguarda_base`), e os dois botões da escolha ficam em destaque. Perguntas de conceito,
    agradecimentos e conversa seguem como antes. Com a base pronta, o pedido guardado segue pelo caminho completo, com "Com os
    dados prontos, sigo com o seu pedido.".
  - **Comparação indireta** (`dialogo.py`, ato `compara_extremos`; `painel.conversation_top`): o maior e o menor, os
    extremos, os dois ou três maiores ou menores, pelas ordens do motor sobre o gráfico em exibição, com os empates; com um
    estado citado fora do gráfico, primeiro os municípios dele e a continuação (`continuar`), que a tela envia sozinha quando
    o motor calcula; na pergunta da diferença, a leitura da diferença do motor depois do cálculo; no plural sem quantidade,
    "Quer comparar os dois ou os três …?", com as alternativas em botões.
  - **Exemplos:** três exemplos do que a análise aberta faz, sem lugares, com o indicador em uso, alternados conforme a
    conversa avança (`exemplosDaAnalise`); as respostas dão exemplos pela função ("compare o de maior e o de menor
    densidade", "use como referência o município de maior densidade", "a mais de 150 km").
  - **Histórico e visual:** letra de 15 px (14 px no celular), balões com contorno e sombra, a hora em cada mensagem,
    parágrafos separados, o rótulo do começo em negrito e os exemplos em destaque, sem mudar o texto; numa resposta longa, a
    pergunta curta fica no alto e o começo da resposta abaixo; caixa de até 440 px e 84% da altura (800 px); orientação
    compacta depois da primeira mensagem; barra de rolagem visível.
  - **Gráfico:** com uma comparação em exibição, só os comparados ficam inteiros no gráfico de bolhas, e as demais bolhas
    esmaecem a 25% (no modo leve, a camada a 30%); com territórios base escolhidos um a um, as bases e as referências delas.
    O texto do painel Comparar diz isso.
  - **Tempo:** a parte local de uma pergunta leva 27–63 ms (287 ms numa comparação por nomes, com o gráfico novo); nenhuma
    chamada nova ao provedor começa depois de 20 s do pedido; a tela avisa aos 12 s e aos 45 s e interrompe a espera aos 100 s
    ("A resposta demorou mais que o esperado").
- **Permanece:** cálculos, métodos e resultados do motor; a gramática local e o reconhecimento dos demais atos (as mensagens
  dos casos versionados, em 330 combinações de mensagem e contexto, com o mesmo ato de antes); a referência por critério
  (CAP-REF-01); marcar sem esmaecer; o mapa; o modelo
  `gemini-3.5-flash-lite` e o prazo de 75 s por chamada; nenhum arquivo, registro, identificador ou nome de campo ao
  provedor; o histórico sem armazenamento persistente (quando a sessão termina, pela Nova sessão, pela expiração ou com o
  servidor reiniciado, a página recomeça limpa, como antes); os dados versionados.
- **Motivo:** pedido do responsável de 26/10/2026, depois da navegação com o Gemini: o começo sem base lento ("rodando
  estático"); a comparação de "maior e menor densidade" que ordenava ou pedia os nomes; exemplos com municípios reais que
  confundem; a conversa que não ficava à vista como num aplicativo de mensagens; letra miúda e sem contornos; as bolhas da
  comparação misturadas às demais; e a latência maior depois das últimas mudanças.
- **Documentação e testes:** `README.md` (ajustes da conversa, começo sem base, orçamento de tempo),
  `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (histórico, visual, estados, prazos, orientações, começo sem base, comparação
  indireta), `Docs/DIALOGO_GOVERNADO.md` (orçamento do pedido, comparação pelos extremos), `Docs/PAINEL_INTEGRADO_INTERFACE.md`
  (destaque da análise, texto do Comparar) e `Docs/OTIMIZACAO_LATENCIA.md` (seção 4.10). Testes novos: em `test_dialogo.py`,
  a comparação pelos extremos (reconhecimento, ordens do motor, empates, estado fora do gráfico com a continuação, diferença,
  plural com alternativas e exemplos sem lugares); `test_conversa_tempo.py` (orçamento de 20 s na interpretação e na
  redação, lembrete sem base sem o provedor, conceito sem lembrete e a rota sem o campo); em `test_painel_resumo.py`, a
  equivalência de `places_for` com a comparação par a par e `conversation_top` com empates; nos testes do frontend, a hora,
  os blocos de leitura, a rolagem, o aviso de demora, os exemplos e o destaque da análise; `conversa_simulada.py` ganhou
  `continua` (a continuação enviada pela tela); `ui_conversa_grafico.py` (lembrete e botões em destaque com e sem o
  provedor, a hora no balão, o pedido guardado seguindo nos dois modos e a comparação pelos extremos com o esmaecimento),
  `ui_area_de_analise.py` (Comparar esmaece as demais) e `ui_mapa.py` (base escolhida esmaece as demais). Testes alterados
  por mudança intencional (o comportamento mudou de propósito; nenhum teste foi afrouxado): os textos esperados das
  orientações com lugares (`test_conversa_grafico.py`, `conversaGrafico.test.mjs`, a orientação da Seleção em
  `ui_conversa_grafico.py`); e, em `ui_conversa_grafico.py`, o passo do pedido antes dos dados, que agora recebe o lembrete
  nos dois modos (o aviso de indisponibilidade sem o provedor passou a ser conferido com uma conversa livre, "Me conte uma
  curiosidade"), e a conferência "sem territórios, nada é pedido ao motor", que passou a valer nos dois modos.

### 2026-10-26 · Conversa: Gemini conversa e explica sob conferência de fidelidade, triagem nova, resultados exibidos no contexto, sem teto local de chamadas, indisponibilidade cordial e histórico visível
- **Classificação (regra 1):** todas as mudanças decorrem do pedido do responsável (missão "Evolução integrada da
  inteligência conversacional", 26/10/2026, autorizações A a H) e passaram no teste de escopo. Compatibilidade: a paráfrase
  metodológica, a redação da conversa pelo LLM, o alcance dos resultados agregados no contexto e o texto da indisponibilidade
  contrariavam a letra de V-16, RQ-SIN-02/07/10, FN-META-01 e RQ-DEG-02 (TPL-01); o responsável os autorizou expressamente,
  e a SPEC ganhou o Adendo PAR-20261026 (divergência aprovada). A política dos dados ("nada da base ao provedor") foi
  ajustada pela autorização D, nos limites de RQ-DAD-23. Nenhuma metodologia, fórmula, indicador, critério ou classe mudou.
- **Antes:**
  - **Triagem:** `_sanitize` mascarava toda palavra com inicial maiúscula fora de uma lista curta ("Não era isso que eu
    queria." perdia o "Não"; "Município." virava marcador), números viravam `[VALOR_LOCAL]` ("Caiu em 2023?" perdia o ano) e
    valores, nomes de campo e palavras comuns que coincidiam com eles viravam `[DADO_LOCAL]`, inclusive territórios citados.
  - **Gemini:** só classificava atos (enumerações) e, a pedido de outra formulação, reescrevia um esqueleto com marcadores
    opacos (`backend/redacao.py`); não via o resultado em exibição nem a conversa; explicações de método só literais.
  - **Contexto:** a janela eram as 4 últimas mensagens da pessoa; nenhuma resposta do agente, nenhum valor da tela.
  - **Limite:** `MAX_REQUESTS_PER_DAY = 20` bloqueava a 21ª chamada do dia (HTTP 429 local).
  - **Falhas:** HTTP 429, 502 e 503 nas rotas da conversa e o texto técnico na caixa ("Gemini não configurado. Defina
    GEMINI_API_KEY…", "… (HTTP 503)"); saída fora do contrato era HTTP 502; na página única, sem provedor, TPL-01.
  - **Tela:** só a última resposta do agente aparecia; as mensagens da pessoa sumiam depois do envio.
- **Agora:**
  - **Triagem** (`backend/triagem.py`): as quatro classes de RQ-DAD-20; identificadores (CPF, e-mail, telefone com marcador
    ou formato inequívoco, sequências de 10 ou mais dígitos, valores de colunas sem papel autorizado) e nomes sem evidência
    viram marcadores numerados por tipo (RQ-DAD-39); nomes de campo e de arquivo, `[CAMPO_n]` e `[ARQUIVO_n]`; negação,
    verbos, operadores, períodos, quantidades, comparações, territórios, grupos, regiões e categorias da base, unidades
    federativas, nomes após marcador territorial, títulos ("Dr.", "Sra.") e letras isoladas (símbolos de fórmula) ficam. O
    que já virou marcador num envio continua marcador, com o mesmo número, em todos os textos dele. A mensagem da tela nunca
    muda.
  - **Contexto** (`backend/contexto_conversa.py`): cartão com a tela, o resultado agregado em exibição (valores formatados
    como na tela, ordens do motor, classes, notas, disponibilidade), o resultado anterior, a janela das 8 mensagens recentes
    da pessoa e do agente (campo `turnos`), a pendência e as funcionalidades da página; com muitos itens, os extremos. O
    texto da pessoa passa pela triagem completa; o do sistema (resultado, resposta verificada, fichas), pelas classes A e C,
    sem transformar fórmulas e códigos de método em marcadores; o nome escrito pela pessoa que a resposta verificada repete
    continua marcador.
  - **Gemini conversa, motor decide** (`backend/conversa_gemini.py`, `backend/fidelidade.py`, `backend/definicoes.py`): com
    o provedor disponível, perguntas de conversa e orientações do catálogo vão a ele com o cartão e a resposta verificada; o
    texto aparece só se passar na conferência (números, nomes, ordens e classes do motor; nenhuma relação calculada pelo
    modelo nem número de exemplo documentado usado como valor; juízo, causa, acesso, destaque e previsão só como ressalva;
    ressalvas obrigatórias; elementos essenciais e proibições das fichas de método; a frase copiada da resposta
    verificada não conta como afirmação nova); até 2 regenerações;
    depois, a resposta verificada com TPL-08. O contrato do intérprete ganhou `resposta`. Comandos do gráfico,
    esclarecimentos, desfazer, voltar e recusas de governança continuam determinísticos. A explicação de uma classe de
    tendência passa a trazer a regra em palavras (a ficha, o texto da tela). `redacao.py` saiu.
  - **Sem teto local:** o consumo é monitorado (`/api/llm/status`: `requests_used_today`, `monitoramento`, `disponivel`,
    `espera`, `indisponibilidade`; `local_daily_limit` saiu). Um 429 põe a espera informada pelo provedor (RetryInfo;
    minuto ou tokens) ou, na cota diária, até a virada do dia no Pacífico; 5xx, tempo esgotado e rede, 20 s; chave recusada,
    5 min. Durante a espera nada é chamado.
  - **Falhas:** as rotas da conversa respondem 200 com `indisponibilidade` (tipo `cota` só com limite confirmado pelo
    provedor; senão `indisponivel`), e a tela mostra no histórico "Assistente conversacional temporariamente indisponível"
    com o texto aprovado de cada caso, sem código. Saída fora do contrato: 2 regenerações e a resposta de reserva (200,
    `reserva: true`). Pedido inválido continua 422.
  - **Tela** (`frontend/src/historicoConversa.ts`, `AnalysisAssistant.tsx`): o histórico completo, em ordem, com as mensagens
    da pessoa como ela escreveu, as respostas do agente e os avisos; rolagem que não puxa quem lê mensagens antigas
    (`chat-ir-ao-fim`); caixa maior (até 400 px e 74% da altura; 72% no celular); faixa de situação do serviço.
- **Permanece:** cálculos, métodos e resultados do motor; a gramática local e o gestor de diálogo; a biblioteca
  conversacional; o modelo `gemini-3.5-flash-lite`; nenhum faturamento; nenhum arquivo, registro, identificador ou nome
  de campo ao provedor; os controles e análises com o provedor indisponível; a CI sem chamadas reais.
- **Motivo:** missão do responsável de 26/10/2026, a partir de `DIAGNOSTICO_LIBERDADE_CONVERSACIONAL.md`.
- **Documentação e testes:** SPEC (Adendo PAR-20261026), `README.md` (política dos dados, conversa, disponibilidade),
  `AGENTS.md` (regra 2), `Docs/DIALOGO_GOVERNADO.md`, `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (histórico da conversa),
  `Docs/CONVERSACAO_INCREMENTO_FN.md` e `Docs/BIBLIOTECA_CONVERSACIONAL.md`. Testes novos: `test_triagem.py`,
  `test_fidelidade.py`, `test_contexto_conversa.py`, `frontend/tests/historicoConversa.test.mjs` e, em `test_llm_bridge.py`,
  sem teto, cotas, espera e recuperação; em `test_dialogo_adversarial.py`, a redação fiel simulada sem reserva por falso
  positivo da conferência, com a base versionada; `ui_conversa_grafico.py` ganhou o histórico, os avisos cordiais, a redação
  conferida, a reserva de contrato e o limite e a queda simulados. Testes alterados por mudança intencional (o defeito
  estava no comportamento antigo, não nos testes): os que esperavam 502/503/429 nas rotas da conversa, o limite local, a
  máscara de territórios, períodos e categorias da própria mensagem, a redação por marcadores e o "Dr." mascarado; e o
  verificador de números de `test_dialogo_adversarial.py`, que aceita os números do exemplo documentado de uma ficha
  autorizada só quando a formulação inteira aparece literalmente na resposta (a explicação de uma classe agora traz a regra
  em palavras, com o exemplo da tela).

### 2026-10-26 · Página única: gestor de diálogo governado, explicação verificada do resultado, redação pelo Gemini sob validador e o resultado em exibição enviado à conversa
- **Classificação (regra 1):** todas as mudanças abaixo decorrem do pedido do responsável (desafio adversarial de engenharia
  conversacional, 26/10/2026) ou de defeito encontrado ao cumpri-lo, e passaram nos dois testes. Compatibilidade: a conversa
  só interpreta e organiza (INV-02, INV-03); números, classes e relações são segmentos copiados do motor e conferidos (C-04,
  RQ-SIN-02, RQ-SIN-10); explicação de método só com formas literais do catálogo (V-16, RQ-SIN-07); a redação pelo Gemini
  muda organização e tom, nunca valores, formas ou significado (CAP-SIN-01 "LLM com validação", INV-13, RQ-SIN-04,
  RQ-SIN-05, RQ-SIN-08); o modo sem provedor usa TPL-01. O que contrariaria a SPEC ou a decisão de 20/10/2026 não foi
  implementado e ficou como proposta (P-A, P-B e P-C em `Docs/DIALOGO_GOVERNADO.md`).
- **Antes:**
  - **Resposta a esclarecimento:** só pelo botão. "Município." depois de "estado ou município?" ia ao intérprete com o
    provedor; sem ele, "Gemini não configurado".
  - **Continuidade:** "não era isso que eu queria", "desfaz", "volta para a comparação anterior", "troca o primeiro pelo
    segundo", "agora inclui mais um", "Não, o estado." e "Não, eu queria a evolução" não tinham tratamento local.
  - **Perguntas sobre o resultado** ("qual deles tem a maior densidade?", "e em relação à população?"), explicações
    ("Não entendi a aceleração."), verificações ("isso significa que melhorou?", "qual foi a causa?"), perguntas sobre a tela
    e tentativas de indução ("muda o valor de X para 10") iam ao provedor; sem ele, erro.
  - **Resultado em exibição:** a tela enviava `displayed_result_id` vazio, porque lia `sessao.result_id` na resposta guardada,
    que a normalização da área traz como `sessao.resultId`. A conversa nunca recebia o resultado do gráfico.
  - **"Explique o resultado"** e as formas com explique, explica, explicar, descreva, descreve ou descrever eram respondidas
    na tela com a frase-resumo do motor, sem mais fatos e sem memória para as perguntas seguintes.
  - **Sem o provedor, com o gráfico na tela:** HTTP 503 e o aviso de erro na caixa.
  - **Intérprete com o provedor:** 12 atos de diálogo, sem os campos `style`, `subject`, `attribute` e `direction`.
    `dialogue_action` tomava "que" dentro de palavras ("queria") como pergunta sobre o resultado.
  - **Gramática local:** não reconhecia "contraste", "coteje", "versus", "vs", "um do lado do outro", "frente a frente",
    "se diferenciam" e "a diferença entre" como comparação; "desses", "destes", "dessas", "destas", "os dois", "as duas", "os
    três" e "ambos" como os territórios na tela; "compare" sem nomes com 2 ou 3 unidades na tela; "só 2024" (e "somente",
    "apenas"); "traz", "joga", "bota", "põe", "coloca", "plota" e "desenha" como pedidos de vista. "por" estava entre os
    verbos de vista.
  - **Catálogo governado:** a forma "mensagem" de TPL-06 (ADM-FE), TPL-07 (ADM-SC), TPL-01 (LLM_INDISPONIVEL) e TPL-08
    (REGENERACAO_ESGOTADA) não era materializável.
  - **Mapa sem disponibilidade:** o motivo ficava só na tela. "Entenda esta análise" não abria pela conversa.
- **Agora:**
  - **Gestor de diálogo** (`backend/dialogo.py`), na página única, antes da gramática e do provedor e sem calcular:
    - resposta escrita a esclarecimentos, como o clique ("Entendi: RIO DE JANEIRO (RJ). …"), com a informação de uma
      pergunta encadeada lembrada ("Anotei “a do Pará” para quando essa escolha aparecer"); correção da escolha ("Não, o
      estado.": estado e município não ficam no mesmo gráfico, e a conversa oferece comparar os estados);
    - continuidade: correção com novo pedido, desfazer (a tela volta ao estado do gráfico de antes da última mudança feita
      pela conversa; logo depois de uma pergunta, "não era isso" deixa a pergunta de lado e oferece desfazer), voltar (uma
      mudança como as outras, que "desfaz" reverte), trocar, incluir ("inclui mais um" pergunta qual), tirar e todos;
    - perguntas sobre o resultado em exibição, com os valores e a ordem do motor (`painel.conversation_facts`, empates
      preservados) e a diferença da comparação do motor, sem mudar o gráfico;
    - explicação em quatro registros, com memória do tópico (`backend/explicacao.py`): a frase-resumo e os fatos de cada
      território; termos da Tendência com as classes, contagens, valores observados e, no técnico, velocidades e a nota do
      método, e a ação que abre "Entenda esta análise" com a classe destacada (`analise-apresentacao-destaque`); temas com
      formas liberadas do catálogo (densidade, distância, referência, agregação, quintis) com as formas literais;
    - verificações com os fatos e as regras governadas (CFG-NOR; TPL-06 com EXC-03, conferindo antes a premissa: "o
      resultado não mostra queda para …"; TPL-11; notas de procedência do motor);
    - perguntas sobre a tela (dados, territórios, seleção, mapa, relatório, análise anterior, o que mudou, ausência,
      disponibilidade) e recusas naturais, com a forma governada e uma alternativa, às tentativas de indução (valores,
      classificações, método, ocupações, juízos, política, correlação, projeção, pessoas, fontes externas, parâmetros
      ignorados e escolhas delegadas). `ADT_DIALOGO=0` restaura o caminho anterior.
  - **API:** `/api/exploration/interpret` aceita `conversa` e `displayed_result_id`; `/api/llm/interpret-context`, `conversa`.
    As respostas do gestor trazem `memoria`, `dialogo`, `explicacao`, `acoes`, `desfazer`, `modelo_de_resposta`,
    `pedido_original` e, com a redação pelo Gemini, `redacao`.
  - **Resultado em exibição:** `resultadoDaSessao` lê `sessao.resultId` (e ainda `result_id`), e a conversa recebe o
    resultado do gráfico guardado na sessão. Com ele, o intérprete com o provedor passa a receber `has_verified_result`
    verdadeiro quando há gráfico (só o estado enumerado; nenhum valor).
  - **"Explique o resultado"** e as formas com explique, explica, explicar, descreva, descreve ou descrever vão ao gestor de
    diálogo, que responde com a frase-resumo e os fatos de cada território, copiados do motor. "O que esse gráfico mostra?",
    "resuma o gráfico" e "o que estou vendo?" continuam respondidos na tela.
  - **Sem o provedor, com o gráfico na tela:** os casos de HTTP 503 viram resposta (HTTP 200, `degradado: true`) com a forma
    de TPL-01, o motivo (salvo chave ausente), exemplos do que continua disponível e "O que você quer ver?".
  - **Intérprete com o provedor:** 16 atos novos (`answer_choice`, `correction`, `undo`, `previous_state`, `compare_result`,
    `concept`, `technical`, `reformulate`, `verify`, `cause`, `screen_state`, `out_of_scope`, `include`, `replace`, `remove`,
    `all_units`) e os campos `style`, `subject`, `attribute` e `direction`, todos enumerações; o gestor executa o ato. A
    biblioteca conversacional ganhou 10 trajetórias (`K_dialogo_governado.jsonl`) e as ações `DESFAZ` e `VOLTA_ESTADO`, o
    que muda os exemplos enviados ao provedor. `dialogue_action` usa limites de palavra.
  - **Redação pelo Gemini** (`backend/redacao.py`), só a pedido de outra formulação ("de outro jeito", "mais simples", "de
    forma didática", "explique melhor") e com o provedor configurado: vai o esqueleto com marcadores opacos; o texto volta
    pelo validador (marcadores exatos, nenhum número, termo de juízo, causa, tendência, acesso, relação, destaque ou
    heterogeneidade novo, nenhum nome próprio novo); até 2 regenerações; esgotadas, o texto verificado com a mensagem de
    TPL-08. A pergunta sobre um termo é composta localmente. `ADT_REDACAO_GEMINI=0` desliga.
  - **Gramática local:** reconhece as formas de comparação, dêixis, "só 2024" e verbos de vista listados acima; "por" saiu
    dos verbos de vista.
  - **Catálogo governado:** materializa a forma "mensagem" de TPL-06, TPL-07, TPL-01 e TPL-08 com aquelas evidências.
  - **Mapa sem disponibilidade:** a tela envia o motivo (`painel_motivo_sem_mapa`) ao backend local, que o usa na resposta.
- **Permanece:** nenhum cálculo pela conversa; nada da base, nem a memória da conversa, vai ao provedor; as alternativas em
  botões; as frases-resumo respondidas na tela; "volte ao resultado anterior" pelo Histórico; o caminho fora da página única
  e antes dos dados (inclusive o HTTP 503 ali); o tratamento de cota, autorização e falhas 429 e 502 do provedor; a lista de
  temas metodológicos liberados na conversa (a regra das classes da Tendência continua fora, na tela).
- **Motivo:** pedido do responsável pelo produto (26/10/2026): ampliar a inteligência conversacional sem dar autoridade
  analítica ao Gemini. O defeito do resultado em exibição foi encontrado pelo roteiro de navegador desta mudança.
- **Documentação e testes:** `Docs/DIALOGO_GOVERNADO.md` (novo: arquitetura, atos, matriz de cobertura, avaliação antes e
  depois, propostas), `README.md`, `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`, `Docs/CONVERSACAO_INCREMENTO_FN.md` e
  `Docs/BIBLIOTECA_CONVERSACIONAL.md`. Testes: `backend/tests/test_dialogo.py` (novo), `backend/tests/test_dialogo_adversarial.py`
  (novo, com a base versionada, job `dados-reais`, sobre os conjuntos de `backend/tests/dialogo_adversarial/` e o simulador
  `backend/tests/conversa_simulada.py`), `backend/tests/ui_conversa_grafico.py` (passos 6b a 6d e a memória da conversa entre
  os itens protegidos), `frontend/tests/conversaGrafico.test.mjs` ("Explique o resultado." e "me explica esse gráfico" saíram
  das frases-resumo da tela, de propósito; o motivo do mapa vai em `painel_motivo_sem_mapa`; memória da conversa) e
  `frontend/tests/paginaUnica.test.mjs` (`resultadoDaSessao` com a resposta normalizada).

### 2026-10-25 · Análise Espacial: territórios base cumulativos, cada um ligado à sua referência no gráfico; "Entenda esta análise" recolhido por padrão
- **Antes:**
  - **Território base único:** um `<select>` (`analise-ref-base`) com "Todos os selecionados (cada um com a sua referência)",
    o padrão, ou uma das unidades em análise. No padrão, o gráfico não mostrava nenhuma referência nem ligação: só com uma base
    escolhida aparecia a bolha de contexto dela, no 0 km, ligada à base por uma linha tracejada. No relato do responsável (ALTO
    ALEGRE DOS PARECIS e ALTO PARAISO, de Rondônia; RODRIGUES ALVES e SANTA ROSA DO PURUS, do Acre; referência mais próxima
    no Brasil inteiro com densidade acima de 2), o gráfico ficava só com os quatro, de 0 a 300 km, e a referência de cada um
    aparecia só na tabela.
  - **Empate:** a bolha de contexto e a ligação iam só até a primeira referência empatada (as outras ficavam no texto).
  - **Mapa:** as ligações eram as dos municípios marcados (até 30) e a do território base escolhido, que vinha primeiro.
  - **"Entenda esta análise":** abria na primeira visita de cada análise na sessão (menos na Tendência, que já começava
    recolhida) e ficava como a pessoa deixou.
- **Agora:**
  - **Territórios base cumulativos** (`analise-ref-base-passo`, no início do painel do Território de referência): "Todos os
    selecionados" (`analise-ref-base-todos`, o padrão, que vale também para quem entrar depois) ou alguns, marcados um a um na
    lista das unidades em análise (`analise-ref-base`, caixas `analise-ref-base-opcao`; com a referência pelo nome, sem os
    membros dela, que são a referência). Com algumas marcadas, "Todos" fica indeterminado; marcar todas volta a "Todos"; tirar
    "Todos" deixa nenhuma.
  - **Gráfico:** com o território de referência aplicado, cada território base aparece ligado ao seu território de referência.
    - Uma linha tracejada por par (`analise-ligacao-base`, com `data-base` e `data-referencia`), até 30 ligações, das bases à
      vista (dentro da régua e dos filtros), as marcadas primeiro. No empate, uma linha até cada referência empatada
      (CAP-ESP-02).
    - Cada referência que o gráfico não desenha entra uma vez como bolha de contexto (`analise-referencia-da-base`, com
      `data-bases`): círculo claro com a mira, no 0 km, os valores do motor. As mais populosas ficam atrás, e o círculo deixa ver
      as que se cobrem.
    - A dica da referência traz a população, os profissionais, a densidade e a distância até cada base ligada a ela (até 4; as
      outras, na tabela).
    - Nomes à vista: até 12 bases e até 12 referências; com mais, a dica.
    - Só as bases escolhidas uma a uma ganham o anel e "· território base"; com todos os selecionados, as bases ficam com o nome
      de sempre.
    - A legenda de símbolos diz "círculo claro com mira: território de referência fora da seleção, no início do eixo (0 km)" e
      "linha tracejada: do território base até o seu território de referência".
  - **Acima do desenho** (`analise-par-base`, sempre que há bases possíveis):
    - **Uma base:** o par dela, como antes.
    - **Mais de uma:** "Territórios base: 4 (todos os selecionados) · cada um ligado ao seu território de referência (o mais
      próximo) por linha tracejada: …", com os quatro primeiros pares (base → referência, distância do motor) e quantos faltam.
    - **Menos ligações que pares:** quando o gráfico liga menos do que os pares com referência, quantas ligações ele desenha.
    - **Sem bases:** "Nenhum território base: …".
    - **Nenhuma referência:** com várias bases e nenhuma com referência, a linha sai, e o aviso `analise-ref-sem-resultado` diz
      o motivo.
    - **Botão:** "Mudar os territórios base" (ou "Mudar o território base", ou "Escolher os territórios base").
  - **Resumo do Território de referência:** cita as bases só quando escolhidas uma a uma.
  - **Mapa:** ligações até 30, na ordem: as bases escolhidas uma a uma, depois as unidades marcadas e, com todos os
    selecionados como base, as demais, na ordem dos nomes. O aviso diz "um território base ou um município marcado".
  - **Desfazer:** cada escolha é um passo ("Incluir BOA VISTA (RR) nos territórios base", "Tirar … dos territórios base",
    "Todos os selecionados como territórios base", "Nenhum território base"). O estado salvo guarda a lista, e um território base
    guardado antes vira a lista com ele.
  - **"Entenda esta análise":** começa recolhido em todas as análises, desde a primeira visita; se a pessoa o abre ou fecha, a aba
    guarda a escolha na sessão.
- **Permanece:**
  - **Motor e cálculo:** o pedido ao motor (os territórios base não entram nele, RQ-REP-06) e o cálculo (os elegíveis, a relação,
    as distâncias, nunca o próprio município).
  - **Contagens e exportações:** a frase-resumo, os grupos, a régua, os filtros, a tabela e o CSV, nos quais as bolhas de contexto
    não entram.
  - **Referência pelo nome:** o membro continua como item, a distância zero, com a mira, e a ligação vai até ele.
  - **Clique na bolha:** continua só marcando (Comparar e as ligações do mapa).
  - **Explicações:** o conteúdo das explicações e a orientação da Seleção, sempre à vista.
  - **Dados:** nada da base vai ao provedor de IA.
- **Motivo:** pedido do responsável em 25/10/2026, ao conferir a versão mais atual:
  - Pedidos:
    - "a caixa seletora deveria ser cumulativa […] Todos ou alguns. Como território base";
    - "quando aplica território de referência, precisa aparecer no gráfico com linha tracejada cada território base e o seu
      território de referência […] e no eixo X os quilômetros";
    - "toda a explicação, tipo, entenda esta análise, ela sempre deve ficar com o botão recolhido por padrão, para não ocupar
      muito espaço".
  - Conferido na base: SANTA ROSA DO PURUS → BRASILEIA (AC), a 257,98 km; BRASILEIA, com 65 profissionais e 27.841 habitantes em
    junho de 2024, tem densidade de 2,33 por 1.000 e atende à condição.
  - **Classificação, pela leitura, antes de codar:** mudanças previstas; decorrem do pedido e não contrariam a SPEC.
    - A escolha das bases é estado visual (RQ-REP-06).
    - As ligações e as referências de contexto só mostram resultados do motor (Adendo BOL e RQ-REP-09: a posição pela distância,
      todo número do motor) e não criam operação comparativa (CAP-REF-01).
    - O empate preserva todas as referências empatadas (CAP-ESP-02).
    - O mapa só lê as coordenadas autorizadas (RQ-REP-07).
    - "Entenda esta análise" recolhido é decisão de apresentação do próprio responsável e muda a de 24/10/2026, sem SPEC que a
      regule.
- **Documentação e testes:**
  - **Documentação:**
    - `Docs/PAINEL_INTEGRADO_INTERFACE.md`: os territórios base, "Entenda esta análise", o que a área entrega ao mapa e os testes.
    - `Docs/MAPA_DA_PAGINA_UNICA.md`: as props, as linhas tracejadas, os anéis, os nomes, a decisão 3 de 25/10/2026 e os testes.
    - `Docs/PAINEL_INTEGRADO.md`, na linha de `referencia.membros`.
    - `README.md`.
  - **Testes mudados de propósito** (o comportamento mudou por este pedido; os testes estavam certos):
    - Node, `areaDeAnalise.test.mjs` (os territórios base). Cobre:
      - todos ou alguns (`basesEmUso`, `normalizarBases`);
      - os pares, com todas as empatadas, e as opções sem os membros da referência pelo nome;
      - as referências de contexto com as bases ligadas e a dica delas;
      - a linha acima do desenho com uma base, com várias, com menos ligações e sem bases;
      - o resumo;
      - o pedido igual com e sem bases;
      - o estado salvo, também o de antes;
      - a escala do gráfico.
    - Roteiro `ui_mapa.py`, passo 11c, na base versionada, com Roraima inteira:
      - todos os selecionados como padrão, com as 15 caixas marcadas e a frase dos pares;
      - uma ligação por par, igual às referências do motor;
      - as referências de contexto com os valores do motor, à esquerda de todas as bolhas;
      - depois, nenhuma base e só BOA VISTA, com o passo do Desfazer, o resumo, o anel e a ligação;
      - no mapa, a referência à vista e com o nome;
      - nenhum pedido novo ao motor.
    - Roteiro `ui_area_de_analise.py`: "Entenda esta análise" recolhido na primeira visita da Espacial e da Distribuição; ao abrir,
      fica como a pessoa deixou.

### 2026-10-25 · Análise Espacial: o território base e a referência à vista no gráfico e no mapa
- **Antes:**
  - O motor achava a referência de cada município (por elegibilidade, o mais próximo ou o mais distante dos elegíveis), mas a
    tela não a mostrava: o gráfico desenha só as unidades em análise, e a referência de fora da seleção aparecia só em palavras,
    na dica e na coluna dos Detalhes; nem a unidade em análise que é a referência de outra ganhava a mira. Marcar uma bolha só
    dava o anel e o nome; as ligações ficavam no mapa.
  - No mapa, a mira e a linha tracejada até a referência de fora da seleção ficavam na borda, cortadas e sem nome: o
    enquadramento inicial e o "Ver tudo" usavam só os itens, e os nomes só eram pedidos para eles. No relato do responsável
    (AMAJARI, BOA VISTA e BONFIM, de Roraima; referência no Brasil inteiro com densidade acima de 2; BOA VISTA marcada), a
    referência de BOA VISTA, PRESIDENTE FIGUEIREDO (AM), a 543,82 km, não aparecia.
  - Não havia território base: a escolha implícita era marcar no gráfico.
  - Na resposta, por elegibilidade, `referencia.membros` trazia só `id` e `rotulo`.
- **Agora:**
  - **Território base** (`analise-ref-base`), no início do painel do Território de referência: "Todos os selecionados (cada um
    com a sua referência)", o padrão e o comportamento de antes, ou uma das unidades em análise. Com uma base:
    - no gráfico, a referência dela, quando o gráfico não a desenha (por elegibilidade), entra como bolha de contexto
      (`analise-referencia-da-base`): círculo claro com a mira, no início do eixo (0 km), na altura do indicador e com o tamanho
      pela população dela, os valores do motor, com o nome "· referência" e uma dica própria (população, profissionais,
      densidade e a distância até a base); a base ganha o anel e o nome "· território base", e uma linha tracejada
      (`analise-ligacao-base`) liga as duas, a distância no eixo horizontal; com a referência pelo nome, a linha vai até o
      membro, que já está no gráfico com a mira. A legenda de símbolos diz o que são a bolha clara e a linha;
    - acima do desenho, `analise-par-base`: "Território base: BOA VISTA (RR) · Território de referência (o mais próximo):
      PRESIDENTE FIGUEIREDO (AM), a 543,82 km em linha reta." (sem referência, o motivo do motor), com "Mudar o território
      base"; o resumo do Território de referência ganha "· território base: …";
    - no mapa, a ligação da base vem sempre (mesmo com 30 marcadas), com o anel, e o aviso `mapa-ligacoes` diz "o território
      base ou um município marcado".
    A escolha é só estado visual: um passo do Desfazer ("Escolher BOA VISTA (RR) como território base"; "Voltar a todos os
    selecionados, sem território base"), guardada no estado salvo, sem nenhum pedido novo ao motor.
  - **Mapa, com ou sem base:** o enquadramento inicial e o "Ver tudo" cobrem também as referências desenhadas
    (`limitesComReferencias`), e a de fora do resultado ganha o nome "· referência" quando uma ligação chega até ela.
  - **Motor** (`/api/painel`, por elegibilidade): cada membro da referência leva também `uf`, `populacao`, `quantidade` e
    `densidade` na competência, lidos das mesmas medidas dos itens.
- **Permanece:** o cálculo (os elegíveis, a relação, as distâncias, nunca o próprio município) e o pedido ao motor, igual com ou
  sem base; a referência pelo nome (o membro continua como item, a distância zero, com a mira); a frase-resumo, os grupos, a
  régua, os filtros, a tabela e o CSV, nos quais a bolha de contexto não entra (a mesma unidade em análise continua com a sua
  bolha); o clique na bolha, que continua só marcando (Comparar e as ligações); a aba Seleção, só da seleção (decisão de
  24/10/2026); e nada da base vai ao provedor de IA.
- **Motivo:** relato e pedido do responsável em 25/10/2026 ("não aparece o território de referência no gráfico […] ele tem que
  trazer o território de referência para olhar"; "só selecionar no gráfico […] não fica tão intuitivo"; "território base,
  território de referência", no painel do lado). Diagnóstico: o motor estava certo; o gráfico só desenha as unidades em análise;
  no mapa, o quadro e os nomes só consideravam os itens. O responsável escolheu, entre as opções apresentadas: o território base
  no início do painel da Análise Espacial (e não na aba Seleção, o que mudaria a decisão de 24/10/2026); no gráfico, os
  selecionados com a referência da base como bolha de contexto ligada a ela; e o clique na bolha só marcando.
  - **Classificação, pela leitura, antes de codar:** mudanças previstas: decorrem do pedido e não contrariam a SPEC. A base é
    estado visual (RQ-REP-06); mostrar a referência não cria operação comparativa (CAP-REF-01: nada é calculado entre as duas);
    todo número vem do motor (Adendo BOL e RQ-REP-09: a densidade, a população e a distância); a posição no 0 km é a mesma da
    referência escolhida pelo nome, que o gráfico já desenha a distância zero com a mira; o mapa só lê as coordenadas
    autorizadas do motor (RQ-REP-07).
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (o Território base na análise espacial, o que a área entrega ao mapa
    e os testes), `Docs/MAPA_DA_PAGINA_UNICA.md` (as codificações, a decisão 3 de 25/10/2026, o gancho `referencias` e os testes),
    `Docs/PAINEL_INTEGRADO.md` (o contrato de `referencia.membros`) e `README.md`.
  - **Testes novos:** Node, `areaDeAnalise.test.mjs` (as opções da base; o par por elegibilidade, com a referência fora e dentro
    da análise, pelo nome, no empate e sem referência; os textos e a dica; o pedido igual com e sem base; o estado salvo; a escala
    do gráfico com a referência de contexto) e `mapa.test.mjs` (`limitesComReferencias`); roteiro `ui_mapa.py`, passo 11c (base
    versionada: BOA VISTA como base com a referência no Brasil inteiro e densidade acima de 2; a bolha de contexto com o id, a
    densidade e a população do motor, à esquerda de todas as bolhas; a ligação, o anel da base e a legenda; no mapa, a
    referência à vista e com o nome; nenhum pedido novo ao motor).
  - **Teste mudado de propósito** (o motor mudou por este pedido; o teste estava certo): `test_painel_pagina.py`
    (`test_eligible_reference_filters_first_then_takes_the_nearest_without_the_territory_itself`), que continua conferindo o bloco
    `referencia` inteiro, agora com a UF e os valores de cada membro, contra o catálogo sintético e contra os itens.

### 2026-10-25 · Base municipal: a linha de SANTAREM (PB) em junho de 2016 com a UF, a região, a coordenada e a população certas
- **Antes:** a linha 21 de `Dados_Municipios_Brasil.csv` (`Norte;PA;SANTAREM;251365;-2,43;-54,72;MEDICINA;2016;6;0;331942`)
  trazia o código de SANTAREM (PB) com a região, a UF e a coordenada de SANTAREM (PA) e 331.942 habitantes (a população de
  SANTAREM (PA) no Censo 2022). Em junho de 2016:
  - SANTAREM (PB) ficava no Pará, no mapa e nas distâncias (análise espacial, referência mais próxima e critérios com
    distância), com 331.942 habitantes e densidade 0 (nenhum médico na linha);
  - a população da Paraíba (a soma dos seus municípios, UF-POP-MUNICIPIOS-1) ficava em 4.328.672 (3.999.415 em janeiro), e a
    densidade do estado, em 1,2750 por 1.000 habitantes;
  - a população do Brasil de 2016 (BR-POP-JUNHO-1: a de junho, usada também em janeiro) somava 206.413.387, com a densidade do
    Brasil em 1,6327 em janeiro e 1,6604 em junho;
  - as análises com o Brasil, a Paraíba ou os municípios nessa competência traziam a nota "Em junho de 2016, 1 registro(s) da
    fonte municipal trazem na coluna uf um estado diferente do indicado pelo código IBGE (251365); …"
    (`UF_DECLARADA_DIVERGENTE`), e o pré-exame dava ao 251365 a nota de hierarquia (`hierarchy_note`, só na API);
  - nove municípios tinham coordenadas válidas que mudam entre competências (o 251365, entre eles).
- **Agora:** a linha passa a `Nordeste;PB;SANTAREM;251365;-6,484055297;-38,47915221;MEDICINA;2016;6;0;2685`:
  - **região, UF e coordenada:** as das outras 21 linhas do 251365 (a sede de SANTAREM, PB);
  - **população:** 2.685, a estimativa do IBGE para 1º de julho de 2016 (na tabela enviada ao TCU, o código 2513653 aparece
    como Joca Claudino, o nome atual do antigo Santarém da Paraíba), a mesma da linha de janeiro de 2016;
  - **quantidade:** 0, sem mudança (o responsável confirmou os dados de médicos);
  - **efeitos em junho de 2016:** SANTAREM (PB) fica na Paraíba, com 2.685 habitantes (densidade 0, como antes); a população da
    Paraíba volta a 3.999.415, a mesma de janeiro, e a densidade do estado passa a 1,3800; a do Brasil de 2016 passa a
    206.084.130, com a densidade em 1,6353 em janeiro e 1,6631 em junho. A nota de UF divergente e a nota de hierarquia deixam
    de aparecer: nenhuma linha da base tem UF ou região diferente das do código IBGE. Os municípios com coordenadas que mudam
    entre competências passam a oito;
  - **tendência dos estados com as 22 competências:** a Paraíba passa de Sem classificação (mudança de direção: a densidade
    caía em junho de 2016 e voltava a subir) a Crescimento; os 27 estados ficam com 6 em Crescimento e 21 sem classificação,
    todos por mudança de direção (eram 5 e 22);
  - **nova versão da base:** a fonte municipal tem 9.968.238 bytes e SHA-256 `d244906e6d09…` (antes, 9.968.224 e
    `89c027c90a2d…`); o manifesto foi regravado (versão `c4d82eeee4e4…`; antes, `68944004901c…`). A camada de coordenadas
    (`dados/brasil/complemento_coordenadas.json`) passa a se referir a essa versão (`aplica_se_a`), com os mesmos seis pontos
    (SHA-256 da camada, `4fac87444778…`; antes, `5db726905a91…`): sem isso, ela ficaria `incompativel`, e os seis municípios de
    ponto inválido na fonte perderiam a coordenada.
- **Permanece:** as fontes nacional e estadual e os seus SHA-256; as outras 122.533 linhas da fonte municipal; o nome SANTAREM
  nas 22 linhas do código (o IBGE usa Joca Claudino; a base mantém o nome da fonte); as regras BR-POP-JUNHO-1,
  UF-POP-MUNICIPIOS-1 e `brasil-cod-uf-prefix-1` e o tratamento de uma linha com UF divergente (entra como está, com a nota;
  `UF_DIVERGENTE_EXCLUI` continua falso), coberto pelos testes sintéticos de `test_territorial_levels.py`; os 223 municípios
  da Paraíba; as tendências do Brasil (Crescimento, com 22 e 11 observações) e as dos municípios (a densidade do 251365 em
  junho de 2016 continua 0); os textos da interface (a `hierarchy_note` não é exibida na tela); nada da base vai ao provedor
  de IA.
- **Motivo:** pedido explícito do responsável pelo produto em 25/10/2026, sobre o defeito relatado na entrada seguinte ("trocar
  pelos valores corretos, se você tiver a fonte. Busque os valores corretos"; "os dados de médicos acredito que estejam
  corretos").
  - **Classificação, pela leitura, antes de alterar:** mudança de comportamento (dados versionados), prevista: decorre do pedido
    e não contraria a SPEC (RQ-DAD-03: conteúdo alterado é uma nova versão, que o manifesto identifica) nem a decisão sobre a
    UF divergente, que continua valendo para qualquer linha que a tenha.
  - **Procedimento (AGENTS.md, regra 2):** só a linha 21 substituída (fim de linha CRLF e codificação preservados); manifesto
    regravado (`python backend/brazil_data.py manifesto --gravar`); diff revisado; `python backend/brazil_data.py diagnostico`
    com `"integridade": "verificada"`; camada de coordenadas `valido` para a nova versão.
  - **Fonte dos valores:** a estimativa do IBGE foi conferida por busca na web, sem enviar valor da base (o proxy deste ambiente
    recusa `*.ibge.gov.br`); a região, a UF e a coordenada vêm das demais linhas do próprio código na base.
- **Documentação e testes:**
  - **Documentação:** `README.md` (política dos dados, origem e cobertura e os dez pontos), `Docs/DADOS_BRASIL_VALIDACAO.md`,
    `Docs/ABRANGENCIA_TERRITORIAL.md`, `Docs/MODELO_TERRITORIAL.md`, `Docs/BLOCO1_RESULTADOS_EXPLORAVEIS.md`,
    `Docs/BLOCO2_ETAPA2_CRITERIOS_INTEGRACAO.md`, `Docs/MAPA_DA_PAGINA_UNICA.md`, `Docs/PAINEL_INTEGRADO.md` (o diagnóstico
    de 23/10/2026, com os estados) e o comentário de `UF_DIVERGENTE_EXCLUI` em `backend/territorial_levels.py`.
  - **Testes mudados de propósito** (os dados mudaram; o defeito estava na base, e não nos testes), em
    `test_levels_real_data.py` (job `dados-reais`): a densidade do Brasil em janeiro de 2016 (1,6353) e a população de junho de
    2016 (206.084.130), com a de janeiro conferida à parte (206.084.128, nunca usada); a linha do 251365 em 2016/6 (PB, 2.685);
    a PB em 2016/6 (3.999.415, a mesma de janeiro); a ausência da nota de UF divergente no Brasil e nos estados e da nota de
    hierarquia em todos os municípios; as regiões e as UFs da fonte municipal iguais às do código IBGE, sem exceção. Em
    `test_painel_tendencia.py` (job `dados-reais`): os estados com as 22 competências passam a 6 em Crescimento e 21 sem
    classificação, com a PB em Crescimento (classe conferida por leitura independente da DA-15, antes e depois).

### 2026-10-25 · Página única: Desfazer no lugar de Voltar, todas as unidades em análise no mapa, o aviso "Fora do gráfico", bolhas sem esmaecer e legenda de tamanho na proporção exata
- **Antes:**
  - **Voltar (item 4 do pedido):** o controle global do alto se chamava "Voltar" (`analise-voltar`), com a seta ← (`ArrowLeft`).
    O `title` dizia "Voltar: desfaz abrir a Análise de Tendência" (sem passos, "Voltar: nenhuma ação para desfazer ainda"), e o
    aviso, "Voltar: Abrir a Análise de Tendência desfeito.". Os avisos da Seleção, de Limpar seleção e de Limpar filtros diziam
    "Para desfazer, use Voltar[, no alto]."; os da navegação pela bolha e pelo atalho do mapa, "Para voltar aos estados, use
    Voltar, no alto.". A barra dos dois controles tinha o nome acessível "Voltar e limpar seleção".
  - **Mapa (item 1):** recebia os mesmos itens do gráfico. A unidade sem o valor que a posiciona no gráfico (a distância até o
    território de referência, o indicador ou a coorte) sumia também do mapa, embora tivesse coordenada. Em Roraima, na Análise
    Espacial com o território de referência no mesmo estado e densidade acima de 2,36 (ou população acima de 100.000), só BOA
    VISTA atende à condição, e ela nunca é a sua própria referência: ficava fora do gráfico, do mapa e da tabela, só em Não
    avaliáveis, com o motivo. Nada avisava junto do desenho, além da contagem da frase-resumo ("1 município sem distância.").
  - **Bolhas (item 2):** marcar bolhas (clique, Enter ou a caixa da tabela dos Detalhes, como para ver as ligações da análise
    espacial ou para Comparar) esmaecia as demais a 22% de opacidade; no modo leve (mais de 400 bolhas), a camada inteira ficava
    a 30%.
  - **Legenda de tamanho (item 3):** das três referências redondas (1, 2 ou 5 × 10ⁿ), a menor podia ficar abaixo do raio mínimo
    visível e ser desenhada no mínimo, maior do que a área dela: no gráfico de Roraima, "5 mil hab." a 4 px, no lugar de 3,5 px;
    no mapa de PORTO ALEGRE (RS) e PORTO ALEGRE DO NORTE (MT), "20 mil" a 2,5 px, no lugar de 1,9 px.
- **Agora:**
  - **Desfazer:** o controle se chama "Desfazer" (`analise-desfazer`), com a seta curva do desfazer (↶, `Undo` do lucide, o
    símbolo do Ctrl+Z), no lugar de "Voltar", que parecia levar ao começo da sessão. O `title` e o nome acessível dizem o que o
    próximo clique desfaz ("Desfazer: abrir a Análise de Tendência", o passo sem o ponto final; sem passos, "Nada para desfazer
    ainda"), e o aviso, o que foi desfeito ("Desfeito: abrir a Análise de Tendência."). Os avisos passam a "Para desfazer, use o
    botão Desfazer, no alto.", "… Para desfazer, use o botão Desfazer." e "Para voltar aos estados, use Desfazer, no alto."; a
    barra, "Desfazer e limpar seleção". O que o controle faz não mudou (os mesmos passos, até 80, sem Refazer).
  - **Mapa:** todas as unidades em análise (`itensParaOMapa`), também as que o gráfico deixa de fora, cada uma no lugar dela:
    com a pintura da camada (na análise espacial, o quintil do indicador do motor; BOA VISTA fica no 5º) ou, sem valor nela,
    vazada; a cor única, sem camada, fica vazada para a unidade sem o valor do indicador (`pintar`). A dica traz o motivo
    ("Distância: Não avaliável", com o texto do motor). A régua e os filtros esmaecem pelos mesmos critérios do gráfico
    (`dentroDosFiltros`); sem o valor do indicador e com a régua em uso, a unidade esmaece, nunca some.
  - **Fora do gráfico:** com o gráfico à vista, acima do desenho, `analise-fora-do-grafico` (`textoForaDoDesenho`) diz quem ficou
    de fora e por quê, pelo nome: "Fora do gráfico, sem distância até a referência: BOA VISTA (RR). O motivo está em Não
    avaliáveis, nos Detalhes; no mapa, o município aparece no lugar dele." Três motivos (sem valor do indicador na competência,
    sem distância até a referência, sem coorte inicial avaliável), até cinco nomes por motivo, com "e mais N"; nas planilhas,
    com os nomes delas. Não aparece quando nenhum território ficou com referência (vale o aviso `analise-ref-sem-resultado`), na
    Série temporal nem com só o mapa à vista.
  - **Bolhas:** marcar não esmaece as demais (`opacidadeDaBolha`): as marcadas ganham o anel escuro e o nome, como no mapa. A
    pintura apagada (não atende, fora dos primeiros) continua mais clara (45%), e o modo leve continua semitransparente (62%),
    pela sobreposição de milhares de bolhas.
  - **Legenda de tamanho:** todas as referências na proporção exata (`valoresDaLegendaDeTamanho` no gráfico e `marcasDeTamanho`
    no mapa): a que ficaria abaixo do mínimo visível dá lugar ao menor número redondo que já o alcança, ou sai, se repetiria a
    anterior. Em Roraima: 200 mil, 50 mil e 10 mil habitantes no gráfico; 200 mil, 50 mil e 20 mil no mapa.
- **Permanece:**
  - Os números e os métodos: as distâncias (CAP-ESP-01 e CAP-ESP-02), o território de referência por elegibilidade, os quintis do
    mapa (CAP-DIS-02), a fórmula do tamanho (área proporcional à população, com o raio pela raiz quadrada; o raio máximo, de 12 a
    34 px no gráfico e de 16 px no mapa, vai para o maior valor do resultado; os mínimos visíveis de 4 e 2,5 px), a régua, as
    condições, a ordenação, Comparar, Juntar e as rotas do motor (nada mudou no backend).
  - O gráfico continua sem desenhar quem não tem a distância ou o indicador (à parte, com o motivo: RQ-REP-04 e Adendo BOL); a
    tabela dos Detalhes continua com os mesmos itens do gráfico, e Não avaliáveis, com o motivo de cada um.
  - "Voltar aos estados" (`analise-grupo-voltar`), "Voltar ao gráfico" e "Voltar ao último gráfico calculado" continuam: são
    navegação, não o desfazer.
  - O nome de Porto Alegre (item 5): conferido, sem mudança. A base escreve "PORTO ALEGRE" (431490, RS) nas 22 linhas, e a tela
    mostra "PORTO ALEGRE (RS)" na Seleção, no título, na frase-resumo, na dica, na tabela e no mapa. Os nomes da base vêm em
    maiúsculas e sem acento ("SAO PAULO", "UIRAMUTA"); Porto Alegre não tem acento.
  - Os dados versionados não mudaram nesta entrada (a linha 21 foi corrigida depois, na entrada acima), e nada da base vai ao
    provedor de IA.
- **Motivo:** pedido do responsável pelo produto em 25/10/2026 (cinco pontos, na branch de ajustes de UX): municípios de
  Roraima que "não apareciam na análise espacial, na análise de tendência, como se tivesse algum problema nas coordenadas
  geográficas", com a revisão geral das coordenadas ("todos os municípios precisam estar representados ao serem selecionados");
  as bolhas "esmaecidas, com pouca cor" no gráfico da análise espacial; a verificação da proporcionalidade das bolhas; "Desfazer",
  com a seta redonda do desfazer, no lugar de "Voltar"; e o nome de Porto Alegre.
  - **Classificação, pela leitura, antes de codar:**
    - **Mapa com todas as unidades e o aviso "Fora do gráfico":** mudança prevista. Decorre do pedido e não contraria a SPEC:
      RQ-REP-04 (não avaliável distinto de zero, com legenda: o anel tracejado), RQ-REP-07 e RQ-REP-09 (o mapa só lê as
      coordenadas autorizadas do motor; nada é calculado) e o Adendo BOL (no gráfico, os não avaliáveis ficam à parte, com o
      motivo: o aviso os nomeia).
    - **Bolhas sem esmaecer:** mudança prevista. A seleção é estado visual (RQ-REP-06), e nada na SPEC pede o esmaecimento.
    - **Legenda de tamanho:** mudança prevista. A verificação pedida achou a imprecisão, e o Adendo BOL pede área proporcional e
      legenda.
    - **Desfazer:** mudança prevista. Decorre do pedido; a decisão de 24/10/2026 já descrevia o controle como "um desfazer
      sequencial, como o Ctrl+Z".
    - **Revisão das coordenadas e o nome de Porto Alegre:** conferências, sem mudança de comportamento.
  - **Diagnóstico de Roraima:** o motor devolve os 15 municípios de Roraima com coordenada e valores (`/api/painel/mapa` e
    `/api/painel`), e a tela desenha todos eles na Distribuição e na Tendência (no gráfico e no mapa das visões Tendência e
    Trajetória; a Série temporal é só do gráfico e, com mais de 12 unidades, pede a escolha de até 12, pela decisão 6 verificada
    em 25/10/2026). O que sumia era a unidade sem
    distância na Análise Espacial: Roraima tem 15 municípios, e só BOA VISTA passa das condições comuns (densidade acima da
    taxa do Brasil, população acima de 100.000); no mesmo estado, ela fica sem território de referência e saía do gráfico, do
    mapa e da tabela. Com "No Brasil inteiro" e população acima de 100.000, a referência dela é MANAUS (AM), a 662 km.
  - **Revisão das coordenadas (só leitura, pela rota do mapa, nas 22 competências):** as 5.570 sedes municipais têm coordenada
    válida em todas as competências em que o município tem registro (os sem registro numa competência, como CRISTAL DO SUL (RS)
    em 2015, ficam sem ponto nela, com o motivo); todas dentro do Brasil e perto dos demais municípios do estado (as duas mais
    afastadas, AFRANIO e FERNANDO DE NORONHA (PE), estão certas: o extremo oeste do estado e a ilha), nenhuma com latitude e
    longitude trocadas, nenhuma duas no mesmo ponto; os seis pontos inválidos da fonte seguem complementados pela camada governada. Oito municípios têm
    pequenas diferenças de coordenada entre as competências (até 6,5 km, em SUCUPIRA (TO)), cada competência com um ponto só.
    **Um defeito na base, fora das coordenadas da sede:** a linha 21 de `Dados_Municipios_Brasil.csv`
    (`Norte;PA;SANTAREM;251365;-2,43;-54,72;MEDICINA;2016;6;0;331942`) traz o código de SANTAREM (PB) com a UF, a coordenada e a
    população de SANTAREM (PA), que tem a sua própria linha em junho de 2016 (código 150680). Em junho de 2016, SANTAREM (PB) fica
    no Pará, com 331.942 habitantes e nenhum profissional (densidade 0); a população da Paraíba nessa competência fica em
    4.328.672 (3.999.415 em janeiro), e a do Brasil de 2016, que segue junho (BR-POP-JUNHO-1), também a inclui. A correção muda
    dados versionados e depende de pedido explícito do responsável (AGENTS.md, regra 2): ficou pendente, com duas propostas
    (tirar a linha, e SANTAREM (PB) fica sem registro em junho de 2016, como os demais municípios sem registro numa competência;
    ou trocá-la pelos valores certos, com a fonte). O responsável escolheu a segunda: a correção está na entrada acima ("Base
    municipal: a linha de SANTAREM (PB) em junho de 2016…").
  - **Verificação da proporcionalidade:** com os 15 municípios de Roraima no gráfico, o raio de cada bolha é igual, com duas
    casas, ao da área proporcional à população (BOA VISTA, a maior, no raio máximo; SAO LUIZ, a menor, a 4,37 px). A impressão de
    bolhas maiores tem duas origens: a escala é relativa à maior população do resultado (com só municípios pequenos, o maior
    deles fica no raio máximo, como São Paulo numa seleção que o tenha), e o mínimo visível iguala os muito pequenos (dito na
    legenda). O único desvio era a menor referência da legenda, corrigido aqui.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (a seção "Desfazer e Limpar seleção", o que a área entrega ao mapa,
    "Fora do gráfico", o tamanho e a legenda, a seleção sem esmaecer e os testes), `Docs/MAPA_DA_PAGINA_UNICA.md` (os itens do
    mapa, a legenda, as decisões de 25/10/2026 com a revisão das coordenadas e os testes),
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (o Desfazer do pedido da conversa), `README.md` e a tabela de cobertura de
    `backend/tests/legado/README.md`.
  - **Testes novos:**
    - **Node:** `areaDeAnalise.test.mjs` (o mapa com todas as unidades em análise e a ordem; os filtros que esmaecem nele, com
      a régua, "Mostrar só quem atende" e a classe; a cor única vazada sem o indicador; o aviso "Fora do gráfico", com um e dois
      motivos, a contagem, a planilha no feminino, o conjunto e a rotatividade; a opacidade que não depende da seleção; os textos
      do Desfazer e do Desfeito); `painel.test.mjs` (a legenda de tamanho de Roraima na proporção exata e o gráfico estreito);
      `mapa.test.mjs` (as marcas do mapa na proporção exata).
    - **Roteiros:** `ui_mapa.py` (Roraima inteira com o território de referência no mesmo estado e densidade acima de 2,36: BOA
      VISTA sem distância, fora do gráfico com o aviso pelo nome e no mapa, no lugar dela, com a cor do quintil, junto dos outros
      14; os quintis do mapa; as legendas de tamanho do gráfico e do mapa na proporção exata); `ui_area_de_analise.py` (as
      bolhas marcadas para Comparar sem esmaecer as demais; o Desfazer com a seta curva, `lucide-undo`, o único
      `analise-desfazer` da área).
  - **Testes mudados de propósito** (o comportamento mudou por este pedido; os defeitos estavam no produto, e não nos testes):
    - **O nome e os textos do Desfazer:** `ui_area_de_analise.py`, `ui_conversa_grafico.py` e `ui_modo_escuro.py` (o seletor
      `analise-desfazer`, o nome do botão, o `title`, o aviso "Desfeito: …" e "use o botão Desfazer"; a ausência de
      `analise-desfazer`, que valia para o Desfazer antigo da Seleção, passa a "um só, o do alto"); `areaDeAnalise.test.mjs`
      (`textoDoVoltar` deu lugar a `textoDoDesfazer` e `textoDoDesfeito`).
    - **`ui_mapa.py`:** `com_ponto` (o que o mapa desenha) passa a ser as unidades com coordenada, também sem o indicador; a
      régua conta como fora do corte quem não tem o indicador.
    - **`mapa.test.mjs`:** as marcas da legenda com 12 milhões no máximo passam de 10 mi, 2 mi e 200 mil (esta desenhada no
      mínimo visível, maior do que a área dela) a 10 mi, 2 mi e 500 mil, todas na proporção exata.

### 2026-10-24 · Página única: nome da plataforma, Voltar e Limpar seleção globais, Seleção em duas áreas, Território de referência por elegibilidade e as visões Tendência, Trajetória e Série temporal
- **Antes:**
  - **Nome (item 1):** a abertura (E0) dizia "Diagnóstico Territorial da Força de Trabalho em Saúde".
  - **Voltar e Limpar (itens 2 e 3):**
    - O Voltar, acima do título, desfazia só navegações (a bolha de um estado, o atalho do mapa e uma mudança de territórios
      pedida na conversa) e sumia sem navegação. Uma mudança à mão esvaziava a pilha.
    - Na Seleção, "Limpar a seleção de municípios" (ou "de estados") e o "Desfazer" depois de uma mudança coletiva
      (`analise-desfazer`, com o aviso `analise-desfazer-aviso`); nas análises, "Desfazer a limpeza"
      (`analise-desfazer-filtros`).
    - "← Voltar aos estados", na lista aberta de um estado, era um botão secundário pequeno.
  - **Seleção (item 4):** a lista, com a busca no alto, e "Na análise" presa à base da tela (no celular, no fim da lista),
    estado a estado, só com o × do estado inteiro; os municípios marcados apareciam como texto, e a lista se recolhia acima de 6
    linhas ("Ver quais (N)").
  - **Abas (item 5):** os botões das análises tinham uma linha de apoio ("Indicador de cada território", "Distância até uma
    referência", "Mudança e tendência no tempo", "Só com os dados enviados").
  - **Análise Espacial (item 6):** o painel "Referência da distância" tinha três caminhos: por critério (a lista de candidatos
    de `/api/painel/referencias`, na ordem do motor, com "Usar o primeiro" e a escolha no empate), pelo nome (a busca) ou por
    um conjunto (a distância até o membro mais próximo). O mesmo município podia ser a referência de todos, inclusive dele
    mesmo (distância zero).
  - **Comparar e Juntar (item 7):** os painéis repetiam os itens escolhidos em retângulos grandes, com os dados de cada um.
  - **Tendência (itens 8, 9, 10 e 12):**
    - "Entenda esta análise" abria na primeira visita também na Tendência.
    - O Período começava sem escolha (decisão 5a), e nada de tendência era pedido até a escolha; a vista do desenho era a que
      estivesse em uso.
    - O desenho ficava abaixo do título, com a legenda e as contagens acima dele, como nas outras análises.
    - As visões se chamavam Classes (o quadro de setas), Mudança e Séries; as Séries mostravam só os 4 períodos da janela, com
      as velocidades da unidade em foco.
  - **Termos de bastidor (item 11):** a coluna do quadro de setas era "Classe (do motor)", e textos da tela e da conversa
    falavam em "motor" ("Limitação registrada pelo motor: …", "Parâmetros enviados ao motor", "maior, menor e diferença vêm do
    motor", "Percentuais e contagens do motor", "O CSV traz os valores do motor…", "o motor Python e os controles continuam
    funcionando", "aplicada pelo motor", "suportado pelo motor experimental").
  - **Motor (`/api/painel`):** a referência era só por membros (`{membros, criterio}`), e não havia a série temporal. A recusa
    da ordenação pela variação sem a competência inicial citava a "visão Mudança".
- **Agora:**
  - **Nome (item 1):** "Diagnóstico Territorial da Força de Trabalho na Saúde", o nome da plataforma (o do cabeçalho e da
    SPEC), no título central de E0; o cabeçalho no alto à esquerda continua como estava.
  - **Voltar e Limpar seleção (item 2):** dois controles globais, lado a lado, fixos no alto da área ao rolar, em todas as abas
    (`analise-controles-globais`):
    - **Voltar** (`analise-voltar`, a seta ←) é um desfazer sequencial, como o Ctrl+Z, de toda a interação na área: a
      seleção (uma a uma, coletiva, o × da lista da direita, o nível, a lista aberta), os conjuntos, as abas, os ajustes (o
      período, a visão, o intervalo da série, o território de referência…), os filtros, a régua (o arraste vira um passo só),
      a escala, a vista, um pedido da conversa e a reabertura do Histórico. Cada Voltar desfaz um passo, até 80; o botão diz o
      que vai desfazer ("Voltar: desfaz abrir a Análise de Tendência") e, sem nada a desfazer, fica desligado, com "Voltar:
      nenhuma ação para desfazer ainda". Não é o voltar do navegador.
    - **Limpar seleção** (`analise-limpar-selecao`, a vassoura) tira os territórios do nível em uso, porque cada nível guarda
      a sua escolha (em Municípios, os municípios e os conjuntos; em Estados, os estados), sem apagar os dados carregados, os
      ajustes nem a escolha dos outros níveis. Fica desligado sem nada marcado no nível em uso e no nível Brasil, em que o país é
      a própria unidade ("No nível Brasil, o país inteiro é a unidade em análise: não há seleção para limpar."). É o único
      "limpar a seleção": o da Seleção saiu.
    - Saíram o "Desfazer" da Seleção (`analise-desfazer`, `analise-desfazer-aviso`) e o "Desfazer a limpeza"
      (`analise-desfazer-filtros`): o Voltar faz o mesmo. O aviso de uma mudança coletiva continua por escrito
      (`analise-selecao-aviso`, "… Para desfazer, use Voltar, no alto."). "Limpar filtros" continua.
  - **Voltar aos estados (item 3):** maior e preenchido, com a seta à esquerda, distinto do Voltar do alto; só fecha a lista.
  - **Seleção em duas áreas (item 4):** à esquerda, a busca no alto e a lista (`analise-territorios-lista`); à direita, sempre
    à vista e em tempo real, o que está marcado, agrupado por estado (`analise-selecionados-itens`), com o × de cada município
    (`analise-selecionado-unidade`), de cada estado (`analise-selecionado-tirar-grupo`) e de cada conjunto
    (`analise-selecionado-conjunto`), sem recolher. Abaixo de 900 px, uma sobre a outra, com o que está marcado antes da lista.
  - **Abas (item 5):** só os nomes das análises.
  - **Território de referência (item 6):** o painel "Território de referência" (o título "Referência da distância" saiu) é um
    fluxo só: a relação (Mais próximo ou Mais distante), a delimitação geográfica (no Brasil, o mesmo estado, estados
    escolhidos, a mesma região, regiões escolhidas ou o Brasil inteiro; numa planilha, a província da coluna-mãe ou a planilha
    inteira), o atributo (Densidade, Quantidade ou População), o operador (Maior que ou Menor que) e o valor de corte, com a
    unidade e a validação do atributo. Nenhum campo tem valor padrão; a prévia diz a definição em palavras. O motor primeiro
    filtra os elegíveis e depois escolhe, para cada município, o mais próximo ou o mais distante deles, nunca ele mesmo, com os
    empates, pelas mesmas geodésicas; sem elegível ou com coordenada faltando, a distância fica não avaliável, com o motivo,
    nunca zero. Quando nenhum município em análise fica com referência, um aviso acima do desenho diz o que aconteceu
    (`analise-ref-sem-resultado`: "Nenhum município da base atende à condição …: não há território de referência. Mude o
    atributo, o operador ou o valor de corte." ou as causas possíveis), com "Mudar o território de referência". A seleção e o
    território de referência se mantêm um sem o outro, e o painel reabre com a definição em uso. A
    lista de candidatos ("Usar o primeiro") e a escolha pelo nome ou por um conjunto saíram da tela (a referência pelo nome,
    pedida na conversa, continua valendo).
  - **Comparar e Juntar (item 7):** sem os retângulos; o botão, o título do painel, uma orientação objetiva
    (`analise-comparar-orientacao`, `analise-juntar-orientacao`), os itens escolhidos numa lista curta e o resultado.
  - **Tendência (itens 8, 9, 10 e 12):**
    - "Entenda esta análise" começa recolhido na Tendência desde a primeira visita (nas outras análises, como antes).
    - A aba abre no Período **Anual** (sem ele na base, no único ritmo que ela tem) e na vista **Gráfico**; o mapa continua
      como alternativa.
    - Os ajustes em cima; abaixo, as ferramentas e o desenho em destaque; à direita, o painel "Como ler"
      (`analise-explicacao`), com o subtítulo, a frase-resumo, as contagens, a legenda e as velocidades da linha escolhida,
      separado do desenho por uma divisória arrastável e ajustável pelo teclado (`analise-divisoria`), entre 240 px e a metade
      da área.
    - As visões **Tendência** (o quadro de setas), **Trajetória** (a mudança, agora com os períodos do meio no caminho do
      rastro e na dica) e **Série temporal** (a série histórica completa, lida dos dados, ou o intervalo escolhido em "De" e
      "Até", com "Toda a série"; sem classificação, sem linha ajustada e sem preencher lacunas; o conjunto não comparável fica
      só com os pontos). Trocar de visão não refaz a seleção.
  - **Termos de bastidor (item 11):** a coluna é "Tendência"; os textos da tela e da conversa não falam em "motor" ("Limitação
    registrada no cálculo: …", "Parâmetros da análise", "com o maior, o menor e a diferença", "Percentuais e contagens da
    análise"…). Os nomes internos (código, chaves do contrato, `visao: "classes" | "mudanca" | "series"`) não mudaram.
  - **Motor (`/api/painel`):**
    - `referencia: {relacao, delimitacao: {tipo, valores?}, condicao: {atributo, operador, valor}}`, só na página única e
      no nível municípios, com a validação e os textos descritos em `Docs/PAINEL_INTEGRADO.md`; a resposta traz
      `referencia.tipo: "elegiveis"` (a definição, os textos, as contagens da condição e os territórios usados) e, por item,
      `referencia_do_item`. A busca do extremo é exata (`nearest_reference.extreme_exact`): só geodésicas de Karney decidem;
      os limites (a corda 3D e, na mais distante, o arco na esfera de raio a) só poupam geodésicas que não podem decidir.
    - `serie: {competencias}` devolve o valor observado de cada item em cada competência do intervalo (municípios,
      conjuntos, estados e Brasil), pelas mesmas funções da tendência, com o topo `serie`, `dominios.serie`, a nota e o trecho
      da frase-resumo.
    - A recusa da ordenação pela variação cita a "visão Trajetória".
  - **Conversa:** "trajetória" abre a visão Trajetória; "série temporal" ou "séries históricas", a Série temporal; as respostas
    usam os nomes novos ("Visão da tendência: Trajetória."); o critério de referência ("use como referência o município de
    maior densidade") abre o Território de referência com o atributo citado e o operador do "maior" ou "menor" ("Maior que"
    ou "Menor que", com o aviso `analise-ref-da-conversa`), e a relação, a delimitação e o valor de corte ficam com a pessoa.
- **Permanece:**
  - Os métodos e os números: CAP-ESP-01 e CAP-ESP-02 (Karney, `minimo_completo`, empates), CAP-TEN-01 e DA-15, CAP-TMP-01,
    CAP-SUB-01/02/03, CAP-AGR-01; nenhum método novo.
  - A referência por membros (`{membros}`, como pede a conversa pelo nome), a rota `/api/painel/referencias` (a tela não a usa
    mais), o contrato sem `nivel`, o Histórico, Nova análise e Nova sessão, o mapa e as vistas, "Limpar filtros", a Seleção
    por níveis e cumulativa, o cabeçalho.
  - Os dados versionados não mudam, e nada da base vai ao provedor de IA.
- **Motivo:** pedido do responsável pelo produto em 24/10/2026, "Implementação integral de ajustes de interface, navegação e
  experiência do usuário no Agente Diagnóstico Territorial da Força de Trabalho na Saúde" (12 requisitos).
  - **Classificação, pela leitura, antes de codar:** todos os itens são mudança de comportamento prevista: decorrem do pedido
    e não contrariam a SPEC nem as divergências aprovadas.
    - **Território de referência (item 6):** CAP-REF-01 admite o conjunto produzido por critério autorizado aplicado aos dados
      (CAP-SUB-01); para cada município, o conjunto é a delimitação E a condição E "não pertence a [ele mesmo]" (a pertença a
      uma lista é atributo de CAP-SUB-01). O mais próximo é CAP-ESP-02 (`minimo_completo`); o mais distante, as distâncias de
      CAP-ESP-01 ordenadas (CAP-SUB-02) com a 1ª posição (CAP-SUB-03). As regiões seguem o primeiro dígito do código IBGE, a
      regra já usada na conversa. Nada é presumido: sem a definição completa, nenhum pedido sai.
    - **Período anual ao abrir (item 9):** a tabela de autoridade (C §5.5) admite a definição do período "quando por regra";
      a regra é a decisão do responsável, à vista e trocável, e o pedido ao motor continua explícito
      (`tendencia.competencias`). Com um só ritmo aplicável, RQ-GOV-14. Substitui a decisão 5a da rodada anterior.
    - **Série temporal (item 12):** CAP-REP-02 e Parte 13 (sem linha ajustada), RQ-REP-15 (agregados incomparáveis sem
      linha); os valores são os observados, sem método novo.
    - **Os demais (1 a 5, 7, 8, 10 e 11):** apresentação, navegação e textos, sem regra da SPEC em contrário.
    - **Correções de 25/10/2026 (decisões 4 e 5):** mudança prevista. Decorrem das diretrizes 4 e 5 do responsável e dos
      itens 2 e 6; a condição continua a de CAP-SUB-01, com o valor de corte decidido pela pessoa, e a limpeza por nível
      restabelece a regra já aprovada ("Cada nível guarda a sua escolha").
  - **Decisões verificadas em 25/10/2026** (as sete diretrizes do responsável, conferidas com o pedido original, o
    AGENTS.md, a SPEC e o contrato):
    1. **Território de referência:** o fluxo único é exigência do pedido ("Elimine controles redundantes e substitua a
       configuração fragmentada por um fluxo único"); por isso saíram do painel a lista de candidatos, a busca pelo nome e a
       escolha por conjunto. A conversa ainda aceita a referência pelo nome ou por um grupo (CAP-REF-01, lista explícita da
       pessoa), que aparece como "Referência em uso".
    2. **Período da tendência:** o Anual é o preferido (item 9). Sem 4 períodos anuais, abre no único ritmo com 4 períodos
       (RQ-GOV-14: um único valor aplicável resolve o parâmetro, sem substituir o pedido explícito; DA-15; a matriz de
       autoridade da SPEC admite a definição "quando por regra"); sem nenhum, nada é escolhido e um aviso pede a escolha.
    3. **Velocidades:** no painel "Como ler" da visão Tendência (itens 10 e 12), com as barras, os valores e a interpretação;
       continuam nas setas do quadro, na dica e no CSV.
    4. **Conversa (corrigida em 25/10/2026):** o "maior" ou "menor" ficava sem efeito; agora vira o operador da condição.
       Escolher sozinho o primeiro colocado não é operação autorizada: CAP-REF-01 pede uma condição de CAP-SUB-01, e o valor de
       corte é da pessoa.
    5. **Voltar e Limpar seleção (corrigida em 25/10/2026):** o Voltar desfaz até 80 passos e não há "Refazer". Limpar
       seleção apagava a escolha de todos os níveis e, no Brasil, trocava para Municípios; agora limpa só o nível em uso e fica
       desligado no nível Brasil, com o motivo.
    6. **Série temporal:** abre com a série inteira; o desenho mostra até 12 unidades (as marcadas ou, sem marcação, todas
       quando são até 12), e o cálculo e o CSV cobrem todas as unidades da seleção.
    7. **Rota `/api/painel/referencias`:** continua no contrato, com os testes, embora a tela não a use.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (E0, Seleção em duas áreas, "Voltar e Limpar seleção", ajustes,
    Território de referência, Tendência com o layout e as três visões, títulos, pedido e testes), `Docs/PAINEL_INTEGRADO.md`
    (`referencia` por elegibilidade, `referencia_do_item`, `serie`), `Docs/MAPA_DA_PAGINA_UNICA.md`,
    `Docs/CONVERSACAO_INCREMENTO_FN.md`, `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`, `Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md`,
    `README.md` e a tabela de cobertura de `backend/tests/legado/README.md` (o passo 9 com o Território de referência, a visão
    Trajetória e o celular no passo 16, que a tabela ainda dava como 15).
  - **Testes novos:**
    - **Motor:** `test_nearest_reference.py::test_extreme_search_equals_exhaustive_search_without_the_territory_itself` (o
      mais próximo e o mais distante, com e sem a exclusão, contra todas as geodésicas, inclusive polos, antípodas e
      empates); em `test_painel_pagina.py`, o território de referência (o mais próximo sem o próprio município, conferido
      com o critério de densidade da análise existente; o mais distante; as cinco delimitações; sem elegível; um elegível
      sem coordenada; conjuntos; quantidade e população; a validação; a planilha com e sem a coluna-mãe) e a série temporal
      (os mesmos valores das observações da tendência, nos municípios, conjuntos, estados e Brasil, e a validação); com a
      base versionada, `test_real_eligible_reference_matches_every_geodesic_and_the_series_matches_the_trend`.
    - **Conversa (`test_conversa_grafico.py`):** "trajetória", "série temporal" e "séries históricas"; o critério de
      referência com "maior", "menor" e "mais populoso", e o operador na resposta.
    - **Node (`areaDeAnalise.test.mjs`):** o histórico do Voltar, o período com que a tendência abre, as visões e os
      ajustes, a Série temporal (o intervalo, a resposta, o CSV, o método e o desenho), a Trajetória (os períodos do meio no
      rastro e na dica) e o território de referência (a guarda, as delimitações, o valor de corte, a resposta, a dica, o CSV,
      as ligações do mapa e a apresentação); o operador que vem do "maior" ou "menor" da conversa (`operadorDoCriterio`) e a
      limpeza por nível (`limparNivel`).
    - **Roteiros:**
      - `ui_area_de_analise.py`:
        - o nome da plataforma;
        - Voltar e Limpar seleção no alto, fixos ao rolar: o Voltar desligado sem passos, com o texto dele, e o `title` de
          cada passo (uma aba, marcar e desmarcar, o × de um município e de um estado, a bolha, Limpar seleção, a régua, o
          território de referência, o período, a visão, Limpar filtros), com a volta ao estado de antes, um passo por vez;
        - Limpar seleção sem apagar os dados, só no nível em uso (a escolha dos estados continua) e desligado no nível
          Brasil, com o motivo;
        - "Voltar aos estados" preenchido, maior e diferente do Voltar do alto (pelo estilo calculado);
        - as duas áreas da Seleção, com o × de município e de estado;
        - as abas só com o nome;
        - o Território de referência: sem valor padrão; a prévia; o pedido; as distâncias iguais às do motor, nunca até o
          próprio município; o mais distante nunca mais perto que o mais próximo; sem elegíveis, a mensagem
          `analise-ref-sem-resultado` e "Mudar o território de referência"; o Voltar;
        - Comparar e Juntar com a orientação;
        - a Tendência: o Anual (ou o único ritmo) e o Gráfico ao abrir, mesmo com o mapa antes; "Entenda esta análise"
          recolhido; o painel "Como ler" e a divisória pelo teclado, com os limites; a Trajetória com os pontos do meio;
          a Série temporal com toda a série, o intervalo escolhido, o pedido `serie` e o Método;
        - nenhum "motor" nos textos da área, também nos rótulos acessíveis e nos `title`;
        - no celular, os controles do alto e as duas áreas da Seleção.
      - `ui_conversa_grafico.py`: o critério de referência pela conversa ("menor densidade"): o painel com o atributo e o
        operador já escolhidos, a relação, a delimitação e o valor de corte em aberto, e o Voltar que desfaz o pedido.
      - `ui_mapa.py`: o Território de referência no mapa (os elegíveis do mesmo estado acima da mediana da população,
        cada município com a referência entre eles e nunca ele mesmo, as ligações e a mira do território de referência).
      - `ui_modo_escuro.py`: Voltar e Limpar seleção, o aviso da mudança coletiva e o "Voltar aos estados" preenchido,
        legíveis no escuro.
      - `ui_pagina_unica.py`: o nome da plataforma.
  - **Testes mudados de propósito** (o comportamento mudou por este pedido; os defeitos estavam no produto, e não nos testes):
    - **`test_conversa_grafico.py`:** as respostas com os nomes novos das visões, sem "vêm do motor", e o critério de
      referência (antes, "usar o primeiro"). Um texto antigo que restava no produto ("abra a análise espacial" ainda dizia
      "escolha a referência pelo nome, por um critério ou por um conjunto") foi corrigido.
    - **`painel.test.mjs`:** os títulos da Trajetória e da Série temporal, o nome da plataforma, os textos sem "motor", os
      avisos da família, o pedido da Série temporal e `referenciaDoItem` (no lugar de `referencia_mais_proxima` no cliente).
      O teste de "Usar o primeiro" (`primeirosColocados`, que saiu com a lista de candidatos) deu lugar ao das competências; a
      cobertura do território de referência está nos testes novos acima. Os testes de `apoioDaFamilia` (os apoios das abas, que
      saíram) foram retirados.
    - **`areaDeAnalise.test.mjs`:** o nome da plataforma, o motivo do mapa na Série temporal e `referenciaDoItem`.
    - **`conversaGrafico.test.mjs`:** a resposta sobre a tabela, sem "do motor".
    - **Roteiros:** as conferências das funções que saíram passaram às do comportamento novo, com as mesmas checagens
      contra o motor:
      - "Desfazer" e "Desfazer a limpeza" (`analise-desfazer`, `analise-desfazer-aviso` e `analise-desfazer-filtros`) e o
        Voltar só das navegações (que sumia sem navegação): agora, o Voltar do alto, que devolve as mesmas escolhas, e a
        ausência dos botões antigos.
      - "Limpar a seleção (vassoura)" da Seleção, no modo escuro: agora, o Limpar seleção do alto.
      - Limpar seleção de todos os níveis (`ui_area_de_analise.py`, que conferia os estados desmarcados): agora, só o nível em
        uso, com a escolha dos estados guardada.
      - A referência por critério com a lista de candidatos (as posições, o empate, "Usar o primeiro" e os controles
        `analise-ref-*` da lista), em `ui_area_de_analise.py` e `ui_mapa.py`: agora, o fluxo do Território de referência. A
        rota `/api/painel/referencias`, que a tela não usa mais, continua coberta no pytest
        (`test_uploaded_trend_conditions_and_reference_candidates`).
      - O Período sem escolha ao abrir (o aviso "Escolha o período…" e os dois ritmos desmarcados): agora, o Anual (ou o
        único ritmo) já escolhido.
      - A visão Séries (as velocidades nela e o motivo do mapa "Na visão Séries"): agora, a Série temporal, com as
        velocidades no painel "Como ler" da visão Tendência.
      - A legenda e as contagens acima do quadro de setas: agora, no painel "Como ler", com as mesmas conferências.
      - Os nomes das abas: o texto exato, no lugar de "contém", e a ausência dos apoios.
      - O título de E0.
  - Nenhum teste foi enfraquecido, pulado ou apagado sem a cobertura registrada acima.

### 2026-10-24 · Página única: correções da revisão da rodada de interface (Desfazer, Voltar, conjuntos, filtro de classe e textos)
- **Antes** (desde `0874349`):
  - "Desfazer a limpeza" continuava valendo depois de outra escolha de territórios e devolvia a comparação antiga, que o motor
    recusava ("Itens da comparação fora do gráfico").
  - Um pedido da conversa feito com o nível em análise vazio (por exemplo, Estados sem nenhum marcado) trocava a escolha dos
    municípios sem guardar o Voltar, e a escolha de antes se perdia.
  - Juntar ou desfazer um conjunto não invalidava o Voltar e o Desfazer, que depois apagavam o conjunto novo.
  - Desfazer um conjunto comparado deixava-o na comparação, e o motor recusava o pedido.
  - O filtro de classe da tendência podia ficar em uso sem a contagem dele à vista (com um território só ou com zero na classe),
    com o quadro vazio.
  - Um painel de função aberto continuava à vista no nível Brasil, sem efeito.
  - Uma unidade marcada sem grupo da lista não aparecia em "Na análise", e "Ver a análise" e "Limpar" ficavam desligados.
  - Os textos das análises não concordavam com uma unidade feminina da planilha ("cada comuna escolhido", "um comuna").
- **Agora:**
  - "Desfazer a limpeza" vale até a mudança seguinte (um filtro novo ou outra escolha de territórios), e a comparação devolvida
    só continua com os itens na análise.
  - O pedido da conversa guarda o Voltar sempre que havia alguma escolha, em qualquer nível.
  - Juntar ou desfazer um conjunto é uma mudança à mão: esvazia o Voltar e o Desfazer e tira o conjunto desfeito da comparação.
  - A classe do filtro em uso fica sempre à vista, para o filtro poder ser desligado.
  - No nível Brasil, um painel de função aberto fecha.
  - Em "Na análise", as unidades sem grupo da lista ficam numa linha à parte.
  - Os textos concordam com o gênero da unidade ("cada comuna escolhida", "Cada bolha é uma comuna", "Com várias comunas, você
    pode dividi-las").
- **Permanece:** o resto da rodada de `0874349`, os cálculos e os pedidos ao motor (só sem a comparação inválida).
- **Motivo:** defeitos achados na revisão independente do código da rodada, antes do segundo envio. Classificação: correções
  previstas, que fazem o código cumprir o que a entrada de `0874349` e os documentos descrevem, sem contrariar a SPEC.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (Desfazer, Voltar, "Na análise", contagens por classe e o nível
    Brasil).
  - **Testes:**
    - `painel.test.mjs`: a unidade sem grupo em `marcadasPorGrupo` e a concordância dos textos com "comunas".
    - `ui_area_de_analise.py`: "Desfazer a limpeza" some com outra escolha de territórios.
  - Os testes só ganharam conferências; nenhum foi enfraquecido, pulado ou apagado.

### 2026-10-24 · Página única: duas entradas dos dados, Seleção de Territórios por níveis e cumulativa, Voltar e Limpar, explicações recolhíveis e frase-resumo individual
- **Antes:**
  - **Abertura (E0):** "Diagnóstico territorial da força de trabalho em saúde" e "Escolha os dados para começar", com três
    entradas ("Dados do Brasil", "Enviar meus dados" e "Modelo de planilha XLSX") e o texto "… O aceite de privacidade vem
    antes.". As abas das análises ficavam à vista antes dos dados, e clicar numa delas registrava a intenção ("Você escolheu
    Análise de Tendência. Agora escolha os dados."). Nova sessão, Nova análise (desabilitada) e Histórico ficavam à vista desde
    o início.
  - **Envio:** "Enviar meus dados" abria direto o seletor de arquivos; o modelo de planilha era um botão à parte, na área e na
    conversa (`analise-fonte-modelo`, `chat-fonte-modelo`); "Trocar" trazia as três entradas. A conversa perguntava "… Prefere
    começar com os dados do Brasil, enviar os seus ou baixar o modelo de planilha?".
  - **Seleção de Territórios:**
    - "Territórios disponíveis", com as opções "Todos os estados (27)" e "Todos os municípios do Brasil (5.570)", a lista dos
      estados e, no fim, a busca ("Procurar pelo nome ou código (opcional)"), com instruções sobre as caixas.
    - **Defeito:** "Ver os N municípios" abria a lista e punha só aquele estado na análise. Marcar municípios da Bahia e depois
      abrir Santa Catarina trocava a seleção, e a da Bahia se perdia.
    - A aba mostrava também o desenho, a frase-resumo e os Detalhes.
    - Não havia o Brasil como unidade nem a escolha de alguns estados; a Tendência nos estados esperava os municípios.
  - **Voltar:** a trilha "Brasil › Amazonas (62 municípios)": "Brasil" voltava aos estados, e o nome do estado, ao estado
    inteiro. Não havia Limpar nem Desfazer.
  - **Explicações:** a apresentação de cada análise ficava sempre aberta no alto da aba. A das classes da tendência falava de
    "avanços" e terminava com "Método de classificação: CAP-TEN-01 (DA-15).".
  - **Frase-resumo:** sempre coletiva, também com um território só ("o gráfico tem 1 município. Entre os municípios, a
    densidade vai de 9,40 a 9,40 …; 0 municípios sem valor."), e com as contagens zeradas ("família do declínio, 0; …; não
    avaliável, 0").
  - **Nomes da planilha (defeito):** o pedido ao `/api/painel` não levava os rótulos confirmados no painel Colunas (só o pedido
    do mapa levava). O motor respondia com "unidade/unidades", e a área e a frase-resumo trocavam os nomes da planilha pelos
    genéricos depois do primeiro cálculo ("Em 2024, o gráfico tem 3 unidades.").
- **Agora:**
  - **Abertura e envio (itens 1 e 2 do pedido):**
    - **Abertura (E0):** mais acima e centrada, só "Diagnóstico Territorial da Força de Trabalho em Saúde", "Escolha seus dados
      para começar", uma frase ("Use os dados do Brasil, já preparados, ou envie a sua planilha em CSV ou Excel.") e dois
      botões, "Usar dados do Brasil" e "Enviar meus dados". O texto sobre o aceite de privacidade saiu (o aceite continua antes
      de tudo).
    - **Abas e navegação:** as abas e Nova sessão, Nova análise e Histórico aparecem quando a base fica pronta. A escolha da
      análise antes dos dados (a "intenção") saiu.
    - **Janela de envio:** "Enviar meus dados" abre a mesma janela em todas as entradas (a abertura, a conversa, o "Trocar" e
      o "Enviar meus dados" da Rotatividade): o que enviar, "Escolher o arquivo" e o modelo de planilha, com as colunas
      descritas e "Baixar o modelo de planilha (XLSX)". Os botões do modelo na área e na conversa saíram.
    - **Conversa:** "O que você quer analisar? Prefere usar os dados do Brasil ou enviar os seus?", com "Usar dados do Brasil"
      e "Enviar meus dados".
    - **Trocar:** as mesmas duas entradas, com "Cancelar"; a análise em uso continua à vista até a nova fonte ficar pronta, e
      um cancelamento ou um arquivo recusado não a tiram da tela.
  - **Seleção de Territórios (item 3):**
    - **Níveis,** um em análise por vez, cada um com a sua escolha: o **Brasil** como unidade (o total da fonte nacional, que
      não é a soma dos estados nem a seleção de todos os municípios), os **estados** (um, vários ou todos, com "Marcar todos os
      estados (27)" e "Desmarcar todos os estados") e os **municípios**, navegados por estado e cumulativos.
    - **Defeito corrigido na causa:** abrir a lista de um estado ("Ver os N municípios ›") só mostra a lista e não muda a
      seleção; marcar na Bahia e depois em Santa Catarina mantém os dois.
    - **Comandos coletivos** que dizem sobre qual conjunto agem: "Marcar todos os municípios do Brasil (5.570)" (no lugar de
      "Todos os municípios do Brasil"), "Desmarcar todos os municípios", "Marcar todos os municípios da Bahia", "Desmarcar os
      municípios da Bahia" e a caixa do estado inteiro.
    - **Busca no alto,** por nome ou código, com os estados e os municípios encontrados.
    - **Na análise:** o resumo do que está marcado ("3 municípios de 2 estados", "Bahia e Santa Catarina", "PORTO ALEGRE
      (RS)"), estado a estado, cada um com um × para tirá-lo, "Ver a <análise>" e "Limpar a seleção". A aba fica só com a
      seleção: o desenho, a frase-resumo e os Detalhes ficam nas análises. Os textos técnicos e as instruções das caixas saíram;
      fica a orientação curta.
    - **Planilhas:** os mesmos passos, sem os níveis; sem a lista das unidades no catálogo, "Marcar todos" continua valendo
      para a planilha inteira, e o resumo fica sem um "(0)".
    - **Tendência dos estados:** a Análise de Tendência vale para os estados escolhidos (o motor já a calculava no nível
      estados); a espacial continua esperando os municípios.
  - **Voltar, Limpar e Desfazer (item 4):**
    - **Voltar** (a seta ←, no alto da análise) desfaz a última navegação, com o nome dela: abrir um estado pela bolha e o
      atalho do mapa ("Voltar aos estados") e uma mudança de territórios pedida na conversa ("Voltar à seleção anterior"). Uma
      mudança à mão na Seleção esvazia a pilha. A trilha saiu.
    - **Limpar** (a vassoura): "Limpar a seleção de municípios" (ou "de estados"), na Seleção, e "Limpar filtros", nas
      análises (a régua, as condições, a ordenação, a comparação, o filtro da classe e os itens marcados, sem mexer nos
      territórios nem nos ajustes).
    - **Desfazer** depois de marcar ou desmarcar muitos de uma vez, de limpar a seleção e de limpar os filtros.
  - **Explicações (itens 5, 7 e 8):**
    - **Classes da tendência** em linguagem simples, com um exemplo curto cada ("Aceleração do crescimento: o indicador subiu em
      todos os períodos, e cada alta foi do mesmo tamanho ou maior que a anterior, com pelo menos uma maior: o crescimento
      ganhou ritmo. Exemplo: 10, 11, 13 e 16 (altas de 1, 2 e 3)."). A nota termina com "A referência do método fica em
      Detalhes, na aba Método e procedência.", onde está "CAP-TEN-01, rótulos de DA-15".
    - **"Entenda esta análise":** nas quatro análises, a apresentação fica num bloco recolhível, aberto na primeira visita de
      cada aba e recolhido nas seguintes, para os resultados ficarem no alto.
  - **Frase-resumo e significado (item 6):**
    - **Um território só:** a frase é individual: "PORTO ALEGRE (RS), em junho de 2024: densidade de 9,40 por 1.000
      habitantes. Entre junho de 2021 e junho de 2024, a variação da densidade foi de 25,96% (aumento). Tendência de junho de
      2021 a junho de 2024: Aceleração do crescimento. Referência de contexto: a taxa do Brasil (total nacional) é de 2,36 por
      1.000 habitantes."; abaixo dela, o que a classe quer dizer ("Aceleração do crescimento: o indicador subiu em todos os
      períodos…"). Sem contagens por classe na tela com um território só.
    - **Vários territórios:** sem "de X a X" com valores iguais e sem as contagens que são zero.
  - **Motor (`/api/painel`):**
    - **`nivel: "brasil"`:** um item `tipo: "brasil"`, `id: "br"`, com a contagem da fonte nacional e a população
      BR-POP-JUNHO-1, a mudança e a tendência; grupos, faixas, condições, ordenação, comparação, conjuntos, referência e
      rotatividade recusados com o motivo; sem a linha de contexto.
    - **`estados`:** no nível estados, a lista dos estados escolhidos (sem ela, todos, como antes).
    - **Frase-resumo:** individual com um território só; coletiva sem faixas artificiais nem contagens zeradas; a linha de
      contexto como "Referência de contexto: a taxa do Brasil (total nacional) é de …".
  - **Nomes da planilha:** os rótulos confirmados vão em todo pedido de planilha ao `/api/painel`, e a resposta, a área e a
    frase falam deles ("Em 2024, o gráfico tem 3 condados.").
  - **Comparação que continua:** na verificação desta rodada, trocar o nível ou tirar da seleção um item comparado deixava a
    comparação no pedido, e o motor o recusava ("Itens da comparação fora do gráfico"). Agora, a comparação só continua
    enquanto os itens dela estão na análise.
- **Permanece:**
  - **Métodos e valores:** os cálculos, os métodos e as classes (CAP-TEN-01, DA-15, CAP-TMP-01, CAP-DIS-02), os rótulos, a
    população BR-POP-JUNHO-1, a linha de contexto do Brasil (D5) nos municípios e nos estados e todos os números do motor.
  - **Regras de leitura:** nenhum nível somado a outro (RQ-DAD-30) e as decisões D3, D4 e D5.
  - **Contrato sem `nivel`:** o contrato de `/api/painel` sem `nivel` e o nível estados sem a lista `estados` (todos).
  - **Planilha:** o aceite de privacidade antes de tudo; a preparação da planilha (formatos, tamanho, aba, painel Colunas);
    o Histórico, Nova análise e Nova sessão (com o diálogo de sempre); o mapa e as vistas.
  - **Dados e provedor:** os dados versionados não mudam, e nada da base vai ao provedor de IA.
- **Motivo:** pedido do responsável pelo produto em 24/10/2026, "Comando para o Opus — rodada de ajustes de interface,
  navegação e análises" (itens 1 a 10), com o defeito prioritário da seleção cumulativa ("ao selecionar municípios da Bahia
  e, em seguida, municípios de Santa Catarina, a seleção da Bahia é perdida").
  - **Classificação:** todos os itens são mudança de comportamento prevista. Decorrem do pedido e não contrariam a SPEC nem
    as divergências aprovadas. Classificados pela leitura, antes de codar:
    - **Brasil como unidade:** previsto na D3 (abrangência vertical com Brasil), na D4 (população nacional) e na matriz
      por análise ([abrangência territorial](ABRANGENCIA_TERRITORIAL.md)). Com o Brasil, valem os valores, a mudança e a
      evolução temporal; o que agrupa, ordena, filtra ou compara vários territórios "não se aplica". A linha de contexto (D5)
      não aparece quando o item é o próprio total nacional.
    - **Estados escolhidos e tendência dos estados:** a D3 admite a distribuição só entre estados e a evolução temporal nos
      estados.
    - **Navegação só com os dados:** o controle "Encerrar sessão" (RQ-FLX-17, AT-152) continua em "Nova sessão" assim que a
      base fica pronta. Antes dos dados não há base nem resultado a descartar, e a inatividade continua encerrando a sessão.
    - **Modelo de planilha:** só na janela de envio; a SPEC não tem regra sobre onde fica o modelo.
    - **Texto sobre o aceite:** sai só a frase; a declaração continua antes de tudo, como na divergência de 19/10/2026
      (RQ-FLX-19, TPL-09).
    - **Classes e âncora do método:** as classes descritas sem mudar critério nem classe. A âncora do método (CAP-TEN-01, DA-15)
      fica no bloco de método (TPL-12, "Método e documentação"), e a apresentação aponta para ele (V-05, RQ-SIN-10).
    - **Frase-resumo:** só cópias verificadas (D7), com a direção da mudança de CAP-TMP-01 (aumento, redução, sem mudança) e
      LEX-TEN só com a tendência.
    - **Nomes da planilha e comparação:** defeitos encontrados na verificação desta rodada. As correções fazem o código cumprir
      o que os documentos já diziam (a nomenclatura da planilha nos textos da área; a comparação só entre itens da análise) e
      usam chaves que o motor já aceitava (`rotulos`, `comparar`).
- **Documentação e testes:**
  - **Documentação:**
    - `Docs/PAINEL_INTEGRADO_INTERFACE.md`: entradas dos dados, estados da tela, Seleção por níveis, Voltar, Limpar e
      Desfazer, Brasil como unidade, "Entenda esta análise", classes, significado, pedido e testes.
    - `Docs/PAINEL_INTEGRADO.md`: o nível `brasil`, a lista `estados` e a frase-resumo individual e coletiva.
    - `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`: estrutura, envio, Trocar e conversa.
    - `Docs/MAPA_DA_PAGINA_UNICA.md`, `Docs/CONVERSACAO_INCREMENTO_FN.md`, `Docs/ABRANGENCIA_TERRITORIAL.md` (a nota da
      página única) e `README.md`.
  - **Testes novos:**
    - **Motor (`test_painel_pagina.py`):** `test_states_level_with_the_chosen_states`,
      `test_brazil_level_is_the_national_total_as_one_unit` e, com a base versionada,
      `test_real_brazil_level_is_the_national_reference_and_the_national_trend`.
    - **Frase (`test_painel_resumo.py`):** `test_one_territory_gets_its_own_sentence_without_ranges_or_zero_counts`.
    - **`painel.test.mjs`:** a seleção cumulativa entre estados (Bahia e Santa Catarina), o resumo do que está na análise
      (inclusive a planilha sem a lista das unidades), as opções do pedido no nível Brasil, com os estados escolhidos e com os
      nomes da planilha, os títulos e a comparação que sai com os itens.
    - **`areaDeAnalise.test.mjs`:** as classes em palavras simples, com os exemplos conferidos pela mesma regra do motor
      (`classify_speeds`); `significadoDaClasse`; os ajustes no nível Brasil.
    - **Roteiros:**
      - `ui_area_de_analise.py`: E0 sem abas, os níveis, "Entenda esta análise", a seleção cumulativa, o ×, Limpar e
        Desfazer, a busca no alto, Voltar, o Brasil como unidade, os estados escolhidos e "Limpar filtros".
      - `ui_pagina_unica.py`: a janela de envio por todas as entradas, os nomes da planilha no pedido e na Seleção depois da
        resposta e a análise que continua com o cancelamento e o arquivo recusado.
      - `ui_conversa_grafico.py`: os nomes da planilha de condados no pedido, na resposta e na Seleção.
      - `ui_conversa_grafico.py`, `ui_mapa.py` e `ui_modo_escuro.py`: também atualizados para a nova abertura, os níveis da
        Seleção e a janela de envio (no modo escuro, a janela também é conferida no escuro).
  - **Testes mudados de propósito:** o comportamento mudou por este pedido; os defeitos da seleção, dos nomes da planilha e da
    comparação estavam no produto, e não nos testes.
    - **Frase (`test_painel_resumo.py`):** as frases esperadas sem "Entre os municípios", sem as contagens zero e com a nova
      forma da linha de contexto e da tendência.
    - **`painel.test.mjs`:**
      - o teste da trilha (`trilhaDoUniverso`, que saiu) virou o do resumo e do lugar no título;
      - o título de E0;
      - a disponibilidade da tendência nos estados.
    - **`areaDeAnalise.test.mjs`:** os textos da Seleção e das classes.
    - **`conversaGrafico.test.mjs`:** a pergunta da abertura.
    - **Roteiros:** os passos que usavam os botões e as opções que saíram (`analise-territorios-estados`,
      `analise-territorios-todos`, `analise-fonte-modelo`, `chat-fonte-modelo`, a trilha) passaram aos controles novos, com as
      mesmas conferências contra o motor.
  - Nenhum teste foi enfraquecido, pulado ou apagado sem a cobertura registrada acima.

### 2026-10-24 · Tendência sem janela longa e os rótulos "Aceleração de declínio" e "Desaceleração de declínio"
- **Antes:**
  - Uma janela pedida na conversa valia como veio na tela, até a escolha de um ritmo no campo Período. Por exemplo, "tendência
    nos últimos 4 anos" abria as 8 competências de 2021 a 2024, e "todas as competências", as 22 da base do Brasil.
  - Na conversa, "série anual de junho", "últimos N junhos", anos, datas e "últimos N anos" davam janelas com todas as
    competências citadas, também nas condições, na ordenação, em comparar, em juntar e na referência da análise espacial.
  - O quadro de setas tinha um arranjo para janelas longas: sem a ponta da seta nos avanços curtos e, no eixo, só o primeiro e
    o último período.
  - Dois rótulos do declínio eram "Aceleração do declínio" e "Desaceleração do declínio".
- **Agora:**
  - **Sem janela longa:** a tendência usa sempre os últimos 4 períodos do ritmo escolhido, anual ou semestral, também pela
    conversa.
    - **Ritmo citado na conversa:** "tendência anual", "semestral", "ano a ano", "por semestre", "série anual de junho" e
      "últimos N junhos" dão os últimos 4 períodos do ritmo, e a resposta diz quais ("Abri a tendência da densidade, com os
      últimos 4 períodos anuais (junho de 2021, junho de 2022, junho de 2023 e junho de 2024).").
    - **Período sem ritmo:** um período com várias competências (anos, datas, "últimos N anos", mesmo com as âncoras
      divergentes da AT-34, "todas as competências", "mudança entre junho de 2023 e junho de 2024") vira a pergunta do ritmo.
      A pergunta traz um botão por ritmo que a base tem, e cada botão reescreve o pedido com o ritmo no lugar do período.
      Nada muda no gráfico enquanto isso.
    - **Pedidos de função:** o mesmo vale nas condições, na ordenação, em comparar e em juntar. A distribuição e a análise
      espacial (também a referência e a ordenação pela distância) usam uma competência por vez: com um período assim, a
      conversa pede uma competência ou a tendência anual ou semestral.
    - **Exemplo da variação:** a pergunta da variação fora da tendência passa a sugerir "mostre a mudança anual".
    - **Janela de outra rota na tela:** ela vale pelo ritmo dos intervalos dela (cerca de 12 meses, o anual; cerca de 6, o
      semestral, com a folga de 2 meses) e passa a ser os últimos 4 períodos desse ritmo, com o aviso "A tendência usa os
      últimos 4 períodos …". Sem ritmo, ou sem 4 períodos nele, a janela não muda, e o aviso pede a escolha. A janela só vale
      para a tendência: a rotatividade e a análise espacial não a recebem.
    - **Campo Período e quadro:** o texto do campo deixa de ter a forma "Janela de N períodos…", e o quadro de setas sempre
      desenha a ponta da seta e os 4 períodos no eixo.
  - **Rótulos:** "Aceleração de declínio" e "Desaceleração de declínio" valem em todo o sistema.
    - Valem na tela e no motor: o `rotulo` da tendência na API, a coluna "Tendência" das tabelas e do CSV e os textos que
      listam as classes.
    - Os do crescimento continuam "Aceleração do crescimento" e "Desaceleração do crescimento".
- **Permanece:**
  - O método (CAP-TEN-01, DA-15), os códigos das classes (`DECLINIO_ACELERADO`, `DECLINIO_DESACELERADO`) e os nomes das
    famílias ("Família do declínio").
  - O motor e o contrato de `/api/painel`: `tendencia.competencias` aceita de 2 a 80 competências. Quem limita a janela aos
    últimos 4 períodos do ritmo são a tela e a conversa.
  - Fora da tendência, a AMB-04 nas leituras de "últimos N anos" e a pergunta da competência de um ano com várias.
  - Na rotatividade, as duas pontas citadas na conversa.
  - O catálogo documental (`Docs/CFG_DOC_CATALOG.yaml`), que cita a SPEC e é conferido com ela, continua com "do declínio".
  - O campo Período, o quadro de setas, o mapa e o CSV continuam como estavam, fora o rótulo.
- **Motivo:** pedido do responsável pelo produto em 24/10/2026: "Mas não tem janela longa agora. Quando o usuário escolhe o
  período (semestral ou anual) a análise olha os últimos 4 períodos. E o nome adequado é aceleração de declínio, e
  desaceleração de declínio e não "do" declínio."
  - **Classificação, sem janela longa:** prevista. Decorre do pedido e não contraria a SPEC.
    - CAP-TEN-01 vale para qualquer janela com 4 observações ou mais.
    - A pessoa continua escolhendo: pela decisão 5a, ela escolhe o ritmo.
    - A AT-34 é respeitada: nada é escolhido em silêncio, porque a pergunta do ritmo mostra os 4 períodos de cada ritmo.
  - **Classificação, rótulos:** contraria a SPEC: na L415, os rótulos de apresentação de DA-15; na L1776, "classe com o
    rótulo de DA-15". O responsável foi consultado e aprovou em 24/10/2026:
    - os rótulos novos em todo o sistema;
    - os do crescimento sem mudança;
    - a divergência registrada aqui, sem alterar a SPEC.
  - **Divergência da SPEC registrada, sem alterar a SPEC:** DA-15 (L415, CategoriaTendencia) e a saída de CAP-TEN-01 (L1776).
    Os rótulos de `DECLINIO_ACELERADO` e `DECLINIO_DESACELERADO` são "Aceleração de declínio" e "Desaceleração de declínio".
- **Documentação e testes:**
  - **Documentação:**
    - `Docs/CONVERSACAO_INCREMENTO_FN.md`: o período da tendência na conversa, as perguntas, as respostas e os testes.
    - `Docs/PAINEL_INTEGRADO_INTERFACE.md`: a janela que chega à tela, o quadro sem o arranjo das janelas longas, os rótulos e
      os testes.
    - `Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md`: os rótulos, com a divergência.
    - `Docs/PAINEL_INTEGRADO.md` e `README.md`.
  - **Testes novos:**
    - `test_conversa_grafico.py`:
      - `test_periodo_da_tendencia_anual_ou_semestral_com_os_ultimos_4_periodos`: o ritmo citado, a pergunta do ritmo, a
        Mudança e `janela_do_ritmo`.
      - `test_periodo_nos_pedidos_de_funcao_segue_o_ritmo_da_tendencia`: condições, ordenação, comparar, juntar e
        referência, o exemplo da variação e a AMB-04 fora da tendência.
    - `painel.test.mjs`: o ritmo pelos intervalos, `janelaPeloRitmo` e a guarda de `aplicarPedido` (nada na rotatividade
      nem na análise espacial).
  - **Testes mudados de propósito:** o comportamento mudou por este pedido, e o defeito não estava no produto nem no teste.
    - **Rótulos:** `test_painel_tendencia.py`, `test_real_data.py`, `test_levels_real_data.py`, `test_representation.py`,
      `painel.test.mjs`, `areaDeAnalise.test.mjs` e `ui_area_de_analise.py` passam a esperar "de declínio".
    - **Janela, em `painel.test.mjs`:** a janela de duas competências pedida pela conversa deixa de valer como veio; a base do
      teste, com dois junhos, não tem 4 períodos anuais.
    - **Janela, em `test_conversa_grafico.py`:** o teste antigo da janela da tendência com os últimos anos e os atalhos foi
      substituído pelos dois testes novos. A cobertura do ritmo e da pergunta está neles, e a da AMB-04 (AT-34) fora da
      tendência, no segundo.
  - Nenhum teste foi enfraquecido, pulado ou apagado sem a cobertura registrada acima.

### 2026-10-24 · Página única: o campo Período (anual ou semestral, os últimos 4 períodos) e o quadro de setas da Análise de Tendência
- **Antes:**
  - A janela da tendência era escolhida pelos atalhos "Últimos 4 junhos", "Série anual de junho" e "Todas as competências"
    ou pelas competências marcadas uma a uma, num painel que abria sozinho ao entrar na aba.
  - Com janelas longas (as 22 competências da base do Brasil), quase nenhuma unidade recebia classe.
  - Na visão Classes, as unidades eram bolhas com o cometa, pintadas pela família da classe.
  - Os textos da aba falavam em "trechos" e diziam que janelas longas têm menos classes.
- **Agora:**
  - **Campo Período:** a aba traz o campo Período, com o seletor Anual ou Semestral, e a análise usa os últimos 4 períodos do
    ritmo escolhido, contados da competência mais recente.
    - Na base do Brasil, o anual dá 06/2021, 06/2022, 06/2023 e 06/2024, e o semestral, 01/2023, 06/2023, 01/2024 e 06/2024.
    - A cada passo, vale a competência mais perto de 12 ou 6 meses antes, com folga de 2 meses (de janeiro a junho são 5
      meses).
    - Não há ritmo padrão: nada de tendência é pedido até a escolha, e o aviso diz "Escolha o período da tendência, anual ou
      semestral: a análise usa os últimos 4 períodos.".
    - O ritmo que a base não tem fica desligado, com o motivo à vista ("Esta base não tem 4 períodos anuais seguidos (um por
      ano) até a competência mais recente.").
    - O texto do campo lista as 4 competências usadas.
    - Os atalhos antigos e o painel da janela saíram.
    - Uma janela pedida na conversa, ou de um estado salvo antes, continua valendo como veio, até a escolha de um ritmo.
  - **Quadro de setas:** a visão Classes passa a ser um quadro de setas, como um painel de cotações.
    - Cada linha é uma unidade, com o nome, um ponto por período e uma seta por avanço: para cima é alta, em azul; para baixo,
      queda, em laranja; para o lado, pausa, em cinza, pelo sinal da velocidade do motor.
    - Ao lado, o último valor, a variação entre o primeiro e o último período, do motor, e a classe do motor, com um ícone.
    - Cada linha tem a própria escala vertical.
    - As linhas vêm agrupadas pela classe e, dentro dela, pela variação, 50 por página, ou pela posição da Ordenação.
    - A dica, no mouse e no foco, lista os períodos com o valor e o avanço.
    - Clicar na linha escolhe a unidade para Séries e Comparar.
    - A contagem por classe filtra o quadro.
    - O cometa e "Primeira", "Última" e "Reproduzir" ficam só na visão Mudança, e a escala não se aplica ao quadro.
  - **Textos da aba:** usam períodos e avanços, como nas regrinhas.
    - Uma alta sozinha é só uma alta, e duas ainda não são tendência: são precisos 4 períodos, ou seja, 3 avanços.
    - "Sem classificação: entre os períodos, houve alta e queda (mudança de direção)."
    - A nota das sem classificação já não fala de janelas longas.
- **Permanece:**
  - O método e as classes: CAP-TEN-01 com DA-15, o mínimo de 4 observações e a velocidade por mês. A tela não classifica nada:
    a classe e o sinal de cada seta são do motor (RQ-REP-02).
  - O motor e o contrato: a janela continua indo em `tendencia.competencias`.
  - As visões Mudança e Séries, o mapa pintado pela família da classe, a contagem por classe, a nota das sem classificação por
    motivo, a âncora "Método de classificação: CAP-TEN-01 (DA-15)." (V-05), a conversa e o CSV.
- **Motivo:** pedido do responsável pelo produto em 24/10/2026: o campo Período com o seletor anual ou semestral, a regra
  considerando os últimos 4 períodos e um gráfico diferente para a tendência, com setas, como na bolsa de valores.
  - **Classificação:** prevista. Decorre do pedido e não contraria a SPEC: o mínimo de 4 observações é o de DA-15, a janela
    continua escolha da pessoa (decisão 5a: a pessoa escolhe o ritmo) e a classe continua a do motor.
  - **Cores das setas:** conferidas no validador da skill de visualização. Alta e queda (`#2a78d6` e `#eb6834` no claro;
    `#3987e5` e `#d95926` no escuro) passam em todos os pares: CVD ΔE 24,7 e 26,8; visão normal 33,6 e 31,8; contraste de 3:1 ou
    mais. A pausa, `#898781`, fica a 3,50:1 no claro e 4,85:1 no escuro, e a forma da seta também diz a direção.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (Período, quadro de setas, eixos, cores e testes),
    `Docs/PAINEL_INTEGRADO.md` (a janela que a tela pede) e `README.md`.
  - **Testes de Node:**
    - `painel.test.mjs`: o teste da janela cobre os ritmos (anual, semestral, base mensal, anos), o ritmo indisponível com o
      motivo e o ritmo de uma janela; a cobertura dos atalhos removidos passou para essas conferências.
    - `areaDeAnalise.test.mjs`: o quadro de setas (pontos, sinal do motor, escala, lacuna e ordem) e os textos novos.
  - **Roteiro de navegador:** `ui_area_de_analise.py` cobre o Período, sem ritmo padrão e com o anual desligado no catálogo
    sintético, e o quadro de setas, conferido linha a linha com a resposta do motor.
  - **Testes mudados de propósito:** os textos esperados da apresentação, do motivo e da nota, e o aviso da família. O
    comportamento mudou por este pedido, e o defeito não estava no produto nem no teste.
  - Nenhum teste foi enfraquecido, pulado ou apagado.

### 2026-10-23 · Página única: as províncias (ou outros grupos) da planilha na Seleção de Territórios
- **Antes:** numa planilha com a coluna-mãe (papel `grupo_territorial`, por exemplo a província de cada distrito), a lista de
  territórios mostrava só as unidades, sem os grupos: o catálogo da planilha trazia o grupo de cada unidade em `parents`, mas a
  tela só lia o estado da base do Brasil. A documentação já dizia que os grupos apareciam.
- **Agora:** a Seleção de Territórios lista os grupos da planilha (as províncias), cada um com "Ver os N distritos" e a caixa
  do grupo inteiro, como os estados na base do Brasil; o grupo marcado inteiro vai ao motor pelo valor dele
  (`base.municipios.estados`), como a conversa já fazia.
- **Permanece:** na base do Brasil, o estado pelo código IBGE; numa planilha sem a coluna-mãe, a lista das unidades; as regras
  do motor para os grupos da planilha.
- **Motivo:** pedido do responsável pelo produto de 23/10/2026 (itens 2 e 4: a seleção segue a estrutura territorial
  reconhecida).
- **Classificação:** mudança prevista. Escopo: decorre do pedido. Compatibilidade: o motor já aceitava os grupos da planilha.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` ("Escolha dos territórios"); `frontend/tests/areaDeAnalise.test.mjs`
  e `backend/tests/ui_pagina_unica.py` (as províncias Norte e Sul na Seleção).

### 2026-10-23 · Página única: mapa com os quintis do motor, sem a pergunta, e enquadramento inicial com contexto
- **Antes:** sem cor própria da análise, o mapa mostrava os pontos na cor única e perguntava "Como pintar o mapa?" (5 grupos
  iguais, faixas, cor contínua ou condições); a cor contínua do indicador era escolha visual, com a escala linear ou
  logarítmica na barra; o enquadramento inicial era justo nos pontos dos itens; o CSV da sessão trazia todos os campos dos
  itens.
- **Agora:**
  - sem cor própria da análise (a distribuição sem grupos nem faixas e a análise espacial, sem condições nem ordenação), o
    mapa pinta os 5 grupos iguais (quintis) do indicador, pelo método existente (CAP-DIS-02): o pedido leva
    `grupos_mapa: {tipo: "quintis"}` junto com a análise, e a legenda mostra cada grupo com o rótulo e a contagem do motor;
    sem os grupos na resposta, a cor única;
  - a pergunta e a cor contínua escolhida saíram; a cor contínua fica só na rotatividade (permanência de 0 a 100%), e o mapa
    não tem escala própria;
  - com os quintis no pedido, trocar o indicador pede de novo ao motor (os quintis seguem o indicador); a volta a um indicador
    já calculado vem da memória da tela;
  - o enquadramento inicial ganha contexto: margem de 25% do vão de cada lado, ao menos um quarto da extensão de todos os
    pontos da fonte e nunca mais que ela, sem escala fixa do Brasil; "Ver tudo" volta a ele, e o zoom continua livre;
  - a nota do mapa diz a origem pela fonte: "Cada ponto é a sede do município (IBGE) na base do Brasil." ou "Cada ponto é a
    coordenada do distrito informada na planilha.";
  - o CSV da sessão (Nova sessão → Exportar CSV) deixa de fora os grupos do mapa, que não são valores da análise.
- **Permanece:** as camadas do gráfico (grupos, faixas, condições, ordem, classes, variação) pintam o mapa como antes; a
  troca de vista não pede nada ao motor (RQ-REP-06); o gráfico, a frase-resumo, a tabela e o CSV da área não mudam com os
  quintis; as legendas de tamanho e de cor; as faixas de distância continuam fora da cor (RQ-REP-02).
- **Motivo:** pedido do responsável pelo produto de 23/10/2026 (itens 10 e 11: retirar o painel "Como pintar o mapa?",
  aplicar os quintis automaticamente e abrir o mapa mais afastado, com geografia reconhecível).
- **Classificação:** mudança prevista. Escopo: decorre do pedido. Compatibilidade: os quintis são classes de CAP-DIS-02
  (RQ-REP-02), calculadas pelo motor com a análise (RQ-REP-06); o enquadramento é só visual.
- **Documentação e testes:** `Docs/MAPA_DA_PAGINA_UNICA.md`, `Docs/PAINEL_INTEGRADO_INTERFACE.md` e `README.md`;
  `frontend/tests/areaDeAnalise.test.mjs`, `mapa.test.mjs`, `modoEscuro.test.mjs` e `paginaUnica.test.mjs`;
  `backend/tests/ui_mapa.py` (os quintis do motor sem pergunta, com a mesma contagem por cor, o enquadramento com contexto e
  os quintis do gráfico iguais aos do mapa), `ui_area_de_analise.py` e `ui_modo_escuro.py`.

### 2026-10-23 · Página única: Análise de Tendência com as classes explicadas e o motivo das sem classificação
- **Antes:** a aba mostrava as classes só pelo rótulo; a dica e os Não avaliáveis traziam o motivo com o código ("Mudança de
  direção (MUDANCA_DE_DIRECAO)"); com janelas longas, quase todas as unidades ficavam "Sem classificação", sem explicação.
- **Agora:**
  - a apresentação da aba diz, em palavras, a regra de cada classe de DA-15 (crescimento, aceleração e desaceleração do
    crescimento, declínio, aceleração e desaceleração do declínio, sem classificação e não avaliável), com a âncora do método
    (CAP-TEN-01, DA-15) exigida pela SPEC (V-05) para descrever as classes; as contagens trazem a descrição no `title`;
  - a dica e os Não avaliáveis dizem o motivo em palavras, sem o código ("Sem classificação: na janela, o indicador subiu em
    alguns trechos e caiu em outros (mudança de direção).");
  - abaixo das contagens, uma nota conta as unidades sem classificação por motivo, com os números do motor
    (`sem_classificacao_por_motivo`) e, quando nenhuma unidade recebeu classe, explica que uma única mudança de direção basta,
    que janelas com menos competências (como os últimos 4 junhos) têm mais chance de classe e que isso é o resultado do
    método, não falta de dados.
- **Permanece:** o método (CAP-TEN-01, DA-15), as classes, as contagens e as velocidades, todas do motor; nenhuma classe,
  regra ou critério novo; a cor da bolha pela família; o código do motivo no CSV.
- **Motivo:** pedido do responsável pelo produto de 23/10/2026 (item 9). Diagnóstico da cadeia inteira (dados, janela,
  motor, resposta e tela), com a base versionada: o motor aplica DA-15 sem defeito, e a tela mostra as classes do motor; nas
  22 competências (janeiro e junho de 2014 a 2024), as 62 séries do Amazonas sobem e descem na janela, e todas ficam sem
  classificação por mudança de direção, como a regra manda (no Brasil, 5.563 sem classificação e 7 em crescimento; nos
  últimos 4 junhos, no Amazonas, 24 classificadas e 38 sem classificação). O defeito real era a comunicação: a tela não dizia
  por quê. A correção explica o resultado sem mexer no método.
- **Classificação:** mudança prevista, de texto e de apresentação. Escopo: decorre do pedido. Compatibilidade: V-05 (menção
  metodológica com âncora, sem afirmar tendência) e CAP-TEN-01 ("tratar SEM_CLASSIFICACAO como falta de dados" é proibido: a
  nota diz o contrário).
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` e `README.md` (o diagnóstico está em
  `Docs/PAINEL_INTEGRADO.md`); `frontend/tests/areaDeAnalise.test.mjs` (as classes, o motivo em palavras e a nota, com o
  cenário real das 22 competências); `backend/tests/ui_area_de_analise.py` (a nota com as contagens do motor e a dica sem
  código); `backend/tests/test_painel_tendencia.py`, no commit anterior (séries controladas de AT-53 e a base versionada).

### 2026-10-23 · Página única: Seleção de Territórios, abertura sem seleção automática, abas com apresentação e nomes padronizados
- **Antes:** a base do Brasil abria nos 27 estados (um pedido ao motor logo de início) e a planilha, com todas as unidades
  marcadas; a lista de territórios ficava numa coluna ao lado do gráfico, com o botão "Territórios" na barra de funções; as
  abas eram "Distribuição", "Análise espacial", "Tendência" e "Rotatividade"; a aba de uma análise que não se executava com os
  dados ficava desabilitada; a Nova análise voltava aos estados; o motivo da rotatividade trazia o código (CAP-ROT-01).
- **Agora:**
  - a base carregada, do Brasil ou de uma planilha, abre sem territórios escolhidos: a área diz "Os dados do Brasil foram
    carregados e estão prontos para a análise." (ou "A planilha foi carregada…") e "Selecione os territórios que deseja
    analisar.", abre a Seleção de Territórios e espera; nada é pedido ao motor até a escolha. A conversa orienta do mesmo jeito
    ("Os dados estão prontos. Escolha os territórios na Seleção de Territórios ou me diga quais quer ver, por exemplo “mostre o
    Pará” ou “todos os estados”."). A Nova análise recomeça assim, com os mesmos dados;
  - sem territórios escolhidos (também depois de desmarcar tudo), o gráfico, o mapa e a frase-resumo da seleção anterior saem
    da tela;
  - uma linha de abas reúne a "Seleção de Territórios" (primeira) e as análises com os nomes padronizados: "Análise de
    Distribuição", "Análise Espacial", "Análise de Tendência" e "Análise de Rotatividade" (os mesmos nomes no painel Colunas e
    nos avisos). A Seleção traz o texto "Selecione os territórios que deseja incluir em suas análises. Você poderá acrescentar
    ou retirar territórios a qualquer momento, e as análises serão atualizadas conforme a seleção realizada." e a lista; cada
    análise mostra o resumo da seleção, com "Alterar a seleção"; o botão "Territórios" saiu da barra de funções;
  - toda aba abre com a apresentação do que faz, em linguagem simples, com os nomes territoriais da fonte; a aba de uma
    análise que não se executa com os dados abre também, com a apresentação e o motivo ("Indisponível com estes dados: …"), sem
    os ajustes, e o desenho continua com a última análise (sem pedido ao motor);
  - o motivo da rotatividade sai sem o código: "A base do Brasil tem contagens, não pessoas: a rotatividade exige dados
    enviados com o identificador individual.".
- **Permanece:** a seleção é uma só para todas as análises; a referência da Análise Espacial e a janela da Análise de
  Tendência continuam escolhas de cada análise, separadas dos territórios analisados; os métodos, os pedidos de cada análise e
  as condições de execução; a trilha, a busca e a lista em grupos; os `data-testid` das análises (`analise-familia-<família>`).
- **Motivo:** pedido do responsável pelo produto de 23/10/2026 (itens 3 a 8 e 12).
- **Classificação:** mudança prevista. Escopo: decorre do pedido. Compatibilidade: a SPEC não fixa a abertura nem os nomes da
  interface (README: a interface é independente das diretrizes de UX da SPEC); a separação entre os territórios analisados
  (as unidades-alvo) e a referência é a de CAP-ESP-02 e CAP-REF-01.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md`, `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` e
  `README.md`; `frontend/tests/areaDeAnalise.test.mjs`, `painel.test.mjs`, `conversaGrafico.test.mjs` e
  `paginaUnica.test.mjs`; os roteiros `ui_pagina_unica.py`, `ui_area_de_analise.py`, `ui_mapa.py`, `ui_conversa_grafico.py` e
  `ui_modo_escuro.py`.

### 2026-10-23 · Página única: banner de volta e entradas dos dados na área central e na conversa
- **Antes:** no alto, o nome do agente com Nova sessão, Nova análise e Histórico ao lado, e a barra da fonte com "Dados do
  Brasil", "Enviar meus dados" e o modelo de planilha; a área central tinha só "Dados do Brasil" e "Enviar meus dados"; a
  conversa, os dois botões.
- **Agora:** o banner de apresentação volta ao cabeçalho ("FORÇA DE TRABALHO NA SAÚDE", "Transforme dados em diagnósticos
  territoriais." e "Um novo olhar sobre seus dados. Explore territórios, conecte informações e compreenda cenários."), com
  Nova sessão, Nova análise e Histórico abaixo dele, à esquerda. As entradas saíram do alto: "Dados do Brasil", "Enviar meus
  dados" e "Modelo de planilha XLSX" ficam na área central e na conversa, com as mesmas ações; a barra da fonte aparece só com
  dados em uso ou em preparo, com o resumo e "Trocar", que traz as três entradas de volta à área central, com "Cancelar". A
  conversa pergunta "O que você quer analisar? Prefere começar com os dados do Brasil, enviar os seus ou baixar o modelo de
  planilha?".
- **Permanece:** o aceite de privacidade antes de tudo; a preparação, o painel Colunas, a escolha da aba e os erros da
  leitura na barra da fonte; a troca só vale quando a nova fonte fica pronta; o Diagnóstico técnico da fonte.
- **Motivo:** pedido do responsável pelo produto de 23/10/2026 (item 1).
- **Classificação:** mudança prevista, de interface. Escopo: decorre do pedido. Compatibilidade: a SPEC não fixa o leiaute.
- **Documentação e testes:** `README.md`, `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` e `Docs/PAINEL_INTEGRADO_INTERFACE.md`;
  `frontend/tests/conversaGrafico.test.mjs`; `backend/tests/ui_pagina_unica.py` (o banner, a navegação abaixo dele, as
  entradas na área e na conversa e o download do modelo) e `ui_modo_escuro.py`.

### 2026-10-23 · Página única: textos territoriais pela estrutura reconhecida (motor e conversa)
- **Antes:**
  - no nível estados, `disponibilidade.espacial.motivo` era fixo: "No nível estados, a distância não se aplica: estados não
    têm um ponto único. Abra os municípios de um estado para usar a análise espacial.";
  - numa planilha com a coluna do grupo igual à das unidades, a recusa dizia "A coluna do província (grupo_territorial)…";
  - na conversa, com uma planilha, algumas orientações citavam a base do Brasil: "“municípios com menos de 1 médico por mil
    habitantes”", "cada município precisa atender a todas", "“a mais de 150 km de Manaus”", "“use Manaus como
    referência”", "“mostre o Pará”" e, na referência que pede a base inteira, "A referência é um município ou um conjunto
    de municípios…".
- **Agora:**
  - o motivo usa os rótulos e o gênero da fonte: "No nível dos estados, a distância não se aplica: os estados não têm um
    ponto único. Abra os municípios de um estado para usar a análise espacial." (numa planilha: "No nível das províncias,
    … Abra os distritos de uma província …");
  - a recusa diz "A coluna da província (grupo_territorial) precisa ser diferente da coluna de distritos e do código.";
  - na conversa, com uma planilha, as orientações usam os nomes dela ("“distritos com menos de 1 médico por mil
    habitantes”", "cada distrito precisa atender a todas", "A referência é um distrito ou um conjunto de distritos: a
    referência não pode ser a base inteira. Diga os distritos pelo nome, por exemplo, “use … como referência”."), e os
    exemplos com nomes da base do Brasil dão lugar às reticências ou a "“mostre todos os distritos”".
- **Permanece:** as regras e as condições de aplicabilidade; na base do Brasil, os textos da conversa são os de sempre; os
  textos do nível `estados`, que nomeiam o nível que só existe na base do Brasil; nada vai ao provedor de IA.
- **Motivo:** pedido do responsável pelo produto de 23/10/2026 (item 2: os textos acompanham a estrutura territorial
  reconhecida, sem texto fixo do Brasil).
- **Classificação:** mudança prevista, só de texto. Escopo: decorre do pedido. Compatibilidade: a SPEC não fixa esses
  textos.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO.md` ("Planilhas enviadas", `rotulos`) e
  `Docs/CONVERSACAO_INCREMENTO_FN.md` ("Planilhas de outros países"); em `test_painel_pagina.py`, a disponibilidade no
  nível estados confere o texto novo (mudou de propósito) e há o teste com distritos, províncias e comunas; em
  `test_conversa_grafico.py`, o teste das orientações com os rótulos da planilha e "todos os estados" (o exemplo da
  orientação da base sem seleção) pondo os estados no gráfico.

### 2026-10-23 · Página única: grupos do mapa (`grupos_mapa`) pedidos junto com a análise
- **Antes:** os grupos por posição (CAP-DIS-02) só vinham com `grupos`, que entram nas notas e na frase-resumo. Não havia como
  pedir os grupos que pintam o mapa sem mudar o que o gráfico e a frase mostram.
- **Agora:** `POST /api/painel` (com `nivel`) aceita `grupos_mapa: {"tipo": "quartis" | "quintis" | "decis"}`, nos dois
  níveis e junto com qualquer chave, inclusive `grupos`:
  - a resposta traz `grupos_mapa` no topo, com a estrutura de `grupos`, e `grupo_mapa` em cada item, com a forma de `grupo`;
  - o cálculo e a memória são os de `grupos` (com as mesmas entradas, um só cálculo);
  - tipo inválido → 422 "Grupos por posição inválidos (grupos_mapa): use {…}.";
  - com menos de duas unidades com valor do indicador, `grupos_mapa` vem `null`, sem recusar o pedido;
  - a chave de execução muda com a opção.
- **Permanece:** sem a opção, a resposta é a de antes (corpos iguais aos do código anterior, conferidos com a base
  versionada); com ela, as notas, as limitações, os domínios, a frase-resumo e a sessão não mudam; `grupos` mantém as regras
  e as mensagens, inclusive a recusa com menos de duas unidades; sem `nivel`, a chave é recusada como as demais da página
  única; nada vai ao provedor de IA.
- **Motivo:** pedido do responsável pelo produto de 23/10/2026: o mapa pinta, sem pergunta, os 5 grupos iguais (quintis), e
  a troca de vista continua sem pedir cálculo novo (RQ-REP-06), por isso os grupos do mapa vêm com a análise.
- **Classificação:** mudança prevista. Escopo: decorre do pedido. Compatibilidade: é o método de CAP-DIS-02, sem método
  novo (Hyndman–Fan tipo 7, mesmos empates e não avaliáveis); o nulo com menos de duas unidades evita derrubar a análise por
  causa da cor do mapa.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO.md` (options, resposta, "Grupos do mapa", frase-resumo, desvios,
  desempenho e "Tendência na janela", com o diagnóstico da tendência); `backend/tests/test_painel_grupos_mapa.py` (novo, com
  a base versionada no job `dados-reais`) e `backend/tests/test_painel_tendencia.py` (novo: cada desfecho de AT-53 conferido
  contra DA-15 e o diagnóstico com a base versionada; o método não muda).

### 2026-10-23 · Página única: modo escuro que segue o aparelho, com a impressão sempre clara
- **Antes:** a página era só clara, em qualquer esquema de cor do aparelho (o documento da interface dizia "A aplicação é
  toda clara; não há modo escuro.").
- **Agora:**
  - com o aparelho no escuro (`prefers-color-scheme: dark`), sem botão, a página inteira fica escura: o aviso de
    privacidade, a estrutura, a fonte dos dados, a área de análise, o gráfico, o mapa e o mapinha, a dica, os painéis, os
    Detalhes, a conversa flutuante, o Histórico e os diálogos; os campos, as listas e as barras de rolagem nativas acompanham
    (`color-scheme`). A troca do esquema no aparelho vale na hora, sem recarregar;
  - superfícies do escuro: página #0d0d0d, cartões #171716, gráfico e mapa #1a1a19 e elevados #232321 (dica, painel das
    funções, conversa, diálogos, menu do Histórico, controles do mapa). Textos, links, avisos (âmbar e rosa) e botões ficam a
    4,5:1 ou mais nas superfícies em que aparecem; o foco visível, a 3:1 ou mais. Os preenchimentos que no claro levam texto
    branco (aba e segmento escolhidos, botões primários, "Li e concordo") ficam claros, com texto escuro;
  - o desenho usa a paleta do escuro, conferida no validador de paletas: série única #1ba3b5; tendência #3987e5, #d95926 e
    #199e70; grupos, faixas e a cor contínua do mapa do escuro (menor) ao claro (maior), de #184f95 a #9ec5f4; a variação com
    o aumento de #1c5cab a #9ec5f4, a redução de #a8431b a #f2ad8c e o zero #45443f; o neutro #5f5e5a nas condições; o anel do
    não avaliável #898781;
  - a impressão é sempre clara, também o gráfico e o mapa, que voltam ao claro no começo da impressão.
- **Permanece:** o modo claro com as cores de antes (alguns tons quase iguais passaram a dividir uma variável, e as sombras
  ficaram em 3 níveis, sem diferença visível); os valores, os pedidos ao motor, os textos, o CSV e todos os `data-testid`; as
  cores continuam só mapeamento visual dos valores do motor; nada vai ao provedor de IA.
- **Motivo:** bloco 5 do plano da rodada de 23/10/2026, com a decisão do responsável pelo produto de 23/10: o modo escuro
  segue o aparelho, sem botão.
- **Classificação:** mudança prevista, só visual. Escopo: decorre do pedido. Compatibilidade: a SPEC não trata do esquema de
  cor, e nenhuma divergência aprovada é contrariada.
- **Documentação e testes:** README (interface e o job `ui-block1`); `Docs/PAINEL_INTEGRADO_INTERFACE.md` e
  `Docs/MAPA_DA_PAGINA_UNICA.md` (seções "Modo escuro"); `frontend/tests/modoEscuro.test.mjs` (novo);
  `backend/tests/ui_modo_escuro.py` (novo, suíte `bloco1`, com o navegador no escuro); ganchos de teste novos: `data-esquema`
  em `mapa-analise` e `esquema` e `superficie` em `window.__adtMapa`.

### 2026-10-23 · Conversa: "ver no mapa" troca a vista do desenho, e "o que esse gráfico mostra?" responde com a frase-resumo do motor
- **Antes:**
  - "ver no mapa" (e o ato `show_map` do intérprete) respondia "Nesta página, a análise acontece no gráfico; o mapa não faz
    parte dela. A distância até uma referência fica na Análise espacial."; "volte ao gráfico" não era reconhecido na tela;
  - o comando `painel` não tinha vista: "mostre o Pará no mapa" mostrava o Pará e ignorava "no mapa";
  - "o que esse gráfico mostra?", "resuma o gráfico", "explique o resultado" e "o que estou vendo?" seguiam para o intérprete
    (local, contextual e, sem resposta local, o provedor de IA); "explique o resultado" usava a explicação do resultado do
    backend;
  - o contexto da conversa não levava a vista, a disponibilidade do mapa nem a frase-resumo.
- **Agora:**
  - "ver no mapa", "mostre no mapa", "abra o mapa" e "agora o mapa" mandam à área o pedido `{ vista: "mapa" }` ("Mostrei o
    mapa no lugar do gráfico. Para voltar, peça “volte ao gráfico”."); "volte ao gráfico", "mostre no gráfico" e "agora o
    gráfico", `{ vista: "grafico" }` ("Voltei ao gráfico. …"). Com o mapa indisponível segundo a área (estados, planilha sem
    coordenadas, visão Séries), nenhum pedido sai, e a resposta é o motivo da área seguido de "Nada mudou no gráfico.";
    `show_map` e `show_chart` têm o mesmo tratamento; "agora a tabela" aponta os Detalhes, abaixo do gráfico ou do mapa;
  - o comando `painel` ganha `vista` (`mapa` ou `grafico`; nula quando não citada): "mostre o Pará no mapa", "onde ficam os
    municípios com menos de 1 médico por mil?", "volte aos municípios no mapa", "a quantidade no gráfico"; a resposta
    acrescenta "Passei para o mapa." (ou "O mapa continua na tela.", "Deixei só o mapa.", "Voltei ao gráfico.", "Deixei só o
    gráfico."). Onde o pedido já decide que o mapa não mostra a análise (estados ou grupos, planilha sem latitude e
    longitude, rotatividade sem coordenadas, visão Séries, ou mapa indisponível segundo a área sem mudança de nível,
    unidades, análise ou visão), a vista não entra, e a resposta diz por quê;
  - "o que esse gráfico mostra?", "resuma o gráfico", "explique o resultado", "o que estou vendo?" e variações próximas, sem
    outro pedido junto, são respondidos na tela com a frase-resumo verificada do motor, como veio; sem ela, "Ainda não há um
    gráfico calculado para resumir."; nada vai ao intérprete nem ao provedor. "Por que…", perguntas de método e "explique de
    forma mais simples" seguem para o backend como antes;
  - o contexto leva `painel_vista`, `painel_mapa_disponivel` e `painel_resumo`; o backend os tira das opções antes do
    pré-exame, do intérprete e do provedor (`CONTEXTO`).
- **Permanece:** trocar de vista é estado visual e não recalcula (RQ-REP-06); a conversa não calcula nada; "volte ao
  resultado anterior" segue como antes; nada da base vai ao provedor de IA.
- **Motivo:** plano da rodada de 23/10/2026, blocos 2 (mapa como segunda vista do gráfico) e 3 (explicação do resultado
  em palavras).
- **Classificação:** mudança prevista. Escopo: decorre do pedido e dos itens do plano. Compatibilidade: a SPEC prevê o mapa
  com coordenadas autorizadas e a síntese ancorada; a frase repetida é a do motor, ancorada no resultado (RQ-QUA-07,
  RQ-REP-09); a troca de vista é estado visual (RQ-REP-06). Desfaz em parte a resposta de 22/10/2026 ("o mapa não faz parte
  da página").
- **Documentação e testes:** README (conversa); `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` e
  `Docs/CONVERSACAO_INCREMENTO_FN.md`; `frontend/tests/conversaGrafico.test.mjs` (a asserção "o mapa não faz parte dela" muda
  de propósito); `backend/tests/test_conversa_grafico.py` (vista nos comandos compostos, sem mapa, chaves fora do pré-exame,
  do intérprete e do provedor nas duas rotas); `backend/tests/ui_conversa_grafico.py` (suítes `conversa` e
  `gemini-simulado`; o passo "Quero ver no mapa." nos estados muda de propósito).

### 2026-10-23 · Área de análise: ajustes dentro de cada análise, o mapa como segunda vista do gráfico (com o lado a lado e o mapinha) e a frase-resumo do motor
- **Antes:**
  - indicador, competência, categoria, as opções da família e a escala ficavam numa linha solta abaixo das abas, igual para
    todas as análises (o indicador aparecia até na rotatividade, onde não tem efeito); numa planilha sem população, Densidade
    continuava clicável;
  - desde 22/10/2026, a página única não tinha mapa: a análise era só o gráfico de bolhas; a dica da bolha não mostrava onde
    fica a unidade;
  - não havia frase-resumo na tela, e o arquivo de método começava pelo título.
- **Agora:**
  - **Ajustes dentro da análise:** cada aba se liga a um painel de ajustes (`analise-ajustes`) com só o que vale para ela:
    Distribuição (indicador, categoria, competência, grupos e faixas), Análise espacial (indicador, categoria, competência,
    referência), Tendência (indicador, categoria, janela e a visão Classes | Mudança | Séries), Rotatividade (períodos e
    categoria, sem indicador) e, nos estados, indicador, competência, grupos e faixas. O indicador é um só e acompanha a troca
    de aba; numa planilha sem população, Densidade fica desligada, com o motivo, e um pedido da conversa por densidade fica na
    quantidade. A Escala foi para a barra junto do desenho, só quando se aplica.
  - **Vista do desenho:** Gráfico | Mapa | Lado a lado (este só com a janela de 1.600 px ou mais; ao estreitar, volta ao
    mapa), em `data-desenho` da área; o gráfico é a vista inicial; a escolha vale para a sessão e entra no Histórico, que
    reabre a análise na vista em que foi guardada. O mapa fica desligado, com o motivo, nos estados (os estados não têm um
    ponto; atalho "Ver os municípios no mapa"; os ladrilhos dos estados não foram aprovados), numa planilha sem latitude e
    longitude e na visão Séries. Convite "Ver onde ficam no mapa" depois das Condições e na Análise espacial. A troca entre o
    gráfico e o mapa desloca as bolhas até os pontos (sem movimento reduzido e com até 400 itens; senão, é direta).
  - **Mapa** (`MapaAnalise.tsx`, sobre o desenho do mapa antigo): os pontos são as coordenadas autorizadas de
    `POST /api/painel/mapa` (sede municipal do IBGE na base do Brasil; latitude e longitude da planilha, no referencial
    informado), e a nota diz que a posição é só para o desenho; as demais unidades da fonte ficam ao fundo, em cinza claro;
    tamanho com área proporcional (população na densidade, quantidade na quantidade, coorte inicial na rotatividade); cor da
    camada do gráfico (grupos, faixas, condições, ordem, classes ou variação), contínua (linear por padrão; logarítmica só por
    escolha e com valores positivos; a legenda diz que a cor não é classe nem limiar e marca o Brasil só como contexto) ou,
    sem cor escolhida, neutra, com a pergunta "Como pintar o mapa?" (quintis do motor como recomendação, faixas, cor contínua
    ou condições, conforme a análise); a régua e os filtros esmaecem o que fica fora, sem esconder; membros de conjuntos com
    anel escuro; a referência com a mira do gráfico; ligações tracejadas dos marcados (até 30) até a referência mais próxima,
    "ligação ilustrativa, não é trajeto"; faixas de distância não viram cor (RQ-REP-02 não lista CAP-ESP-03) e não há círculos
    de distância; navegação do mapa antigo (botões, arrasto, Ctrl + roda, pinça, duplo clique, teclado e busca por nome),
    mapinha no canto com zoom e a mesma dica do gráfico; unidades sem coordenada válida entram em Não avaliáveis (aspecto
    "mapa"), com o motivo do motor.
  - **Etapa 2 do mapa:** com o mapa disponível, a dica da bolha de um município mostra o mapinha com o destaque ("onde
    fica?"); no lado a lado, o item sob o mouse num desenho ganha o anel no outro; na rotatividade de uma planilha com
    coordenadas, o mapa pinta a permanência da coorte inicial (0 a 100%).
  - **Frase-resumo do motor** (`analise-resumo`, `aria-live`) logo abaixo do subtítulo, só quando fala do indicador à vista;
    entra na impressão (que sai com a vista em exibição; no lado a lado, as duas) e no arquivo de método. O contexto da
    conversa leva a vista, a frase e a disponibilidade do mapa.
- **Permanece:** todo número vem do motor; trocar a vista ou a cor do mapa não pede nada novo (RQ-REP-06); nenhuma classe,
  quantil, contagem ou posição é criada na tela; logarítmica só por escolha; estados não têm ponto; todos os `data-testid`
  de antes e o CSV não mudam; a tabela dos Detalhes continua o caminho acessível; nada da base vai ao provedor de IA.
- **Motivo:** plano da rodada de 23/10/2026 (blocos 1, 2 e 3 e a etapa 2 do mapa), aprovado pelo responsável pelo produto,
  com as decisões de 23/10: o mapa pergunta como pintar; a régua esmaece no mapa; sem ladrilhos dos estados (o adendo não
  foi aprovado).
- **Classificação:** mudança prevista. Escopo: decorre do pedido. Compatibilidade: a SPEC prevê o mapa com geometria
  autorizada (CAP-REP-03, RQ-REP-07, RQ-REP-10), o painel simples (RQ-REP-08) e a síntese ancorada; cor contínua e tamanho
  são mapeamento visual contínuo de valores existentes (Parte 13). Desfaz em parte a remoção do mapa de 22/10/2026.
- **Documentação e testes:** README; `Docs/PAINEL_INTEGRADO_INTERFACE.md`; `Docs/MAPA_DA_PAGINA_UNICA.md` (novo); a nota
  inicial de `Docs/BLOCO3_MAPAS_VISUALIZACOES.md`; `frontend/tests/areaDeAnalise.test.mjs` e `frontend/tests/mapa.test.mjs`
  (novos); `backend/tests/ui_area_de_analise.py`; `backend/tests/ui_mapa.py` (novo, na suíte `base-versionada`).

### 2026-10-23 · Página única: desempenho sem mudar números; respostas grandes comprimidas
- **Antes:** no ambiente de medição desta rodada, "com tudo" sobre os 5.570 municípios levava 1,98 s; a tendência de 11 junhos
  com condições, 1,03 s; as respostas grandes (até 13,4 MB) iam sem compressão.
- **Agora:** 0,76 s e 0,53 s no mesmo ambiente (mediana de 10 pedidos depois do primeiro; tabela em `Docs/PAINEL_INTEGRADO.md`).
  O motor reaproveita entre pedidos o que não mudou (distâncias, condições, grupos, faixas, ordenação, tendência por item e a
  linha de contexto, pela memória da versão); a distribuição é montada em bloco; a variação exata usa inteiros, com o mesmo
  valor de `temporal_change.change`; respostas a partir de 64 KB vão com gzip para quem aceita (10,7 MB → 2,2 MB).
- **Permanece:** números, textos e chaves de execução (corpos idênticos ao do código anterior, conferidos por SHA-256 nos
  casos medidos e em outras 76 respostas); o contrato (nenhum campo saiu); a integridade conferida a cada pedido; planilhas
  nunca guardadas. Ficam acima da meta o primeiro pedido com tendência de todos os municípios (cálculo frio) e o tamanho das
  respostas com tendência.
- **Motivo:** bloco 4 do plano da rodada de 23/10/2026 (meta de 0,4 a 0,8 s).
- **Classificação:** os resultados não mudam; muda o transporte (`Content-Encoding: gzip`), e o corpo descomprimido é o mesmo.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO.md` (Desempenho); `test_painel_desempenho.py` (novo); `bench_painel.py`
  (medição, fora do CI).

### 2026-10-23 · Página única: frase-resumo do motor (`resumo`)
- **Antes:** a resposta da página única não dizia em palavras o que o gráfico mostra; a frase verificada existia só em
  `/api/analyze` (decisão D7).
- **Agora:** toda resposta com `nivel` traz `resumo` (`texto`, `partes`, `segmentos`, `contagens`, `nota`). A frase usa só
  cópias conferidas da própria resposta (contagens e extremos vêm do motor) e cobre as análises pedidas: distribuição, grupos
  e faixas, mudança, análise espacial (com a nota da linha reta), tendência ou o bloqueio, condições, comparação,
  rotatividade (em %), a ressalva dos conjuntos, a nota da fonte estadual e a taxa do Brasil só como contexto. Exemplo: "Em
  junho de 2024, o gráfico tem 62 municípios. Entre os municípios, a densidade vai de 0,36 a 2,15 por 1.000 habitantes; …".
- **Permanece:** nenhum número muda nem é calculado na frase; as regras de léxico da D7 (nunca "acima" ou "abaixo"); nada vai
  ao provedor; uma falha omite o campo sem derrubar a resposta; o contrato de 21/10 (sem `nivel`) não muda.
- **Motivo:** bloco 3 do plano da rodada de 23/10/2026.
- **Classificação:** mudança prevista; a SPEC prevê a síntese ancorada.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO.md` (Frase-resumo); `test_painel_resumo.py` (novo); o conjunto `TOP` de
  `test_painel_pagina.py` ganha `resumo` (muda de propósito).

### 2026-10-23 · Página única: coordenadas do mapa (`POST /api/painel/mapa`)
- **Antes:** as coordenadas autorizadas só eram usadas por dentro, nas distâncias da análise espacial; não havia rota de mapa.
- **Agora:** `POST /api/painel/mapa` (mesmo formulário de `/api/painel/referencias`; opções `competencia`, `categoria`,
  `premissas` e `rotulos`) devolve `{competencia, referencial, pontos, sem_coordenada}` com todas as unidades do catálogo na
  competência, na ordem do código e com os mesmos ids de `/api/painel`. Base do Brasil: a sede municipal em SIRGAS 2000, com
  a camada complementar governada. Planilhas: latitude e longitude no `crs` confirmado (SIRGAS 2000 ou WGS 84); sem `crs`, a
  pendência da análise espacial; sem colunas de coordenadas, 422 com o motivo. Sem coordenada válida (ou sem registro na
  competência), a unidade vai em `sem_coordenada`, com o motivo e o código.
- **Permanece:** as coordenadas, as premissas e a camada são as da análise espacial, sem cálculo novo; estados não têm ponto;
  nada vai à sessão nem ao provedor; `/api/painel` e `/api/painel/referencias` não mudam.
- **Motivo:** bloco 2 do plano da rodada de 23/10/2026 (o mapa como segunda vista do gráfico).
- **Classificação:** mudança prevista; a SPEC prevê o mapa com geometria autorizada (CAP-REP-03, RQ-REP-07). Desfaz em parte
  a remoção de 22/10/2026.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO.md` (Rota 3); `test_painel_mapa.py` (novo, com a base versionada no job
  `dados-reais`).

### 2026-10-22 · Página única: o painel Colunas pergunta quem são os trabalhadores, e a troca do indicador redesenha o eixo
- **Antes** (commits `ef58a33` e `6ec1ef4`, ainda não aprovados no CI):
  - o painel Colunas não tinha o objeto da análise (ele saiu com a preparação): numa planilha sem coluna de categoria, o
    gráfico recusava com "Informe o objeto de análise: a profissão ou o conjunto de trabalhadores da força de trabalho em
    saúde.", sem campo para responder;
  - com a memória da tela sem o indicador, trocar densidade e quantidade não pedia nada ao motor, mas o eixo Y continuava no
    indicador do último pedido.
- **Agora:**
  - sem coluna de categoria, o painel Colunas pergunta "Quem são os trabalhadores contados?" (por exemplo, médicos); o texto
    vai como objeto da análise (`category_constant`) ao pré-exame, à conversa e ao gráfico, como na preparação de antes, e
    dá nome à categoria no título; sem ele, "Começar a análise" lista "Diga quem são os trabalhadores contados, por exemplo,
    médicos ou enfermeiros.";
  - o eixo e as bolhas seguem o indicador escolhido, salvo quando o pedido depende dele (grupos, faixas, tendência,
    comparação ou ordenação pela variação), em que o novo indicador pede o gráfico de novo.
- **Permanece:** com coluna de categoria, nada é perguntado; o objeto reconhecido pelo catálogo (médicos, enfermagem…)
  continua registrado como `fts_scope_recognized`; nada vai ao provedor de IA.
- **Motivo:** a quarta execução do CI (roteiros `ui_conversa_grafico.py`, planilha "condados.csv", e `ui_area_de_analise.py`,
  troca do indicador) mostrou os dois pontos. O defeito estava no produto: faltava o campo que o motor exige, e o desenho
  usava a presença do indicador no pedido, que agora vai sempre. Classificação: correção dentro do escopo da página única,
  compatível com a SPEC (o objeto da análise é sempre informado, nunca presumido).
- **Documentação e testes:**
  - **Documentação:** README e `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (painel Colunas).
  - **Testes:**
    - `paginaUnica.test.mjs`: a pendência e a premissa do objeto, com e sem coluna de categoria; o teste das pendências muda
      de propósito (a planilha sem categoria passa a pedir o objeto);
    - `painel.test.mjs`: quando o pedido depende do indicador;
    - `ui_conversa_grafico.py` muda de propósito: a planilha de condados, sem categoria, informa "médicos" antes de começar.

### 2026-10-22 · Página única: as colunas escolhidas da planilha chegam ao gráfico, e trocar o indicador não recalcula
- **Antes** (commits `ef58a33` e `75a893c`, ainda não aprovados no CI):
  - numa planilha, as colunas escolhidas pela pessoa no painel Colunas iam ao pré-exame (`confirmed_roles`), mas não ao gráfico:
    com uma coluna que o motor não reconhece pelo nome ("condado"), o gráfico recusava com "Escolha a coluna de Território no
    seletor…";
  - com `indicador` em todo pedido, trocar densidade e quantidade pedia o gráfico de novo, mesmo quando a resposta já trazia os
    dois valores; uma pendência de papel confirmado gravava um texto em `confirmed_roles`, que é uma lista.
- **Agora:**
  - as colunas escolhidas no seletor vão em `premissas.confirmed_roles` em todo pedido da planilha, como no pré-exame (D1: a
    escolha no seletor substitui a confirmação); o papel confirmado numa pendência entra nessa lista;
  - sem grupos, faixas, tendência, comparação ou ordenação pela variação, trocar o indicador usa a resposta já recebida, sem
    pedir nada ao motor; o pedido enviado continua com o indicador em exibição.
- **Permanece:** o grupo territorial não é papel do motor comum (vai no mapeamento do gráfico e, no pré-exame, em
  `hierarchy_columns`); nada vai ao provedor de IA.
- **Motivo:** a terceira execução do CI (roteiros `ui_conversa_grafico.py`, planilha "condados.csv", e `ui_area_de_analise.py`,
  troca do indicador) mostrou os dois pontos. O defeito estava no produto: a tela não mandava as escolhas da pessoa ao gráfico,
  e a memória da tela tratava o indicador como parte de todo pedido. Classificação: correção dentro do escopo da página única,
  compatível com a SPEC e com a divergência aprovada D1.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` e `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`.
  - **Testes:**
    - `ui_pagina_unica.py` muda de propósito: as premissas da planilha de distritos passam a trazer `confirmed_roles:
      ["territory"]`, a coluna escolhida pela pessoa;
    - `paginaUnica.test.mjs` ganha as colunas escolhidas nas premissas;
    - `painel.test.mjs` ganha a chave da memória sem o indicador quando ele não muda a resposta.

### 2026-10-22 · Página única: a planilha enviada abre com todas as unidades no gráfico
- **Antes** (commit `ef58a33`, ainda não aprovado no CI): depois de "Começar a análise", a área de uma planilha abria sem
  nenhuma unidade marcada ("Marque os distritos na lista de territórios para ver o gráfico."), e nada era pedido ao motor.
- **Agora:** a planilha abre com todas as unidades marcadas, e o gráfico aparece logo depois de "Começar a análise"; a lista
  das unidades (e dos grupos, com a coluna-mãe) continua à vista para restringir. Na base do Brasil, a porta de entrada
  continua os 27 estados.
- **Permanece:** sem nenhuma unidade marcada, nada é pedido ao motor; as planilhas não têm bolhas de grupo; o modo leve vale
  para planilhas grandes.
- **Motivo:** a segunda execução do CI (roteiro `ui_conversa_grafico.py`, passo da planilha "condados.csv") mostrou a
  diferença entre as frentes: a estrutura da página (roteiros `ui_pagina_unica.py` e `ui_conversa_grafico.py`) espera o gráfico
  logo após "Começar a análise", e a área esperava a escolha das unidades. Sem estados nem bolhas de grupo, a visão geral da
  planilha são todas as unidades, como os estados na base do Brasil ("a mesma lógica", decisão do responsável de 22/10/2026).
  Classificação: correção dentro do escopo da página única, compatível com a SPEC.
- **Documentação e testes:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (abertura da planilha); `painel.test.mjs` (a planilha abre
  com todas as unidades e a base do Brasil sem nenhuma); os roteiros de navegador não mudam.

### 2026-10-22 · Página única: a comparação pendente volta na conversa, e o Histórico reabre sem recalcular
- **Antes** (commits `22e0e28` e `ef58a33`, ainda não aprovados no CI):
  - "compare Manaus" (um nome só) respondia "Identifiquei MANAUS (AM). Para comparar, diga dois ou três nomes no mesmo
    pedido…", sem guardar a pendência: a mensagem seguinte ("Tefé e Parintins") só mostrava esses municípios;
  - reabrir pelo Histórico uma análise igual ao estado inicial da área (os estados) pedia o gráfico de novo ao motor.
- **Agora:**
  - "compare Manaus" pergunta "Identifiquei MANAUS (AM). Com qual outro município você quer comparar? Diga um ou dois nomes.
    Nada mudou no gráfico.", com `pending_operation: "comparisons"` e `pending_ids`; a tela devolve a pendência na mensagem
    seguinte (`conversation_pending_ids`, que não vai ao provedor de IA), e "Tefé e Parintins" completa a comparação com
    Manaus. Outro comando ou uma pergunta não completam a pendência, e um pedido aplicado ao gráfico a encerra;
  - o Histórico reabre a análise como estava, sem pedir nada ao motor, também quando ela é igual ao estado inicial.
- **Permanece:** a comparação de 2 ou 3 itens; nada da base vai ao provedor de IA; o Histórico guarda a resposta do motor.
- **Motivo:** a primeira execução do CI da página única (roteiros `ui_conversa_grafico.py` e `ui_pagina_unica.py`) mostrou que
  a continuação da conversa, que já existia antes da página única ("pendências da conversa continuam",
  `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`), e a reabertura sem recálculo não funcionavam. O defeito estava no produto: a
  conversa nova não guardava a pendência, e a área agendava o pedido inicial antes de restaurar o estado salvo. Classificação:
  correção dentro do escopo da página única, compatível com a SPEC.
- **Documentação e testes:**
  - **Documentação:** `Docs/CONVERSACAO_INCREMENTO_FN.md` (comparar com um nome só).
  - **Testes:**
    - `test_conversa_grafico.py` muda de propósito (a resposta de "compare Manaus" passou a ser a pergunta com a pendência) e
      ganha a continuação, a recusa da pendência com outro comando e a comparação explícita que a substitui;
    - `ui_area_de_analise.py` passa a esperar `nivel` e `indicador` em todo pedido (mudança de propósito da integração);
    - os roteiros `ui_conversa_grafico.py` e `ui_pagina_unica.py` não mudam.

### 2026-10-22 · WGS 84 como segundo referencial das coordenadas, além do SIRGAS 2000 (Adendo REF-20261022 da SPEC)
- **Antes:**
  - o motor só aceitava o SIRGAS 2000 (`SIRGAS2000` e os apelidos de D24); `WGS84` era "não suportado" (422 na distância e na
    referência mais próxima; mapa com a pendência `REFERENCIAL_NAO_SUPORTADO`; pendência do gráfico com as opções
    `["SIRGAS2000"]`);
  - no painel "Colunas", o referencial das coordenadas tinha "SIRGAS 2000", "Outro referencial" e "Não sei"; só o SIRGAS 2000
    virava a premissa `crs`.
- **Agora:**
  - **Motor:** o conjunto de referenciais aceitos é {SIRGAS2000, WGS84}. `WGS84`, `WGS 84`, `WGS-84` e `WGS_84` (só variação
    de caixa e espaços nas pontas) viram `WGS84`; "WGS 1984", "EPSG:4326" e outros nomes continuam não suportados. A distância
    (análise espacial, referência mais próxima, critérios com distância e o gráfico) é calculada no elipsoide do referencial
    informado: GRS80 no SIRGAS 2000 e WGS 84 no WGS 84 (a = 6.378.137 m, 1/f = 298,257223563), sem converter coordenadas de
    um no outro. O método e a nota do resultado citam o referencial e o elipsoide usados. As mensagens de referencial não
    suportado e a pendência do gráfico passam a citar os dois (`opcoes: ["SIRGAS2000", "WGS84"]`).
  - **Base do Brasil:** continua em SIRGAS 2000 (premissa do perfil oficial, com a camada complementar no mesmo
    referencial). Outro referencial informado para ela não é usado, pois exigiria transformação: 422 com "As coordenadas da
    base do Brasil estão no referencial SIRGAS 2000, e o sistema não converte um referencial em outro. Use SIRGAS 2000 nesta
    base."; no mapa, a pendência nova `REFERENCIAL_INCOMPATIVEL`.
  - **Painel "Colunas":** o seletor oferece "SIRGAS 2000" (`SIRGAS2000`) e "WGS 84" (`WGS84`), além de "Outro referencial" e
    "Não sei", com a explicação: "Informe o referencial em que as coordenadas foram coletadas: SIRGAS 2000 ou WGS 84. O
    sistema não converte um no outro. Com outro referencial, ou sem saber qual é, a análise espacial fica indisponível: nada é
    presumido."; o referencial informado segue como está na premissa `crs`; com outro, ou "Não sei", o motivo passa a "Só os
    referenciais SIRGAS 2000 e WGS 84 são admitidos; com outro, ou sem saber qual é, nada é presumido.".
- **Permanece:** nenhum referencial é presumido (sem referencial, a pendência `REFERENCIAL_GEODESICO`); nenhuma transformação
  entre referenciais (RQ-DAD-27); a limitação DISTANCIA_GEODESICA_DIRETA; a camada geográfica complementar só em SIRGAS 2000;
  nada vai ao provedor de IA. Para o SIRGAS 2000, distâncias, notas e chaves de execução não mudam.
- **Motivo:** decisão do responsável pelo produto em 22/10/2026, para planilhas de outros países: à pergunta "quer que eu
  inclua o WGS 84 como referencial aceito no adendo da SPEC?", respondeu "certo. aceito wgs 84". Classificação: mudança
  prevista, incorporada à SPEC pelo Adendo REF-20261022 (CFG-MET, seção 4.4.5; RQ-DAD-26; CAP-ESP-01; AT-51, AT-108 e AT-143),
  no fim de `IMPLEMENTATION_SPEC.md`, sem mexer no corpo (conferido pelo catálogo CFG-DOC). As formas literais do catálogo
  CFG-DOC que enumeram {SIRGAS2000} continuam as do corpo, como no Adendo BOL-20261021.
- **Documentação e testes:**
  - **Documentação:** README, `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`, `Docs/BLOCO2_ETAPA1_REFERENCIAS_PROXIMIDADE.md`,
    `Docs/BLOCO3_MAPAS_VISUALIZACOES.md`, `Docs/DADOS_BRASIL_VALIDACAO.md`, `Docs/PAINEL_INTEGRADO.md` e
    `Docs/PAINEL_INTEGRADO_INTERFACE.md`.
  - **Testes mudados de propósito** (o comportamento mudou; o defeito não está no produto nem no teste): nos testes que usavam
    `WGS84` como exemplo de referencial não suportado, o exemplo passa a `SAD69`, que continua recusado com a mesma verificação
    (`test_audit_integrity.py`, `test_nearest_reference.py`, `test_representation.py`, `test_geo_complement.py` e
    `test_painel_pagina.py`, que também espera as duas opções na pendência); `nearest_exact` e `nearest_exhaustive` recebem o
    referencial (`crs`), e a busca exata é conferida contra a exaustiva nos dois elipsoides.
  - **Testes novos:** elipsoide WGS 84 conferido com Vincenty independente; apelidos de `WGS84` na referência mais próxima e na
    análise espacial, com a distância do elipsoide WGS 84; mapa de planilha em WGS 84; base do Brasil com `WGS84` recusada (422
    e `REFERENCIAL_INCOMPATIVEL`); gráfico de planilha em WGS 84 igual a `/api/analyze`; nomes fora dos apelidos ("WGS 1984",
    "EPSG:4326") recusados. Frontend: `paginaUnica.test.mjs` (os quatro valores do seletor, a premissa `crs: "WGS84"`, a análise
    espacial disponível com o WGS 84 e o motivo novo) e o roteiro `ui_pagina_unica.py`.

### 2026-10-22 · Página única: a tela, o motor e a conversa ligados (integração das quatro frentes)
- **Antes:** as quatro partes da página única (motor do gráfico, área de análise, estrutura da página e conversa) foram feitas
  em paralelo, cada uma sobre o contrato comum, e não se falavam em alguns pontos.
- **Agora:**
  - **Pedido ao motor:** a área manda `nivel` e `indicador` em todo pedido (sem `nivel`, o motor responde no formato de 21/10,
    que não conhece as chaves da página única). Nas planilhas, as premissas do painel Colunas vão em todo pedido; sem população
    associada, o indicador começa na quantidade. Na base do Brasil, nenhuma premissa vai ao motor.
  - **Leitura da resposta:** o membro mais próximo com empate (`empate`), o estado de cada condição com o texto da definição do
    topo, os limites das faixas em texto decimal, a comparação com `maior` e `menor` em ids e a diferença `{a, b, relacao,
    diferenca}`, e o motivo da tendência em texto com o código entre parênteses.
  - **Conversa:** cada pedido leva o estado do gráfico (`painel_indicador`, `painel_nivel`, `painel_municipios`,
    `painel_competencia`, `painel_janela` e `painel_referencia`); antes de o gráfico informar o contexto, `painel_familia` vai
    nulo, e a conversa responde no formato do gráfico. Numa planilha, os nomes da unidade e do grupo (`rotulos`) vão à conversa,
    não ao pré-exame. Os comandos de grupos ("divida em quintis") e de referência por critério ("a de maior densidade como
    referência", que abre a lista de candidatos nessa ordem, com a escolha da pessoa) passam a mudar o gráfico.
  - **Textos que citavam telas que saíram:** a pergunta do período não confirmado ("Deseja revisar o período?", antes "…na
    preparação?"); as linhas idênticas ("Escolha remover as cópias nesta análise ou corrija a base.", antes "Em «Linhas
    idênticas», escolha…"); a leitura de resultado ("Recorte do resultado diferente da análise atual.", antes "…da preparação
    atual."); a pendência de recorte da conversa ("…escolha o recorte.", antes "…escolha o recorte na preparação."); e a recusa
    de planilha no formato de 21/10 do gráfico, que passa a indicar o formato da página única, com `nivel`.
  - **Saem, sem uso:** o invólucro de transição `PainelIntegrado.tsx` e o catálogo das 12 análises (`analysisCatalog.ts`), com o
    seu teste unitário.
- **Permanece:** todo número vem do motor; nada da base nem as chaves do contexto do gráfico vão ao provedor de IA; o formato de
  21/10 de `/api/painel` continua para quem o usa.
- **Motivo:** integração da página única de análise, decidida pelo responsável pelo produto em 22/10/2026. Classificação:
  mudança prevista, no escopo do contrato da página única e compatível com a SPEC e com as divergências aprovadas.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (opções enviadas, planilhas e campos da resposta),
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (contexto da conversa e comandos novos) e `backend/tests/legado/README.md`.
  - **Testes unitários:** `painel.test.mjs` (`nivel` e `indicador` em todo pedido, mudados de propósito porque o pedido mudou;
    planilha sem população; premissas da fonte; grupos e referência por critério vindos da conversa; resposta no formato do
    motor), `conversaGrafico.test.mjs` (o estado do gráfico nas opções da conversa e `painel_familia` nulo, mudados de propósito;
    grupos no comando) e `paginaUnica.test.mjs`. Sai `analysisCatalog.test.mjs`, com o módulo, sem uso na página única.
  - **Roteiros de navegador:** `ui_pagina_unica.py`, `ui_area_de_analise.py` e `ui_conversa_grafico.py`, nas suítes de sempre.

### 2026-10-22 · Página única de análise: estrutura, fonte dos dados e conversa; saem as telas clássicas
- **Antes:**
  - a navegação tinha cinco ações (Início, Nova sessão, Nova análise, Histórico e Resultados). Com a base do Brasil, a página
    principal era o gráfico de bolhas, e "Todas as análises" e "Outras análises" levavam ao fluxo clássico: o catálogo de 12
    análises, a preparação (Categoria, Período, Abrangência territorial, Indicador e condições), os resultados em abas (Mapa,
    Gráficos e Tabela), a investigação progressiva e os diagnósticos compostos;
  - a escolha dos dados ficava no início ("Usar dados do Brasil" e "Importar seus dados"), e no chat só depois da primeira
    mensagem; as colunas de uma planilha eram escolhidas na preparação de cada análise;
  - "Nova análise" abria as modalidades ou a escolha entre análise independente e composição;
  - a conversa preparava a análise, e o cálculo dependia de uma ação na preparação; "agora a tabela" e "ver no mapa" abriam as
    abas do resultado.
- **Agora:**
  - **Página única.** Primeiro, o aceite de privacidade. No alto, o nome do agente e a navegação: Nova sessão, Nova análise e
    Histórico (saem "Início" e "Resultados"). Logo abaixo, a fonte dos dados: "Dados do Brasil" ou "Enviar meus dados", com o
    resumo da fonte em uso (por exemplo, "Dados do Brasil · Medicina · jan/2014 a jun/2024") e "Trocar". Depois, a área de
    análise, registrada à parte com o motor do gráfico e a conversa no motor (mesmo pedido).
  - **Fonte dos dados.** A base do Brasil e as planilhas passam por `/api/inspect`; com a base pronta, o gráfico começa pelos
    estados. Arquivo com várias abas: a escolha da aba. Planilha: o painel curto "Colunas" pede só o que falta, com a sugestão
    no topo, marcada "(sugerida)", nunca usada sem escolha (D1):
    - papéis: unidade territorial, código, grupo territorial (`grupo_territorial` no `mapping` da área; ao pré-exame e à
      conversa, em `hierarchy_columns`), período, categoria, quantidade, população, latitude, longitude e identificador
      individual; unidade territorial, período e quantidade são obrigatórios;
    - o que a quantidade conta (pessoas, vínculos, postos ou outra unidade, descrita);
    - os nomes da unidade e do grupo, no singular e no plural, sugeridos pelo nome da coluna ("distrito" e "distritos",
      "província" e "províncias"; `FonteDados.rotulos`). Com uma planilha, nenhum texto da estrutura e da conversa diz
      "município"; na base do Brasil, município/municípios e estado/estados;
    - com coordenadas, o referencial: só o SIRGAS 2000 é admitido; outro, ou "Não sei", deixa a análise espacial
      indisponível, com o motivo, sem presumir;
    - o que a planilha permite: cada análise sem os dados de que precisa fica indisponível, com o motivo.
  - **Histórico e sessão.** "Nova análise" guarda a análise em exibição no Histórico e volta ao começo do gráfico com os
    mesmos dados. O Histórico lista as análises da sessão e reabre cada uma como estava, sem recalcular; as de outra fonte
    ficam listadas, desabilitadas, com o motivo. "Nova sessão" pede confirmação e oferece o CSV (valores do motor, em
    precisão integral) e a impressão da análise em exibição.
  - **Conversa.** A caixa flutuante com o rosto do agente fica sempre na página. Na abertura, aberta e mais larga, ela pergunta
    o que analisar e mostra "Dados do Brasil" e "Enviar meus dados"; a escolha também vale por mensagem. Cada pedido leva em
    `options` o contexto do gráfico (territórios na tela, família, indicador e competência). O campo `painel` da resposta vira
    um pedido para a área, com um identificador novo a cada comando; antes dos dados, o pedido fica guardado e segue quando o
    gráfico fica pronto. Ambiguidades: alternativas em botões. "Agora a tabela" aponta os Detalhes, abaixo do gráfico; "ver no
    mapa" explica que o mapa não faz parte da página; "volte ao resultado anterior" reabre a análise anterior do Histórico, sem
    recalcular.
  - **Saem do produto** (remoções de funções):
    - o catálogo de 12 análises, "Todas as análises" e "Outras análises";
    - a preparação: as caixas Categoria, Período, Abrangência territorial e Indicador, as condições específicas, o construtor
      de critérios, a Hierarquia territorial, "Linhas idênticas", os componentes desagregados, o objeto de análise, "Retomar
      parâmetros" e "Usar como municípios-alvo";
    - os resultados em abas (Mapa, Gráficos e Tabela): o cabeçalho do resultado, os cartões de destaque, o mapa de pontos, as
      barras e linhas, o pirulito do ranking, a faixa da distribuição, os halteres, os pequenos múltiplos, os selos e o filtro
      por família da tendência e "Baixar registro técnico (JSON)";
    - a investigação progressiva: diagnósticos compostos, análise independente e composição, "Destacar seleção nesta análise",
      "Usar seleção na próxima análise" e os controles lembrados por resultado;
    - os componentes e modelos usados só por essas telas: `ChatAnalysisCarousel`, `ContextConfig`,
      `ConversationalPreparation`, `CriteriaBuilder`, `CriteriaResults`, `DataResolution`, `DistributionResults`,
      `InvestigationOverview`, `InvestigationViewState`, `PeriodSelection`, `PreparationPanel`, `PreviousAnalyses`,
      `ReferenceSetup`, `RequirementChecklist`, `ResultCharts`, `ResultHeader`, `ResultTable`, `ResultVisuals`,
      `ResultWorkspace`, `TerritorialScopeSelector`, `TerritoryMap`, `TrendVisuals` e `WelcomeHero` (`.tsx`); `criteriaTree`,
      `curatedPreparation`, `diagnostics`, `headerModel`, `investigation`, `preparationReadiness`, `representation`, `trend`,
      `visualModels`, `workspaceNavigation` e `analysisCatalog` (o catálogo das 12 análises) (`.ts`).
- **Permanece:**
  - o motor e a API: `/api/analyze` e as capacidades, `/api/inspect`, `/api/preflight`, `options.abrangencia` e
    `metadata.representacao`; todos os números vêm do motor;
  - a conversa local e com o Gemini (`/api/exploration/interpret`, `/api/llm/interpret-context`, `/api/llm/interpret` e
    `/api/brazil/description`), os esclarecimentos, a sessão de 1.800 s e a privacidade; nada da base vai ao provedor de IA;
  - o aceite de privacidade, "Nova sessão" com confirmação, a falha ao encerrar, que mantém a tela, e a revogação da sessão;
  - a caixa da conversa arrastável (mouse, teclado, posição guardada e minimizar), agora com a abertura mais larga;
  - `territorialScope.ts`, `TerritorialSelection.tsx`, `useNarrow.ts`, `conversationSession.ts`, `BrandAvatar.tsx`,
    `periods.ts` e `fieldChoices.ts`, com os seus testes;
  - os dados versionados.
- **Motivo:** decisão do responsável pelo produto em 22/10/2026: "Eu só quero entrar por aquela linha, por aquele gráfico" e
  "Aproveitar a tela, funcionalidades antigas, se elas não vão contribuir para esse tipo de processo de análise e de
  visualização, eu não quero. Aí a gente precisa reestruturar." No mesmo dia, ele pediu que as planilhas de outros países
  (distritos, condados, províncias) funcionem com os nomes delas e com a pergunta do referencial das coordenadas.
  Classificação: mudança grande e prevista, aprovada pelo responsável em 22/10/2026, com as remoções listadas acima.
  - Escopo: o pedido.
  - Compatibilidade:
    - a interface é independente das diretrizes de UX da SPEC (README), e o gráfico segue o Adendo BOL-20261021;
    - a SPEC só admite o SIRGAS 2000: outro referencial deixa a análise espacial indisponível, sem presumir;
    - a decisão D1 (nenhuma confirmação de colunas) continua valendo no painel "Colunas";
    - nenhuma divergência aprovada é contrariada.
- **Documentação e testes:**
  - **Documentação:** README (interface, fonte dos dados, planilhas, conversa, testes e os trechos das capacidades que
    descreviam a tela clássica), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (reescrito para a página única),
    `Docs/SEMANTIC_BRIDGE_ADAPTACOES.md`, `Docs/CONVERSACAO_INCREMENTO_FN.md`, `Docs/DADOS_BRASIL_VALIDACAO.md`,
    `Docs/MODELO_TERRITORIAL.md`, `Docs/OTIMIZACAO_LATENCIA.md` e a nota da página única nos documentos que descreviam as
    telas clássicas (`ABRANGENCIA_TERRITORIAL`, `ANALISE_EXPLORATORIA_INTEGRADA`, `BLOCO1_RESULTADOS_EXPLORAVEIS`,
    `BLOCO2_ETAPA1_REFERENCIAS_PROXIMIDADE`, `BLOCO2_ETAPA2_CRITERIOS_INTEGRACAO`, `BLOCO3_MAPAS_VISUALIZACOES`,
    `EVOLUCAO_TEMPORAL_E_TENDENCIA`, `PREPARACAO_GUIADA` e os relatórios datados de 15 a 18/10/2026).
  - **Roteiros de navegador novos**, registrados em `run_ui_checks.py`, sem mudar os nomes das suítes nem o `ci.yml`:
    - `ui_pagina_unica.py` (suítes `bloco1` e `base-versionada`): a estrutura da página, a base do Brasil, o Histórico, Nova
      análise, Nova sessão, a caixa da conversa, uma planilha de distritos e províncias sem código IBGE pelo painel "Colunas"
      (criada no próprio roteiro, numa pasta temporária), duas abas, formato recusado, 390 px e o fim da sessão;
    - `ui_conversa_grafico.py` (suítes `conversa` e `gemini-simulado`): a conversa mudando o gráfico, com o contexto do
      gráfico nos pedidos, esclarecimentos, botões de ambiguidade, pedidos de apresentação, análise anterior, uma planilha de
      condados pela conversa e nada da base ao provedor. A suíte `conversa` passou ao catálogo sintético do Bloco 1.
  - **Roteiros que saíram com o fluxo clássico (16):** `ui_block1_smoke.py`, `ui_block1_regression.py`,
    `ui_nearest_smoke.py`, `ui_criteria_smoke.py`, `ui_map_smoke.py`, `ui_visibility_diagnostic.py`, `ui_investigation.py`,
    `ui_integrated_workspace.py`, `ui_sem_confirmacoes.py`, `ui_territorial_scope.py`, `ui_result_visuals.py`,
    `ui_conversational_smoke.py`, `ui_block1_integration.py`, `ui_semantic_continuity.py`, `ui_stabilization.py` e
    `ui_painel_integrado.py`; também `bench_ui_criteria.py`, `bench_ui_journey.py`, `bench_ui_map.py`,
    `bench_ui_nearest.py` e `prepare_ui_brazil_catalog.py`. O que cada um cobria, onde a cobertura está hoje e as lacunas:
    `backend/tests/legado/README.md`. `ui_support.py` foi reescrito para a página única (saem `select`, `stage` e `card`).
  - **Testes unitários do frontend:** novos `paginaUnica.test.mjs` e `conversaGrafico.test.mjs`. Saíram com os seus módulos
    `diagnostics`, `headerModel`, `investigation`, `preparationReadiness`, `representation`, `trend`, `visualModels` e
    `workspace` (`.test.mjs`); de `workspace.test.mjs`, os testes de `normalizeCommand`, `viewCommand` e
    `previousResultCommand` foram para `conversaGrafico.test.mjs`. Nenhuma verificação de comportamento mantido foi afrouxada.
  - **Capturas:** `scripts/capturar_telas.py` percorre a página única.

### 2026-10-22 · Área de análise da página única: famílias de análise, eixo Y do indicador e territórios em lista à vista
- **Antes:**
  - o gráfico de bolhas da página principal tinha a barra das análises: Densidade, Quantidade, Distância, Crescimento,
    Comparar / Conjuntos e "Outras análises", que abria a preparação clássica de Distribuição, Rankings, Critérios combinados,
    Rotatividade e Relatórios;
  - abria com todos os municípios da base; o universo se montava em "Municípios base": todos, estados inteiros, a busca, a
    lista ou municípios arrastados para o gráfico;
  - sem distância, o eixo único do indicador era horizontal, e a altura era só arranjo;
  - acima de 400 bolhas, com um valor ao menos 100 vezes maior que outro, o eixo começava na escala logarítmica automática;
  - "Crescimento" pedia a competência inicial e desenhava a variação percentual do motor como cometa;
  - só com a base do Brasil, sem título dinâmico nem exportação.
- **Agora:** a área de análise da página única (`frontend/src/AreaDeAnalise.tsx`), que a estrutura da página monta com a fonte,
  o pedido da conversa, o estado a restaurar e os avisos de contexto e de cálculo.
  - **Estados da tela:**
    - E0, antes dos dados: a moldura limpa, "Escolha os dados para começar", com "Dados do Brasil" e "Enviar meus dados", sem
      números; a família clicada vira intenção;
    - E1, com a base do Brasil: os 27 estados em bolhas (`nivel: "estados"`), com a linha de contexto do Brasil e a instrução
      "Clique num estado para ver os municípios dele"; nunca os 5.570 municípios de início;
    - E2 a E4: as unidades escolhidas, outra família e uma função em uso.
  - **Territórios sempre à vista, em lista** (pedido do responsável):
    - "Todos os estados (27)" e "Todos os municípios do Brasil (5.570)";
    - os 27 estados, cada um com a caixa "Todos os municípios de <estado>" e a ação "Ver os N municípios";
    - os municípios do estado aberto em caixas de marcar, com "Marcar todos" e "Desmarcar todos";
    - a busca só como complemento ("Procurar pelo nome ou código (opcional)");
    - clicar (ou Enter) na bolha de um estado abre os municípios dele, e a dica mostra "Ver os N municípios";
    - a trilha ("Brasil › Amazonas › 3 municípios") leva de volta;
    - **sai o arrastar municípios para o gráfico.**
  - **Famílias de análise,** com um só seletor de indicador (Densidade ou Quantidade):
    - Distribuição: grupos por quartis, quintis ou decis e faixas digitadas, com grupos, cortes e contagens do motor;
    - Análise espacial (no lugar de "Distância"): X = distância até a referência (por critério, nome ou conjunto), faixas de
      distância e a nota TPL-11;
    - Tendência: a janela escolhida pela pessoa, com atalhos, e as visões Mudança (no lugar de "Crescimento"), Classes e
      Séries, com as classes e as velocidades do motor (pelo menos quatro competências);
    - Rotatividade: barras de 100% da coorte inicial; com a base do Brasil, desabilitada, com o motivo e "Enviar meus dados".
  - **Eixos:** Y é o indicador em todas as famílias. No eixo único, as bolhas se espalham na horizontal só como arranjo, com a
    nota "a posição horizontal é só arranjo"; na Análise espacial, X = distância.
  - **Escala:** linear, a partir do zero; a logarítmica só por escolha da pessoa. **Sai a escala logarítmica automática.**
  - **Funções comuns** em painéis laterais: Territórios, Régua, Condições, Ordenar, Comparar, Juntar e Exportar (no celular,
    no botão "Ferramentas"). Condições, Ordenar e Comparar pedem ao motor e mostram as situações, as posições e as diferenças
    dele.
  - **Título dinâmico** ("Densidade de médicos nos municípios do Amazonas · junho de 2024") e **Detalhes** em abas: Tabela
    (100 linhas por página), Não avaliáveis e Método e procedência.
  - **Exportar:** CSV com todos os itens, em precisão integral, com a avaliabilidade e o motivo; Imprimir / PDF; o método em
    texto.
  - **Nomenclatura territorial:** os textos saem dos rótulos da fonte ou do motor (`rotulos`). Na base do Brasil, os de sempre
    (municípios e estados); numa planilha, os confirmados (distritos, províncias…), com concordância simples. Nas planilhas,
    não há bolhas de grupo: a lista dos grupos ou a das unidades.
  - **Pedido ao motor** (`frontend/src/painelApi.ts`, o único lugar com os nomes dos campos):
    - as opções do contrato de 22/10/2026: `nivel`, `grupos`, `faixas`, `faixas_distancia`, `tendencia`, `condicoes`,
      `ordenar`, `comparar`, `rotatividade` e `premissas`; e `indicador`, só com grupos, faixas ou tendência;
    - a disponibilidade das famílias e as pendências de premissa vêm do motor (`disponibilidade` e `pendencia`), com as
      opções que ele mandar (por exemplo, o referencial: SIRGAS 2000 ou WGS 84);
    - 150 ms de espera, o pedido anterior cancelado e as últimas seis respostas na memória da tela.
  - **Conversa e Histórico:** a área aplica o pedido da conversa (cada `id` uma vez), avisa o que está na tela a cada mudança
    e entrega o estado salvo a cada cálculo; o estado restaurado reabre sem recalcular.
  - **Montagem:** a estrutura da página monta a área direto; "Todas as análises" e "Outras análises" saem com as telas
    clássicas.
- **Permanece:**
  - todos os números vêm do motor: valores, grupos, faixas, classes, contagens, posições, comparações, distâncias, variações e
    motivos; a tela não soma, não ordena nem classifica nada por conta própria (RQ-REP-01 e RQ-REP-02);
  - estados e municípios nunca no mesmo eixo nem somados; o conjunto é a soma das contagens dos componentes, com possível
    dupla contagem (RQ-REP-14);
  - a régua só esconde (RQ-REP-06); a tabela equivalente tem todos os itens, em páginas de 100;
  - o modo leve acima de 400 bolhas e o arranjo exato até 400; o cometa só com a variação do motor (RQ-REP-15);
  - as cores da bolha e da mudança (azul e laranja, contínuas, com o zero cinza);
  - as telas clássicas, por "Todas as análises", enquanto a estrutura da página não as retirar;
  - nada vai ao provedor de IA; os dados não mudam.
- **Motivo:** decisões do responsável pelo produto de 22/10/2026 para a página única: uma análise integrada, sem duas telas; o
  eixo Y é o indicador; a escala logarítmica só por escolha; a escolha dos territórios visível e didática ("ele não pode ter
  que adivinhar que ele precisa clicar num estado para poder abrir a caixa de municípios. E não pode ser só por digitar");
  as planilhas de outros países com a nomenclatura delas. Classificação: mudança prevista e aprovada pelo responsável em
  22/10/2026.
  - Escopo: o pedido.
  - Compatibilidade:
    - o gráfico de bolhas segue o Adendo BOL-20261021 e a Parte 13 (RQ-REP-01 a 06, 11, 14 e 15; nenhuma mudança automática
      de escala);
    - as famílias seguem as capacidades da SPEC: CAP-DIS-02 e 03, CAP-ESP-01 a 03 (com TPL-11), CAP-TMP-01, CAP-TEN-01 (com
      os rótulos de DA-15), CAP-ROT-01, CAP-SUB-01 a 03, CAP-CMP-01 e CAP-AGR-01;
    - nenhuma divergência aprovada é contrariada.
  - A escala logarítmica automática da entrada anterior podia ser revertida pelo responsável; a página única a retira.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` passa a descrever a área de análise da página única: estados da
    tela, escolha dos territórios, famílias, eixos e cores, funções, Detalhes, pedido ao motor, acessibilidade e testes.
  - **Roteiro novo:** `backend/tests/ui_area_de_analise.py`, nas suítes `bloco1` e `base-versionada` (`ADT_BLOCK1_REAL=1`),
    registrado em `run_ui_checks.py`. Confere E0 e E1, a lista de territórios sem digitar, abrir um estado pela bolha e pela
    lista, marcar e desmarcar, a busca, a trilha de volta, Quantidade sem pedido, a régua, quartis, a análise espacial conforme
    a disponibilidade do motor, a tendência nas três visões, a rotatividade desabilitada, Condições, Ordenar, Comparar, Juntar,
    o CSV, os Detalhes, os 5.570 municípios no modo leve (base versionada) e o celular.
  - **Roteiro apagado:** `backend/tests/ui_painel_integrado.py`, porque a tela que ele percorria mudou. Onde cada verificação
    passou a existir está em `backend/tests/legado/README.md`. Saem, com o comportamento, as verificações da escala
    automática, do arrastar e da abertura com todos os municípios.
  - **Testes do modelo** (`frontend/tests/painel.test.mjs`), reescritos com o modelo; cada teste anterior tem o seu
    correspondente.
    - Mudados de propósito, porque o comportamento mudou (o defeito não está no produto nem no teste): o eixo Y do indicador
      com o arranjo horizontal, a ausência de escala automática, o cometa vertical e a abertura nos estados.
    - Novos: nomenclatura (distritos, províncias, comunas), escolha dos territórios, trilha, título, opções do pedido,
      disponibilidade das famílias, comando da conversa, janela e séries, camadas de cor, tabela, CSV, estado salvo, contexto
      e leitura da resposta.

### 2026-10-22 · Conversa no gráfico: o pedido vira o comando `painel` da página única
- **Antes:**
  - a conversa só preparava análises da preparação clássica: `/api/exploration/interpret` devolvia `operation`,
    `territory_ids` e `options_patch`; `/api/llm/interpret-context`, a proposta do intérprete (com a interpretação local
    em `exploration`); `/api/llm/interpret`, a proposta;
  - nenhuma resposta dizia ao gráfico de bolhas o que mostrar, e o gráfico só mudava pelos controles;
  - pedidos como "mostre o Pará", "use Belém como referência", "os 5 municípios com maior densidade" e "volte aos
    estados" não eram comandos locais: iam ao provedor ou recebiam "não consegui confirmar todo o recorte".
- **Agora:**
  - **Página única:** a tela envia em `options` a chave `painel_familia` (mesmo nula) e o estado do gráfico. Quando o
    pedido toca o gráfico, as três rotas devolvem `painel`, com família, indicador, nível, municípios, competência,
    janela, visão da tendência, referência, função, seleção, ordenação, condições e grupos. Chave nula mantém o que o
    gráfico tem.
    - A resposta diz o que muda no gráfico, sem valores da base: "Mostrei a densidade nos 144 municípios do Pará.".
    - A conversa só interpreta: os números vêm do motor quando a tela aplica o comando.
  - **Frases:** estado inteiro; referência por nome, por conjunto ou por critério; os N com maior ou menor; condições
    combinadas com "e" (com a distância até um município citado); comparar e juntar; janela da tendência com os "últimos
    N anos" (AT-34); volte aos estados; acrescentar e tirar municípios; competência, indicador, grupos e visões.
  - **Contexto:** o pedido seguinte parte do que está no gráfico (municípios, competência, indicador, referência e
    condições). Entre homônimos, vale o único que já está no gráfico, e a resposta diz qual, com a sigla.
  - **Ambiguidades:** estado e município com o mesmo nome, homônimos, densidade ou quantidade, direção da ordenação,
    competência de um ano com várias e as leituras AMB-04 viram pergunta com alternativas em botões do catálogo local.
    Cada botão envia o pedido completo. Nada muda no gráfico até a escolha.
  - **Planilhas de outros países:** as respostas usam os rótulos da tela (`options.rotulos`): "Mostrei a densidade nos 12
    distritos da província X". O grupo é o valor da coluna-mãe (papel `grupo_territorial` do mapeamento, que vale só para
    a conversa): "mostre a província X" vira `municipios.estados: ["X"]`. As unidades citadas pelo nome se resolvem pelo
    catálogo da planilha (`name:` ou `code:`), sem código IBGE.
  - **Rota com o provedor, na página única:** a operação proposta vira o comando do gráfico. Nomes e competências do
    pedido original são resolvidos localmente, `painel` e `reply` entram no lugar da proposta textual (sem `exploration`),
    e uma escolha pendente vem em `clarification`, com `source: "CATALOGO_LOCAL"`.
  - **Fora da página única:** as respostas anteriores ganham o `painel` equivalente, pelo mapeamento das operações atuais
    (por exemplo, `comparisons` → `funcao: "comparar"`). Pedidos de explicação do resultado não o trazem.
- **Permanece:**
  - nada é calculado na conversa;
  - o caminho local vem primeiro, nada da base vai ao provedor e os identificadores continuam protegidos;
  - fora da página única, os campos e os textos das respostas não mudam (só ganham `painel`);
  - os critérios combinados fora da página única ("uma condição por mensagem"), as leituras AT-34 e as perguntas de
    homônimos e de estados continuam como antes;
  - o motor, as rotas do painel, a interface e os dados não mudam neste commit.
- **Motivo:** pedido do responsável pelo produto em 22/10/2026: "A conversa mexendo no gráfico, eu já quero para agora
  também [...] o chat, ele tem que ser cada vez mais integrado ao contexto da tela e das análises". No mesmo dia, ele
  pediu que planilhas de outros países, com outra nomenclatura territorial (distrito, condado, província), tenham os
  nomes adaptados. Classificação: mudança prevista.
  - Escopo: o pedido (seção 4 do contrato da reestruturação da página única).
  - Compatibilidade:
    - a conversa interpreta e não calcula (Parte 6), e a ambiguidade material vira escolha explícita (CFG-AMB e AMB-04);
    - comparar 2 ou 3 itens (CAP-CMP-01), juntar pela soma dos componentes (CAP-AGR-01), condições e ordenação com empates
      (CAP-SUB-01 a CAP-SUB-03) e a tendência (CAP-TEN-01) seguem a SPEC, e o gráfico segue o Adendo BOL-20261021;
    - nenhuma divergência aprovada é contrariada.
- **Documentação e testes:**
  - **Documentação:** `Docs/CONVERSACAO_INCREMENTO_FN.md` (seção nova "Conversa no gráfico": formato do `painel`, contexto,
    frases, ambiguidades, planilhas e rotas) e README (conversação).
  - **Pytest novo:** `test_conversa_grafico.py`, com:
    - o mapeamento das operações atuais;
    - cada frase do contrato, as respostas e o contexto do gráfico;
    - as ambiguidades com os botões e o pedido de cada botão;
    - uma planilha sintética de distritos e províncias, sem código IBGE;
    - as três rotas, com o provedor de IA proibido no caminho local e sem dados da base no caminho com o provedor;
    - no job `dados-reais`, as frases com a base versionada (144 municípios do Pará, três Belém, dois Paraná).
  - Nenhum teste existente foi alterado.

### 2026-10-22 · Página única de análise: o motor do gráfico com estados, planilhas e as análises integradas
- **Antes:**
  - `POST /api/painel` e `POST /api/painel/referencias` aceitavam só a base Brasil oficial; uma planilha enviada era
    recusada;
  - o gráfico trazia só municípios e conjuntos: quantidade, população, densidade, distância até a referência e variação;
  - o resultado do gráfico não entrava na sessão;
  - a escolha pendente (422) vinha só com o texto em `detail`.
- **Agora:**
  - **Dois formatos de pedido em `POST /api/painel`:**
    - sem `nivel`, o contrato de 21/10, com as mesmas chaves e a mesma resposta (conferido item a item com a versão
      anterior em 27 pedidos); a chave da página única nesse formato continua desconhecida, e a mensagem ganha a dica
      "As chaves da página única valem com nivel (\"municipios\" ou \"estados\").";
    - com `nivel` (`"municipios"` ou `"estados"`) e `indicador` (`"densidade"` ou `"quantidade"`), a página única.
  - **Página única:**
    - **nível estados**, só na base do Brasil: os estados da fonte estadual, com a população do estado, como na
      abrangência por estados;
    - **planilhas enviadas** nas duas rotas, de qualquer país: o mapeamento de `/api/inspect`, o papel `grupo_territorial`
      (coluna-mãe opcional), `options.premissas` com os nomes das opções de `/api/analyze`, o mesmo portão do pré-exame
      (D1, sem afrouxar) e `options.rotulos` (distrito, província…) em todas as mensagens. A distância exige latitude,
      longitude e o SIRGAS 2000 confirmado; outro referencial fica indisponível, com o motivo. Sem população, só a
      quantidade. As planilhas não têm bolha de grupo nem nível estados;
    - **análises**, pelas funções do motor de `/api/analyze`: tendência CAP-TEN-01 por item na janela escolhida, grupos
      por posição (CAP-DIS-02), faixas (CAP-DIS-03) e faixas de distância (CAP-ESP-03), condições (CAP-SUB-01),
      ordenação e N primeiros (CAP-SUB-02 e CAP-SUB-03), comparação de 2 ou 3 itens (CAP-CMP-01), membro mais próximo da
      referência com os empates exatos e rotatividade (CAP-ROT-01, só na planilha com identificador individual);
    - **sempre no topo:** `rotulos`, `disponibilidade` (cada análise com o motivo e a pendência), `contexto` (a linha do
      Brasil, taxa nacional da decisão D5) e `sessao`;
    - **sessão:** com o cabeçalho `X-ADT-Session`, o resultado entra na sessão para o Histórico e a conversa, com contexto
      próprio, sem substituir o contexto da conversa; ficam os 8 resultados mais recentes do gráfico.
  - **Escolha pendente nas duas rotas e nos dois formatos:** o 422 traz também `pendencia: {chave, opcoes, texto}`; o
    `detail` não muda.
- **Permanece:**
  - todo número vem do motor, sem fórmula nova; `/api/analyze`, os resultados das análises e o contexto da conversa;
  - a tela atual, que usa o formato de 21/10, até a tela da página única;
  - nada vai ao provedor de IA; os dados não mudam.
- **Motivo:** decisões do responsável pelo produto de 22/10/2026 (página única de análise; item 1.12 aprovado: a cor da
  bolha pela família da classe de tendência de CAP-TEN-01 e a rotatividade em barras de 100%) e o requisito de 22/10 sobre
  planilhas de outros países (rótulos, grupo territorial, referencial confirmado). Classificação: mudança prevista e
  aprovada.
  - Escopo: o contrato da página única (motor, seção 3) e o requisito das planilhas.
  - Compatibilidade:
    - as capacidades são as da SPEC, pelas mesmas funções de `/api/analyze`;
    - a cor por família e as barras de 100% entram pelo complemento de 22/10/2026 do Adendo BOL-20261021, aprovado pelo
      responsável; o corpo da SPEC não muda;
    - nenhuma divergência aprovada é contrariada.
  - Refatoração sem efeito: `main.distribution_cuts` reúne os pontos de corte que `_compute` já usava, para o gráfico
    devolver os mesmos.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (contrato real, desvios do contrato entre as frentes, pendências,
    sessão e desempenho), README, `Docs/BLOCO3_MAPAS_VISUALIZACOES.md` (seção 7), `Docs/PAINEL_INTEGRADO_INTERFACE.md`
    (a tela atual usa o formato de 21/10) e o complemento do Adendo BOL-20261021 no fim de `IMPLEMENTATION_SPEC.md` (corpo
    conferido pelo catálogo CFG-DOC).
  - **Testes novos:** `backend/tests/test_painel_pagina.py`, com cada extensão conferida contra `/api/analyze` no catálogo
    sintético, uma planilha de distritos e províncias sem código IBGE e os testes com a base versionada (job
    `dados-reais`). Nenhum teste existente foi alterado.

### 2026-10-22 · Página principal com a base do Brasil: o gráfico de bolhas, sem travar com milhares de municípios
- **Antes:**
  - o gráfico de bolhas abria por um botão ("Abrir o painel integrado", junto da fonte atual, e "Painel integrado", na
    navegação); a abertura com a base do Brasil mostrava o catálogo de análises;
  - sem escolha na abrangência, o universo inicial era "todos" só até 300 municípios; acima disso, o gráfico esperava a escolha;
  - com muitos municípios, a página travava: com os 5.570, 193 s sem responder ao marcar "Todos os municípios" e 54 s a cada
    passo da régua; o arranjo do eixo único empilhava as bolhas numa faixa de mais de 21.000 px, e a tabela desenhava todas as
    linhas;
  - a cor do crescimento era proporcional à variação: com uma variação extrema, as comuns ficavam quase sem cor;
  - a caixa da conversa tinha 400 px de largura e a última resposta ia até 180 px de altura.
- **Agora:**
  - **Página principal:** com a base do Brasil pronta, o gráfico abre sozinho no lugar do catálogo, uma vez por fonte, se
    nenhuma análise foi pedida antes (com uma análise pedida, segue a preparação dela, como antes).
    - Sem botão nem nome próprio: saem "Painel integrado" da navegação, "Abrir o painel integrado" e o rótulo "Painel integrado"
      do cabeçalho do gráfico. "Início" leva à página principal.
    - No alto do gráfico, "Todas as análises" (no lugar de "Voltar à preparação clássica") leva ao fluxo clássico, e "Outras
      análises" (no lugar de "Na preparação clássica") abre a preparação de Distribuição, Rankings, Critérios combinados,
      Rotatividade e Relatórios.
    - Os textos da tela falam em "gráfico" no lugar de "painel". No commit seguinte ao `11ee152`, o mesmo vale para os últimos
      textos que ainda diziam "painel": a lista de não avaliáveis, o limite de conjuntos, os rótulos de acessibilidade dos
      conjuntos e dos estados e o subtítulo da caixa da conversa no celular.
  - **Conversa na página principal:** a caixa arrastável traz também a orientação inicial ("Os dados do Brasil já estão
    disponíveis. Explore os municípios no gráfico, use os botões das análises ou converse comigo.") e a fonte atual, com "Trocar
    fonte de dados". Ela abre compacta no canto inferior direito, com 380 px de largura, e a última resposta rola acima de
    120 px.
  - **Universo inicial:** sem escolha na abrangência, todos os municípios da base, também com milhares.
  - **Modo leve, acima de 400 bolhas:**
    - Arranjo do eixo único numa faixa de altura limitada, com sobreposição semitransparente quando a faixa enche, e a nota
      dizendo isso.
    - Posições estáveis: a régua só esconde.
    - Desenho simplificado, sem animação; "Reproduzir" vira "Ir para a competência final".
    - Escala logarítmica automática quando os valores são todos positivos e um é ao menos 100 vezes maior que outro; a escolha
      da pessoa prevalece.
    - Medição local com os 5.570 municípios: a maior trava da página passou a 0,26 s, um passo da régua a 0,3 s e a dica a
      0,06 s.
  - **Tabela equivalente:** 100 linhas por vez, com "Anteriores" e "Próximas".
  - **Arranjo exato, até 400 bolhas:** compara cada bolha só com as que podem alcançá-la; o resultado é idêntico ao anterior,
    conferido com os dados reais em 62, 200 e 400 municípios.
  - **Cor do crescimento:** a intensidade segue a raiz quadrada da proporção da maior variação; o tom do meio de cada braço vale
    um quarto da maior. A legenda marca as pontas, os meios e o zero. Continua contínua, sem classes.
- **Permanece:**
  - o motor e as rotas (`/api/painel` e `/api/painel/referencias`) e todos os números, que vêm do motor;
  - as telas clássicas (preparação, resultados, histórico) e o fluxo com arquivos importados;
  - o arranjo exato e as animações até 400 bolhas;
  - nada vai ao provedor de IA; os dados não mudam.
- **Motivo:** pedido do responsável pelo produto em 22/10/2026: "promova todos os ajustes, então, né, corrigindo o desempenho e
  [reestruture] a abertura, como nós tínhamos orientado já. Com os botões das análises, sem o painel integrado, [...] na página
  principal, com o chat assim arrastando". Também havia o diagnóstico do travamento com "Todos os municípios" e a ideia de
  21/10/2026: "a tela abrir em um gráfico grande e com botões das análises". Classificação: mudança prevista.
  - Escopo: o pedido.
  - Compatibilidade:
    - a interface é independente das diretrizes de UX da SPEC (README);
    - o gráfico segue o Adendo BOL-20261021 e a Parte 13: a régua continua filtro visual (RQ-REP-06), a tabela equivalente
      continua com todos os itens, em páginas, e a cor continua contínua, sem classes (RQ-REP-02);
    - nenhuma divergência aprovada é contrariada.
  - A escala logarítmica automática e a abertura com todos os municípios decorrem da correção do desempenho; o responsável pode
    revertê-las.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (página principal, modo leve, cores, tabela e conversa), README,
    `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` e `Docs/BLOCO1_RESULTADOS_EXPLORAVEIS.md` (navegação).
  - **Testes de navegador mudados de propósito**, porque o comportamento mudou; o defeito não está no produto nem no teste, e
    nenhuma verificação de comportamento mantido foi retirada:
    - `ui_painel_integrado.py`: a abertura sozinha, sem botão, com todos os municípios. Na base versionada, o modo leve com os
      5.570 municípios: desenho, tabela em páginas, escala automática, régua sem travar e sem pedido, dica. Depois, "Todas as
      análises" e a volta pelo "Início".
    - `ui_block1_smoke.py`: quatro botões na navegação, sem "Painel integrado".
    - `ui_integrated_workspace.py`: "Início" leva ao gráfico, e o resultado continua em Resultados, sem recálculo.
    - `ui_conversational_smoke.py`: "Todas as análises" antes do catálogo.
    - `ui_support.select`: passa por "Todas as análises" quando o gráfico está à vista.
  - **Testes do modelo** (`frontend/tests/painel.test.mjs`):
    - novos: o arranjo do modo leve;
    - mudados de propósito: a cor pela raiz quadrada e o universo inicial com milhares.
  - **Capturas:** `scripts/capturar_telas.py` ganhou a captura da página principal.

### 2026-10-21 · Painel integrado de bolhas: a tela, com a conversa numa caixa arrastável
- **Antes:**
  - com a base do Brasil pronta, havia só o fluxo clássico: conversa, preparação em abas e resultados;
  - a navegação principal tinha quatro botões e o Histórico (Início, Nova sessão, Nova análise, Histórico e Resultados);
  - as rotas `/api/painel` e `/api/painel/referencias` não tinham tela;
  - a conversa ficava sempre na faixa ancorada da investigação, sem janela arrastável.
- **Agora:**
  - **Acesso:** só com a base do Brasil pronta (abrangência oficial).
    - "Abrir o painel integrado" aparece junto da fonte atual na conversa, e "Painel integrado" entra na navegação principal.
    - "Voltar à preparação clássica" fecha o painel. Início, Resultados, Nova análise, o Histórico e os pedidos da conversa
      que preparam uma análise também fecham.
    - Reabrir não recalcula: o painel conserva o universo, os conjuntos, a referência e o crescimento.
  - **Gráfico:** bolhas com os valores de `/api/painel`; o tamanho é a população (área proporcional), com legenda de três
    tamanhos.
    - Sem distância, eixo único do indicador, com a nota de que a altura é só arranjo. Com a distância, X em km e Y no
      indicador.
    - Embaixo, a tabela equivalente e os não avaliáveis à parte, com o motivo do motor.
    - A dica aparece ao passar o mouse e ao focar.
  - **Barra das análises:**
    - Densidade e Quantidade trocam o indicador, sem novo pedido.
    - Distância escolhe a referência por critério (`/api/painel/referencias`, "Usar o primeiro" e a escolha no empate).
    - Crescimento pede a competência inicial e mostra a variação percentual do motor como cometa.
    - Comparar / Conjuntos destaca até três itens e agrega os selecionados num conjunto: uma bolha com a soma das
      contagens dos componentes, com possível dupla contagem.
    - Distribuição, Rankings, Critérios combinados, Rotatividade e Relatórios abrem a preparação clássica.
  - **Municípios base:**
    - o universo: todos os municípios, estados inteiros e municípios acrescentados pela busca, pela lista ou arrastando
      para o gráfico;
    - o universo inicial é o da abrangência clássica. Sem escolha, ficam todos os municípios até 300; acima disso, o
      painel espera a escolha, sem pedido ao motor;
    - a régua "acima de / abaixo de", com dois cursores, é filtro visual.
  - **Recusa do motor (422):** a mensagem aparece como veio, com "Voltar ao último painel calculado" e "Tentar novamente".
  - **Conversa no painel:** caixa flutuante com o rosto do agente.
    - Arrastável pelo cabeçalho (mouse, toque e teclado) e minimizável; fica sempre dentro da janela.
    - A posição fica no `localStorage`. No celular, a caixa fica ancorada embaixo.
    - É a mesma conversa, com os mesmos identificadores e textos.
  - **Sessão:** os pedidos do painel levam o cabeçalho da sessão, que só registra o evento de confirmação. O resultado do
    painel não entra na sessão da conversa.
- **Permanece:**
  - a tela inicial, a preparação clássica e os resultados; com um arquivo importado, nada muda;
  - fora do painel, o layout da conversa é o de sempre;
  - nada é calculado na tela: valores, variações, distâncias, domínios, posições dos candidatos e motivos vêm do motor;
  - não há totais, médias, rankings nem destaque automático de quem mais cresceu (RQ-REP-01), nem classes inventadas
    (RQ-REP-02);
  - nada vai ao provedor de IA, e os dados não mudam.
- **Motivo:** decisões do responsável pelo produto de 21/10/2026: a análise acontece dentro de um gráfico grande, ao qual o
  usuário acrescenta municípios; a população fica sempre no tamanho da bolha; os eixos dependem das análises escolhidas; a
  taxa de crescimento se integra ao desenho; e o chat vira uma caixa arrastável com o rosto do agente. Classificação:
  mudança prevista.
  - Escopo: o pedido.
  - Compatibilidade:
    - o gráfico de bolhas é admitido pelo Adendo BOL-20261021 (RQ-REP-10);
    - a tela segue a Parte 13 (RQ-REP-01 a 06, 11, 14 e 15) e o contrato das rotas em `Docs/PAINEL_INTEGRADO.md`;
    - nenhuma divergência aprovada é contrariada.
  - Tornar o painel a tela inicial fica para a validação do responsável.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO_INTERFACE.md` (novo), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (navegação e
    caixa da conversa no painel) e `Docs/BLOCO1_RESULTADOS_EXPLORAVEIS.md` (navegação).
  - **Testes novos:**
    - `frontend/tests/painel.test.mjs`, do modelo puro;
    - `backend/tests/ui_painel_integrado.py`, registrado nas suítes `bloco1` e `base-versionada` (`ADT_BLOCK1_REAL=1`).
  - **Roteiro mudado de propósito:** `ui_block1_smoke.py` passa a contar cinco botões na navegação e confere "Painel
    integrado". O comportamento mudou; o defeito não está no produto nem no teste. Nenhuma verificação foi removida.

### 2026-10-21 · Painel integrado: rotas do motor e gráfico de bolhas admitido na SPEC (Adendo BOL-20261021)
- **Antes:**
  - não havia rota que servisse um gráfico de bolhas;
  - RQ-REP-10 não admitia bolhas, e `Docs/BLOCO3_MAPAS_VISUALIZACOES.md` (seção 7) dizia "Dispersão e bolhas: não
    implementados", com a proposta "pendente de aprovação".
- **Agora:**
  - **SPEC:** o Adendo BOL-20261021, no fim de `IMPLEMENTATION_SPEC.md`, traz:
    - a redação vigente de RQ-REP-10, com o gráfico de bolhas e as suas regras;
    - o nome vigente de CAP-REP-02: "Gráfico de barras, gráfico de linhas, série temporal e gráfico de bolhas";
    - o registro da decisão como complemento de DA-23 (Parte 22).

    A versão continua 1.2.4.
  - **`POST /api/painel`:** só com a base Brasil oficial (fonte municipal), numa competência e numa categoria. Devolve
    população, quantidade e densidade de cada município base e dos membros da referência, na ordem do código IBGE.
    - **Conjuntos:** cada um vira um item agregado (`SOMA_DOS_COMPONENTES`; agregado parcial com `AGREGADO_PARCIAL`).
    - **Distância:** até a referência ou até o membro mais próximo do conjunto de referência, pelo mínimo do conjunto
      completo. Nos conjuntos base, a do membro mais próximo e a do mais distante (`distancia_km_max`).
    - **Variação percentual:** desde a `competencia_inicial` (CAP-TMP-01; base zero e falta de registro ficam nulas,
      com o motivo).
    - **Também na resposta:** `inicial`, `avaliavel`, `motivos`, `dominios`, `notas`, `limitacoes`, `versao_base` e
      `chave_execucao`. Os não avaliáveis seguem com o motivo, nunca como zero.
  - **`POST /api/painel/referencias`:** candidatos do universo na ordem do critério (densidade, quantidade ou população;
    maior para menor ou o inverso), com empates na mesma posição (1, 2, 2, 4) e os não avaliáveis numa lista separada,
    sem posição.
  - **Recusas (422, em português):** base importada; versão divergente; competência ou categoria inexistente;
    competência inicial que não é anterior; ids inexistentes; conjunto sem membros ou com um só; chave desconhecida em
    `options`.
  - **Sessão:** o resultado do painel não entra na sessão da conversa. Com o cabeçalho de sessão, só se registra o
    evento `CONFIRMACAO`, como em `/api/analyze`; a gravação do resultado fica como próximo passo.
- **Permanece:**
  - as análises existentes, `/api/analyze`, as suas chaves de execução e a tela atual (a tela do painel chega em entrega
    própria);
  - o corpo v1.2.4 da SPEC e o Anexo A, literais. O catálogo CFG-DOC confere o corpo pelo SHA-256
    (`document_catalog.SPEC_SHA`) e pelos localizadores (RQ-REP-10 em L2010; o nome de CAP-REP-02 em L1723). Por isso o
    ajuste foi feito por adendo, como o APT-20261016. O snapshot das sessões continua `SPEC-1.2.4/APT-20261016`, e as
    formas literais PT/EN do catálogo não mudam;
  - nada vai ao provedor de IA; os dados não mudam.
- **Motivo:** decisões do responsável pelo produto de 21/10/2026 ("Autorizo a inserção de gráfico de bolhas, pode
  ajustar a Spec nesse sentido.") e o contrato do painel entre o motor e a tela. Classificação: mudança prevista.
  - Escopo: o pedido.
  - Compatibilidade: prevista na SPEC ajustada pelo Adendo BOL-20261021. Os valores seguem os contratos existentes
    (CAP-IND-01/02, CAP-AGR-01, CAP-ESP-01/02, CAP-TMP-01, CAP-REF-01 e CAP-SUB-02), pelas mesmas funções do motor, sem
    fórmula nova.
  - Extensões compatíveis ao contrato, descritas em `Docs/PAINEL_INTEGRADO.md`:
    - `referencia.criterio.universo`, opcional;
    - `dominios.variacao_quantidade` e `dominios.variacao_populacao`;
    - na rota 2, `categoria` e o nome `nao_avaliaveis`;
    - `referencia` (booleano) em todos os itens.
- **Documentação e testes:**
  - **Documentação:** `Docs/PAINEL_INTEGRADO.md` (novo, seção "Motor e rotas"), README,
    `Docs/BLOCO3_MAPAS_VISUALIZACOES.md` (seções 7, 15 e 16) e o adendo da SPEC.
  - **Testes:** `backend/tests/test_painel.py`.
    - Dez testes com catálogo sintético: chaves exatas do contrato; coerência com a análise de densidade e com a
      agregação; distância até a referência e até o conjunto de referência, coerente com `compute_nearest`; mínimo e
      máximo do conjunto base; ausência de coordenada; variação com base zero e `INCOMPARABILIDADE`; ordem com empates
      1, 2, 2, 4; recusas; nenhuma chamada ao provedor.
    - Dois testes com a base versionada, no job `dados-reais`.

    Nenhum teste existente foi alterado.

### 2026-10-21 · Abrangência territorial: municípios do estado escolhido à vista, sem grupo recolhível
- **Antes:** na base oficial, a seção Municípios da lista vertical tinha um grupo recolhível por estado, no fim da lista
  (depois de Brasil e dos 27 estados), com a caixa do grupo e o botão do estado. Os municípios só apareciam ao abrir o
  grupo, numa caixa dentro do estado, e a lista inteira rolava dentro de uma caixa de até 460 px.
- **Agora:**
  - **Seção Municípios:** traz "Todos os municípios" e o seletor nativo **"Estado dos municípios"**
    (`territory-municipal-state`; cada estado com "k de N marcados"). A lista do estado escolhido fica à vista, logo
    abaixo, com a caixa "Todos os N municípios de …" e cada município.
  - **Estado sem escolha:** vale o do primeiro município marcado.
  - **"Marcados em: AM (2) · …":** leva a cada estado com municípios marcados.
  - **Seção Estados:** avisa que cada caixa marca o estado inteiro e que os municípios ficam na seção Municípios.
  - **Rolagem:** os estados e os municípios do estado escolhido rolam por dentro, e os títulos das seções ficam à vista.
  - **Com "Todos os municípios" marcado:** o seletor e a lista saem, e a seção diz como voltar a escolher municípios.
- **Permanece:**
  - a ordem vertical Brasil, estados, todos os municípios e municípios;
  - as caixas de marcar nativas, com os mesmos identificadores (`territory-option-code-…`, `territory-group-check-NN`,
    com o rótulo acessível "Municípios de … (N)");
  - as regras de cada análise, o padrão, a escolha pendente, "Limpar seleção", o resumo ao lado e o que é enviado em
    `options.abrangencia`;
  - nenhum filtro de texto e nenhum item "fora desta análise";
  - nada é calculado na tela.
- **Motivo:** pedido do responsável pelo produto de 21/10/2026. Não ficava claro que, ao clicar num estado, os
  municípios ficavam numa caixa dentro dele; o desenho não devia esconder os municípios do usuário. Classificação:
  mudança prevista.
  - Escopo: o pedido.
  - Compatibilidade: a decisão D3 (abrangência vertical) e a lista enxuta de 19/10/2026 continuam valendo. O seletor do
    estado é um controle de formulário comum, não a navegação avançada nem o filtro de texto deixados de fora da
    lista, e a SPEC não trata da forma da lista.
- **Documentação e testes:**
  - **Documentação:** README (abrangência), `Docs/ABRANGENCIA_TERRITORIAL.md` (tela), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`
    e `Docs/PREPARACAO_GUIADA.md`.
  - **Roteiros mudados de propósito:** o comportamento mudou, e o defeito não está no produto nem no teste. O botão do
    grupo deixa de existir e o estado passa a ser escolhido no seletor.
    - `ui_support.py`: `municipality()` escolhe o estado no seletor, e o novo `municipal_group()` devolve a caixa do grupo
      do estado.
    - `ui_territorial_scope.py` (MG com os 853 municípios à vista, "Todos os 853 municípios de Minas Gerais" e seletor
      vazio sem marcação), `ui_result_visuals.py` e `ui_block1_smoke.py` (teclado no seletor nativo).
    - `scripts/capturar_telas.py` (os municípios do Amazonas à vista).
  - Nenhuma verificação foi removida.

### 2026-10-21 · Continuidade da conversa: territórios mantidos e "últimos N anos" com as duas âncoras
- **Antes:**
  - "Quero fazer a comparação dos últimos 5 anos", depois de citar municípios, caía na gramática local, que reconhecia
    a comparação mas recusava o resto da frase. As palavras "fazer", "últimos", "5" e "anos" não eram conhecidas, e
    nenhum código tratava períodos relativos. A conversa respondia "Identifiquei o tipo de análise, mas não consegui
    confirmar todo o recorte. Quais estados ou municípios você quer usar? …", mesmo com os municípios na abrangência,
    e o período se perdia.
  - "E nos últimos 5 anos?", sem palavra de análise, ia ao provedor de IA.
  - Os municípios citados antes da escolha dos dados não chegavam à abrangência.
  - A resposta de uma continuação dizia só "Recorte identificado com N territórios.".
- **Agora:**
  - **Territórios mantidos:** um pedido sem territórios usa os já escolhidos, e a resposta diz quais ("Mantive os 3
    territórios já escolhidos na conversa: …").
  - **Período sozinho:** um pedido só com o período ("E nos últimos 5 anos?") continua a análise ativa, na gramática
    local, sem o provedor de IA.
  - **"Últimos N anos" e "último ano":** são contados até o último ano da base e até o ano corrente, pela data local
    do navegador (`options.conversation_today`, fora da assinatura do contexto).
    - Mesmas competências da base nas duas contagens: o período é aplicado e dito na resposta ("“Últimos 3 anos”: de
      2022 a 2024 …").
    - Contagens diferentes (AMB-04): a conversa apresenta as duas leituras ("até o último período da base (de 2020 a
      2024) ou até hoje (de 2022 a 2026; a base vai até 2024, então ficariam de 2022 a 2024)"), sem escolher nem
      trocar os períodos. Cada leitura com competências na base vira uma alternativa clicável, que envia o pedido com os
      anos explícitos ("Comparação de 2020 a 2024").
    - Sem o número ("últimos anos"), a conversa pergunta quantos anos.
    - Na virada do ano, sem a data local, a conversa pede os anos (AMBIGUIDADE_MATERIAL).
  - **Verbos comuns:** "fazer", "faça", "façamos", "veja", "vejamos" e "saber" não impedem a interpretação local.
  - **Pedido anterior à escolha dos dados:** é interpretado de novo quando a base fica pronta, e os municípios citados
    nele vão para a abrangência. Sem interpretação local, vale a análise proposta, como antes.
  - **Leituras pendentes pelo canal do provedor:** as alternativas também aparecem quando as leituras chegam pela
    interpretação local refeita no canal do provedor.
- **Permanece:**
  - nada é calculado na conversa;
  - nomes citados no pedido substituem a seleção, como antes;
  - a conversa continua recebendo só os municípios marcados (`territory_ids`), sem a abrangência, e nada vai ao provedor
    de IA além do que já ia;
  - anos e intervalos explícitos, competências e as perguntas de homônimos, de estados e de municípios faltantes não
    mudam;
  - os outros marcadores relativos ("este ano", "ano passado", "recente") seguem o caminho anterior.
- **Motivo:** pedido do responsável pelo produto de 21/10/2026. Ao longo da conversa, o agente não associava "quero
  fazer a comparação dos últimos 5 anos" aos municípios citados no início, e a preservação do estado estruturado da
  conversa devia ser verificada. A causa foi conferida no código: a gramática recusava a frase e os períodos relativos
  não eram tratados. Classificação: mudança prevista.
  - Escopo: o pedido.
  - Compatibilidade: segue a AT-34, a RQ-GOV-23 e a RQ-GOV-18. AMB-04 só se aplica quando as âncoras produzem leituras
    materialmente diferentes (L1014 e L1631); por isso, contagens com as mesmas competências da base prosseguem com a
    interpretação explicitada. O território mantido é dito na resposta, sem escolha silenciosa, e nenhuma divergência
    aprovada é contrariada.
- **Documentação e testes:**
  - **Documentação:** README (continuidade da conversa), `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (seção nova) e
    `Docs/ABRANGENCIA_TERRITORIAL.md` (gramática da conversa).
  - **Pytest novo:** `test_conversation_followup.py`, com:
    - leituras divergentes com as alternativas e os territórios mantidos;
    - leituras coincidentes com a nota;
    - período sozinho continuando a análise ativa, sem trocar os períodos com a leitura em aberto;
    - pergunta do número de anos;
    - ano corrente pela data local e virada do ano (AMBIGUIDADE_MATERIAL);
    - leitura sem anos na base;
    - verbos comuns;
    - a rota `/api/exploration/interpret`.
  - **Roteiro ampliado:** `ui_stabilization.py` ganha "Quero fazer a comparação dos últimos 5 anos." depois de "Inclua
    Parintins.". O roteiro confere os três municípios mantidos, nenhuma chamada ao provedor e a comparação com as
    competências de 2023 e 2024. Nenhum teste existente foi alterado.

### 2026-10-21 · Base oficial: o cálculo só fica retido pelas escolhas da análise; competência dos valores explicada
- **Antes:** na base oficial, o botão "Calcular e mostrar resultado" ficava desabilitado até o pré-exame liberar a
  análise. Abaixo dele aparecia "Ainda faltam condições específicas para esta análise. Você pode ajustá-las acima ou
  consultar as opções adicionais.", sem dizer o que faltava. "Ver outras condições da análise" abria as três etapas da
  preparação guiada: associação de colunas, código IBGE, resoluções e revisão. Uma falha do pré-exame só aparecia
  ali dentro. Na comparação, a caixa "Competência dos valores" ficava na grade em qualquer caso, inclusive com um
  período só, e repetia os períodos já escolhidos.
- **Agora:** o botão fica disponível o tempo todo, menos durante a conferência da análise e o cálculo.
  - **Clique com escolhas faltando:** a tela diz quais faltam, pelo título das caixas e na ordem delas (`missing-choices`,
    por exemplo "Falta escolher: Período e Indicador."). Ela abre a lista do Período ou da Abrangência territorial quando
    é essa a primeira que falta, e nada é calculado.
  - **O que retém o cálculo:** só a Categoria, o Período, a Abrangência territorial (escolha pendente), o Indicador e,
    quando a análise os usa, o Território de referência e o Referencial geodésico. Com essas escolhas feitas, o que ainda
    impedir o cálculo aparece com o texto do pré-exame.
  - **O que saiu:** "Ver outras condições da análise" e o aviso genérico. A falha do pré-exame aparece na própria
    preparação, com "Verificar novamente".
  - **Comparação:** com um período só, não há escolha de competência. Com dois ou mais, a frase "Valores lado a lado em
    [competência] (a última competência do período). As demais competências do período mostram a mudança e a tendência de
    cada território." fica abaixo das configurações (`comparison-values-period`). O seletor dela (`comparison-values-choice`)
    traz só as competências do período, e a nota da lista do Período foi reescrita.
- **Permanece:**
  - o backend decide a disponibilidade e confere o pedido;
  - as opções enviadas não mudam, inclusive `comparison_values_period` (a competência única, a escolhida ou a última da
    janela);
  - as premissas internas seguem em "Método e limitações";
  - a escolha pendente da abrangência e os motivos da análise espacial seguem com os textos do backend;
  - nas bases importadas ficam "Ajustar condições específicas ou situações excepcionais", "Executar análise"
    desabilitado até a análise ficar pronta e o seletor na frase da janela.
- **Motivo:** pedido do responsável pelo produto de 21/10/2026. A base oficial já dá todas as condições da análise, e o
  usuário não precisa conhecê-la. A etapa só fica retida por falta de categoria, período, abrangência ou indicador,
  informada ao clicar, sem pedir código IBGE nem confirmação de informação da base. A "competência dos valores"
  repetia os períodos sem explicar o que era. Classificação: mudança prevista.
  - Escopo: o pedido.
  - Compatibilidade: a SPEC não exige o botão desabilitado nem o painel de condições avançadas na base oficial; ela
    pede não executar o que está retido e apresentar os motivos, o que continua. D1 (sem confirmações) e D6 (competência
    dos valores na comparação com janela, escolhida pelo usuário) continuam valendo.
- **Documentação e testes:**
  - **Documentação:** `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (escolhas que retêm o cálculo; comparação com janela),
    `Docs/PREPARACAO_GUIADA.md` (etapas só nas bases importadas), README (comparação e capturas) e
    `Docs/BLOCO3_MAPAS_VISUALIZACOES.md`.
  - **Node:** `preparationReadiness.test.mjs` (escolhas nomeadas na ordem das caixas, parâmetros da análise espacial,
    mensagem sem pedido sobre a base).
  - **Roteiros mudados de propósito:** o comportamento mudou, e o defeito não está no produto nem no teste.
    - `ui_conversational_smoke.py`, `ui_nearest_smoke.py` e `ui_territorial_scope.py`: "botão desabilitado" passa a
      "clique nomeia o que falta e nada é calculado".
    - `ui_sem_confirmacoes.py`, `ui_block1_smoke.py` e `ui_stabilization.py`: as condições avançadas da base oficial
      passam de "visíveis, sem confirmação" a "inexistentes", e a Distribuição sem indicador diz "Indicador" no clique.
    - `ui_result_visuals.py`: a competência dos valores passa a ser conferida pelo valor do seletor (202406) e pela
      indicação da última competência.
    - `scripts/capturar_telas.py`: a tela 09 passa a ser o aviso das escolhas que faltam.
  - Nenhuma verificação foi removida sem a equivalente do comportamento novo.

### 2026-10-21 · Timeout do Gemini de 75 segundos e mensagem específica de tempo limite
- **Antes:** o cliente HTTP aguardava 22 segundos por operação. Tempo limite e demais falhas de transporte
  retornavam HTTP 503 com a mesma mensagem: "Não foi possível alcançar a API Gemini. Tente novamente.".
- **Agora:** o timeout técnico é de 75 segundos. `httpx.TimeoutException` e suas subclasses retornam HTTP 503
  com "Tempo limite de 75 segundos excedido na comunicação com a API Gemini. Tente novamente."; os demais
  `httpx.RequestError` mantêm a mensagem de conexão. A interface já apresenta o detalhe devolvido pela API.
- **Permanece:** códigos HTTP, tratamento de cota/autorização/erros HTTP do provedor, nenhuma nova tentativa
  automática, modelo, limite local de chamadas, biblioteca e seus exemplos, minimização, motor e prazo da sessão.
  Nenhuma base foi alterada ou enviada ao provedor. A SPEC e o workflow de CI não foram alterados.
- **Motivo:** pedido explícito do responsável em 21/10/2026 após reprodução de `ReadTimeout` em 22,74 s e
  conclusão de uma chamada com espera ampliada em 47,27 s. Classificação prévia: mudança prevista nos dois
  itens (prazo e mensagem). Escopo: o pedido; compatibilidade: CFG-OPR, seção 4.4.24 e RQ-DEG-10 deixam o
  prazo técnico a cargo do componente, separado da sessão; não há divergência aprovada contrariada.
  A investigação de latência, com frase sintética e sem base, não muda o comportamento da biblioteca.
- **Documentação e testes:** README, [diagnóstico de latência](DIAGNOSTICO_LATENCIA_GEMINI_20261021.md) e
  [biblioteca conversacional](BIBLIOTECA_CONVERSACIONAL.md). `test_http_transport_uses_json_schema_header_and_no_dataset`
  em `backend/tests/test_llm_bridge.py` passa de `timeout <= 30` para `timeout == 75.0`: a expectativa anterior
  ficou incompatível com a mudança intencional, não se trata de falha a contornar. O novo teste parametrizado
  cobre os quatro tipos de timeout e quatro outros erros de transporte através da API, mensagens exatas,
  status 503, ausência de detalhes privados, uma única tentativa, limpeza dos exemplos e saúde do backend.
  Os testes de erros HTTP também cobrem 503 e 504 do provedor, que não são confundidos com timeout local.
  A ferramenta manual `scripts/diagnosticar_latencia_gemini.py` mede seis chamadas reais somente quando
  solicitada; não é teste do CI. As suítes de verificação rodam exclusivamente no GitHub Actions.

### 2026-10-20 · Biblioteca de Inteligência Conversacional consumida pelo intérprete
- **Antes:** o Gemini recebia só as regras fixas (`_SYSTEM`), a mensagem minimizada, até quatro mensagens
  anteriores e os estados técnicos, sem nenhum exemplo de interpretação.
- **Agora:** a cada mensagem que chega ao provedor, `backend/llm_bridge.py` acrescenta à instrução de sistema um
  bloco com até cinco turnos de trajetórias da biblioteca (`backend/biblioteca_conversacional/trajetorias/`),
  escolhidos por `backend/conversation_library.py` (recuperação lexical local pela mensagem, pela mensagem anterior
  e pelo estado verificado) e mascarados pela mesma minimização das mensagens do usuário naquele pedido (valores,
  campos e arquivo da base em uso, números e nomes). A resposta de `/api/llm/interpret` e
  `/api/llm/interpret-context` traz `biblioteca: {versao, exemplos}` quando houve exemplos.
  `ADT_BIBLIOTECA_CONVERSACIONAL=0` desliga a biblioteca e restaura o pedido anterior; `ADT_BIBLIOTECA_EXEMPLOS`
  (1 a 8, padrão 5) limita os exemplos.
- **Permanece:** a conversa não calcula; a resposta do provedor passa pelas mesmas validações (enumerações, âncoras
  literais, cortesia da lista fechada, pré-exame) e nenhum valor da base vai ao provedor (a minimização foi separada
  em funções, com o mesmo resultado); referência mais próxima e critérios combinados continuam só no canal
  determinístico; EN continua não autorizado (mensagens em inglês e espanhol são interpretadas e a apresentação segue
  em português). Os testes existentes não mudaram de expectativa.
- **Motivo:** pedido do responsável pelo produto (20/10/2026): biblioteca de trajetórias conversacionais integrada e
  consumida pelo intérprete, para reconhecer intenções, continuidade e alterações de parâmetros sem perguntas
  desnecessárias. Classificação (regra 1): mudança prevista. Escopo: o pedido. Compatibilidade: a SPEC não regula
  exemplos ao intérprete; os exemplos não levam dado da base ao provedor (RQ-ARQ-06, RQ-DAD-20) nem autoridade
  factual (INV-02), e não têm texto de resposta (as explicações continuam no catálogo governado).
- **Documentação e testes:** [Biblioteca conversacional](BIBLIOTECA_CONVERSACIONAL.md) (novo) e README (conversa com
  Gemini). Testes novos: `backend/tests/test_conversation_library.py` (biblioteca íntegra e abrangente, consumo
  mascarado pelo provedor, pedido idêntico ao anterior com a biblioteca desligada, pertinência em trajetórias
  inéditas de `backend/tests/biblioteca_ineditas/` contra exemplos fixos e aleatórios, desempenho e, com a base
  versionada, nenhum valor da base nos exemplos), `backend/tests/test_conversation_library_readings.py` (as formas
  governadas esperadas na leitura do resultado são as que o sistema apresenta) e exemplos registrados pelo Gemini
  simulado em `ui_block1_integration.py`. Ferramenta de manutenção: `scripts/biblioteca_conversacional.py`. A
  comparação com um modelo real (`comparar`, Gemini ou servidor compatível) não foi executada: o ambiente de
  desenvolvimento não tinha `GEMINI_API_KEY` nem acesso a modelos abertos; a melhoria medida é a pertinência dos
  exemplos.

### 2026-10-20 · Competência por extenso e ano reconhecidos na proposta do intérprete
- **Antes:** no caminho do intérprete, o Python só reconhecia competências escritas como na base (AAAAMM) e anos
  soltos: "densidade em junho de 2024" virava o ano "2024", que não é uma competência literal da base, e a conversa
  respondia "O período mencionado não foi encontrado na base. Deseja revisar o período na preparação?", mesmo com
  junho de 2024 na base; "em 2023" recebia a mesma resposta.
- **Agora:** o mês por extenso com ano vira a competência AAAAMM ("junho de 2024" → 202406), como na gramática local;
  o ano sozinho vira as competências da base nesse ano: uma só é usada, e várias ficam em escolha ("Há mais de um
  período ou categoria no pedido; escolha o recorte na preparação."), sem a pergunta de período inexistente. Com mês
  sem ano ("de janeiro a junho de 2024"), nada é convertido, como antes.
- **Permanece:** competência que não existe na base continua com a pergunta ("junho de 2030", 203001); nenhuma
  competência é escolhida em silêncio entre várias; categorias continuam com correspondência literal; nada é
  calculado.
- **Motivo:** pedido do responsável pelo produto (20/10/2026) para a biblioteca conversacional: reduzir perguntas e
  confirmações desnecessárias e reconhecer alterações de parâmetros. Classificação (regra 1): mudança prevista.
  Escopo: o pedido. Compatibilidade: não perguntar quando há valor único ancorado (RQ-GOV-14), com a mesma conversão
  determinística que a gramática local já fazia; sem equivalência semântica.
- **Documentação e testes:** README (conversa com Gemini); `backend/tests/test_conversation_periods.py` (novo).

### 2026-10-20 · Abas do resultado e resultado anterior pela conversa; métodos da distribuição e da referência mais próxima pelo catálogo
- **Antes:** o contrato do intérprete não tinha atos para ver o resultado em mapa, gráfico ou tabela nem para voltar
  ao resultado anterior: "mostra num gráfico" e "volta pro resultado anterior" recebiam orientação genérica ou a
  pergunta "A qual parte da investigação você se refere?". Perguntas conceituais sobre os pontos de corte e as classes
  da distribuição e sobre a referência mais próxima terminavam em "Não identifiquei uma análise inequívoca"; só
  densidade, distância e agregação tinham formas governadas na conversa.
- **Agora:** o contrato do intérprete ganhou os atos `show_map`, `show_chart`, `show_table` e `previous_result`
  (resposta com `dialogue_action`, sem proposta e sem cálculo), descritos na instrução de sistema, e os tópicos
  `distribution` (DOC:CAP-DIS-02.metodo) e `nearest` (DOC:CAP-ESP-02.metodo, .saida e .avaliabilidade), respondidos
  com as formas PT do catálogo. Na interface, com resultado apresentado, as formas diretas ("mostre no gráfico",
  "agora a tabela", "ver no mapa", "volte ao resultado anterior"; `viewCommand` e `previousResultCommand` em
  `workspaceNavigation.ts`) e os atos devolvidos pelo intérprete abrem a aba ("Resultado aberto na aba Gráficos. Nada
  foi recalculado.") ou reabrem o resultado anterior da sessão ("Resultado anterior reaberto, sem recalcular.");
  sem resultado, a conversa avisa ("Ainda não há resultado calculado…" e "Ainda não há resultado anterior nesta
  sessão.").
- **Permanece:** a conversa não calcula; a resposta do provedor passa pelas mesmas validações; formas que não são
  ditas exatamente não mudam a tela. Tendência, mudança temporal, comparação, contagem, ranking, critérios e
  rotatividade continuam sem explicação metodológica na conversa: na conferência de 20/10/2026, suas formas descrevem
  etapas que o protótipo não implementa (a tendência depende de decisão do responsável sobre
  CAP-TEN-01.avaliabilidade). Os testes existentes não mudaram de expectativa.
- **Motivo:** pedido do responsável pelo produto (20/10/2026) para a biblioteca conversacional: o intérprete precisa
  de atos para as ferramentas que já existem, e as explicações só podem vir do catálogo governado. Classificação
  (regra 1): mudança prevista. Escopo: o pedido. Compatibilidade: voltar ao resultado anterior sem recalcular segue
  RQ-LIN-20; as explicações são formas PT existentes, sem paráfrase (CFG-DOC, FN-META-01, APT-20261016), conferidas
  contra o motor.
- **Documentação e testes:** README (conversa com Gemini) e
  [interface conversacional integrada](INTERFACE_CONVERSACIONAL_INTEGRADA.md). Testes novos:
  `backend/tests/test_conversation_actions.py`, casos Node em `frontend/tests/workspace.test.mjs` e passos de conversa
  em `ui_result_visuals.py` (abas e resultado anterior, sem recalcular).

### 2026-10-19 · Estados pela fonte estadual de médicos únicos, com a população dos seus municípios na competência; agregação de estados; conversa com estados, regiões e anos

- **Antes:** a base tinha duas fontes (nacional e municipal), e o estado era a soma dos seus municípios pelo prefixo do código IBGE: nível "Estado (soma dos municípios)", tipo "Soma dos componentes (possível dupla contagem)", AGREGADO_PARCIAL com o valor dos municípios presentes quando faltava algum, `metadata.suporte_agregado`, INCOMPARABILIDADE na evolução quando os municípios presentes mudavam, `metodos.estado` = `brasil-cod-uf-prefix-1` e a nota de que a dupla contagem variava entre os estados no ranking; na agregação, o estado marcado entrava pelos seus municípios (rota municipal). A lista da tela mostrava cada estado como "soma de N municípios", com o aviso de que o mesmo médico podia ser contado em mais de um município, e os gráficos e cartões do estado tinham textura listrada, "possível dupla contagem" e "na soma das contagens dos municípios". A conversa só marcava municípios ("no Amazonas" virava os municípios do estado), não entendia anos soltos ("em 2024") nem intervalos de anos, não reconhecia "quantos médicos …" como quantitativos e respondia "Recorte identificado com 1 territórios". Na comparação com janela, o extremo sem densidade podia levar NaN às colunas da janela.
- **Agora:** **Fonte estadual:** `Dados_Estados_Brasil.csv` (594 registros: 27 UFs × 22 competências, SHA-256 `7f64a828389d…`), gravado sem alterar valores por `backend/build_state_source.py` a partir da planilha de médicos únicos por estado entregue pelo responsável pelo produto (SHA-256 `51aa58879efc…`, não versionada), é a terceira fonte da base, conferida no manifesto e na identidade da versão (`68944004901c…`); `scope=state` não é recorte (422) e `available_scopes` continua nacional e municipal. **Estado (UF-CONTAGEM-ESTADUAL-1):** a contagem da fonte estadual, nunca a soma dos municípios; nível "Estado", tipo "Unidades distintas: contagem estadual (não é a soma dos municípios)"; competência sem registro do estado: "Não avaliável: sem registro nesta competência na fonte estadual". **População (UF-POP-MUNICIPIOS-1):** soma dos municípios do estado na própria competência, só com todos registrados; sem algum, a densidade do estado fica "Não avaliável: população estadual incompleta nesta competência (DENOMINADOR_AUSENTE)", com a contagem preservada, a cobertura ("População: 644 de 645 municípios; sem registro: 353286") e a nota (RO, MG e SP em 2015/1, SC em 2017/1 e RS em 2015/6 e 2020/1); `metadata.populacao_estadual` na densidade (e `metadata.suporte_agregado` só na agregação de estados); `metodos.estado` = `UF-CONTAGEM-ESTADUAL-1` e `metodos.populacao_estadual` = `UF-POP-MUNICIPIOS-1`; SP em junho de 2024: 148.909 ÷ 45.973.194 × 1.000 = 3,2390. Contagem estadual acima da soma completa dos municípios (DF de 2014/1 a 2017/6) entra como está, com nota. **Análises:** evolução com lacunas onde a população está incompleta (sem INCOMPARABILIDADE de estado); comparação, ranking e distribuição com o estado sem valor fora da relação, com a condição; universos "estados selecionados (contagem estadual de médicos únicos)"; **agregação de estados** pela rota de níveis: soma das contagens estaduais e das populações, tipo "Soma dos componentes (possível dupla contagem)", limitação SOMA_COM_POSSIVEL_DUPLA_CONTAGEM e a nota "Agregação de estados: …"; mínimo de dois estados; estados com municípios na agregação é escolha pendente; "unidades sem sobreposição" e "pessoas distintas" recusadas ("A agregação de estados é sempre a soma das contagens estaduais …"); estado sem contagem ou sem a população completa na competência fica fora, e o agregado é parcial sobre os avaliáveis (AGREGADO_PARCIAL, nota e `metadata.suporte_agregado` com previstos, incluídos e não avaliáveis), como pede a CAP-AGR-01; sem nenhum avaliável, não há resultado. **Inspeção:** `niveis` com `regra_estado`, `regra_populacao_estadual`, `regra_membros_estado`, `fonte_estadual` e `estados[].objeto`; sem a fonte estadual no perfil, "estado" sai da matriz com o motivo. **Tela:** selo "médicos únicos", aviso "Cada estado conta os médicos diferentes do estado (fonte estadual): …", "população de N municípios" e só as UFs da fonte estadual como estado; `uf-warning` "Fonte estadual: médicos únicos de cada estado · a soma dos estados não é o total do Brasil.", sem textura; painéis "· Estados"; procedência com "fontes nacional, estadual e municipal" e "População dos estados"; descrição da base com a origem do Brasil e dos estados. **Conversa (gramática local da base oficial):** marca estados como objeto (campo `estados` da proposta, que substitui a seleção na tela): o nome do estado, "estado de …" e "estados da Região …" (primeiro dígito do código IBGE); anos e intervalos de anos viram as competências da base (numa análise de uma competência, com várias no ano, a conversa pede a escolha); "quantos médicos" e "número de médicos" preparam quantitativos ou o indicador quantidade, e as palavras do pedido prevalecem sobre o indicador anterior na evolução e na comparação; nome de estado que também é de município pergunta "estado de …" ou "município de …", com a análise pendente; "Pará" só com acento; estado como alvo da referência mais próxima é explicado; "1 território" no singular. Anos, intervalos de anos e a precedência das palavras do pedido valem também nas bases importadas (competências AAAAMM do ano ou, num período anual, o próprio ano); antes, "em 2024" ficava como recorte não reconhecido. **Correção:** o extremo sem valor na comparação com janela é lacuna (None), nunca NaN.
- **Permanece:** o Brasil (contagem nacional, BR-POP-JUNHO-1), os municípios (linhas, chaves e notas do caminho municipal), os grupos "Municípios de um estado" (expansão pelos códigos IBGE, com o 251365 na PB), níveis nunca somados entre si, a taxa nacional só de contexto, o mapa só de municípios, uploads sem abrangência; as fontes nacional e municipal e seus SHA-256; nenhuma fonte é somada a outra; nada da fonte estadual, das regras ou dos valores vai ao provedor de IA; "municípios de …" na conversa continua marcando municípios.
- **Motivo:** pedido do responsável pelo produto de 19/10/2026: integrar a contagem de médicos únicos por estado à base existente, com a regra metodológica de que o estado é a contagem única da planilha (nunca a soma dos municípios), o Brasil é a contagem nacional, a população do estado é a soma dos municípios na referência temporal, sem estimar, e a agregação interestadual não autoriza afirmar pessoas únicas no conjunto; as análises e a conversa existentes devem funcionar para estados. Classificação (regra 1): todos os itens decorrem do pedido e passam na compatibilidade com a SPEC: contagem de pessoas distintas no território vinda de fonte autorizada (CAP-IND-01; RQ-DAD-12), população incompleta com DENOMINADOR_AUSENTE, sem imputação nem exclusão (CAP-IND-02; DA-10; INV-04), agregação de estados como SOMA_DOS_COMPONENTES (CAP-AGR-01), recusa de "sem sobreposição" pela regra do responsável e pela coerência da premissa (DA-07: a soma dos estados supera o total do Brasil em todas as competências). Nenhuma divergência da SPEC; a SPEC não foi alterada.
- **Documentação e testes:** README (três fontes, abrangência, origem da base e conversor, limitações, política dos dados e testes reais), `Docs/ABRANGENCIA_TERRITORIAL.md` (princípios, matriz, regras do estado, análises, tela, API, conversa, chaves, residuais e testes), `Docs/DADOS_BRASIL_VALIDACAO.md` (fonte estadual: procedência, conversão, validação e limitações), `Docs/MODELO_TERRITORIAL.md`, `Docs/BLOCO3_MAPAS_VISUALIZACOES.md`, `Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md`, `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md`, `Docs/CONVERSACAO_INCREMENTO_FN.md` e `Docs/BLOCO2_ETAPA2_CRITERIOS_INTEGRACAO.md`; `AGENTS.md` (regra 2), a governança e `scripts/verificar_tudo.py` com o arquivo novo. Pytest: novo `test_build_state_source.py`; `test_territorial_levels.py` com fonte estadual sintética (contagem, população completa e incompleta, competência sem registro, divergência, agregação e recusas, evolução e comparação com lacunas, inspeção, fonte sem uma UF ou fora do perfil, conversa com estados, regiões e anos); `test_levels_real_data.py` (594 contagens e densidades contra leitura independente, Brasil ≤ Σ estados ≤ Σ municípios, ranking, agregações, tendências, regiões e as quatro perguntas do pedido com o cálculo); `test_brazil_catalog.py` (recorte `state` recusado), `test_brazil_source.py` (fonte estadual alterada recusada), `test_result_summary.py`, catálogos sintéticos com a fonte estadual (`catalog_support.write_state_source`) e arquivos reais escolhidos pelo nome; roteiros `ui_territorial_scope.py` e `ui_result_visuals.py`; `frontend/tests/visualModels.test.mjs`.

### 2026-10-19 · Comparação com janela, mudança e tendência por território; resultados com frase-resumo, indicadores, procedência e visual completo

- **Antes:** a comparação aceitava só uma competência na tela (`comparisons` fora dos vários períodos) e, sem competência escolhida, as relações saíam em cada competência do recorte; não havia mudança nem tendência por território, e o par de comparação aparecia com "Mapa indisponível" (as linhas só tinham "Valor A" e "Valor B"). Na conversa sobre o resultado, a relação de valores iguais sumia da resposta: o motor emite `IGUALDADE` e a conversa só reconhecia "IGUAL". O resultado mostrava, abaixo da descrição, uma grade genérica com as `metrics`; a API só tinha métricas na densidade, nos quantitativos e nos relatórios, e, na rota de níveis, "Unidades avaliáveis" e "Não avaliáveis" contavam só os municípios. A descrição da densidade era a frase solta "pessoas por 1.000 habitantes." (na rota de níveis, também). A "Situação do resultado" aparecia sem acentos ("avaliavel com limitacoes"), e a fonte de um arquivo importado, como "[object Object]". A distribuição somava no frontend as unidades das classes para o total ("N unidades territoriais avaliadas") e desenhava duas vezes o gráfico de contagens. O ranking usava barras; a agregação e a rotatividade não tinham visual próprio; a evolução temporal só tinha o gráfico de linhas; os cartões de destaque não diziam o nível, e o do estado dizia "profissionais". No mapa, a escala de cor era linear entre o mínimo e o máximo: com os 5.570 municípios (0,23 a 81,07 por 1.000 habitantes), quase todos os pontos ficavam claros. A taxa nacional aparecia só na legenda do mapa e nas barras dos municípios.
- **Agora:** **Comparação com janela (API, D6):** a opção nova `comparison_values_period` (a competência dos valores, dentro da janela de `period_filters` ou igual ao `period_filter`) faz as relações da CAP-CMP-01 usarem só essa competência, no formato de sempre em `rows` e com a cardinalidade do conjunto pedido (AT-84); `detail_rows` traz um registro por território com quantidade, população, densidade (só a quantidade no indicador quantidade), unidade ou tipo de contagem, cobertura e condição ("Não avaliável: sem registro na competência dos valores" quando falta) e, com duas ou mais competências, Período inicial e final, Inicial, Final, Variação absoluta, Direção e Condição da mudança, Tendência, Motivo e Observações da tendência, pela mesma `temporal_change.evolution` da evolução temporal, **sem "Variação (%)", razão ou diferença percentual automáticas**; `metadata.comparacao` (competência dos valores, janela, grupos por nível, objetos sem relação), `metadata.tendencia` e `metadata.mudanca`; notas da competência dos valores, da janela e "Classes de tendência lado a lado: entre territórios, só se lê se a classe é a mesma; as classes não têm ordem entre si."; a janela exige as premissas temporais da evolução (aplicadas pelo backend e conferidas no pré-exame) e a competência fora dela é recusada (422, "A competência dos valores precisa estar entre os períodos escolhidos para a comparação."). Na rota de níveis, as relações ficam dentro do mesmo nível, o Brasil lado a lado sem relação, o estado parcial fora das relações com o valor preservado no registro e o estado com suporte variável na janela sem tendência (INCOMPARABILIDADE pela entrada). **A chave de execução das comparações muda** quando a opção é enviada (ela entra em `options`, e `metodos.tendencia` com a janela); sem a opção, o caminho e a chave são os de antes. Com `detail_rows`, a representação usa `tabela = detail_rows` e a coordenada da competência dos valores: **o par passa a ter mapa**. **Na tela:** a comparação aceita vários períodos e, sem período escolhido, começa na **série anual de junho** (11 competências na base versionada) com os valores na última (06/2024); um período único já escolhido é mantido; a caixa "Competência dos valores" (`comparison-values-period`) troca a competência dentro da janela; a interface envia `comparison_values_period` (a competência única, a escolhida ou a última da janela; sem competência escolhida, não envia), e a conversa não recebe a opção. **Conversa:** a relação `IGUALDADE` vira "O valor de A é igual ao de B." (correção). **Frase-resumo, indicadores e procedência (D7):** `metadata.representacao.resumo` (`backend/result_summary.py`), composto só com cópias verificadas de caminhos do resultado (os mesmos verificadores da conversa), sem LEX-DES, LEX-NORM e LEX-CAU, LEX-CMP só nas relações do motor e LEX-TEN só com `metadata.tendencia`; a taxa nacional é "Referência de contexto: … não classifica nem colore os territórios.", nunca "acima" ou "abaixo"; até quatro KPIs (a taxa nacional, só na densidade e no relatório com densidade, como cartão de contexto com minigráfico) e a procedência (fonte e versão, fórmula, população do Brasil, tendência, níveis, tipo de contagem, chave de execução). Fica fora de `llm_context` e de `provider_snapshot`; uma falha ao compô-lo só deixa o resultado sem resumo. Na tela, o cabeçalho `result-header` (`result-summary`, `result-kpis`/`result-kpi`, `kpi-sparkline`, `result-provenance`) substitui a grade de métricas (resultados sem resumo mantêm a grade, `result-metrics`). **Métricas novas da API:** evolução temporal ("Séries territoriais", "Aumento entre os extremos", "Redução entre os extremos", "Sem mudança entre os extremos", "Mudança não avaliável"), comparações ("Territórios comparados" e, com a opção, "Competências na janela"), agregação ("Territórios agregados"), distribuição ("Unidades classificadas", "Classes" e, na rota de níveis, "Estados fora da distribuição"), ranking ("Territórios ordenados", "Não avaliáveis"; estado parcial conta como não avaliável), rotatividade ("Coortes avaliáveis", "Coortes não avaliáveis (sem registro em um dos períodos)") e relatório de quantidade ("Registros territoriais"); na rota de níveis, métricas por nível com a chave `nivel` ("Brasil (total nacional): registros avaliáveis", "Estados (soma dos municípios): …", "Municípios: …", avaliáveis e não avaliáveis). **Descrição:** "Densidade de {unidade} por 1.000 habitantes." e, na rota de níveis, "Densidade de pessoas por 1.000 habitantes por nível territorial (…), em blocos separados; nenhum nível é somado a outro." e "Quantitativos de pessoas por nível territorial (…)". **Série nacional:** `metadata.referencia_nacional.serie` e `representacao.referencias[].serie`, a taxa de todas as competências da fonte nacional (lacuna sem população de junho), só para o minigráfico. **Visual completo:** "Situação do resultado" com acentos ("avaliável com limitações") e a fonte importada pelo nome do arquivo; descrição com competências como mês/ano; níveis em blocos (`levels-panel` com `level-panel-br|uf|mun`; estado com textura, `uf-warning`, "na soma das contagens dos municípios" e "por 1.000 habitantes (soma dos municípios)", RQ-REP-14; separadores por estado nas barras dos municípios); comparação com valores lado a lado por nível (`comparison-panel`, `comparison-side-by-side`, `comparison-object`, `comparison-pair-relation` com a relação e a diferença do motor), halteres com o selo da tendência (`comparison-dumbbell`) e o bloco `comparison-card-extra` nos cartões da tabela; evolução temporal com pequenos múltiplos na mesma escala (`trend-small-multiples`, 12 por página) e halteres (`temporal-dumbbells`), além dos selos e da contagem por classe; ranking em pirulito (`ranking-lollipop`, posição do motor); distribuição **sem a soma do frontend** (total = métrica "Unidades classificadas", `distribution-total`, "N unidades territoriais classificadas (total do motor)"), sem o gráfico repetido e com a faixa de pontos por classe (`distribution-strip`); cartão da agregação (`aggregate-card`, tipo de contagem como selo, membros e ausentes); barras da coorte da rotatividade (`rotation-cohort-bars`); taxa nacional também no cartão de contexto, na dica do ponto, no detalhe do território (`detail-national-reference`) e como linha tracejada nas séries de densidade (K10: nunca em ranking, distribuição, comparação ou agregação, nunca no painel dos estados); Brasil marcado tracejado nas séries. **Escala de cor do mapa:** contínua e **logarítmica por padrão** quando todos os valores são positivos (posição = ln(valor ÷ mínimo) ÷ ln(máximo ÷ mínimo)); linear à escolha ("Escala de cor do mapa": Logarítmica | Linear) ou com zero e negativos; domínio [mínimo, máximo]; extremos (`legend-extreme`) e marcas de leitura 1, 2 e 5 × 10ⁿ (`legend-tick`) na legenda, com o texto `legend-scale`; `__adtMapModel.scale` e `representacao_aplicada.escala` (`tipo`, `transformacao`, `escolha`, `dominio`, `classificacao: false`). Nenhuma classe, quebra ou quantil criada na tela. **Revisão visual do fim do bloco:** na frase-resumo do par, a "Diferença A − B" leva a unidade ("… −3,67 por 1.000 habitantes."); os cartões de indicadores não se esticam à altura do maior; a legenda escreve as marcas sem zeros à direita (0,5) e, com um só valor, diz "Um só valor no resultado: a cor fica no meio da rampa; a cor não é classe nem limiar." sem a escolha da escala; nomes de pontos próximos no mapa não se sobrepõem nem cobrem outros pontos, os botões e as coordenadas da borda (só o texto muda de lugar); as barras com eixo (até 40) trazem o valor do motor no fim, e o número das barras com rolagem tem fundo opaco sobre a linha da taxa nacional; os valores lado a lado da comparação dizem a unidade; nos cartões da comparação, cada formato de linha mostra só as suas colunas (o Brasil e os municípios deixam de listar "Relação A/B: Não avaliável", o maior do nível e o Brasil, "Próximo valor maior: Não avaliável", e o resumo do par, "Território: Não avaliável"; tabela, CSV e filtros sem mudança); no pirulito, vizinhos que o arredondamento igualaria ganham as casas que os distinguem (RQ-REP-05); a faixa da distribuição é desenhada na largura do contêiner e, com valores positivos, num eixo logarítmico com extremos e marcas 1, 2 e 5 × 10ⁿ (antes, os quatro primeiros quintis ficavam espremidos junto ao mínimo); abaixo de 640 px, as barras com rolagem, as listas de valores, os halteres e o pirulito põem o nome numa linha própria, inteiro; os selos da contagem por classe da tendência mostram o rótulo inteiro (antes, "Sem classificação (mudança de …").
- **Permanece:** sem `comparison_values_period`, as `rows` e a chave da comparação são as de antes (`test_audit_integrity.py:143-173` sem mudança); `rows` continua sendo a tabela principal da comparação (`comparison-territory-row`, `comparison-pair-summary`, "Valor integral" uma vez por cartão); a evolução temporal continua com todas as competências por padrão; nada é calculado na tela além do desenho (totais, contagens, classes, diferenças, relações, variações e frases vêm do motor); a taxa nacional continua só de contexto e calculada no backend, fora de `metrics`, ranking, distribuição, comparação e agregação; estados continuam "soma dos municípios", nunca comparados com o Brasil; contratos de teste (`result-title`, `result-status`, `result-highlights` com um `article` por linha, `change-delta`, "Territórios das séries", "Quantas unidades pertencem a cada quintil?", "Territórios por grupo da distribuição", `#tabela-resultado .data-table tbody tr`, `__adtMapModel.fills` nulo só para valor nulo, legenda com mínimo e máximo, `national-reference`, `bars-reference-line`, `level-panel-*`); CSV, JSON e impressão; nada da base, do resumo, da tendência, da abrangência, da comparação ou da taxa nacional vai ao provedor de IA; dados, manifesto, SPEC e `ci.yml`; nenhuma dependência nova no frontend.
- **Motivo:** decisões do responsável pelo produto de 19/10/2026: D6 (comparação com janela, mudança e tendência por território, padrão na série anual de junho) e D7 (cabeçalho com frase-resumo, indicadores e procedência; visual completo dos resultados, nada para depois, ajustes da mesma data); pendências das prévias do Bloco B (métricas que contavam só municípios num resultado com níveis, a frase solta "pessoas por 1.000 habitantes.", a situação sem acentos, o mapa quase todo claro e o par com "Mapa indisponível"); defeito do chat com `IGUALDADE`; a soma do frontend na distribuição (pendência do Bloco 3, RQ-REP-08). **Divergências da SPEC: nenhuma nova.** A escala logarítmica é transformação formal contínua da apresentação (RQ-REP-02: "Escala visual contínua é transformação formal e não constitui classificação"), não muda a escala do indicador (RQ-REP-11) e depende só do sinal dos valores e da escolha do usuário.
- **Documentação e testes:** README (comparação com competência dos valores, taxa nacional, evolução e Bloco 3), `Docs/BLOCO3_MAPAS_VISUALIZACOES.md` (contrato com `resumo`, escala de cor, mapa do par, gráficos, cabeçalho, acessibilidade, testes, RQ-REP-14 e a pendência da soma da distribuição resolvida), `Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md` (pequenos múltiplos e halteres; seção nova da comparação com janela, com o exemplo real), `Docs/ABRANGENCIA_TERRITORIAL.md` (métricas e descrição por nível, comparações com janela por nível, série nacional, visual dos níveis, chave e privacidade) e `Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md` (vários períodos na comparação, caixa "Competência dos valores", padrão de junho, a conversa sem a opção e a correção da IGUALDADE). Pytest novos: `test_comparison_window.py`, `test_result_summary.py` (todo segmento verificado, léxico, taxa como contexto, níveis, nada ao provedor, falha controlada), casos novos em `test_territorial_levels.py`, `test_representation.py` (mapa do par DISPONIVEL) e `test_result_conversation.py` (IGUALDADE) e, com dados reais, em `test_levels_real_data.py` (série anual de junho com valores em 06/2024: Brasil 2,3638 em Crescimento com 11 observações, SP 5,2032 em Crescimento, RS não comparável, AM, Manaus, Tefé e Parintins sem classificação, desfecho RES-LIM; resumo e série nacional). Teste mudado de propósito: `test_audit_integrity.py::test_a08_declared_unit_in_aggregate_label_density_description_and_notes` (a descrição esperada passa a "Densidade de {unidade} por 1.000 habitantes."; o defeito não está no produto nem no teste: o comportamento mudou de propósito por D7, fim da frase solta, e a unidade declarada continua conferida). Node novos: `headerModel.test.mjs` e `visualModels.test.mjs`; casos novos em `periods.test.mjs` (competência dos valores e janela padrão) e `investigation.test.mjs` (situação com acentos e fonte importada). Roteiro novo `ui_result_visuals.py` nas suítes `bloco1` e `base-versionada`. Nenhum teste enfraquecido, pulado ou apagado.

### 2026-10-19 · CI como único ambiente de verificação e classificação das mudanças por escopo e compatibilidade com a SPEC

- **Antes:** a seção 4 do `AGENTS.md` pedia, antes de cada push, a verificação local proporcional à mudança: os testes dos módulos alterados, o build do frontend, os roteiros de navegador afetados, a governança e, quando a mudança tocava o motor, a API ou os dados, os testes com dados reais. A regra 1 não dizia como classificar a mudança antes de codar nem quando consultar a SPEC.
- **Agora:** o CI é o único ambiente de verificação. Antes do push rodam só checagens de segundos: `py_compile` do Python alterado, `tsc --noEmit` quando `frontend/node_modules` já existe e, depois do commit, a governança. Suíte pytest, testes com dados reais, roteiros de navegador, `npm run build`, `scripts/verificar_tudo.py` e capturas de tela só rodam localmente por pedido explícito do responsável; a única exceção é rodar o teste que falhou no CI quando o log não explica a falha. Os testes do comportamento alterado continuam no mesmo commit, sem execução local. Antes de codar, cada item do pedido é classificado pela leitura, todos de uma vez. Sem mudança de comportamento, o agente segue para o código sem consultar a SPEC. Com mudança, ele lê a SPEC e as divergências aprovadas e aplica dois testes, numa leitura não literal: escopo (a mudança decorre do pedido ou do item da SPEC em implementação) e compatibilidade (não contraria a SPEC nem uma divergência aprovada). Se falhar em um deles, mesmo num pedido do responsável, o agente para antes de implementar e o consulta, juntando as dúvidas do lote; aprovada, a mudança entra no registro, como divergência aprovada quando contrariar a SPEC. Vale também para mudanças que surgem durante a implementação ou na correção de uma falha do CI. Implementar um item da SPEC também é mudança de comportamento e vai para o registro. A correção do CI tem no máximo 3 rodadas para a mesma falha; uma falha sem relação com a mudança é reexecutada uma vez e, se persistir, relatada ao responsável.
- **Permanece:** o CI roda todos os jobs em todo push, e o trabalho só termina com o CI em PASS em todos os jobs obrigatórios; nenhum job do CI foi alterado. O registro no mesmo commit (regra 1), a integridade e a ordem de atualização da base (regra 2), as regras de testes (regra 3) e a SPEC não mudam. Nenhum comportamento do produto muda.
- **Motivo:** decisão do responsável pelo produto (19/10/2026): as tarefas chegavam a durar cerca de 10 horas com verificações locais que o CI refaz em todo push. O CI passa a ser o único ambiente de verificação; a SPEC só é consultada quando há mudança de comportamento, e o que falha nos testes de escopo ou compatibilidade volta ao responsável antes de virar código. **Substitui** a entrada "Verificação local proporcional ao risco e ao alcance da mudança" (18/10/2026).
- **Documentação e testes:** `AGENTS.md` (regras 1 a 5 e mapa rápido), README (seção Testes) e descrição de `scripts/verificar_tudo.py`. O `CLAUDE.md` continua só importando o `AGENTS.md`. Regra de processo, sem teste do produto.

### 2026-10-19 · Abrangência territorial em lista vertical com Brasil, estados e municípios; taxa nacional no mapa e nas barras; análise espacial com competência e coordenada inválida só no território

- **Antes:** na base oficial, a caixa "Abrangência territorial" oferecia só em quantitativos, evolução temporal e relatórios a escolha por rádios entre "Brasil (total nacional)" e "Municípios"; nas demais análises, informava "Esta análise usa somente a fonte municipal; o total nacional está disponível em Quantitativos, Evolução temporal e Relatórios.". A lista de municípios era uma pesquisa por nome ou código ("Pesquisar por nome ou código", "Estado derivado do código", "Adicionar todas as correspondências válidas"). Trocar de análise ou de abrangência recarregava a base no outro recorte (`/api/inspect`), com a preparação bloqueada ("Carregando o total nacional…"), memória da preparação de cada recorte e a opção "Abrangência da análise" nas condições avançadas; marcar municípios com o total nacional levava a análise ao recorte municipal. Estados não eram selecionáveis; no total nacional, "Densidade por 1.000 habitantes (somente municípios)" aparecia indisponível. A taxa nacional da API não aparecia na tela. Nas barras com rolagem (mais de 40 territórios), o número de cada barra ficava no começo da faixa, por cima da barra. Na análise espacial, a caixa Período informava "Não se aplica" e a análise usava todas as competências; uma coordenada ausente ou fora dos intervalos recusava o pedido inteiro ("Coordenadas ausentes ou fora dos intervalos geográficos válidos."), também nas bases importadas, e coordenadas diferentes entre competências davam "Coordenadas conflitantes para o mesmo território. Verifique o identificador ou selecione um período consistente.". Com estados e municípios misturados, ou territórios de menos, o `/api/preflight` com abrangência era recusado (422).
- **Agora:** a base oficial é examinada uma vez, no recorte municipal, com o bloco `niveis`; trocar de análise não chama `/api/inspect` nem troca de fonte. A caixa "Abrangência territorial" é uma lista vertical com caixas de marcar nativas (`TerritorialScopeSelector.tsx`, região "Seleção territorial compartilhada"): **Brasil** ("Brasil (total nacional)", "Total da fonte nacional; não é a soma dos municípios."), **Estados** (selo "soma dos municípios", o aviso "Cada estado é a soma dos seus municípios: o mesmo médico pode ser contado em mais de um município. Por isso, o valor do estado não é o número de médicos diferentes e a soma dos estados não é o total do Brasil.", "Todos os estados (N)" e cada estado com "soma de N municípios") e **Municípios** ("Todos os municípios" e um grupo recolhível por estado, com a caixa do grupo, "k de N municípios" e os municípios dentro; sem estados identificados pelos códigos, uma lista simples). Ao lado: "{n} selecionados", a composição ("Brasil · 1 estado · 1 município") ou "Padrão desta análise: …", a escolha pendente e "Limpar seleção". Sem nada marcado vale o padrão da análise, com o selo "padrão desta análise" e a caixa desmarcada (Brasil em quantitativos, evolução temporal e relatórios; todos os municípios nas demais); a primeira marcação substitui o padrão. Os municípios marcados continuam valendo entre as análises (a conversa, "Usar seleção na próxima análise", "Usar os que atendem…" e "Usar como municípios-alvo" substituem a seleção pelos municípios; a transferência de um resultado com níveis devolve o Brasil e os estados como tais); o Brasil e os estados só valem nas análises que os aceitam, e nas demais a seção fica desabilitada com o motivo em uma linha. Resumo da caixa na ordem Brasil → estados → municípios ("Brasil (total nacional), Amazonas (estado) e MANAUS (AM)", "Amazonas e Pará (estados)", "Municípios do Amazonas (62)"). A interface envia `options.abrangencia` (só a parte que vale na análise, ou o padrão dela; a rotatividade segue sem) e manda a análise no pré-exame; a conversa continua recebendo só os municípios marcados. Um pedido explícito pelo país inteiro marca só o Brasil; "nos municípios", sem municípios marcados, marca "Todos os municípios". A densidade do Brasil fica disponível no Indicador. **API:** o `/api/preflight` com abrangência e escolha pendente (estados e municípios juntos na distribuição ou no ranking, ou territórios de menos) devolve o pré-exame da fonte municipal com a análise em escolha pendente, o motivo em `reasons` e em `capabilities[op].niveis.selecao`, e `abrangencia_pendente`; a tela mostra o motivo (`territory-rule-message`), destaca a caixa, diz "Ajuste a abrangência territorial para continuar." e bloqueia o cálculo; o `/api/analyze` continua recusando com o mesmo texto. **Taxa nacional na tela (D5):** na densidade de uma competência, a legenda do mapa traz uma marca tracejada sobre a escala e "Brasil (total nacional): 2,36 por 1.000 habitantes · referência de contexto; a cor dos municípios não é classificada em relação a ela." (`national-reference`; "(fora da escala dos municípios)" quando cabe; em janeiro, a nota da população de junho), sem mudar cores nem o domínio (gancho de teste `__adtMapModel.reference`); as barras dos municípios ganham a linha tracejada "Brasil 2,36" e a legenda "… referência de contexto; a linha não classifica os municípios." (`bars-reference-line`), também na janela com rolagem; nessa janela, o número de cada barra passa a ficar logo depois do fim dela (perto da borda direita, dentro da barra), num fundo claro por cima da linha tracejada, para que nem a barra nem a linha o cubram. Com níveis, municípios e estados ficam em figuras de barras separadas (`level-panel-mun`, `level-panel-uf`) e a série, um gráfico por painel (`level-panel-{id}`); nunca há barra do Brasil entre municípios. **Análise espacial:** a caixa Período pede uma competência ("Escolher período"), com a nota "As distâncias usam as coordenadas da competência escolhida; em algumas competências, a fonte traz coordenadas diferentes para o mesmo município."; os motivos do pré-exame dessa análise aparecem abaixo das caixas (`spatial-reasons`). Coordenada ausente, não numérica ou fora dos intervalos deixa só aquele território não avaliável (RQ-DAD-25): distância vazia, nunca zero, "Condição" "Não avaliável: coordenada inválida" ou "… ausente" (coluna presente só nesse caso), no fim da ordem, fora do mapa, com a nota "{n} território(s) sem coordenada válida no recorte ficam não avaliáveis (COORDENADA_INVALIDA), sem distância e fora do mapa; os demais foram calculados." e o resultado avaliável com limitações; vale na base oficial (depois da camada complementar) e nas importadas. Referência sem coordenada válida: "O território de referência não tem coordenada válida na competência escolhida. Escolha outro território de referência.". Coordenadas válidas diferentes entre competências: "Coordenadas conflitantes para o mesmo território entre competências. Escolha uma competência no período da análise." (escolha pendente); na mesma competência, "… na mesma competência. Verifique o identificador territorial.". As chaves de execução da base oficial passam a levar a abrangência (os municípios marcados em ordem de código): mudam de propósito; `options.territory_ids` dos resultados passa a vir na ordem do código.
- **Permanece:** cálculos, rotas e regras do backend da entrada anterior (BR-POP-JUNHO-1, estados pelo prefixo IBGE, níveis nunca somados, taxa nacional só de contexto e calculada no backend); nada é calculado na tela; os uploads e a "Seleção de referências" com a seleção por pesquisa; a escolha de períodos entre análises de mesmo modo; a vírgula decimal com o ponto escolhido como erro de formato; a referência mais próxima e os critérios com a regra por elemento que já tinham; dados, manifesto e SPEC. Na base Brasil sem o perfil oficial, a escolha entre o total nacional e os municípios continua no texto da preparação.
- **Motivo:** decisões do responsável pelo produto de 19/10/2026: D3 (abrangência vertical Brasil/estados/todos os municípios/municípios), D5 (taxa nacional como referência de contexto, na legenda e nas barras) e os ajustes da mesma data (lista enxuta: sem filtro de texto, sem foco único com busca por letra e sem itens "fora desta análise"; municípios marcados valem entre análises; Brasil e estados só onde são aceitos). **Substitui** as decisões das entradas "Preparação: abrangência, resumo visual e intervalo de períodos" (18/10: escolha por rádios em três análises, recarga ao trocar de recorte, "Abrangência da análise" nas condições avançadas e memória da preparação de cada recorte) e "Preparação em abas com contorno e configurações em caixas seletoras" (19/10, `deb3882`: rádios Brasil/Municípios, consulta da lista municipal ao abrir a caixa, densidade indisponível no total nacional) e a parte da análise espacial da entrada "As quatro caixas das configurações em todas as análises" (Período "Não se aplica"). **Não é divergência da SPEC:** a validade por elemento segue a RQ-DAD-25 (L1386; a divergência registrada na entrada "Sem confirmações…" continua só na parte "requer confirmação do usuário").
- **Documentação e testes:** README (duas formas de carregar dados, ponte semântica, chat, validação da base e limitações), `Docs/ABRANGENCIA_TERRITORIAL.md` (tela, taxa nacional na tela, pré-exame com escolha pendente e análise espacial), guia da interface, preparação guiada, validação da base Brasil e Bloco 3. Pytest novos: `test_spatial_por_territorio.py` (território inválido, não numérico ou ausente não avaliável; referência inválida; coordenadas entre competências; formato) e, em `test_territorial_levels.py`, o pré-exame com escolha pendente. Testes mudados de propósito (o defeito não está no produto nem no teste; o comportamento mudou por D3, D5 e RQ-DAD-25): `test_semantic_bridge.py::test_out_of_range_coordinate_does_not_demote_the_column` (referência inválida recusada com o motivo novo; outra referência fica disponível), `test_geo_complement.py::test_existing_spatial_analysis_uses_the_layer_with_traceability` (sem a camada, 200 com os territórios inválidos não avaliáveis em vez de 422) e, com dados reais, `test_real_data.py::test_real_resident_spatial_comma_and_coordinate_changes` (sem a camada, junho de 2024 dá 200 com os seis municípios não avaliáveis e as mesmas distâncias do subconjunto válido; todas as competências pedem uma competência) e o fim de `test_real_resident_spatial_with_the_official_layer` (upload sem complemento: 200 com os seis não avaliáveis em vez de 422). Node: `territorialScope.test.mjs` reescrito (o que vale em cada análise, padrão, marcar e desmarcar, grupos, contagem, resumo, transferência e competências; os cinco resumos de antes continuam) e `representation.test.mjs` ampliado (taxa nacional e nível dos itens). Roteiro novo `ui_territorial_scope.py` nas suítes `bloco1` e `base-versionada` (lista, espacial com competência, Brasil + estado + município na densidade, taxa nacional na legenda e nas barras sem mudar o domínio, ranking só de estados, escolha pendente, "Limpar seleção", conversa sem abrangência, nenhum `/api/inspect` ao trocar de análise, 390 e 768 px; na base versionada, 27 estados, MG com 853 municípios, "2,36 por 1.000 habitantes" e, nas barras com rolagem dos 5.570 municípios, o número de cada barra fora da borda dela e por cima da linha da referência). Roteiros mudados de propósito: `ui_stabilization.py` (rádios → caixas de marcar com selo de padrão; densidade do Brasil disponível; nenhum `/api/inspect` ao trocar de análise; espacial "Escolher período"), `ui_conversational_smoke.py` (caixas de marcar, base sem estados, `options.abrangencia` e a rota municipal; os valores do município B continuam), `ui_criteria_smoke.py` (Brasil marcado fica desabilitado com o motivo nos critérios, sem troca de fonte), `ui_block1_smoke.py` (municípios marcados no grupo do estado; teclado no botão do grupo e na caixa; `territory_ids` na ordem do código, com a abrangência; espacial com a competência), `ui_investigation.py` (lista bloqueada durante o cálculo pela caixa "Todos os municípios"; o reenvio pela API repete o pedido com a abrangência, sem os municípios derivados) e `ui_sem_confirmacoes.py` (município marcado no grupo); `ui_support.py` ganha `municipality()`; `scripts/capturar_telas.py` abre o grupo do Amazonas. Nenhuma verificação foi removida.

### 2026-10-19 · Brasil, estados e municípios como níveis da base oficial; população nacional de junho e taxa nacional de referência (API)

- **Antes:** a API só conhecia a fonte nacional (`scope=national`, sem população e sem densidade) e a municipal; não havia estado como objeto de análise, nem densidade do Brasil, nem "Todos os municípios" ou "Municípios de um estado" como escolha. Grupos de municípios eram listas de códigos montadas na tela, e um membro sem registro no recorte derrubava o pedido inteiro. O 251365, com a coluna `uf` divergente na fonte (PA em 2016/6), ficava bloqueado para seleção também na base oficial, e "municípios da Paraíba" na conversa trazia 222 municípios. A densidade da base oficial não trazia nenhuma referência nacional. A descrição da base dizia "recortes do país e dos municípios" e "Os resultados nacionais e municipais são fontes do mesmo catálogo, mas não são somados automaticamente entre si.". A dúvida estado/município homônimo na conversa terminava com "Selecione os municípios na pesquisa territorial ou pelo filtro de estado.".
- **Agora:** contrato novo `options.abrangencia` = `{brasil, estados, municipios: {todos, estados, ids}}` em `/api/analyze` e `/api/preflight` (`dataset=brazil`, `scope=auto` ou `municipal`), com erros em português (upload, junto de `territory_ids`, `scope=national`, nada marcado, estado não reconhecido, identificadores repetidos, nível fora da análise, mistura e mínimo conferidos no backend) e absorções explícitas (`metadata.selecao_territorial.absorvidos`). Roteamento (`backend/territorial_levels.py`): só municípios (ou estados na agregação) seguem o caminho municipal, com os grupos expandidos nos municípios presentes depois dos filtros e nota de cobertura; só o Brasil em quantitativos (ou na evolução e no relatório por quantidade) segue o caminho nacional; o resto vai para a rota de níveis, que calcula cada universo pelo mesmo motor (`_compute` com o quadro já preparado e `evolution`) e apresenta Brasil → estados → municípios em blocos, com as colunas "Nível", "Tipo de contagem", "Cobertura", "Competência da população" e "Condição", sem nunca somar um nível a outro. **Regra BR-POP-JUNHO-1 (D4):** população do Brasil = soma da população estimada dos municípios em junho do ano, uma vez por município, usada em janeiro e junho (jun/2024 = 212.583.750; densidade 502.495 ÷ 212.583.750 × 1.000 = 2,3638); em 2015 falta o 430607 em junho, e a população soma os 5.569 municípios com registro, avaliável com limitações (`POPULACAO_NACIONAL_PARCIAL`), com a nota "Em junho de 2015, a base municipal não tem registro de 1 município (CRISTAL DO SUL, RS, 430607); a população do Brasil desse ano soma os 5.569 municípios com registro."; a série nacional continua comparável (22 observações na série completa e 11 na de junho, ambas Crescimento); ano sem junho fica não avaliável (`SEM_COMPETENCIA_DE_JUNHO`), lacuna e nunca zero; numa série de vários anos, a nota de procedência diz "dos {N} municípios em junho de cada ano" só quando todos os anos somam o mesmo número de municípios, e "dos municípios com registro em junho de cada ano" quando algum ano é parcial (como a série que inclui 2015). **Estados:** soma dos municípios pelo prefixo do código IBGE (regra `brasil-cod-uf-prefix-1`, não a coluna `uf`), "Soma dos componentes (possível dupla contagem)", com `metadata.suporte_agregado` e AGREGADO_PARCIAL quando falta membro; ranking e distribuição só entre estados, com o parcial fora da ordem; na evolução, estado com municípios presentes diferentes na janela fica com a tendência não comparável (INCOMPARABILIDADE pela entrada de `evolution`, que ganha `change_incomparable` para a mudança entre extremos com membros diferentes) e entra em `serie.quebras`. **Comparações:** relações só dentro do mesmo nível; Brasil e objetos isolados lado a lado. Notas novas (procedência do Brasil, janeiro com outro nível, estados com dupla contagem, ordem dos estados, agregado parcial, níveis separados e `UF_DECLARADA_DIVERGENTE`) e limitações em `metadata.evaluability.limitacoes`. **Taxa nacional (D5):** `metadata.referencia_nacional` e `metadata.representacao.referencias` em toda densidade e todo relatório com densidade da base oficial com municípios, **inclusive pela rota antiga, sem abrangência**, como referência de contexto que não classifica nem colore os municípios; falha vira `{"estado": "INDISPONIVEL"}` sem derrubar a análise. `/api/inspect` da base oficial no recorte municipal ganha o bloco `niveis` (estados com `rotulo_grupo`, Brasil, matriz por análise com textos e motivos); `/api/preflight` com abrangência devolve `capabilities[op].niveis`. A representação desenha só municípios no mapa ("Mapa não aplicável: Brasil e estados são agregados sem ponto; marque municípios para ver o mapa.") e declara `niveis` e `serie.paineis`. **251365:** na base oficial, selecionável como PB pelo prefixo, com `hierarchy_note`; toda opção territorial ganha `state_code`; a Paraíba passa a 223 municípios na conversa. Chaves de execução: `metodos` ganha `populacao_nacional`, `niveis` e `estado` quando usados e `options` guarda a abrangência normalizada, o que **muda de propósito as chaves das densidades e dos relatórios com densidade da base oficial** e as da rota de níveis. Textos: a descrição da base passa a "em recortes do país, dos estados e dos municípios" e "O total do Brasil vem da fonte nacional; a densidade do Brasil usa a população municipal de junho (regra governada); estados são somas dos municípios. As fontes não são somadas entre si."; a dúvida estado/município homônimo termina com "Marque os municípios na abrangência territorial.".
- **Permanece:** a interface não envia abrangência (a lista vertical é a entrada seguinte), então as telas e os resultados atuais continuam iguais, exceto o 251365 selecionável como PB, a descrição da base e a frase da conversa acima; `scope=national` continua sem densidade (422); `DEFAULT_SCOPES`; os pedidos sem abrangência dão as mesmas linhas, notas e métricas; o total nacional nunca vem da soma municipal; uploads continuam bloqueando a unidade com hierarquia divergente e não recebem abrangência nem referência nacional; as chaves das demais análises; dados, manifesto e SPEC. Refatoração preparatória no mesmo commit, sem efeito próprio: `main._finish` (metadados, notas e representação extraídos de `compute`), `_compute(..., prepared=)` e `brazil_data.load_brazil_sources` (as duas fontes numa leitura verificada).
- **Motivo:** decisões do responsável pelo produto de 19/10/2026: D3 (abrangência vertical Brasil/estados/todos os municípios/municípios), D4 (população do Brasil pela soma municipal de junho, com o ajuste de 2015: soma parcial com nota, no lugar de não avaliável) e D5 (taxa nacional como referência de contexto na densidade). **Não são divergências da SPEC:** BR-POP-JUNHO-1 é regra autorizada da CAP-IND-02 (L1742), com DENOMINADOR_ALTERNATIVO; `brasil-cod-uf-prefix-1` é a correspondência autorizada para a soma por estado (CFG-TER L968; RQ-DAD-12 L1349), sempre SOMA_DOS_COMPONENTES (L1747, L1751); NIVEIS-BR-UF-MUN-1 segue a RQ-DAD-30 (L1394); nada é imputado. **Divergência da SPEC decidida pelo responsável (D4, ajuste de 2015):** a SPEC pede NAO_AVALIAVEL com DENOMINADOR_AUSENTE quando falta a população e não admite tratar a ausência por exclusão (CAP-IND-02 L1742; DA-10 L2838; INV-04 L292; AT-08 L2252), e a densidade parcial que ela autoriza exige numerador e denominador no mesmo suporte (CAP-AGR-01 L1751); no Brasil de 2015, o 430607 fica fora do denominador e o numerador continua sendo a contagem nacional inteira. Por decisão do responsável, o valor é avaliável com limitações (`POPULACAO_NACIONAL_PARCIAL`), com a nota e a lista dos ausentes; a divergência também está no README, e a SPEC não foi alterada.
- **Documentação e testes:** novo `Docs/ABRANGENCIA_TERRITORIAL.md`; README (base Brasil, limitações das fontes e "seleção territorial avançada" parcialmente atendida), validação da base Brasil (fontes, regras governadas e capacidades), modelo territorial, Bloco 1 (251365) e Bloco 3 (contrato `niveis`, `referencias`, `paineis` e mapa só de municípios). Pytest novos: `test_territorial_levels.py` (31 casos sintéticos: contrato e erros, absorções, roteamento e paridade, matriz das 12 análises, BR-POP-JUNHO-1, Brasil, estados e 251365, blocos sem soma, ranking, distribuição, comparações, evolução com INCOMPARABILIDADE e lacuna, `change_incomparable`, agregação, análises de distância, D5 nas rotas antiga e nova e com falha controlada, chaves, inspeção e pré-exame, conversa e provedor sem níveis, representação) e `test_levels_real_data.py` (7 casos com a base versionada, SHA-256 conferido antes e depois: as 22 densidades do Brasil contra leitura independente, 2015 com [430607], taxa nacional nas duas rotas, Σ estados = Σ municípios e Brasil menor que a soma municipal, os seis agregados parciais, ranking dos estados, agregação de todos os municípios, 251365 na PB com 223 municípios, análise espacial com todos os municípios e as âncoras da tendência). `bench_latency.py` ganha o perfil da rota de níveis (fora do CI). Nenhum teste existente foi alterado, pulado ou removido.

### 2026-10-19 · Evolução temporal com a tendência da SPEC (CAP-TEN-01) e a direção da mudança

- **Antes:** a coluna Tendência da evolução temporal tinha quatro rótulos calculados em float ("Estável", "Mudança de direção", "Crescimento", "Declínio") ou "Não avaliável (< 4 observações)", sem aceleração nem desaceleração, sem motivo e sem o número de observações; a densidade entrava na classificação em float. Não havia direção da mudança; com o valor inicial zero, a Variação (%) ficava vazia e a condição continuava "Avaliável". Com menos de quatro competências não havia bloqueio da etapa. Os cartões mostravam "Tendência do motor: <texto>"; não havia contagem por classe, filtro por família, velocidades nem atalho de série anual. A representação da evolução não declarava indicadores, e a série não tinha `quebras`.
- **Agora:** a tendência segue CAP-TEN-01 (DA-15) em aritmética exata (`backend/trend.py`, `backend/temporal_change.py`): sete classes (Crescimento, Aceleração do crescimento, Desaceleração do crescimento, Declínio, Aceleração do declínio, Desaceleração do declínio, Sem classificação), "Não avaliável: série insuficiente" e "Não avaliável: série não comparável", com as colunas novas "Motivo da tendência" (Mudança de direção, Série estável, "N de 4 observações necessárias" ou o componente divergente; com a classe atribuída não há motivo: vazio no CSV e "Não se aplica" na tabela da tela, nunca "Não avaliável") e "Observações da tendência". A densidade é recalculada exata (quantidade × 1.000 / população); velocidades por mês (AAAAMM), dia (datas) ou unidade do período, sem imputar ausências. A coluna "Direção da mudança" (Aumento, Redução, Sem mudança, por igualdade exata, CAP-TMP-01) entra antes de "Condição da mudança", que ganha "Avaliável; variação percentual não avaliável: base zero" (BASE_ZERO). Com menos de quatro competências, a etapa recebe BLQ-MET com os textos do catálogo ("Não foi possível analisar a tendência porque há apenas {quantidade} observações válidas." e "A análise de tendência exige quatro observações válidas."), e a mudança continua disponível. Contrato novo da API: `metadata.tendencia` (desfecho RES-VAL, RES-LIM, RES-SCL ou BLQ-MET; bloqueio; contagens por classe, motivo e família; janela com intervalos e série anual; velocidades em float por unidade), `metadata.mudanca` (direções, extremos ausentes e base zero) e `metadata.metodos` (`{"tendencia": "CAP-TEN-01/DA-15/1"}`), que também entra na chave de execução da evolução temporal — a chave dessa análise muda; as demais não. A representação declara Tendência (CLASSE, CAP-TEN-01), Direção da mudança (ESTADO, CAP-TMP-01), Variação absoluta e Variação percentual (CONTINUO), e toda série ganha `quebras` (unidades sem trajetória, desenhadas só como pontos). Notas novas: o método da tendência, o bloqueio, os intervalos desiguais ("As competências desta série estão separadas por 5 e 7 meses; …") e a base zero; a descrição passa a "…; tendência (CAP-TEN-01) somente com quatro ou mais observações válidas.". Na tela: selo da classe (`trend-badge`, com `data-class`) nos cartões, na tabela e no detalhe; motivo, número de observações e minigráfico das velocidades (`trend-velocities`); contagem por classe na ordem da SPEC em Gráficos (`trend-counts`), com os não avaliáveis à parte; filtro por família (`trend-family-filter`); aviso da etapa (`trend-stage-note`) com o BLQ-MET ou o RES-SCL; atalho "Série anual (junho) · N competências" na caixa Período (`period-annual-june`), com o resumo "série anual de junho: …" e, na evolução da base oficial, um texto explicativo; no resultado, o botão "Usar a série anual (junho)", que só leva as competências de junho à caixa Período.
- **Permanece:** Inicial, Final, Variação absoluta e Variação (%) em float, com a mesma aritmética e os mesmos valores; `detail_rows`; o CSV com o texto do motor; o padrão "todas as competências" da evolução temporal; o mapa não aplicável; a regra de avaliabilidade do resultado (Sem classificação e a base zero não viram limitação); nenhuma classificação pela IA e nada da tendência no contexto enviado ao provedor (`provider_snapshot`); dados, manifesto e SPEC. Na base real, as classes conferidas: série completa em quantidade com 53 Crescimento, 5 Declínio, 5.505 Sem classificação (mudança de direção) e 7 (série estável); série anual de junho com 276, 19, 5.257 e 18; Brasil (contagem nacional) Crescimento.
- **Motivo:** decisão do responsável pelo produto (19/10/2026, D6): comparação e evolução com a tendência CAP-TEN-01 da SPEC. Esta entrada cobre a evolução temporal; a comparação com janela e os níveis Brasil e estados vêm nas entradas seguintes. **Não é divergência da SPEC:** implementa CAP-TEN-01 (DA-15, L1767-1776), CAP-TMP-01 (DA-14, L1765) e os enums `CategoriaTendencia` (L415) e `MotivoSemClassificacao` (L390).
- **Documentação e testes:** novo `Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md`; README (seção nova, Bloco 3 e limitações: sai "todas as subclasses de tendência"), Bloco 1, Bloco 3, guia da interface, validação da base Brasil e notas datadas nos relatórios de 16/10/2026 (`REAVALIACAO_INCREMENTO_CONVERSACIONAL_20261016.md`, `DECISAO_CATALOGO_PT_20261016.md`, `EVOLUCAO_CONVERSACIONAL_20261016.md` em `Docs/` e na raiz). Pytest novo `test_trend.py` (AT-53, AT-09, AT-10, AT-18, AT-69/AT-80, regressão do float, janela e série anual, equivalência de `classify_frame` com `classify`); `test_real_data.py` ampliado (classes iguais a uma classificação independente nas séries completa e de junho, em quantidade e densidade; âncoras Brasil e ANAMÃ 130008); `test_territorial_selection.py` ampliado (direção, desfecho e BLQ-MET com dois períodos); `test_llm_context.py` ganha a guarda de privacidade da tendência. Teste mudado de propósito (o defeito não está no produto nem no teste; o comportamento mudou por D6): `test_representation.py`, cujo contrato da série passa a ter `quebras` e que agora confere os indicadores da evolução. Node: `trend.test.mjs` novo (inclui o texto do motivo na tabela) e `periods.test.mjs` ampliado. Roteiro `ui_block1_smoke.py` ampliado (selos iguais às linhas, motivo da tendência igual ao do motor ou "Não se aplica", contagens iguais à metadata, RES-SCL na base real e o atalho da série anual: BLQ-MET no catálogo sintético e 33 linhas de série na base real). Nenhuma verificação foi removida.

### 2026-10-19 · Sem confirmações de colunas e campos: escolha nos seletores e premissas no resultado

- **Antes:** em bases importadas e na base oficial com significados alterados, a preparação pedia "Confirmar correspondências", "Confirmar associação", "Confirmar identificador territorial", "Confirmar objeto de análise", "Confirmar as colunas de latitude e longitude selecionadas", botões de confirmação de quantitativo, população e identificação individual, e caixas "Confirmo…/Declaro…/Autorizo…" (força de trabalho em saúde, população, período único, comparabilidade, identidade territorial, populações sem sobreposição, ausência de sobreposição das pessoas entre territórios na agregação, soma dos componentes, identidade e cobertura da rotatividade, partes da contagem, contagem por identificador). Escolher uma coluna zerava a confirmação. O código territorial, as coordenadas com vírgula (ou com algum valor fora da faixa) e o período composto ficavam sempre "propostos", e o seletor já vinha preenchido com propostas. A etapa 2 se chamava "Parâmetros e confirmações" e contava confirmações; o selo dizia "Confirmação necessária"; a base oficial mostrava "Código confirmado" e "Objeto confirmado". Mudar uma única coluna da base oficial desligava o perfil inteiro. No chat, todo território citado gerava "Confirme a unidade territorial". Na rotatividade, unidade sem registro no período final contava como 100% de saída. O mapa sem papéis de coordenada pedia "Confirme que latitude e longitude estão em graus decimais" e a pendência genérica era `CONFIRMACAO`.
- **Agora:** o usuário só escolhe colunas e parâmetros. Regra conclusiva estabelece o papel (alias governado; período AAAAMM composto e validado, que só fica como sugestão se a base já tiver outra coluna de período reconhecida; latitude e longitude com nome do vocabulário e valores numéricos num formato decimal único, sendo que valor fora da faixa não impede o reconhecimento da coluna (o tratamento por território na análise espacial está na entrada seguinte de análise espacial)); sugestão não conclusiva (código territorial, UF, região, padrão de contagem, categoria sugerida pelo cabeçalho) deixa o seletor vazio, com a sugestão no topo marcada "(sugerida)" (`suggested_columns` no `/api/inspect`); escolher a coluna a estabelece, e sugestão nunca é seleção. O objeto de análise é o texto informado (`category_constant` ou, com coluna de categoria, `object_declaration`), com botão "Usar sugestão"; o período único é uma opção do seletor de período; o separador decimal das coordenadas é verificado nos dados (escolha só quando o formato é misto); o referencial continua um parâmetro. As antigas declarações viram premissas aplicadas pelo backend (`backend/analysis_premises.py`, gravadas em `analysis_premises` só quando há itens), com origem (`PERFIL_GOVERNADO`, `VERIFICADA_NOS_DADOS`, `PREMISSA_DA_ANALISE`, `DECLARADA_PELO_USUARIO`; o objeto reconhecido pelo catálogo é registrado como `fts_scope_recognized`, o que mantém o rótulo "profissionais"), nota em "Método e limitações" e limitação SOMA_COM_POSSIVEL_DUPLA_CONTAGEM quando cabível (`metadata.evaluability.limitacoes`); escolher as colunas dos componentes aplica a premissa de soma das partes; a coluna de identificador individual associada (reconhecida pelo nome do vocabulário ou escolhida) aplica as premissas de contagem de pessoas distintas e, na rotatividade, de identidade longitudinal e cobertura da coorte; na agregação, a tela deixa de oferecer a declaração de ausência de sobreposição das pessoas entre territórios (total como unidades distintas): o padrão é a soma dos componentes e, com identificador e sem quantidade, a caixa "Total da agregação" oferece pessoas distintas pelo identificador (a API continua aceitando `no_overlap_confirmed`); a identidade territorial ao longo do tempo é verificada nos dados e, se falhar, impede a evolução temporal com o motivo. Na rotatividade, unidade sem registro em um dos períodos fica não avaliável (SEM_REGISTRO_OBSERVADO). O perfil oficial vale campo a campo (`governed_roles`); a base oficial nunca cai no fluxo das importadas. A etapa passa a "Parâmetros", "pend." conta só escolhas (`requirements[].kind` = `escolha` ou `dados` e `requirements[].step`, classificados pelo backend; impedimentos nos dados aparecem sem contador) e o selo diz "Escolha pendente". Cada estado de campo traz `origin`; o pré-exame devolve também `object`, `premises` e `coordinate_separator`. O botão "Executar análise" fica sempre visível, desabilitado até a análise estar pronta. O chat registra o território como "Definido na abrangência territorial" (`set_in_scope`), sem bloqueio. Mudança de contrato no mapa: a pendência `CONFIRMACAO` passa a `ESCOLHA_PENDENTE`. A chave de execução das análises muda (as opções levam `governed_roles` e, quando aplicadas, as premissas da análise), e o comando "some os componentes" da conversa deixa de gravar premissas.
- **Permanece:** cálculos, fórmulas, dados e manifesto; a recusa de coluna não reconhecida e não escolhida (sugestão não é seleção; `test_remediation.py` sem mudança); valor explícito da API prevalece (premissa recusada com `false` continua bloqueando, com o texto "A premissa … foi recusada nas opções desta solicitação."); campos e enums da API (`confirmed_roles`, `needs_confirmation`, `confirmed`) com o significado de escolha; `ConfirmationRequired` como nome alternativo de `ChoiceRequired`; unidade de contagem, indicador, período, referencial e critérios como escolhas; o rótulo "Soma dos componentes (possível dupla contagem)"; a garantia "Total da fonte nacional; não é a soma dos municípios"; o conteúdo e a ordem de `governed_premises`; a análise espacial sem a camada complementar continua recusando o pedido inteiro quando há coordenada inválida.
- **Motivo:** decisão do responsável pelo produto (19/10/2026, D1): nenhuma confirmação de colunas e campos, em nenhum nível de análise, nas bases oficial e importada. **Substitui** as decisões registradas em "As quatro caixas das configurações em todas as análises" (que mantinha as confirmações da rotatividade e a preparação das bases importadas), "Referencial e separador decimal internos nas distâncias da base oficial" (que mantinha as caixas das bases importadas) e "Premissas de comparabilidade internas na base oficial" (que mantinha todas as declarações nas importações). **Divergências da SPEC registradas, sem alterar a SPEC:** RQ-DAD-05 (L1336: a proposta não é apresentada para confirmação; o seletor fica vazio e a escolha substitui a confirmação); RQ-DAD-06 (L1337: "confirmação incide sobre candidato já ancorado" passa a escolha pelo seletor); RQ-DAD-25 (L1386), na parte "requer confirmação do usuário" (a validade por elemento segue a SPEC); RQ-DAD-35 (L1408) e CAP-ROT-01 (L1778-1786: a identidade da pessoa, na contagem de pessoas distintas e na rotatividade, é estabelecida pela coluna de identificador individual, escolhida no seletor ou reconhecida pelo nome do vocabulário, e não por regra de identidade autorizada nem por declaração); RQ-DAD-36 (L1341, item b e última frase) e CFG-TER (L968: aditividade e comparabilidade viram premissas com nota e limitação; na base importada, o significado longitudinal da chave territorial é verificado nos dados, e não estabelecido por regra, metadado ou confirmação); tabela de interação, L274 ("Confirmar significado de campo").
- **Documentação e testes:** README (ponte semântica, base Brasil, chat, divergências da SPEC), adaptações da ponte semântica, validação da base Brasil, preparação guiada, guia da interface, Blocos 1, 2 e 3, modelo territorial e análise exploratória. Pytest novos: `test_sem_confirmacoes.py` (nenhum texto de confirmação nas 12 análises das bases importada e oficial, escolha pendente com `kind`, premissas com nota, recusa explícita, perfil campo a campo, sugestão do cabeçalho não aplicada, período único, separador verificado e misto, coordenada fora da faixa, rotatividade com SEM_REGISTRO_OBSERVADO) e, em `test_real_data.py`, a cópia importada da base municipal (31 testes reais). Pytest mudados de propósito (o defeito não está no produto nem no teste; o comportamento mudou por D1): `test_semantic_bridge.py` (mapeamento sem a proposta de contagem, região como sugestão, latitude fora da faixa reconhecida, objeto informado sem confirmação), `test_split_period.py` (período composto reconhecido; código só sugestão), `test_audit_conversation.py` (escolha pendente com cabeçalho de período não reconhecido), `test_llm_context.py` (`set_in_scope`), `test_representation.py` (vírgula verificada; formato misto mantém SEPARADOR_DECIMAL), `test_brazil_catalog.py` (premissas da análise na importação), `test_recommended_template.py` (código escolhido), `test_remediation.py::test_authorized_disaggregation_keeps_population_once` (componentes escolhidos aplicam a premissa; `false` explícito recusa), `test_nearest_reference.py` (vírgula verificada; formato misto pede a escolha) e o primeiro teste de `test_real_data.py` (código escolhido). Node: `fieldChoices.test.mjs` novo; `workspace.test.mjs` passa a testar o perfil campo a campo. Roteiros: as jornadas importadas passam a escolher o código e deixam de clicar em confirmações (`ui_conversational_smoke.py`, `ui_block1_regression.py`, `ui_criteria_smoke.py`, `ui_map_smoke.py`, `ui_nearest_smoke.py`, `ui_stabilization.py`, `ui_visibility_diagnostic.py`); "2. Parâmetros" (`ui_block1_smoke.py`, `ui_support.py`, `scripts/capturar_telas.py`); `ui_support.py` ganha `choose()`; roteiro novo `ui_sem_confirmacoes.py` na suíte `bloco1`, que também confere que nenhuma requisição leva premissa com `false`. Nenhuma verificação de segurança removida.

### 2026-10-19 · Pop-up de início só com a declaração de privacidade

- **Antes:** o pop-up de início tinha um ícone, o título "Antes de começar", a declaração de privacidade e um parágrafo sobre o prazo da sessão: "Esta sessão e seu conteúdo são eliminados ao acionar Encerrar sessão ou após 30 minutos (1800 segundos) sem interação efetiva sua…" (texto TPL-09 da SPEC). Depois de uma sessão encerrada, esse parágrafo aparecia também junto do aviso de descarte.
- **Agora:** o pop-up mostra só a declaração "Declaro que não compartilharei dados pessoais ou sensíveis, seja por meio dos arquivos enviados ou das mensagens inseridas no chat." e o botão "Li e concordo". A declaração passa a dar nome ao diálogo para leitores de tela. Depois de uma sessão encerrada, o aviso de descarte continua acima da declaração.
- **Permanece:** o aceite por aba, o aviso de descarte ("A sessão anterior foi encerrada." ou "A sessão anterior expirou ou ficou indisponível no servidor.", seguido de "Os resultados e a investigação temporária foram descartados. Eles não podem ser reabertos nesta nova sessão."), o encerramento da sessão no servidor após 1.800 segundos sem interação efetiva e o descarte do conteúdo. Só o texto sobre o prazo deixa de aparecer.
- **Motivo:** decisão do responsável pelo produto (19/10/2026): "Pop-up de início é só precisa ter declarado que não compartilharei dados pessoais ou sensíveis, seja por meio dos arquivos enviados ou das mensagens inseridas no chat. Só isso." e a informação sobre conteúdos eliminados e 1.800 segundos "não tem sentido". **Divergência da SPEC registrada:** RQ-FLX-19 e TPL-09 pedem esse aviso no início da sessão (AT-44); a SPEC não foi alterada.
- **Documentação e testes:** README (sessão e fronteira da SPEC) e análise exploratória integrada. `ui_integrated_workspace.py` passa a conferir que o diálogo tem a declaração como nome e não mostra o prazo, "eliminados" nem o título antigo. Nenhuma verificação foi removida.

### 2026-10-19 · As quatro caixas das configurações em todas as análises

- **Antes:** depois de `deb3882`, as caixas Categoria, Período, Abrangência territorial e Indicador apareciam completas só em densidade, quantitativos, distribuição, comparações, evolução temporal e relatórios. Agregações, recortes e rankings, referência mais próxima e critérios combinados não tinham a caixa Indicador; a análise espacial não tinha Período nem Indicador; a rotatividade não tinha Período nem Indicador e pedia o período inicial e o final em seletores soltos no texto, com os códigos das competências (201401). Valores longos nas caixas de escolha eram cortados com reticências.
- **Agora:** todas as análises da base oficial mostram as mesmas quatro caixas, na mesma ordem. Sem escolha entre quantidade e densidade, a caixa Indicador mostra, numa opção só, o indicador que o motor calcula: Quantidade e densidade por 1.000 habitantes (agregações), Densidade por 1.000 habitantes (recortes e rankings), Distância geodésica (km) (análise espacial), Permanência e rotatividade da coorte (%) (rotatividade), Distância à referência mais próxima (km) (referência mais próxima) e, nos critérios combinados, os atributos usados nas condições, na ordenação e nas faixas ("Definido nos critérios" enquanto não há nenhum). Na análise espacial, a caixa Período informa "Não se aplica: as distâncias não dependem do período". Na rotatividade, a caixa Período mostra a coorte ("de janeiro de 2014 a junho de 2024") e abre o período inicial e o final, com as competências por extenso; sem escolha, valem a primeira e a última, como já fazia o motor. As caixas de escolha mostram o valor inteiro, com quebra de linha.
- **Permanece:** cálculos, pré-exame, contratos e dados; as escolhas e os padrões de cada análise; os quadros "Referências territoriais" e "Critérios do usuário" abaixo das caixas; as confirmações da rotatividade; a preparação das bases importadas e da base oficial com significados alterados, inclusive os seletores de período da rotatividade no texto.
- **Motivo:** orientação do responsável pelo produto (19/10/2026): "Esses mesmos ajustes precisam ocorrer ao acionar as demais análises".
- **Documentação e testes:** README e guia da interface. Testes Node novos do indicador próprio de cada análise (`ownIndicator`) e do período da coorte (`rotationPeriods`). `ui_support.py` passa a navegar também até referência mais próxima e critérios combinados; `ui_stabilization.py` percorre as doze análises e confere as quatro caixas, o indicador próprio de cada uma, o período não aplicável da análise espacial e a escolha do período inicial da rotatividade. Nenhuma verificação foi removida.

### 2026-10-19 · Preparação em abas com contorno e configurações em caixas seletoras

- **Antes:** "1. Preparação" e "2. Resultados" eram dois botões pequenos acima do conteúdo, sem ligação visual com ele. A preparação começava com "Defina territórios, período e parâmetros. O motor valida as condições antes de habilitar o cálculo.". Na base oficial, o "Resumo da análise" mostrava cartões só informativos de fonte, categoria, períodos e indicador. O período era escolhido numa etapa separada ("Escolha o período da análise", com "Avançar" e "Voltar à escolha do período"), o indicador numa frase ("Deseja trabalhar com …?"), a abrangência na escolha "Abrangência dos dados" entre Municípios e Brasil (total nacional), e os municípios num bloco "Territórios" acima da preparação, disponível só no recorte municipal. No total nacional, a densidade podia ser escolhida e deixava o cálculo bloqueado.
- **Agora:** as duas áreas são abas, e um contorno desce da aba ativa e envolve todo o conteúdo da etapa. A orientação passa a ser "Realize as configurações conforme a sua escolha.". Na base oficial, "Configurações" reúne caixas seletoras: Categoria (MEDICINA, a única da base), Período (no singular), Abrangência territorial e Indicador (Quantidade ou Densidade por 1.000 habitantes; fixo em Densidade e Quantitativos). Agrupamento, Território de referência e, fora da versão governada, Referencial geodésico entram na mesma grade; o cartão "Fonte" deixa de existir. Uma caixa sem escolha fica destacada, e o cálculo continua bloqueado até ela ser preenchida. A caixa Período abre a lista de competências abaixo das configurações, com um ou vários períodos conforme a análise (vários só em quantitativos, evolução temporal e relatórios), e "Concluir" a recolhe; a etapa separada de período deixa de existir. A caixa Abrangência territorial reúne Brasil (total nacional) e a lista de municípios, com busca e escolha de um ou mais. Marcar municípios com o total nacional escolhido leva a análise ao recorte municipal, já com os municípios marcados; para isso, a lista municipal é consultada ao abrir a caixa (`POST /api/inspect` do recorte municipal, só leitura), quando o último pré-exame municipal não a deixou guardada. Desmarcar ou limpar no total nacional só altera a seleção guardada. Nas análises só municipais, a caixa informa que só a fonte municipal se aplica. No total nacional, "Densidade por 1.000 habitantes" aparece indisponível. Na base oficial, o bloco "Territórios" acima da preparação deixa de aparecer: a caixa Abrangência territorial o substitui.
- **Permanece:** cálculos, pré-exame, contratos da API e dados; os padrões de abrangência por análise; a seleção guardada ao escolher o total nacional; a lista de vários períodos (intervalo, todos, limpar e clique que escolhe); os comandos de navegação ("Volte para a seleção de territórios." abre a caixa Abrangência territorial); a preparação das bases importadas e da base oficial com significados alterados, inclusive o bloco "Territórios"; as condições avançadas.
- **Motivo:** orientação do responsável pelo produto (19/10/2026): deixar claro que todo o conteúdo abaixo da aba pertence à preparação, trocar a orientação, chamar o resumo de configurações e transformar os cartões em caixas seletoras de categoria, período, abrangência territorial (Brasil e municípios) e indicador, sem a fonte. A densidade indisponível no total nacional segue a regra de não oferecer escolha que leve a um bloqueio (entrada "Preparação: abrangência, resumo visual e intervalo de períodos").
- **Documentação e testes:** README, guia da interface, preparação guiada e validação da base Brasil. Teste Node novo de `territorialScope.ts` (texto da caixa e regra de marcar ou desmarcar no total nacional). `ui_support.py` ganha `expand()`, que abre a lista de uma caixa. `ui_stabilization.py`, `ui_conversational_smoke.py`, `ui_block1_smoke.py`, `ui_block1_integration.py` e `ui_criteria_smoke.py` deixam de usar "Voltar à escolha do período", "Avançar", o texto "Escolha o período da análise" e a informação "municípios brasileiros", que deixaram de existir, e passam a abrir as caixas Período e Abrangência territorial. As verificações de valores, períodos, recorte e bloqueio continuam; o cálculo sem período, antes oculto, agora é conferido desabilitado. Novas verificações: marcar um município no total nacional leva ao recorte municipal e o cálculo usa só ele (`ui_conversational_smoke.py`); a densidade fica indisponível no total nacional e volta nos municípios, e a aba ativa se liga ao contorno da etapa nas quatro larguras (`ui_stabilization.py`). `scripts/capturar_telas.py` ganha a captura da abrangência territorial. Nenhuma verificação foi removida.

### 2026-10-18 · Verificação local proporcional ao risco e ao alcance da mudança

- **Antes:** a seção 4 do `AGENTS.md` exigia, antes de cada push, a verificação local completa: pytest do backend, build do frontend, todas as jornadas de navegador e governança, além dos testes com dados reais quando a mudança tocava o motor, a API ou os dados.
- **Agora:** a verificação local é proporcional à natureza, ao alcance e ao risco da mudança. Uma tabela indica o que rodar conforme o que mudou: os testes dos módulos alterados, o build e os roteiros de navegador afetados, a governança depois do commit e, quando a mudança toca o motor, a API ou os dados, também os testes com dados reais. Microajustes não pedem a verificação completa, e o escopo cresce quando há risco concreto de integração, regressão ou violação de governança. `run_ui_checks.py --roteiro` roda só os roteiros indicados.
- **Permanece:** o CI roda todas as verificações em todo push, e o trabalho só termina com o CI em PASS em todos os jobs obrigatórios. Os testes com dados reais continuam obrigatórios quando a mudança toca o motor, a API ou os dados, a integridade e a ordem de atualização da base (regra 2) não mudam, e a governança continua obrigatória. Nenhum job do CI foi alterado, e nenhum comportamento do produto muda.
- **Motivo:** decisão do responsável pelo produto (18/10/2026), que adotou o princípio de proporcionalidade operacional: evitar verificações redundantes e ciclos longos sem reduzir as garantias exigidas na entrega.
- **Documentação e testes:** `AGENTS.md` (seções 4 e 5 e mapa rápido), README (seção Testes), descrição de `scripts/verificar_tudo.py` e a opção `--roteiro` do executor de navegador. Regra de processo, sem teste do produto.

### 2026-10-18 · Resumo de períodos: poucas competências fora de sequência pelo nome

- **Antes:** duas ou três competências fora de sequência eram descritas como intervalo com exceções, por exemplo "2 competências, de janeiro de 2014 a junho de 2015, exceto junho de 2014, janeiro de 2015".
- **Agora:** até três competências fora de sequência aparecem pelo nome: "janeiro de 2014 e junho de 2015" ou "janeiro de 2014, junho de 2015 e junho de 2024". Vale para o cartão "Períodos" do resumo da análise e para a linha "Selecionadas" do seletor.
- **Permanece:** competência única, intervalos contínuos ("2 competências, de janeiro de 2024 a junho de 2024"), todas as competências e seleções maiores com lacunas nomeadas ou contadas; a ordem cronológica; cálculos e contratos.
- **Motivo:** proposta da rodada anterior, autorizada pelo responsável pelo produto em 18/10/2026. A forma com exceções era difícil de ler em seleções pequenas, como a do vídeo de orientação.
- **Documentação e testes:** guia da interface. Teste Node de `describePeriods` com duas e três competências fora de sequência; o intervalo contínuo e a contagem de lacunas continuam cobertos. `ui_stabilization.py` passa a esperar "janeiro de 2023 e junho de 2024" no cenário do vídeo.

### 2026-10-18 · Verificação local: npm ci dispensado quando as dependências não mudam

- **Antes:** a seção 4 do `AGENTS.md` exigia `npm ci` antes de cada build da verificação local, mesmo sem nenhuma mudança nas dependências do frontend.
- **Agora:** na verificação local, o `npm ci` pode ser dispensado quando `package.json` e `package-lock.json` não mudaram desde o último `npm ci` bem-sucedido; nesse caso, basta `npm run build`.
- **Permanece:** o CI roda `npm ci` em todo push, e os jobs e verificações obrigatórios não mudam. Quando as dependências mudam, o `npm ci` continua obrigatório também localmente. Nenhum comportamento do produto muda.
- **Motivo:** decisão do responsável pelo produto (18/10/2026), para simplificar a verificação local sem reduzir as garantias do CI. Localmente, o `npm ci` repetia uma instalação idêntica e, no Windows, falhava quando um servidor Vite aberto travava arquivos de `node_modules`.
- **Documentação e testes:** `AGENTS.md` (seção 4) e README (seção Testes). Regra de processo, sem teste do produto.

### 2026-10-18 · Escolha de vários períodos: clicar escolhe a competência

- **Antes:** quando a lista de vários períodos vinha com todas as competências incluídas por padrão, como na evolução temporal, todas apareciam marcadas e clicar numa delas a retirava. Quem clicava para escolher competências acabava tirando justamente as que queria analisar. Durante o carregamento de outro recorte, a lista continuava clicável, mas a escolha se perdia quando o recorte chegava.
- **Agora:** nesse estado padrão, as competências aparecem sem marca, com o aviso "Todos os períodos estão incluídos. Para analisar só alguns, clique neles:", e o primeiro clique escolhe só a competência clicada; os cliques seguintes acrescentam ou retiram. Depois de "Todos os períodos disponíveis", as competências aparecem marcadas e o clique retira, como antes. O resumo descreve a escolha, por exemplo "2 competências, de janeiro de 2023 a junho de 2024, exceto junho de 2023, janeiro de 2024". Enquanto outro recorte carrega, a lista de períodos fica bloqueada, porque a escolha feita nesse intervalo era descartada quando o recorte chegava.
- **Permanece:** a evolução temporal continua começando com todas as competências; intervalo, "Todos os períodos disponíveis", "Limpar", a exigência de ao menos uma competência para avançar, cálculos e contratos.
- **Motivo:** o responsável pelo produto confirmou (18/10/2026) que, no vídeo de orientação (06:04), os cliques em janeiro de 2014 e junho de 2015 eram para escolher esses períodos. A entrada "Preparação: abrangência, resumo visual e intervalo de períodos" tinha deixado essa parte à espera da confirmação. A perda da escolha durante o carregamento apareceu na verificação desta mudança.
- **Documentação e testes:** guia da interface. Teste Node da regra do clique (`clickPeriod`). `ui_stabilization.py` ganha o cenário do vídeo na evolução temporal (dois cliques escolhem as duas competências) e confere a lista bloqueada enquanto o recorte nacional carrega. Na importação, o primeiro clique escolhe a competência e retirá-la deixa a confirmação bloqueada; antes, dois cliques esvaziavam a seleção a partir de todas marcadas, o que deixou de ser o comportamento.

### 2026-10-18 · Referencial e separador decimal internos nas distâncias da base oficial

- **Antes:** na base Brasil oficial, a análise espacial, a referência mais próxima e os critérios com distância pediam na preparação o referencial geodésico (SIRGAS2000). A referência mais próxima e os critérios também pediam o separador decimal das coordenadas, e a análise espacial ficava bloqueada ("Há valores não numéricos ou não finitos em latitude…") até o usuário escolher "Vírgula decimal" em "Formato dos valores numéricos", nas condições avançadas. Essas condições avançadas também exibiam, na base oficial, a caixa de comparabilidade entre territórios e as declarações da agregação, embora essas premissas já fossem internas e marcá-las ou desmarcá-las não mudasse o cálculo.
- **Agora:** na versão governada da base (integridade verificada e versão do manifesto), o referencial SIRGAS 2000 é regra do perfil, porque a fonte não o declara, e a vírgula decimal é verificada nos dados (coordenadas com vírgula decimal ou inteiras; quantidades e populações sem vírgula). As duas premissas entram só nas análises que usam coordenadas, com nota em "Método e limitações", registro em `governed_premises` e, no mapa, `premissa_referencial` e a legenda "Referencial SIRGAS 2000: premissa da base oficial…". A preparação mostra "Referencial: SIRGAS 2000 (premissa da base oficial)" e não exibe os seletores de referencial e de separador; o pré-exame descreve o requisito como premissa governada. Nas condições avançadas da base oficial, "Formato dos valores numéricos" passa a ser uma informação ("vírgula decimal nas coordenadas, verificada na base oficial"), e as caixas de premissas internas não aparecem.
- **Permanece:** distâncias, método geodésico e camada complementar; nenhuma transformação de referencial. Análises sem distância não recebem as duas opções (mesmas opções e chave de execução), e o mapa delas continua com a configuração só de apresentação. Bases importadas, versões externas fixadas e significados alterados continuam pedindo referencial, separador e declarações. Valor informado explicitamente pela API prevalece: referencial não suportado e ponto decimal com coordenadas com vírgula continuam recusados. A declaração de ausência de sobreposição, nas condições avançadas, continua disponível e prevalece sobre a soma dos componentes.
- **Motivo:** decisão do responsável pelo produto (18/10/2026), em resposta à pergunta deixada pela análise do vídeo de orientação: "pode deixar interno"; as caixas de confirmação das bases importadas são mantidas. As caixas que restavam nas condições avançadas eram uma lacuna da entrada "Premissas de comparabilidade internas na base oficial".
- **Documentação e testes:** README, validação da base Brasil (tabela de premissas internas), Blocos 2 e 3 e guia da interface. Novos testes do perfil (verificação do separador e restrição à versão governada) e da API na versão governada (pré-exame, resultados iguais aos declarados, notas, contrato do mapa, densidade sem as opções, conversa sobre o resultado na mesma preparação e prevalência do valor explícito). Testes reais: a lista de premissas da versão governada ganha as duas novas (mudança intencional), e espacial, mais próxima e critérios sem declaração dão o mesmo resultado que com declaração. `ui_block1_smoke.py`: na base real, a análise espacial calcula sem pedir referencial, com nota e legenda da premissa, e as condições avançadas não mostram seletores nem caixas de premissas internas; no catálogo sintético, o seletor de referencial continua.

### 2026-10-18 · Resultados mais legíveis: destaques, mapa com nomes e série temporal

- **Antes:** um resultado com um único município mostrava no mapa só um ponto numa área vazia, sem destaque do valor principal. O gráfico de linhas começava o eixo em zero, achatando variações pequenas, e sempre mostrava a caixa de legenda, mesmo com uma série. As tabelas exibiam competências como 201406. A aba "Mapa (não aplicável)" abria com o título "Mapa indisponível para este resultado". A identidade do resultado listava todas as competências.
- **Agora:** densidade, quantitativos, relatório e evolução com até três registros mostram cartões de destaque com os valores do motor; na evolução, inicial → final, variação absoluta e percentual e a tendência do motor. O mapa nomeia os territórios quando há até 12 pontos (até três, também com o valor) e mostra grade de coordenadas em zoom alto. O gráfico de linhas enquadra o eixo vertical nos valores observados, informa quando ele não começa em zero, usa marcadores de 8 px, dispensa a caixa de legenda numa série única e rotula só o último valor de cada série (até quatro). As tabelas exibem competências como 06/2024, e a busca aceita 06/2024 ou 202406. "Mapa não aplicável a este resultado" tem título próprio e, na evolução, orienta como ver os territórios no mapa. A identidade do resultado resume mais de três competências por quantidade e extremos.
- **Permanece:** valores, cálculos, CSV (com as competências originais), contrato de representação, regra de não desenhar a evolução no mapa, ordem neutra e ausência de totais, médias, posições, classes e linhas de tendência. A escala de apresentação continua por 1.000 habitantes.
- **Motivo:** orientação em vídeo do responsável pelo produto (18/10/2026, 03:47–04:14 e 07:05–08:04): mapa só com um ponto, mapa considerado não aplicável e pedido de visualização mais inteligível, dentro das transformações admitidas pela Parte 13 da SPEC.
- **Documentação e testes:** Bloco 3 e README. Testes Node de `niceDomain`, `tableColumns` e `compactPeriods`. `ui_block1_smoke.py` (sintético e base real) exige três cartões na evolução e competência legível na tabela; `ui_conversational_smoke.py` exige o cartão do quantitativo nacional.

### 2026-10-18 · Preparação: abrangência, resumo visual e intervalo de períodos

- **Antes:** a abrangência ficava num recolhível "Alterar a abrangência territorial" em todas as análises, inclusive nas que só existem na fonte municipal. Trocar de recorte apagava a preparação e mostrava a escolha da fonte ("Preparando seus dados...") até o novo recorte chegar. "Parâmetros da análise" era um parágrafo com todas as competências na ordem do arquivo. A seleção de vários períodos começava com todos marcados e só aceitava cliques competência por competência, com pouca diferença visual entre marcadas e desmarcadas. Na troca de recorte entre análises, o período único de uma densidade podia ser copiado para a evolução temporal, que ficava com uma só competência.
- **Agora:** "Abrangência dos dados" é uma escolha visível entre Municípios e Brasil (total nacional) em quantitativos, evolução temporal e relatórios; nas demais análises, a preparação informa que usa somente a fonte municipal. Durante a troca, a preparação continua na tela, bloqueada, com aviso de carregamento; se o novo recorte falhar, ela é mantida com o motivo. "Resumo da análise" mostra cartões de fonte, categoria, períodos e indicador, com os períodos em ordem cronológica e resumidos por intervalo. O seletor de vários períodos tem "Intervalo: de … até …", "Todos os períodos disponíveis", "Limpar", chips marcados com ✓ e a descrição da escolha. Períodos só atravessam a troca de recorte, ou a restauração do rascunho do recorte, quando a análise de destino aceita o mesmo modo (único ou vários).
- **Permanece:** cálculos, pré-exame, contratos e dados; os padrões de abrangência por análise; a opção "Abrangência da análise" nas condições avançadas; a memória da preparação de cada recorte na aba.
- **Motivo:** orientação em vídeo do responsável pelo produto (18/10/2026): dúvida sobre a abrangência (02:17–03:12), troca de recorte que voltou à tela inicial (03:12–03:35), parâmetros em texto corrido e fora de ordem (05:21–05:50) e escolha de períodos que desmarcou o intervalo pretendido (05:59–06:17). O defeito da troca entre análises apareceu na verificação visual desta mudança.
- **Documentação e testes:** README, guia da interface, validação da base Brasil e preparação guiada. Testes Node de `periods.ts` (descrição e intervalo). `ui_conversational_smoke.py` passa a trocar a abrangência em Quantitativos e confere a informação fixa na Densidade e o resumo. `ui_criteria_smoke.py` escolhe o recorte nacional em Quantitativos antes do comando de critérios. `ui_stabilization.py` usa o intervalo de períodos e ganha uma regressão da troca de recorte entre análises. Nenhuma verificação existente foi removida.

### 2026-10-18 · Territórios dentro da preparação

- **Antes:** cada análise tinha três etapas, "1. Territórios", "2. Preparação" e "3. Resultados". A seleção territorial ocupava uma etapa própria, com "Avançar para preparação" e "Voltar aos territórios".
- **Agora:** duas áreas, "1. Preparação" e "2. Resultados". A seleção territorial é um bloco da preparação, com resumo de uma linha ("Territórios: todos os territórios do recorte" ou "1 selecionado: ABREU E LIMA (PE)") e os botões "Escolher territórios", "Alterar territórios" e "Concluir seleção". O bloco começa recolhido. Comandos como "Volte para a seleção de territórios.", "Usar seleção na próxima análise" e "Usar como municípios-alvo" abrem a preparação com o bloco expandido. Em referência mais próxima e critérios, o bloco se chama "Municípios-alvo" e "Universo dos critérios". No recorte nacional, o bloco só informa o território único (Brasil), e o comando de territórios explica que a escolha de municípios vale para a abrangência Municípios.
- **Permanece:** o componente de seleção (busca, estado, limpar, adicionar correspondências e atalhos de análise), a preservação da seleção ao navegar, os cálculos e os contratos. Nenhum controle volta a ser empilhado numa página longa.
- **Motivo:** orientação em vídeo do responsável pelo produto (18/10/2026, 00:45–01:47 e 04:19–04:36): a etapa de territórios é desnecessária e a segmentação incomoda, sem voltar à rolagem longa que motivou as etapas.
- **Documentação e testes:** guia da interface, README e nota na auditoria de estabilização. O auxiliar `workspace()` de `ui_support.py` abre o bloco quando a jornada pede territórios, e os roteiros usam o auxiliar em vez dos rótulos antigos. As verificações de seleção, valores e exportações não mudaram.

### 2026-10-18 · Premissas de comparabilidade internas na base oficial

- **Antes:** na base Brasil governada, a evolução temporal exigia as caixas "Confirmo que os quantitativos e os períodos são comparáveis." e "Os territórios correspondem às mesmas unidades ao longo do tempo.". Comparações e rankings só dispensavam a confirmação numa competência municipal identificada, por inferência do navegador. A agregação exigia declarar populações sem sobreposição e a forma de contagem. O resultado temporal dizia que as premissas tinham sido declaradas pelo usuário.
- **Agora:** com o perfil governado reconhecido, `brazil_catalog_profile.py` aplica no backend a comparabilidade temporal, a comparabilidade entre municípios, as populações sem sobreposição e a soma dos componentes (regras do perfil). A identidade territorial ao longo do tempo só é aplicada depois de verificar nos dados que cada código mantém o mesmo nome em todas as competências. A interface não mostra essas caixas na base oficial, nem nas opções avançadas. `curated_defaults.premises` lista as premissas do recorte; `governed_premises`, nas opções do resultado, registra as aplicadas; "Método e limitações" informa a origem de cada uma.
- **Permanece:** cálculos, fórmulas, valores e o rótulo "Soma dos componentes (possível dupla contagem)". Bases importadas e significados alterados continuam com todas as declarações. A declaração explícita de ausência de sobreposição, nas opções avançadas, prevalece sobre a soma. Nada novo vai ao provedor de IA: a conversa lê só uma lista fixa de opções. Dados, manifesto e SPEC inalterados.
- **Motivo:** orientação em vídeo do responsável pelo produto (18/10/2026, 06:17–07:01): na base disponibilizada, o usuário não tem como confirmar essas premissas; a verificação deve ser interna e sem regressão. A tentativa anterior (`9d3c7cf`, revertida) só escondia as caixas e deixava a evolução bloqueada.
- **Documentação e testes:** README, validação da base Brasil (seção nova), guia da interface, Bloco 1 e nota na auditoria de estabilização. Testes novos de backend (catálogo sintético, evidência da identidade territorial, importações) e com dados reais. Em `test_real_resident_aggregation_is_not_national_unique_count`, a expectativa de 422 sem declaração mudou de propósito; continuam conferidos o rótulo de dupla contagem, as somas e a diferença para a contagem nacional, agora sem declarações. `ui_block1_smoke.py` e `ui_stabilization.py` passam a exigir a ausência das caixas e a origem nas notas, mantendo os valores conferidos.

### 2026-10-18 · Estabilização de navegação, períodos e comparações

- **Antes:** etapas controladas em dois componentes e uma regra CSS podiam ocultar a preparação; navegação atrasada após o cálculo podia desfazer o retorno do usuário. O seletor mantinha um modo local divergente dos períodos da análise. Configurações disponíveis desapareciam quando o pré-exame era aprovado; a atualização do pré-exame também podia reiniciar a navegação pelo carrossel. A comparação A/B era apresentada como um único território e perdia filtros. A proteção nominal removia o interrogativo “Quantos” do pedido ao intérprete.
- **Agora:** `App` controla a etapa única; botões, chat, retomada e reutilização abrem a etapa correspondente sem apagar escolhas. Os painéis inativos preservam estado e ficam ocultos; impressão continua incluindo o resultado. Período único e conjunto de períodos mudam atomicamente; seleção vazia não equivale a todos. A preparação oficial permite editar períodos e condições disponíveis; comparabilidade automática só vale com os significados reconhecidos preservados, em uma competência municipal identificada. O carrossel conserva a opção em exploração quando apenas a disponibilidade é atualizada. Comparações A/B exibem dois registros e as diferenças originais, com filtros, ordenação e exportação. A última resposta do agente permanece junto ao compositor. “Quantos/Quantas” são reconhecidos como interrogativos, mantendo a proteção de identificadores e dados.
- **Permanece:** dados, manifesto, SPEC, SVG do avatar, métodos, fórmulas, resultados numéricos e contratos analíticos. Importações e comparabilidade temporal conservam declarações necessárias. Mensagens preparam, nunca executam cálculos. CSV mantém as linhas originais do motor, inclusive a relação A/B.
- **Motivo:** auditoria da branch a partir de `7dd5d2c`, CI #330 reprovado e reprodução local da preparação oculta; falhas de produto distinguidas de roteiros que ainda interagiam com etapas simultâneas.
- **Documentação e testes:** guia da interface e README atualizados; relatório `AUDITORIA_ESTABILIZACAO_20261018.md`; nova jornada `ui_stabilization.py` registrada no executor, testes de comandos/validade do reconhecimento oficial e integração de proteção de identificadores. Roteiros existentes percorrem etapas sem remover asserções analíticas, de privacidade, exportação ou integridade. Nenhum teste foi removido ou enfraquecido.

### 2026-10-17 · Interface conversacional integrada, sessões e diagnósticos

- **Antes:** menu lateral permanente e chat em coluna separada; a investigação reunia todos os resultados sem distinguir diagnósticos; encerramento imediato por um controle separado.
- **Agora:** banner horizontal e cinco ações únicas (Início, Nova sessão, Nova análise, Histórico e Resultados); conversa expansível e campo contextual; personagem original junto à condução e aos resultados. Nova sessão exige confirmação, oferece exportação com limitação explícita por análise e revoga a sessão no servidor. Nova análise distingue criação independente e composição ordenada; intenção explícita na conversa evita a escolha redundante. O histórico reabre resultados e diagnósticos sem recálculo.
- **Permanece:** cálculos, fórmulas, validações, contratos analíticos/conversacionais, isolamento e limites de sessão, fontes nacional e municipal, manifesto, SPEC, personagem, visualizações, filtros e exportação técnica. Composição não harmoniza nem combina valores. Não há persistência nem exportação consolidada de múltiplas análises.
- **Motivo:** conduzir toda a investigação no mesmo ambiente, com distinção clara entre sessão, análise e diagnóstico, preservando identidade e rastreabilidade.
- **Documentação e testes:** guia da interface, relatório de rastreabilidade, README e guias temáticos atualizados. Jornadas preservam asserções funcionais e adotam a nova navegação; novo roteiro integrado registrado no executor. Teste de autorização PT corrigido para remover efetivamente o adendo em arquivos CRLF antes de exigir rejeição; nenhuma verificação de segurança foi relaxada.

### 2026-10-17 · Disponibilidade da investigação e encerramento visível

- **Antes:** expiração, reinício do servidor ou encerramento descartavam a investigação e recarregavam a página sem informar o motivo ao retornar.
- **Agora:** a abertura de uma nova sessão informa descarte por encerramento ou indisponibilidade/expiração, sem oferecer reabertura inexistente. A visão geral descreve apenas a página visível para evitar retenção de listas territoriais de todas as etapas.
- **Permanece:** prazo, isolamento, limites, descarte, memória temporária, contratos de API e proteções conversacionais. Guarda-se apenas um marcador de motivo no armazenamento da aba, removido no próximo aceite; nenhum resultado, token ou dado é persistido.
- **Motivo:** tornar a disponibilidade dos resultados compreensível e verificar as jornadas de maior volume e falhas.
- **Documentação e testes:** guia da investigação e relatório técnico; ampliação de `ui_investigation.py` com distância, paginação, limite real de referências, falha de rede e perda de sessão pelo backend.

### 2026-10-17 · Investigação progressiva e destaque territorial coordenado

- **Antes:** resultados podiam ser reabertos pelo histórico, mas faltava visão acumulada da investigação e controles visuais eram reiniciados ao navegar.
- **Agora:** etapas paginadas identificam operações, fontes, recortes, períodos, unidades e situação; cada resultado pode ser expandido/recolhido. Filtros, seleção, indicadores e páginas são lembrados por resultado. Destaque explícito entre etapas exige identidade compatível e informa diferenças; não transfere valores, classes ou relações. Resultados sem linhas e sem referência conversacional têm estados visíveis.
- **Permanece:** operações, motores, métodos, dados, SPEC, validações, exportações e histórico anterior; parâmetros só são retomados explicitamente, cálculos exigem execução, conversa usa referências verificadas e a retenção continua temporária.
- **Motivo:** permitir investigação contínua sem misturar resultados metodologicamente distintos.
- **Documentação e testes:** `ANALISE_EXPLORATORIA_INTEGRADA.md`, testes de compatibilidade do frontend e `ui_investigation.py` registrado no executor, com catálogo sintético e base versionada.

### 2026-10-17 · Incremento 3 — leitura ancorada de resultados

- **Antes:** a conversa não recuperava o resultado apresentado por referência verificada e não distinguia explicação de novo cálculo.
- **Agora:** densidade, quantitativos e comparação territorial admitem leitura do resultado da sessão, segmentos com caminhos verificáveis, relações já produzidas pelo motor, documentação PT e simplificação sem retirar fatos ou limitações. Relação ausente oferece preparação explícita de comparação, sem executá-la. A preparação atual e o recorte do resultado permanecem distintos. Alteração de dados, referência forjada ou conteúdo adulterado não sustentam resposta. Cortesia e descrição geral não dependem de base pronta. A minimização no caminho de sessão também reconhece variações de acento/caixa e protege o nome do arquivo.
- **Permanece:** cálculos, validações analíticas, limites/modelo do Gemini, catálogo literal e bloqueio EN. As demais operações continuam acessíveis diretamente; sua leitura analítica conversacional recebe insuficiência documental até haver composição específica validada. Não há explicação causal nem novo ranking derivado pelo chat.
- **Motivo:** tornar resultados exploráveis com controles proporcionais por construção, sem LLM auditor ou interpretação analítica livre.
- **Documentação e testes:** README, `CONVERSACAO_INCREMENTO_FN.md`, `EVOLUCAO_CONVERSACIONAL_20261016.md`, `test_result_conversation.py`, ampliação de testes de sessão e da jornada `ui_semantic_continuity.py` já registrada.

### 2026-10-16 · Incremento 2 — seleção contextual e sessão temporária

- **Antes:** resultados existiam apenas no navegador; não havia vínculo de sessão no servidor, expiração efetiva ou controle de encerramento. “Esses municípios” e correções de indicador podiam perder o contexto.
- **Agora:** sessão opaca em memória com expiração de 1.800 segundos e encerramento; captura verificada da seleção/parametrização; IDs de resultados resolvidos somente na sessão de origem; respostas tardias rejeitadas por revisão. Referências dêiticas, correção de quantidade/densidade e inclusão de município reaproveitam preparação. A conversa informa possibilidades atuais sem executar.
- **Permanece:** métodos e motor, manipulação direta da interface, ausência de persistência de arquivos e limites do Gemini. API sem sessão conserva compatibilidade; a interface utiliza sessão.
- **Motivo:** consciência de tela sem confiar em resultados enviados pelo navegador nem criar banco de dados.
- **Documentação e testes:** README, `EVOLUCAO_CONVERSACIONAL_20261016.md`, `test_conversation_session.py` e ampliação de `ui_semantic_continuity.py`, já registrada no executor.

### 2026-10-16 · Incremento 1 — catálogo PT e continuidade conversacional

- **Antes:** explicações metodológicas usavam textos locais não materializados do catálogo; saudações podiam reiniciar a apresentação e referências explícitas só alcançavam a última mensagem.
- **Agora:** densidade, distância e agregação usam formas PT literais verificadas contra o Anexo A; EN bloqueado. O contrato reconhece intenção de esclarecimento, simplificação, próximos passos e alteração contextual. Cortesia do modelo é limitada por construção; saudação repetida é breve; referências explícitas atravessam perguntas intermediárias. Simplificação reorganiza formas existentes, sem paráfrase metodológica.
- **Permanece:** cálculos, dependências externas, modelo, cota e controles de execução. Nenhuma forma do catálogo foi reescrita.
- **Motivo:** autorização expressa de implementação e uso delimitado PT. Adendo APT-20261016 excepciona somente a dependência de aprovação EN para uso PT local.
- **Documentação e testes:** `DECISAO_CATALOGO_PT_20261016.md`, `EVOLUCAO_CONVERSACIONAL_20261016.md`, adendo da SPEC e `test_document_conversation.py`. Expectativa textual de densidade atualizada para a fórmula canônica; motivo documentado no relatório de execução.

### 2026-10-16 · Interpretações concorrentes, continuidade municipal e painéis de conversa/resultados

- **Antes:** o prompt limitava o modelo a uma capacidade; a interpretação não se ligava à seleção municipal local e pedidos subsequentes voltavam a orientações genéricas. A fonte e o carrossel repetiam-se após cada interação. O histórico só aparecia a partir do segundo cálculo, dentro do resultado; preparação e resultado longos afastavam o campo de mensagem.
- **Agora:** o contrato aceita até cinco candidatas de operação/indicador com âncoras literais no pedido sanitizado atual. Leituras materialmente diferentes apresentam escolhas; sem base, a escolha prepara rascunho e, com base, prepara a análise localmente. A capacidade validada pode ser ligada aos nomes municipais pelo Python, sem enviar o catálogo ao provedor. Comparações com um município perguntam qual outro; pedidos de dois ou três sem nomes pedem os nomes e aproveitam a próxima mensagem na mesma fonte. Não há seleção arbitrária de municípios. Orientação e agradecimento são atendidos inclusive durante essa pendência, sem apagá-la. A resposta do backend é preservada na conversa.
- **Interface:** conversa à esquerda e preparação/resultados à direita a partir de 1.024 px, com rolagens independentes e compositor visível; em telas estreitas, painéis empilhados. Botões levam à preparação ou ao resultado dentro da área de análise. A fonte atual tem identificação compacta; o carrossel fica recolhido depois da escolha. “Histórico de análises” permanece acessível desde zero ou um resultado e reabre cálculos em memória sem recalcular. A legenda do mapa acompanha a largura do painel, sem estreitar o canvas por causa da largura total da janela.
- **Permanece:** motor determinístico, confirmação e cálculo explícitos, dados e SPEC intactos, proteção do conteúdo enviado ao provedor, validação de homônimos/períodos e parâmetros metodológicos. Histórico temporário em memória; consultar resultado anterior não restaura opções silenciosamente. A cobertura da arquitetura FN/CFG da SPEC continua parcial.
- **Motivo:** permitir continuação natural após resultados e esclarecer ambiguidades reais, preservando a visibilidade da conversa e o acesso aos cálculos anteriores.
- **Documentação e testes:** README, `CONVERSACAO_INCREMENTO_FN.md`, `SEMANTIC_BRIDGE_ADAPTACOES.md` e Blocos 1/3. Testes de alternativas ancoradas/rejeitadas, municípios pendentes, privacidade e orientação durante pendência; nova jornada `ui_semantic_continuity.py` registrada no executor e CI com provedor simulado. As jornadas existentes mantêm cobertura: histórico passa a ser localizado no topo do painel e a fonte pelo identificador compacto; não dependem mais da apresentação repetida. No teste de resize do mapa, a falha era medir o canvas no tamanho de impressão antes de o `ResizeObserver` retornar à tela; a sincronização agora espera a largura efetiva do canvas, mantendo a tolerância e as verificações anteriores.


### 2026-10-15 · Conversa contextual e resultados com mapas, gráficos e filtros acessíveis

- **Antes:** respostas explicativas antes da escolha da fonte eram substituídas pela apresentação inicial; barras desapareciam acima de 40 territórios e linhas acima de oito. O mapa da base Brasil aguardava um formulário técnico na aba de resultados. Tabelas truncavam em 150 linhas; JSON embutido, checklist territorial duplicado e botões PNG sobrecarregavam a exploração.
- **Agora:** perguntas sobre capacidades, conceitos e agradecimentos recebem o conteúdo correspondente, inclusive antes da fonte e sem consumo do provedor nos casos locais. Barras com rolagem incluem todos os territórios; séries têm páginas de oito, preservando lacunas. Quantitativos de pessoas com FTS confirmado são apresentados como “profissionais”. Tabelas têm filtros por coluna, comparações numéricas, ordenação visual, páginas de 150 e CSV de todo o filtro. A seleção pela tabela só vai à preparação por ação explícita. Retomada de parâmetros continua direta; metadados técnicos ficam no JSON. Removidos formulário da aba Mapa e botões PNG.
- **Mapa Brasil:** a versão íntegra correspondente ao manifesto governado recebe configuração contextual **somente de apresentação**, com SIRGAS2000 e formato decimal da fonte; a premissa ilustrativa e sua origem ficam visíveis e no JSON. O datum original continua não declarado pela fonte. Não se aplica a uploads nem a versões externas diferentes; dados, pré-exame, métodos de distância e opções analíticas não são alterados. Em uploads, a origem pode ser configurada nas opções avançadas da preparação.
- **Permanece:** resultados integrais, valores nulos e precisão original, CSV superior, JSON, impressão e histórico temporário recolhido em “Análises anteriores”. Nenhum arquivo da base ou SPEC foi alterado; nenhum dado é enviado ao provedor de IA. Os controles de invalidação e as notas técnicas já retiradas continuam ausentes.
- **Motivo:** corrigir os fluxos apontados na navegação local e tornar as visualizações previstas no Bloco 3 acessíveis sem parâmetros técnicos nos resultados.
- **Documentação e testes:** README, Blocos 1 e 3; testes de conversa e representação (incluindo mapa automático, restrição de versão e invariância dos cálculos). As jornadas existentes mantêm a cobertura: retomada direta substitui a abertura do antigo painel; JSON exportado substitui o JSON em tela; tabela + reutilização explícita substituem o checklist; ausência dos PNG, impressão e exportações substituem a antiga expectativa de download de imagem. `ui_visibility_diagnostic.py` passa de diagnóstico do defeito a regressão com 180 territórios, filtros, paginação e séries. O manifesto permanece somente leitura.

### 2026-10-15 · Análises anteriores acessíveis na sessão

- **Antes:** o histórico existia apenas internamente; não havia acesso à lista de resultados já obtidos.
- **Agora:** após a segunda análise, o usuário dispõe de **“Análises anteriores”**, painel recolhido por padrão, com títulos, solicitação, período e indicação de qual resultado está em exibição. Pode reabrir um resultado desta sessão diretamente, sem nova chamada ao motor.
- **Permanece:** resultados e parâmetros continuam temporários e apenas em memória; nenhum login ou salvamento persistente. Reabrir não modifica automaticamente os parâmetros, a fonte ou a seleção atual. Resultados de outra fonte podem ser consultados, mas não reutilizados para novas análises. O controle de invalidação **não** foi restaurado.
- **Motivo:** disponibilizar ao usuário a consulta a análises anteriores, sem expor controles internos e sem sobrecarregar a interface.
- **Documentação e testes:** atualização de `Docs/BLOCO1_RESULTADOS_EXPLORAVEIS.md`; jornada `ui_block1_smoke.py` verifica quatro resultados, ida e volta entre eles, ausência de nova requisição e regressão com base sintética e Brasil real.

### 2026-10-15 · `dbaa0bd` · Histórico de resultados e invalidação retirados da interface

*Registro tardio: a mudança foi publicada sem registro. Ela foi confirmada pelo responsável pelo
produto em 15/10/2026, que decidiu mantê-la.*

- **Antes:** a página de resultados exibia o painel "Histórico de resultados", uma lista numerada dos
  resultados da sessão com a situação de cada um ("Válido · vigente", "Válido · histórico não vigente"
  ou "Invalidado") e o botão "Voltar ao resultado anterior". Na distribuição, o painel só aparecia a
  partir do segundo resultado. Cada resultado oferecia "Registrar correção que invalida este
  resultado": com um motivo factual, o resultado ficava INVALIDADO, perdia o CSV e a retomada de
  parâmetros e deixava de ser reaproveitado. Em "Método e limitações" apareciam, entre outras, as
  notas técnicas "Período AAAAMM composto em memória…" e "Identificação territorial: …".
- **Agora:**
  - A página mostra só o resultado atual. Não há lista de resultados nem botão para voltar ao anterior.
  - Não é possível invalidar um resultado pela interface. O JSON de "Método e parâmetros" traz sempre
    `validity: "VALIDO"` e `invalidation_reason: ""`. Os campos continuam no contrato por
    compatibilidade.
  - As duas notas técnicas citadas deixaram de aparecer na tela, mas continuam no JSON exportado.
- **Permanece:** o histórico em memória da sessão continua existindo internamente, e nada é gravado
  de forma permanente. Ele sustenta:
  - o reaproveitamento de cálculo idêntico ("Resultado existente recuperado, sem recalcular.");
  - a ação "Retomar parâmetros deste resultado";
  - a navegação entre competências já calculadas do mesmo pedido;
  - a recuperação de critérios combinados;
  - a indicação de situação do resultado ("válido e vigente" ou "histórico válido · não vigente").
- **Motivo:** simplificação da interface, por decisão do responsável pelo produto.
- **Documentação e testes:**
  - Documentos corrigidos junto com este registro: `Docs/MICROITERACAO_INTERFACE_DISTRIBUICAO_20261015.md`,
    `Docs/BLOCO3_MAPAS_VISUALIZACOES.md` (seção 9) e `Docs/BLOCO1_RESULTADOS_EXPLORAVEIS.md` (atualização final).
  - `ui_conversational_smoke.py` e `ui_block1_regression.py` verificam a ausência do painel, do controle
    de invalidação e das duas notas.
  - Os testes de invalidação pela interface foram retirados em `dbaa0bd`.


### 2026-10-17 · Regularização retrospectiva da iteração visual e do recorte Brasil

Registro retrospectivo dos commits publicados na mesma branch sem atualização simultânea deste documento. Esta regularização não equivale a homologação funcional; os testes de interface e o CI continuam sendo a evidência necessária.

- **cd3b554, 9ed4bd8, eba9952:** simplificação do banner inicial, preservação do contrato de propriedades do componente, redução da altura e ajuste de legibilidade. Permanece a possibilidade de iniciar análise pela conversa e importar dados no fluxo existente.
- **c6acac3, a0ea2d4:** simplificação da identificação visível do resultado e supressão de estado técnico redundante; metadados técnicos permanecem disponíveis para exportação. Não há alteração pretendida de cálculo.
- **b5fa0a6, fd34839:** modo de resultados em largura ampliada com conversa abaixo, retirada de atalhos redundantes e limpeza de importação não utilizada. A navegação do histórico e a execução de análises devem permanecer disponíveis.
- **92863b3, 8a4d631, d7cfa00:** navegação com Início, Tipos de análise expansíveis e Resultados; uso do identificador declarado de cada análise e limpeza de importações. Não se pretende alterar o catálogo de análises nem os contratos analíticos.
- **78b7313, 9e9fd9d:** encaminhamento de pedidos explícitos pelo Brasil inteiro ao recorte nacional governado, com serialização da seleção após proposta conversacional. O objetivo é utilizar os registros nacionais próprios, e não somar registros municipais. A efetividade deste fluxo depende de validação específica com dados reais e jornadas de navegador.
- **911c7f7:** fechamento das duas expressões JSX condicionais do menu de análises (desktop e móvel) que impediam a compilação TypeScript, identificado na execução CI #235.

**Escopo preservado:** sem alteração deliberada dos arquivos de dados, motor determinístico, regras de cálculo ou especificação de implementação. **Pendências de validação:** build frontend, governança, jornadas de navegador e seleção do agregado nacional na interface. A regularização documental não substitui essas verificações.


### 2026-10-17 · Refinamento de navegação e persistência explícita da sessão

- **4d8fc5f:** menu Histórico de análises recolhe ao clicar fora, pressionar Escape ou selecionar análise anterior; preserva a consulta sem recálculo.
- **0b7d93f:** bordas azuis e contraste reforçado no painel de conversa, cabeçalho, barra de ferramentas e histórico; somente apresentação.
- **a709296, ca13784:** opção Nova análise restaurada nos menus desktop e móvel, com confirmação e aviso de que o histórico existe apenas na sessão. Nova análise limpa a seleção e o resultado em exibição, preservando fonte e histórico da sessão; não encerra sessão nem altera cálculos.
- **df0e491:** exportação CSV e impressão/PDF em evidência, aviso de que o histórico é temporário; o botão JSON foi removido da barra principal e sua função técnica deslocada para opções avançadas, preservando rastreabilidade e testes existentes.
- **bf1def0:** roteiro de navegador atualizado para acessar a exportação técnica na área avançada; preserva conferências de seleção visual e identificadores do resultado.

**Validação:** sujeita ao GitHub Actions no HEAD posterior a este registro. Nenhuma alteração deliberada no motor determinístico, nos arquivos nacionais/municipais ou nos contratos de cálculo.

### 2026-10-17 · CI #252 — manutenção das jornadas após recolhimento do histórico

- **d4ae485:** no teste de Bloco 1, reabre o histórico após a seleção anterior, preservando a asserção de que o item em exibição fica desabilitado, a contagem de resultados e a ausência de recálculo. O fechamento automático do menu permanece funcional.
- **ea230b0:** no teste de regressão, corrige a referência inexistente `board` para o localizador `result` já definido; mantém o teste da exportação técnica JSON e dos metadados.
- **Diagnóstico:** CI #252 (run 39074064405) apresentou duas falhas de histórico no mesmo roteiro (dados sintéticos e Brasil real) e uma falha por `NameError` em roteiro de regressão. Backend, dados reais, frontend, interface conversacional e governança haviam passado.
- **Escopo:** somente testes de navegador e este registro; nenhum cálculo, dado, contrato ou código de interface foi modificado. **Resultado:** pendente de aprovação do CI subsequente.

### 2026-10-17 · Contrato de testes de interface por comportamento

- **63365ba, 1977f2d:** adicionados identificadores estáveis (`data-testid`) aos controles de nova análise, confirmação, exportação CSV, impressão/PDF, opções técnicas e histórico. Os rótulos acessíveis permanecem disponíveis e a lógica de produção não foi alterada.
- **8a62496, 2486b14:** jornada Playwright estendida para confirmar fechamento do histórico por clique externo e cancelamento de nova análise sem recálculo nem perda do resultado; o botão é localizado dentro da navegação desktop. Permanecem as asserções de reabertura, contagem de linhas e não recálculo.
- **Diretriz permanente:** alterações de interface exigem identificar roteiros Playwright afetados, preservar asserções funcionais e acrescentar cobertura para novos comportamentos. Preferir seletores acessíveis e identificadores estáveis, sem afrouxar os critérios de aceite apenas para obter CI verde.
- **Validação:** aguarda execução do CI no HEAD desta iteração; não declarar aprovação antes de verificar os jobs.


### 2026-10-17 · CI #263 — contenção de largura intrínseca na interface integrada

- **7bde790:** CSS da área integrada ajustado para permitir encolhimento de componentes flexíveis, cartões e textos extensos, sem ocultação global de conteúdo.
- **Comportamento: sem alteração —** correção exclusivamente de apresentação responsiva; não modifica navegação, cálculos, contratos analíticos, dados, sessão ou personagem.
- **Evidência:** CI #263 (run 39084993288) aprovou backend, dados-reais, frontend e ui-conversational, mas ainda reprovou ui-block1 por transbordamento horizontal em quatro roteiros. A correção CSS foi insuficiente e exige diagnóstico de elemento excedente antes de nova intervenção.
- **Governança:** o job reprovou pela ausência deste registro no commit 7bde790; esta entrada regulariza a rastreabilidade documental sem afirmar que a regressão visual foi resolvida.


### 2026-10-17 · Diagnóstico dirigido de transbordamento no CI #264

- **2a57a06:** instrumenta a asserção já existente de largura em `ui_integrated_workspace.py` para incluir no erro o tamanho da página e os primeiros elementos que ultrapassam a janela, com coordenadas e dimensões. A condição de aprovação permanece exatamente a mesma.
- **Comportamento: sem alteração —** somente diagnóstico de teste Playwright; nenhum componente de produto, regra, dado ou cálculo foi modificado.
- **Motivo:** CI #264 manteve as quatro falhas de largura em `ui-block1`, apesar da correção CSS anterior. A evidência de qual elemento transborda é necessária para uma correção direcionada.
- **Validação:** aguardando logs do CI do novo commit; não declarar correção visual antes da nova evidência.


### 2026-10-17 · CI #266 — correção localizada da barra de visualizações

- **863d178:** o Playwright identificou viewport 390 px, largura da página 403 px e botão `Tabela` até x=403; a barra de abas `Mapa / Gráficos / Tabela` era `inline-flex` sem quebra. Passou a usar largura disponível e quebra de linha, preservando rótulos, seleção, papéis acessíveis e conteúdo das visualizações.
- **Comportamento:** a barra de visualizações passa a quebrar linhas em telas estreitas; não altera o cálculo, as representações, os dados, os contratos analíticos nem o personagem.
- **Limite:** SVGs e tabelas largas são conteúdo interno a examinar nos testes; não foram escondidos por `overflow-x:hidden` global nem houve redução das asserções.
- **Validação:** pendente de CI no commit que inclui esta entrada.


### 2026-10-17 · Respostas textuais na etapa de seleção de fonte

- **563af9d, 8152ff0:** a escolha explícita `Dados do Brasil` e equivalentes restritos passa a acionar o mesmo `chooseBrazil` utilizado pelo botão; pedidos explícitos de importação acionam o seletor existente. O roteamento ocorre somente enquanto não há fonte escolhida. O texto original permanece no contexto da sessão.
- **Comportamento:** respostas diretas à pergunta sobre a fonte deixam de ser tratadas como solicitações analíticas ambíguas. Solicitações de análise abertas continuam submetidas ao interpretador existente.
- **Escopo:** nenhum motor, regra analítica, base, SPEC ou SVG alterado. As demais simplificações da jornada (comparabilidade governada, etapas e apresentação de comparações) não foram implementadas por estes commits e exigem verificação específica.
- **Validação:** aguardando TypeScript, testes e CI do HEAD que inclui este registro; não declarar conclusão integral da iteração.


### 2026-10-17 · CI #271 — corrida do diálogo de privacidade após revogação de sessão

- **921c113:** em `ui_investigation.py`, após o encerramento da sessão pela API, o diálogo de privacidade pode surgir entre a consulta `is_visible()` e o clique em Resultados. O teste agora limita a tentativa de clique a 2,5 s e só tolera seu timeout quando o diálogo obrigatório realmente está visível; caso contrário, propaga a falha original.
- **Comportamento de produto: inalterado.** A privacidade continua bloqueando cliques no conteúdo de fundo; o teste exige aviso de sessão expirada, aceite explícito e limpeza dos resultados anteriores. Não usa `force=True`, não desabilita o diálogo nem remove asserções.
- **Validação:** aguardar o CI do HEAD; a correção elimina somente a corrida do roteiro e não implica aprovação antecipada da suíte.


### 2026-10-17 · Conversa contextual e compositor inferior

- **30b728a:** remove da apresentação a transcrição expansível da conversa; preserva mensagens na memória da sessão e move alternativas de esclarecimento da resposta atual para o contexto visível, sem depender da transcrição. O histórico de análises permanece separado e acessível.
- **d1bce10:** a investigação ocupa ao menos a altura disponível, com compositor ancorado na parte inferior quando há pouco conteúdo, e caixa de digitação contornada em verde alinhado à identidade do banner. A posição sticky existente é preservada na exploração de resultados.
- **Escopo:** interface conversacional e CSS; motor, dados, SPEC, personagem e API analítica inalterados.
- **Limites:** não automatiza confirmações metodológicas nem substitui a preparação por um novo fluxo progressivo; essas mudanças exigem implementação e testes específicos. Validação de CI pendente.

- **d53bfc1, c5ade11:** roteiros de navegador atualizados para exigir ausência do histórico conversacional visível e continuar testando a continuidade semântica, escolhas contextuais, resultados e limpeza de sessão. Nenhuma asserção analítica foi retirada.


### 2026-10-17 · Preparação governada e etapa focalizada

- **b0f9044:** a confirmação de comparabilidade para comparação/ranking é inferida apenas quando a base brasileira é curada, municipal, com período único selecionado, unidade de contagem, quantitativo, população e território associados e denominador certificado pelo perfil curado. Em outros recortes ou arquivos importados, permanece a confirmação explícita. O motor continua validando o pedido.
- **64e0b29:** a seleção de período em operações de competência única é uma etapa focalizada na preparação conversacional da base curada, com retorno explícito à escolha. Os parâmetros e execução só aparecem após essa escolha; não são empilhados junto ao seletor.
- **Comportamento:** redução de confirmações redundantes apenas sob metadados governados e redução da rolagem acumulativa na etapa de período; nenhuma operação estatística, arquivo de dados, SVG, API ou SPEC alterados.
- **Limitações:** ainda falta simplificar integralmente todas as etapas e a apresentação comparativa em linhas distintas. O CI e a inspeção visual do HEAD são necessários antes de considerar estes ajustes aprovados.


### 2026-10-17 · Etapas ativas navegáveis na investigação

- **beb0412:** a área principal da investigação passa a exibir uma etapa por vez: seleção de territórios, preparação ou resultados. As etapas são acessíveis por botões com `aria-current="step"`; a etapa de resultados fica indisponível antes de haver resultado ou execução. O estado de parâmetros e seleção continua no componente pai, sem descarte ao navegar.
- **288f5da:** os comandos conversacionais restritos de navegação ("territórios", "preparação", "resultados", "voltar", "avançar") usam o mesmo estado dos botões, sem reinterpretar os comandos como análises ou recalcular dados.
- **d31f32c:** a navegação global para Resultados e a chegada de um resultado sincronizam a etapa ativa; a última resposta do agente acompanha preparação ou resultados.
- **Governança:** nenhuma alteração em algoritmos, bases, APIs, regras de validação ou exportação. A UI deixa de renderizar simultaneamente os três painéis; isso pode exigir atualização de testes de navegação que pressupunham o empilhamento anterior. Testes de CI e inspeção visual ainda pendentes.


### 2026-10-17 · Rastreabilidade complementar exigida pelo CI #290

- **648fb62** — Comportamento: a escolha do período na base curada torna-se uma etapa focalizada; informações de outras etapas deixam de ser exibidas simultaneamente.
- **f2595cf** — Comportamento: a tabela passa a admitir apresentação vertical dos registros comparados, sem alterar os dados exportados.
- **eef02d6** — Comportamento: a apresentação vertical é habilitada para a operação de comparação territorial.
- **b99948a** — Comportamento: a resposta atual do agente acompanha a preparação ativa, sem exigir rolagem até o rodapé.
- **82bc86e** — Comportamento: sem alteração — correção de fechamento JSX da resposta atual para restabelecer compilação.
- **Validação:** o CI #290 revelou erro de compilação JSX e quatro commits sem registro. As correções foram publicadas; aprovação depende da nova execução do CI.

- **2190e59** — Comportamento: sem alteração — remoção de efeito de rolagem que ainda referenciava o histórico visual já retirado; corrige erro TS2304 identificado no CI #292.

### 2026-10-18 · Inicialização da interface após CI #294

- **280f89d** — Comportamento: sem alteração — corrige a ordem de inicialização de `curatedComparisonReady` em `App.tsx`, posicionando-a antes do uso de `semanticOptions()` nas dependências de efeito avaliadas durante a renderização. Evita acesso à variável antes da inicialização e permite que o diálogo inicial de privacidade seja montado.
- **Diagnóstico:** no CI #294, backend, dados reais, compilação frontend e governança passaram; todos os roteiros Playwright falharam antes de começar, aguardando `Li e concordo`. A falha de renderização é consistente com a referência antecipada observada no código. A correção deve ser confirmada por nova execução de navegador; não se alteraram testes para contornar a falha.

### 2026-10-18 · Bateria de estabilização da navegação progressiva

- **0be6576** — Comportamento: a última resposta do agente permanece visível também na etapa Territórios. Preserva o contexto conversacional quando o usuário alterna entre as etapas, sem reintroduzir o histórico acumulado.
- **64db942, 42d4009, 666ba63, 0481a62, 29ed5a2** — Testes: adequação inicial dos roteiros Playwright para seleção territorial em etapa própria e histórico visual removido. As asserções de seleção e dados continuam.
- **aec647d, 223e393, 7c7d0e, a29a7e4, 08e84d3** — Testes: retorno explícito à etapa Preparação antes de configurar ou executar; substituição de navegação legada pela etapa numerada.
- **bb94ef8, 5417716, 7a33cd8, 14f39e8** — Testes: controles técnicos de dados importados e critérios são acessados pela etapa Preparação; a seleção compartilhada é verificada na etapa Territórios.
- **c9ceb01** — Testes: em base brasileira governada, a confirmação manual de comparabilidade não deve aparecer; a execução continua exigindo resposta analítica válida.
- **402c690** — Testes: comentário esclarece que bases importadas continuam exigindo declaração explícita de comparabilidade.
- **Garantias:** nenhum motor analítico, dado original, regra de pré-exame, API ou SPEC foi alterado. Os testes mantêm verificações de valores, quantidade, seleção, execução e identidade de resultados. A aprovação depende de execução CI completa, inclusive testes de navegador.

- **1fccd12** — Teste: valida reseleção territorial após abrir explicitamente a etapa Territórios e ausência da confirmação manual na base oficial governada.
- **c1bbc5c** — Comportamento: sem alteração — inclui `data-testid="comparison-territory-row"` nas linhas verticais da comparação, permitindo testes sem dependência da estrutura HTML visual.

- **8d52c50, 6e58f4b** — Testes: preservam o rótulo específico das condições avançadas para arquivos importados; a navegação até a etapa Preparação continua explícita. Não se altera o requisito de confirmar coordenadas importadas.

- **79e7daa** — Teste: verifica explicitamente três territórios em registros visuais separados na comparação, além da identidade e dos valores retornados pelo motor.

- **387c746** — Comportamento: a abrangência territorial, parâmetro contextual de fonte, permanece acessível durante a etapa de escolha de período. Corrige o bloqueio de navegação ao alternar base municipal/nacional identificado no teste conversacional do CI #322, sem exibir os demais parâmetros técnicos antecipadamente.

- **60d596d** — Teste: confirma que a descrição curada e o botão de cálculo surgem após a seleção de competência; a escolha de múltiplos períodos usa a navegação explícita de volta e avanço. Corrige expectativa de empilhamento no teste conversacional identificada no CI #324.

- **bc49fa3** — Comportamento: ao trocar de período único para múltiplos períodos, o seletor envia uma única transição `onMultiple(periods)`; o pai já limpa o período único. Evita callbacks conflitantes que poderiam esvaziar a seleção e bloquear Avançar. Detectado na execução conversacional do CI #326; requer validação posterior.

- **d7ff52d** — Teste: após HTTP 200 de análise, aguarda a renderização assíncrona da tabela antes de verificar uma linha; não altera o valor esperado nem o critério de aceitação. Falha de sincronização detectada no CI #328.

### 2026-10-18 — Regularização histórica da tentativa de simplificação revertida

Os commits abaixo foram publicados durante uma tentativa de simplificação da interface, posteriormente **integralmente revertida** pelo commit `40504a3761e739b6d4cf61c656fe4b95ed9c8c92`. Esta entrada registra o histórico exigido pela governança, **não reintroduz as mudanças**. O estado dos arquivos de produto e testes após a reversão corresponde exatamente à árvore da versão estável `5c40232fabbb4e266fdb5911e5aee0afe3a5f08d` (CI #331 aprovado).

- `ff7d023`: unificação experimental das etapas Territórios e Preparação; revertida.
- `68f69be`: redirecionamento experimental dos comandos territoriais; revertido.
- `9d3c7cf`: remoção experimental de confirmações de comparabilidade da interface; revertida.
- `15fba0d`: reformulação experimental de textos e abrangência territorial; revertida.
- `3575484`: ampliação experimental da tipografia operacional; revertida.
- `9678d22`: exibição condicional experimental do formato numérico; revertida.

**Situação atual:** nenhuma dessas alterações permanece no produto. A reversão mantém as regras analíticas, os testes e os dados do baseline aprovado. O presente commit altera exclusivamente este registro documental.
