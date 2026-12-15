# Painel integrado de bolhas

Decisões do responsável pelo produto de 21/10/2026: gráfico de bolhas autorizado, num painel próprio ao qual o usuário
acrescenta municípios. A população aparece sempre no tamanho da bolha. Os eixos dependem das análises escolhidas:
densidade ou quantidade e, com a referência, a distância até ela. Conjuntos de municípios agregados viram uma bolha, e a
variação percentual entre duas competências se integra ao desenho. A SPEC admite o gráfico de bolhas pelo
**Adendo BOL-20261021** (fim de `IMPLEMENTATION_SPEC.md`), que dá a redação vigente de RQ-REP-10 e o nome vigente de
CAP-REP-02. O corpo v1.2.4 continua literal, porque o catálogo CFG-DOC o confere pelo SHA-256 e pelos localizadores do
Anexo A.

Decisões de 22/10/2026 (página única de análise): uma análise integrada, sem as telas clássicas, sobre a base do Brasil
(estados ou municípios) ou sobre planilhas enviadas, com tendência, grupos por posição, faixas, condições, ordenação,
comparação e rotatividade. O complemento de 22/10/2026 do Adendo BOL-20261021 admite a cor da bolha pela família da
classe de tendência de CAP-TEN-01 e a rotatividade em barras de 100%.

Decisões de 24/10/2026 (rodada de ajustes de interface): o nível `brasil`, o país inteiro como uma unidade, com o total da
fonte nacional (decisões D3 e D4); no nível `estados`, a escolha de um, vários ou todos os estados (`estados`); e a
frase-resumo individual quando há um território só, sem faixas artificiais nem contagens zeradas quando há vários.

Decisões de 06/11/2026 (navegação por níveis, comando do responsável, itens 2 e 3): a interface deixa de oferecer o Brasil como
unidade de análise (o todo passa a ser a referência fixa de toda análise; o nível `brasil` continua na API, com o mesmo
contrato); os números do lugar em uso vêm prontos da rota 5 (`POST /api/painel/lugar`); e o mapa vendo por estado recebe, na
rota 3 com `grupos: true`, o ponto de desenho de cada estado (divergência aprovada de RQ-REP-07 só para a bolha no centro).

Este documento descreve o motor e as rotas. A tela tem documento próprio.

## Dois formatos de pedido

`POST /api/painel` aceita dois formatos, decididos pela presença de `nivel` em `options`:

- **Sem `nivel`: contrato de 21/10/2026** (seção "Motor e rotas"). Só a base Brasil oficial, com as chaves e a resposta
  de então, sem mudança. Uma chave da página única nesse formato é desconhecida (422 "Parâmetro não reconhecido no
  painel: … As chaves da página única valem com nivel …"), e uma planilha enviada é recusada com o texto de sempre.
- **Com `nivel`: página única, 22/10/2026** (seção "Página única"). Base Brasil (municípios ou estados) ou planilha
  enviada, as análises novas e os campos fixos de topo (`nivel`, `indicador`, `rotulos`, `disponibilidade`, `contexto`,
  `sessao`). A tela da página única envia sempre `nivel`.

`POST /api/painel/referencias` e `POST /api/painel/mapa` (23/10/2026) têm um formato só, com a base Brasil ou uma
planilha enviada.

## Motor e rotas

### Visão geral

- **Rotas:** `POST /api/painel`, `POST /api/painel/referencias`, `POST /api/painel/mapa`, desde 27/10/2026,
  `POST /api/painel/territorios` e, desde 06/11/2026, `POST /api/painel/lugar` (`backend/main.py`). O motor
  fica em `backend/painel.py`; a frase-resumo da página única, em `backend/resumo_painel.py`.
- **Base (sem `nivel`):** só a base Brasil oficial (fonte municipal), numa competência e numa categoria. Arquivo importado
  recebe 422: "O painel integrado usa só a base Brasil oficial (fonte municipal) nesta versão; …". Com `nivel`, ver
  "Planilhas enviadas".
- **Números:** todo número vem do motor, pelas mesmas funções das análises, sem fórmula paralela. A tela só posiciona,
  filtra e desenha (RQ-REP-09). A régua "abaixo de / acima de" é filtro visual sobre os valores devolvidos e não inicia
  análise (RQ-REP-06).
- **Privacidade:** nenhum nome, valor, campo ou arquivo vai ao provedor de IA. As rotas não chamam o Gemini, e nem a
  frase-resumo nem as coordenadas do mapa entram em contexto enviado a ele.

### Formulário (as seis rotas; a sexta, `/api/painel/criterios`, desde 07/11/2026)

Multipart, no padrão de `/api/analyze`:

| Campo | Uso |
|---|---|
| `dataset` | `brazil` para a base do Brasil. Vazio com `file` (planilha enviada, só com `nivel` na rota 1). |
| `file` | Planilha enviada (CSV, XLSX ou XLS, até 15 MB, ou 15.000.000 bytes; até 01/11/2026, 30 MB), lida como em `/api/analyze`; nada é guardado. |
| `sheet` | Aba da planilha, quando o arquivo tem mais de uma (sem ela, 422 "Escolha a planilha (aba) do arquivo …"). |
| `scope` | `municipal` (ou `auto`, que no painel é municipal). Ignorado com planilha. |
| `dataset_version` | Versão da inspeção. Integridade conferida pelo manifesto a cada pedido; versão divergente → 422 "A base Brasil foi atualizada. …". |
| `mapping` | Mapeamento da inspeção. Na base Brasil, o do perfil oficial: código IBGE, município, período, categoria, quantidade e população e, com a referência, latitude e longitude; vazio vale o perfil oficial; papel sem coluna é ignorado. Nas planilhas, ver "Planilhas enviadas". |
| `options` | JSON descrito em cada rota. Chave desconhecida → 422 "Parâmetro não reconhecido no painel: …". |
| `geo_version` | Opcional, na rota 1 com referência (ou com `consulta`), na rota 4 e no mapa, só na base Brasil: como em `/api/analyze`, recusa o pedido se a camada complementar de coordenadas mudou depois da preparação. |
| `context_revision` | Revisão do contexto da sessão (a mesma da conversa). Na página única, decide se o resultado é gravado na sessão; nas rotas 2 a 5, aceita e não usada (nada é gravado). |
| `X-ADT-Session` | Cabeçalho opcional, só na rota 1: registra o evento de sessão `CONFIRMACAO`, como `/api/analyze`; na página única, grava também o resultado (seção "Sessão"). |

Recusas da proteção de carga (desde 01/11/2026; `backend/carga.py` e `README-development.md`, "Hospedagem: Cloud Run e GitHub
Pages"), nas cinco rotas (a rota 5 desde 06/11/2026, também entre as operações pesadas), como em
`/api/inspect`, `/api/preflight`, `/api/analyze` e `/api/brazil/description`: o pedido acima de 15 MB mais 2 MiB de formulário
→ 413 "Arquivo acima do limite de 15 MB; nenhum dado foi analisado.", antes de qualquer leitura; sem vaga para a operação
pesada (2 ao mesmo tempo, fila de 8, espera de até 20 s) ou com 6 pedidos da mesma sessão em andamento → 503 com
`{"detail": "<mensagem cordial>", "ocupado": true, "tente_em": 5}` e `Retry-After: 5`. Nenhuma das duas encerra a sessão.

### Rota 1: `POST /api/painel` (contrato de 21/10/2026)

`options`:

| Chave | Regra |
|---|---|
| `competencia` | Obrigatória quando a base tem mais de uma competência; precisa existir na versão → senão 422 "Competência inexistente nesta versão da base: …". |
| `competencia_inicial` | Opcional. Precisa existir e ser anterior a `competencia` (422 "… precisa ser anterior …"). Liga a variação (CAP-TMP-01), com as premissas temporais do perfil oficial (comparabilidade temporal e identidade territorial verificada nos dados). |
| `categoria` | Opcional com uma categoria na base (MEDICINA); com mais de uma, obrigatória. |
| `base` | `{"municipios": {"todos", "estados", "ids"}}`, a forma de `options.abrangencia.municipios`, com as mesmas regras (`territorial_levels.parse`). Ids no formato `code:<código IBGE>`, existentes na base (senão 422 "Municípios inexistentes …"). Pode ficar vazia quando há conjuntos. |
| `conjuntos` | Opcional; lista de até 50 `{id, rotulo, membros}`. O `id` tem até 64 letras, números, `_` ou `-`, sem repetir. O `rotulo` tem até 120 caracteres. Os `membros` são pelo menos dois municípios existentes, que podem estar fora de `base` (sem membros → 422 "… está sem membros …"). |
| `referencia` | Opcional; `{membros, criterio}`. Um membro: referência município; dois ou mais: conjunto de referência. `criterio` (`{atributo, ordem}`, opcional) só registra a origem (CAP-REF-01); ver extensões abaixo. Sem `referencia` não há distância. |

Resposta 200 (chaves fixas):

| Campo | Conteúdo |
|---|---|
| `competencia`, `competencia_inicial`, `categoria` | Os efetivos; `competencia_inicial` é `null` sem variação. |
| `versao_base` | Versão verificada da base (SHA-256 das fontes). |
| `chave_execucao` | SHA-256 reproduzível: dados das competências usadas, fonte, mapeamento, pedido normalizado, premissas, métodos e camada de coordenadas válida (como em `/api/analyze`). |
| `referencia` | `null` ou `{tipo: "municipio" \| "conjunto", membros: [{id, rotulo}], origem}`. |
| `itens` | Municípios na ordem do código IBGE (RQ-REP-03): a base e os membros da referência. Depois, os conjuntos, na ordem do pedido. |
| `dominios` | `[mínimo, máximo]` dos valores avaliáveis devolvidos, ou `null` sem nenhum. |
| `notas`, `limitacoes` | Textos de método e premissas; códigos de limitação. |

Item `municipio`: `id`, `tipo`, `rotulo` ("MANAUS (AM)"), `uf`, `populacao`, `quantidade`, `densidade`,
`distancia_km`, `inicial`, `variacao_percentual`, `avaliavel`, `motivos`, `referencia`.

Item `conjunto`: `id`, `tipo`, `rotulo`, `membros` (na ordem do pedido), `populacao`, `quantidade`, `densidade`,
`contagem` (sempre `SOMA_DOS_COMPONENTES`), `distancia_km`, `distancia_km_max`, `inicial`, `variacao_percentual`,
`avaliavel`, `motivos`, `referencia`.

Regras dos campos:

- **Valores na `competencia`:** `populacao`, `quantidade` e `densidade` saem de `data_contract.prepare`, a mesma
  preparação da análise de densidade (CAP-IND-01 e CAP-IND-02). A densidade é quantidade ÷ população × 1.000, por 1.000
  habitantes, em precisão integral; a tela arredonda ao exibir. Contagens inteiras vêm como inteiros. Um município sem
  registro na competência fica com os três valores `null` e o motivo `SEM_REGISTRO_OBSERVADO`, nunca zero.
- **Conjunto (CAP-AGR-01):** `main._compute(..., "aggregate")`, a agregação municipal. Soma as quantidades e as
  populações dos membros com registro (cada município uma vez) e calcula a densidade do conjunto; o tipo de contagem é
  `SOMA_DOS_COMPONENTES`, com possível dupla contagem (RQ-REP-14). Se algum membro não tem registro, o agregado é parcial
  sobre os demais, com o motivo `AGREGADO_PARCIAL` e a lista dos de fora; sem nenhum membro com registro, os valores
  ficam `null`.
- **`distancia_km` (CAP-ESP-01 e CAP-ESP-02):** distância geodésica no elipsoide do referencial: GRS80 no SIRGAS 2000
  (premissa governada da base oficial) e, numa planilha, também WGS 84 no WGS 84 (desde 22/10/2026, Adendo REF-20261022), por `nearest_reference.territory_coordinates` e `nearest_exact`, como em `compute_nearest`, com as
  coordenadas da `competencia` e a camada complementar como na análise espacial.
  - Com um conjunto de referência, vale a distância até o membro mais próximo, pelo mínimo do conjunto completo
    (`minimo_completo`).
  - Se um membro da referência não tem coordenada válida, nenhuma distância é avaliável: `null` com
    `DEPENDENCIA_NAO_AVALIAVEL`, sem trocar pelo mínimo entre as avaliáveis.
  - Município sem coordenada válida: `null`, com `SEM_INFORMACAO_ESPACIAL` ou `COORDENADA_INVALIDA`.
  - Os membros da referência entram como itens, com distância 0 e `referencia: true`.
  - **Num conjunto base:** `distancia_km` é a do membro mais próximo e `distancia_km_max`, a do mais distante, no mesmo
    suporte dos valores do conjunto. Basta um membro sem coordenada para as duas ficarem `null`, com o motivo. O conjunto
    cujos membros são exatamente os da referência recebe `referencia: true`.
  - **Com a Escolha dos territórios** (desde 07/11/2026, item 6 do comando de 07/11/2026; antes, "Distância não se aplica ao
    conjunto"): o mesmo, com cada membro até a sua referência mais próxima (CAP-ESP-02, mínimo do conjunto completo, com os
    empates), calculada mesmo para os membros fora da base. `referencia_do_item` do conjunto é a do membro mais próximo, com o
    membro em `membro` (`id`, `rotulo`; a ligação no mapa sai dele); no empate entre membros à mesma distância, o de menor
    código. Um membro sem distância (sem coordenada, sem referência no recorte ou com referência sem coordenada) deixa as duas
    `null`, com o motivo e o dos membros. Sem ponto único nem centroide. Os conjuntos entram inteiros (os filtros da base valem
    só para as unidades), e uma seleção só com conjuntos vale como base.
- **`variacao_percentual` (CAP-TMP-01, DA-14):** `temporal_change.change` sobre os valores exatos (Fraction; a
  densidade sai da quantidade e da população, sem passar pelo float), para população, quantidade e densidade.
  - Valor inicial zero: `null`, com `BASE_ZERO`.
  - Sem registro na competência inicial: `null`, com `SEM_REGISTRO_OBSERVADO`.
  - Conjunto com membros efetivos diferentes nas duas competências: `null`, com `INCOMPARABILIDADE`; cada valor vale
    isoladamente.
  - `inicial` traz os valores da `competencia_inicial`.
- **`inicial` e `variacao_percentual`:** sempre objetos com as chaves `populacao`, `quantidade` e `densidade`; os
  valores são `null` quando não há competência inicial.
- **`avaliavel`:** `{densidade, distancia, variacao}`.
  - `densidade` diz se há valores na competência.
  - `distancia` e `variacao` são `null` quando não foram pedidas (sem referência, sem competência inicial).
  - `variacao` só é `true` com as três variações avaliáveis.
- **`motivos`:** lista de textos em português, cada um terminado pelo código entre parênteses (por exemplo,
  "Distância não avaliável em junho de 2024: coordenadas ausentes (SEM_INFORMACAO_ESPACIAL)"). Inclui o agregado
  parcial, que é avaliável com limitação.
- **`dominios`:** chaves `densidade`, `quantidade`, `populacao`, `distancia_km`, `variacao_densidade`,
  `variacao_quantidade` e `variacao_populacao`.
  - Os domínios dos indicadores incluem os valores da competência inicial, para as marcas de origem e destino caberem
    no eixo.
  - `distancia_km` inclui `distancia_km_max` dos conjuntos.
- **`origem` da referência (CAP-REF-01):** sem `criterio`, "Escolhida por você (lista explícita); …".
  - Com `criterio`, o motor recalcula a ordenação (CAP-SUB-02) na competência, no universo informado ou, sem ele, entre os
    municípios base. Exemplo: "Escolhida pelo critério densidade (maior para menor), 1ª posição entre os municípios base
    (62 municípios) em junho de 2024".
  - A referência não tem caráter normativo.
- **`limitacoes`:** `SOMA_COM_POSSIVEL_DUPLA_CONTAGEM` (com conjuntos), `AGREGADO_PARCIAL`,
  `DISTANCIA_GEODESICA_DIRETA` (com alguma distância calculada) e `UNIDADES_NAO_AVALIAVEIS` (algum item com valor não
  avaliável).
- **`notas`:** a fórmula da densidade e a unidade de contagem; a cobertura dos municípios base em cada competência; as
  premissas do perfil oficial (agregação, coordenadas, comparabilidade temporal); o texto TPL-11 da distância; o
  referencial e a competência das coordenadas; a camada complementar; a regra da variação; a coluna `uf` divergente do
  código IBGE, quando ocorre.

### Rota 2: `POST /api/painel/referencias`

`options`: `{competencia, categoria, universo: {"municipios": {...}}, criterio: {atributo, ordem}}` e, com planilha,
`premissas` e `rotulos` (seção "Planilhas enviadas"). `universo` tem a forma de `base`. `atributo` é `densidade`,
`quantidade` ou `populacao`; `ordem` é `desc` ou `asc`, sempre escolhida pelo usuário (CAP-SUB-02).

Resposta 200: `{criterio, competencia, categoria, candidatos: [{id, rotulo, uf, valor, posicao}], nao_avaliaveis:
[{id, rotulo, uf, motivos}]}`. Nas planilhas, `uf` é `null`.

- A ordem e as posições são as de `combined_criteria.ranking_of` (CAP-SUB-02): valores exatos, empates na mesma posição
  (1, 2, 2, 4) e, dentro do empate, ordem alfabética só para exibir.
- Os não avaliáveis (sem registro na competência) ficam em `nao_avaliaveis`, sem posição.
- "Usar o primeiro" era a seleção por posição (CAP-SUB-03), feita na tela: com empate na 1ª posição, a tela pedia a escolha
  entre os empatados. A rota só lista; não inicia análise nem escolhe a referência. Desde a segunda rodada de 24/10/2026, a
  tela não usa mais esta rota (desde 27/10/2026, a referência vem da Escolha dos territórios, seção "Escolha dos territórios").
  A rota continua no contrato, com os testes dela.

### Rota 3: `POST /api/painel/mapa` (23/10/2026)

As coordenadas autorizadas do mapa da página única: as mesmas que a análise espacial já usa para medir as distâncias
(`nearest_reference.territory_coordinates`, pela memória da versão), sem cálculo novo. A tela desenha o mapa com elas;
o contrato com a tela é `DadosDoMapa` (`frontend/src/mapaContrato.ts`).

`options`: `{competencia, categoria, grupos?}` e, com planilha, `premissas` e `rotulos` (as mesmas regras da rota 1; chave
desconhecida → 422 "Parâmetro não reconhecido no painel: …"). O pedido passa pelo mesmo portão do gráfico
(`painel.context`). `grupos` (06/11/2026): `true` pede também o ponto de desenho de cada estado, só na base do Brasil (numa
planilha → 422 "Os pontos de desenho dos grupos existem só na base do Brasil, com os estados."; outro valor que não `true`,
`false` ou ausente → 422 "Grupos do mapa inválidos: envie grupos como true para os pontos de desenho dos estados.").

Resposta 200: `{"competencia", "referencial", "pontos": [{id, lat, lon}], "sem_coordenada": [{id, rotulo, motivo}]}` e, com
`grupos: true`, `"grupos": [{id, rotulo, lat, lon, unidades}]`, `"metodo_grupos": "CENTRO-DE-DESENHO-1"` e `"nota_grupos"`.

- **Unidades:** todas as do catálogo territorial da fonte, na ordem do código, cada uma em `pontos` ou em
  `sem_coordenada`. Os ids são os dos itens de `POST /api/painel` (`code:<código>` ou `name:<nome>`). Estados não entram em
  `pontos`: o mapa é das unidades.
- **`grupos`** (06/11/2026, só com o pedido): um item por estado com ao menos uma sede em `pontos`, com o id dos itens do nível
  estados (`uf:NN`), o rótulo, a média das latitudes e a média das longitudes das sedes válidas dos municípios dele na
  competência (`CENTRO-DE-DESENHO-1`) e `unidades`, quantas sedes entraram. É só para desenhar a bolha do estado: não é a
  posição de uma sede nem um limite oficial, e nenhuma distância usa esse ponto (a nota `nota_grupos` diz isso). Divergência
  aprovada de RQ-REP-07 pelo responsável em 06/11/2026, só para isto. Com a base versionada, em junho de 2024, os 27 estados, e
  a soma de `unidades` é o número de pontos (o Pará com 144).
- **Base do Brasil:** a sede municipal do perfil oficial, em SIRGAS 2000 (`referencial: "SIRGAS2000"`), com a camada
  complementar governada nos municípios autorizados (`dados/brasil/complemento_coordenadas.json`), como na análise
  espacial. Coordenadas da competência pedida; as de outras competências não são tratadas como equivalentes.
- **Planilha:** as colunas de latitude e longitude no referencial confirmado em `premissas.crs` (`SIRGAS2000` ou
  `WGS84`, sem converter um no outro). Sem `crs`, a mesma pendência da análise espacial (`pendencia.chave: "crs"`);
  referencial fora dos aceitos → 422 "Referencial geodésico informado não suportado …"; separador decimal não
  verificável → pendência `number_format`. Sem colunas de latitude e longitude associadas → 422 "A planilha não tem
  colunas de latitude e longitude associadas: o mapa precisa delas."
- **`pontos`:** latitude e longitude em graus decimais, como lidas (e complementadas) pelo motor.
- **`sem_coordenada`:** a unidade sem coordenada válida na competência, com o rótulo e o motivo com o código, como nas
  distâncias: "Sem coordenada válida em junho de 2024: coordenadas ausentes (SEM_INFORMACAO_ESPACIAL)", "… coordenada
  não numérica ou fora do intervalo (COORDENADA_INVALIDA)", "… coordenadas divergentes no período
  (COORDENADA_INVALIDA)" ou, sem registro na competência, "… sem registro no período (SEM_REGISTRO_OBSERVADO)". Fica
  fora do mapa e entra em "Não avaliáveis".
- **Só leitura:** nada é registrado na sessão, nada vai ao provedor de IA, nenhuma distância é medida.

Com a base versionada de 22/10/2026, em junho de 2024 os 5.570 municípios têm ponto (os seis da camada complementar,
como ANANAS, pela sede oficial do IBGE); em janeiro de 2015, três municípios sem registro na competência ficam em
`sem_coordenada`.

### Rota 4: `POST /api/painel/territorios` (27/10/2026)

O que a janela Escolha dos territórios mostra enquanto a consulta é montada, tudo do motor e sem iniciar a análise.
`options`: `{competencia, categoria, consulta, base?, lista?}` e, com planilha, `premissas` e `rotulos` (as mesmas regras da
rota 1; chave desconhecida → 422 "Parâmetro não reconhecido no painel: …"). `consulta` tem a forma da seção "Escolha dos
territórios" (sem ela → 422 "Envie a consulta da Escolha dos territórios."); `base` é a seleção prévia; `lista`,
`{"lado": "base" | "referencia", "busca", "limite"}`, pede a lista para marcar (busca de até 120 caracteres; `limite` de 1 a
500, 100 sem ele; forma errada → 422 "Lista inválida: …", "Busca inválida: …" ou "Limite da lista inválido: use um inteiro
entre 1 e 500.").

Resposta 200: `{competencia, categoria, selecao_previa: {total, nomes}, base, referencia, lista?}`, com cada lado
`{contagens: {partir_de, filtros, final, nao_avaliaveis}, pendencias, previa: {total, nomes} | null, marcados: [{id, rotulo,
uf, densidade, passa}]}` e a lista `{lado, busca, total, limite, itens: [{id, rotulo, uf,
densidade}]}`.

- As contagens são as de cada etapa: `partir_de` (quantos há de onde o lado parte), `filtros` (quantos atendem a todos os
  filtros com valor) e `final` (depois da escolha; `null` com os marcados vazios); com a etapa 1 pendente, todas `null`.
- `previa`: quantos entram e os primeiros nomes (até 8, na ordem do código); `marcados`: cada marcado com o estado, a densidade
  e se passa pelas etapas 1 e 2 (`passa`); `lista`: quem passou pelas etapas 1 e 2, pela busca no nome (sem acentos e sem
  caixa), em ordem alfabética.
- Nenhuma distância é medida nesta rota (ela sai no cálculo do gráfico); por isso, o que só o cálculo pede (o referencial de
  uma planilha, por exemplo) não aparece aqui. Até a retirada do filtro de distância (27/10/2026, a pedido do responsável), a
  base era cortada aqui pela distância, com a contagem `sem_referencia`.
- **Só leitura:** nada é registrado na sessão, nada vai ao provedor de IA. Os números vêm das mesmas funções da rota 1.

### Rota 5: `POST /api/painel/lugar` (06/11/2026)

Os números do lugar em uso na trilha da página única (a faixa no alto das abas, as linhas do todo e do grupo e o cartão do
território), prontos nas fontes, sem soma nem estimativa. `options`: `{competencia, categoria, grupo?, desde?, serie?}` (chave
desconhecida → 422 "Parâmetro não reconhecido no painel: …"):

- `grupo`: o estado do lugar, pelo prefixo do código IBGE ("15") ou pelo id do nível estados ("uf:15"); outro valor → 422
  "Estado do lugar inválido: envie em grupo o prefixo do código IBGE do estado, por exemplo \"15\".";
- `desde`: a competência inicial da variação, anterior à da análise (inexistente → 422 "Competência inicial do lugar inexistente
  nesta versão da base: …"; igual ou posterior → 422 "A competência inicial do lugar (desde) precisa ser anterior à competência
  da análise."), com as premissas temporais da mudança;
- `serie`: `{"competencias": [...]}`, as competências da Série temporal, com as regras da rota 1.

Resposta 200: `{competencia, categoria, desde, serie, todo, grupo, notas}`. `todo` e `grupo` (este só com o pedido; sem ele,
`null`) têm `{id, nivel, rotulo, fonte, regra, competencia, quantidade, populacao, densidade, avaliabilidade, motivo, desde,
inicial, variacao_percentual, motivos_variacao, serie}`, e o grupo também `sigla` e `nome`:

- **`todo`:** o Brasil (`id: "br"`, `nivel: "todo"`), pela fonte nacional e a população BR-POP-JUNHO-1
  (`territorial_levels.national_reference`): os mesmos valores da linha de contexto (D5) e do nível `brasil` (D3 e D4).
- **`grupo`:** o estado inteiro (`id: "uf:NN"`, `nivel: "grupo"`), pela contagem estadual de médicos únicos e a população do
  estado (UF-CONTAGEM-ESTADUAL-1 e UF-POP-MUNICIPIOS-1; `_state_measures`, `_state_totals`): os mesmos valores do nível estados e
  dos totais individualizados. Nenhum dos dois é a soma dos municípios, e o do estado não é somado ao do Brasil.
- **A variação** (com `desde`): `inicial` (os valores na competência inicial) e `variacao_percentual` de cada campo, CAP-TMP-01,
  em aritmética exata; com valor inicial zero, não avaliável (BASE_ZERO); sem valor inicial ou final, `null`, com o motivo em
  `motivos_variacao`. A tela pede desde o primeiro dos últimos 4 períodos anuais até a competência da análise.
- **`serie`** (com o pedido): `[{competencia, quantidade, populacao, densidade}]` em cada competência, `null` onde não há valor.
- Sem a fonte (a nacional, ou o estado sem registro na estadual), os valores ficam `null`, com o motivo; nunca zero.
- **Numa planilha** (desde 07/11/2026, item 1.4 do comando de 06/11/2026; antes, 422 "Nesta versão, os números do lugar em uso
  … vêm das fontes nacional e estadual da base do Brasil."): com `premissas` e `rotulos`, como na rota 1, o todo (`id: "todo"`,
  `rotulo`: o nome do todo ou "Toda a base"), desde 07/11/2026 (parte C2 do item 1), com `regiao` (um valor da coluna de
  cima de uma planilha com dois níveis de grupo, ou "uf:" e ele), o grupo de cima pelas unidades dele (`regiao`, com
  `nivel: "regiao"`; só quando pedido; sem o nível de cima → 422 "Sem a coluna do nível acima …"; valor desconhecido → 422
  "… do lugar inexistente na planilha"; na base do Brasil → 422 "O lugar regiao existe só nas planilhas com dois níveis de
  grupo; …") e, com `grupo` (um valor da coluna-mãe, ou "uf:" e ele; outro → 422 "… do lugar
  inexistente na planilha"), o grupo (`id: "uf:<valor>"`) vêm das unidades: com o identificador individual em todas as linhas
  da união (sem coluna de quantidade), as pessoas únicas (`origem: "pessoas_unicas"`, `contagem: "UNIDADES_DISTINTAS"`,
  deduplicação sobre a união, CAP-AGR-01); senão, a soma das unidades (`origem: "soma"`, `contagem: "SOMA_DOS_COMPONENTES"`,
  `limitacoes: ["SOMA_COM_POSSIVEL_DUPLA_CONTAGEM"]`; a decisão "Soma automática" do responsável). A população é a soma das
  unidades com registro, cada uma uma vez; sem a população de alguma, a densidade é `null`, com o motivo. Com a origem diferente
  entre as competências, a variação não é avaliável (INCOMPARABILIDADE). Sem as premissas temporais da planilha, a variação e a
  série saem, com o motivo nas notas, em vez da recusa. Nenhum identificador sai do motor.
- **A linha do todo numa planilha** (rota 1, desde 07/11/2026): `contexto.todo`, `{rotulo, competencia, densidade, quantidade,
  populacao, origem, contagem, avaliabilidade, motivo, nota}`, o mesmo todo da faixa; `contexto.brasil` continua `null`.
- **Só leitura:** nada é registrado na sessão, nada vai ao provedor de IA; o resultado é reaproveitado por versão verificada da
  base (`_reaproveitar`).

Com a base versionada, em junho de 2024: o Brasil com 502.495 médicos, 212.583.750 habitantes e 2,36 por 1.000, e a densidade
cerca de 17,4% acima da de junho de 2021 (19,2% com a população anterior à troca de 13/11/2026); o Pará com 10.307 médicos e 1,19 por 1.000.

### Rota 6: `POST /api/painel/criterios` (07/11/2026)

A prévia de "Selecionar por critérios" (item 6 do comando de 06/11/2026; decisão 4 do responsável), toda do motor, sem iniciar a
análise; nada é registrado na sessão e nada vai ao provedor de IA. Base do Brasil ou planilha enviada (o mesmo formulário).

- `options`: `competencia`, `categoria`, `base` (a seleção em uso, como no gráfico; só para "a seleção atual"), `premissas` e
  `rotulos` (planilha) e:
  - `criterios`: `{"partir_de", "filtros", "distancia"}` — `partir_de` e `filtros` como os da Escolha dos territórios (o todo
    `pais`, `ufs`/`regioes` para o lugar em uso, `selecao` para a seleção atual; os filtros de CAP-SUB-01, combinados por E, o
    mesmo construtor das Condições); `distancia`, opcional: `{"de": <id do território>, "km": X}` ("a até X km de …",
    geodésica direta, TPL-11). Sem critério e sem `agrupar` → 422 "Escolha ao menos um critério (…) ou agrupe por
    proximidade."; filtro sem valor → 422 com a pendência. Com `agrupar`, os critérios de valor são opcionais (desde
    07/11/2026, item 9.1 do comando de 07/11/2026): dá para agrupar só pela distância os territórios de onde procurar.
  - `agrupar`, opcional: `{"km": X}`, os conjuntos por proximidade (RQ-CAP-13, `METODO_AGRUPAMENTO` versão 2.0, desde
    07/11/2026, item 4.4 do comando de 07/11/2026; antes, em cadeia), todos a até X km entre si: cada território começa sozinho
    e, a cada passo, juntam-se os dois conjuntos cujo par mais distante (um território de cada conjunto) é o menor, enquanto
    esse par ficar a até X km; empate, pela ordem do código; quem não entra em nenhum conjunto fica sem conjunto. Em todo
    conjunto, nenhum par passa de X km, e a extensão de ponta a ponta fica sempre até X. Os conjuntos cabem dentro dos
    componentes da cadeia (os pares a até X km), e o cálculo se faz dentro de cada um. A distância é a geodésica de Karney entre
    as sedes, no elipsoide do referencial (o mesmo método da Análise Espacial; a corda 3D só descarta pares que não podem estar
    a essa distância). Até 2.000 que atendem (acima → 422 "… refine os critérios"). A distância é sempre da pessoa (sem ela →
    422 "Diga a distância … o sistema não escolhe a distância."; até 5.000 km).
- Resposta: `regra` (`texto`, os critérios, como "densidade abaixo de 0,5" ou, sem critério de valor, "todos os municípios";
  com `agrupar`, `texto_agrupado`, "…, agrupados a até 200 km entre si"; a competência e o pedido normalizado), `atendem` e
  `ids` (na ordem do código), `nomes` (os primeiros), `nao_avaliaveis` (sem o dado de algum critério: nunca entram nem viram
  "não atende"), e, com `agrupar`: `grupos` (os conjuntos: `id` "g1"…, `rotulo` "Conjunto A", "Conjunto B"… e, depois de Z,
  AA, AB…, `membros`, `grupos_territoriais` com as unidades de cada estado ou grupo da coluna-mãe, `extensao_km`: a maior
  geodésica entre dois membros), `isolados` (os sem conjunto), `sem_posicao` (sem coordenada válida, fora dos conjuntos) e
  `pontos` (`id`, `lat`, `lon`, `grupo`, para o mapa pequeno); `notas`, `limitacoes` (`DISTANCIA_GEODESICA_DIRETA` com a
  distância) e `metodo`. Os conjuntos vêm do maior para o menor; nenhum texto diz "cluster" nem "cadeia".

Com a base versionada, em junho de 2024 (o aceite do comando de 06/11/2026): no todo, densidade abaixo de 0,5 → 89 municípios. A
200 km, desde o item 4.4, nenhum par de um conjunto passa de 200 km (antes, em cadeia: 6 grupos e 8 isolados, o maior com 46
municípios e 1.235 km). A referência do comando de 07/11/2026: no Pará, densidade abaixo de 0,5 e X = 100, o grupo em cadeia de
12 municípios (309 km) vira 3 conjuntos (Igarapé-Miri, Limoeiro do Ajuru, Moju e Muaná; Bagre, Curralinho e Oeiras do Pará;
Acará e Concórdia do Pará), e Anajás, Baião e Melgaço ficam sem conjunto.

### Erros

Respostas 422 com mensagem em português para:

- base que não é a oficial (sem `nivel`);
- mapeamento fora do perfil oficial;
- versão divergente;
- competência ou categoria inexistente;
- competência inicial que não é anterior;
- ids inexistentes ou repetidos;
- conjunto sem membros ou com um só;
- referência sem membros;
- critério com atributo ou ordem inválidos;
- chave desconhecida em `options`;
- pedido sem municípios base e sem conjuntos.

Erros de dados da preparação (população ausente ou conflitante, linhas repetidas) recusam o pedido com o mesmo texto da
análise de densidade. A sessão expirada responde 410, como em `/api/analyze`. Escolha pendente (por exemplo, o referencial
que a versão da base não estabelece) traz também `pendencia` no corpo do 422 (seção "Pendências").

### Extensões compatíveis em relação ao contrato de 21/10/2026

- `referencia.criterio.universo` (opcional): o universo da ordenação, para a origem citar a posição exata vista pelo
  usuário. Sem ele, a posição é calculada entre os municípios base.
- `dominios.variacao_quantidade` e `dominios.variacao_populacao`, além de `variacao_densidade`.
- Rota 2: `categoria` e a lista `nao_avaliaveis` (o contrato pede a lista separada sem nomeá-la).
- `referencia` (booleano) em todos os itens: `true` só nos membros da referência e no conjunto igual a ela.

## Página única (com `nivel`, 22/10/2026)

O pedido com `nivel` vale o que está acima e mais o que segue. As análises novas usam as mesmas funções do motor que
`/api/analyze` usa para cada capacidade; nenhuma fórmula é nova:

| Análise | Capacidade | Função do motor |
|---|---|---|
| Estados | UF-CONTAGEM-ESTADUAL-1 e UF-POP-MUNICIPIOS-1 | `territorial_levels.state_part`, como a abrangência por estados |
| Tendência | CAP-TEN-01 (DA-15) | `trend.classify_frame` e `trend.summarize`, como a evolução temporal |
| Grupos por posição | CAP-DIS-02 | `main._compute(..., "distribution")` e `main.distribution_cuts` (Hyndman–Fan tipo 7) |
| Faixas e faixas de distância | CAP-DIS-03 e CAP-ESP-03 | `combined_criteria.band_edges` e `bands_of` |
| Condições | CAP-SUB-01 | `combined_criteria.parse_tree` e `evaluate` (três estados, combinação E) |
| Ordenação e N primeiros | CAP-SUB-02 e CAP-SUB-03 | `combined_criteria.ranking_of` e `select_top` |
| Comparação | CAP-CMP-01 | `main._compute(..., "comparisons")` |
| Membro mais próximo | CAP-ESP-02 | `nearest_reference.nearest_exact`, com os empates exatos |
| Rotatividade | CAP-ROT-01 | `main._compute(..., "rotation")` |
| Linha de contexto do Brasil | D5 (19/10/2026) | `territorial_levels.national_reference` |
| Brasil como unidade (24/10/2026; desde 06/11/2026, só na API: a interface usa o Brasil como referência fixa, pela rota 5) | D3 e D4 (contagem da fonte nacional, população BR-POP-JUNHO-1) | `territorial_levels.national_reference`, a mesma conta da linha de contexto, na competência e em cada competência da janela |

### `options` da página única

Chaves estritas: além das do contrato de 21/10, só estas (desconhecida → 422 "Parâmetro não reconhecido no painel: …").

| Chave | Regra |
|---|---|
| `nivel` | Obrigatória: `"municipios"`, `"estados"`, desde 24/10/2026, `"brasil"` e, desde 07/11/2026, `"regioes"` (o nível de grupo de cima de uma planilha com o papel `grupo_territorial_superior` e a hierarquia consistente: cada valor da coluna de cima vira um item, `tipo: "estado"`, `id: "uf:<valor>"`, com os valores pelas unidades dele, nunca pela soma dos grupos, e as mesmas regras do nível estados de uma planilha; `estados` leva os escolhidos; sem a coluna → 422 "Sem a coluna do nível acima d… (papel grupo_territorial_superior), …"; hierarquia inconsistente → 422 com o motivo; base do Brasil → 422 "O nível regioes existe só nas planilhas com dois níveis de grupo; …"). `brasil` só na base do Brasil (planilha → 422 "O nível Brasil existe só na base do Brasil, …"). `estados` na base do Brasil e, desde 07/11/2026 (item 1 do comando de 06/11/2026), numa planilha com a coluna-mãe (o papel `grupo_territorial`): cada grupo vira um item (`tipo: "estado"`, `id: "uf:<valor>"`, `rotulo`: o valor, `uf: null`), com os valores pelas unidades dele — com o identificador individual em todas as linhas, as pessoas únicas (`contagem: "UNIDADES_DISTINTAS"`); senão, a soma (`contagem: "SOMA_DOS_COMPONENTES"`, `limitacoes: ["SOMA_COM_POSSIVEL_DUPLA_CONTAGEM"]`, também no topo), a decisão "Soma automática". A Tendência e a Série do nível vêm das mesmas somas em cada competência; `estados` leva os valores (ou os ids "uf:"), e o desconhecido → 422 "… inexistentes na planilha". Planilha sem a coluna-mãe → 422 "Sem a coluna d… (papel grupo_territorial), não há nível acima …". |
| `estados` | Só no nível estados (24/10/2026): os estados escolhidos, pelos prefixos IBGE (`["29", "42"]`) ou pelos ids (`"uf:29"`), sem repetir; os itens vêm na ordem do código. Sem a lista, todos os estados da fonte estadual, como antes. Fora do nível estados → 422 "A lista estados vale só no nível estados: …"; lista vazia ou repetida → 422 "Estados inválidos: …"; estado sem registro → 422 "Estado sem registro na fonte estadual: …". |
| `estados_unidade` | Desde 09/11/2026 (comando V22, decisão 3), só no nível municípios: os estados como unidade junto com os municípios e os conjuntos da `base` (na base do Brasil, os prefixos IBGE ou os ids `"uf:"`; numa planilha com a coluna-mãe, os valores do grupo), sem repetir (seção "Níveis na mesma seleção"). Fora do nível municípios → 422 "estados_unidade vale só com nivel "municipios": …"; repetido → 422 "Estados como unidade inválidos: …"; sem registro → 422 "Estado sem registro: …"; um município de um estado que está como unidade (ou num conjunto de estados) → 422 "… estão na seleção junto com o estado inteiro (como unidade ou num conjunto de estados): …"; sem municípios nem conjuntos de municípios → 422 com o caminho (o nível estados). |
| `indicador` | Obrigatória: `"densidade"` ou `"quantidade"`, o indicador do gráfico. Vale para `grupos`, `grupos_mapa`, `faixas`, `tendencia`, `comparar` e para `ordenar` com `variacao`. Densidade sem população na planilha → 422 "A planilha não tem coluna de população associada: …". |
| `base` | Como no contrato de 21/10, só no nível municípios. Na planilha, `estados` traz os valores do grupo (coluna `grupo_territorial`) e `ids` os identificadores das unidades. |
| `conjuntos`, `referencia` | Como no contrato de 21/10, só no nível municípios. Desde 09/11/2026 (comando V22, seção 5), `conjuntos` também traz **conjuntos de estados** (todos os membros `"uf:<prefixo>"`, ou os prefixos, dois ou mais estados da fonte estadual): no nível estados, junto com os estados escolhidos (ou só eles, com `estados: []`), e no nível municípios, junto com os municípios (seção "Níveis na mesma seleção"). Um conjunto de estados é a soma das contagens estaduais de médicos únicos e das populações dos estados (`contagem: "SOMA_DOS_COMPONENTES"`, `nivel_dos_membros: "estados"`, a nota `NOTE_STATES_SUM` e `SOMA_COM_POSSIVEL_DUPLA_CONTAGEM`: quem atua em mais de um estado conta em cada um); nunca o total do Brasil. Um conjunto que mistura estados e municípios → 422 "O conjunto … mistura estados e municípios: um conjunto reúne territórios do mesmo nível."; no nível estados, membros que não são estados → 422 "Conjunto …: sem registro na fonte estadual (…). Um conjunto reúne territórios do mesmo nível: …"; numa planilha, conjuntos de grupos → 422 "Conjuntos de … não estão disponíveis numa planilha; use Agrupar territórios selecionados com …". O território de referência por elegibilidade (24 a 26/10/2026) saiu: o pedido com `relacao`, `delimitacao` ou `condicao` recebe 422 com o caminho novo (seção "Escolha dos territórios"). |
| `consulta` | Desde 27/10/2026, a **Escolha dos territórios** da análise espacial (seção "Escolha dos territórios"), só no nível municípios e sem `referencia`: a base e a referência em três etapas e a distância até a referência mais próxima. |
| `competencia_inicial` | Como no contrato de 21/10 (visão Trajetória, antes chamada Mudança, CAP-TMP-01), em todos os níveis. |
| `tendencia` | `{"competencias": [...]}`: a janela, de 2 a 80 competências distintas e existentes, em qualquer ordem (o motor ordena). Com menos de quatro, o motor devolve o bloqueio (`BLQ-MET`, série insuficiente). |
| `serie` | Desde a segunda rodada de 24/10/2026: `{"competencias": [...]}`, o intervalo da série temporal, de 2 a 600 competências distintas e existentes, em qualquer ordem (o motor ordena), nos três níveis (seção "Série temporal"). Forma errada → 422 "Série temporal inválida: use {"competencias": [...]}, …"; uma só, repetida ou mais de 600 → 422 "Intervalo da série temporal inválido: …"; competência que a base não tem → 422 "Competência inexistente na série temporal: …". |
| `grupos` | `{"tipo": "quartis" \| "quintis" \| "decis"}`. |
| `grupos_mapa` | `{"tipo": "quartis" \| "quintis" \| "decis"}`: os grupos por posição que pintam o mapa (23/10/2026; seção "Grupos do mapa"). A mesma validação de `grupos` (tipo inválido → 422 "Grupos por posição inválidos (grupos_mapa): use {"tipo": "quartis", "quintis" ou "decis"}."), nos níveis municípios e estados e com qualquer outra chave; pode vir junto com `grupos`, e cada um é calculado à parte. No nível Brasil, recusado (o Brasil é um só). |
| `faixas` | Lista de 2 a 21 limites crescentes e distintos, não negativos, do `indicador` (números ou textos com vírgula ou ponto decimal, como `[0, 1, 2, 5]` ou `["0", "1,5"]`). Intervalos [a, b) e o último fechado. |
| `faixas_distancia` | A mesma forma, em km. Exige `referencia` ou `consulta`. |
| `condicoes` | Lista de 1 a 12 `{"atributo", "operador", "valor"}` combinados por E. `atributo`: `densidade`, `quantidade`, `populacao` ou `distancia_km` (este exige `referencia` ou `consulta`). `operador`: `<`, `<=`, `>`, `>=`, `=` ou `!=`. `valor`: número não negativo ou texto com vírgula ou ponto decimal; densidade por 1.000 habitantes, distância em km. |
| `ordenar` | `{"atributo", "ordem", "primeiros"}`. `atributo`: `densidade`, `quantidade`, `populacao`, `distancia_km` (exige `referencia` ou `consulta`) ou `variacao` (a variação percentual do `indicador`, exige `competencia_inicial`). `ordem`: `desc` ou `asc`. `primeiros` (opcional): inteiro de 1 a 10.000. |
| `comparar` | Lista de 2 ou 3 ids distintos de itens da resposta (municípios, unidades, estados ou conjuntos), no `indicador`. Id que não está na resposta → 422 "Itens da comparação fora do gráfico: …". Itens relacionados (um conjunto e um membro dele, ou conjuntos com membros em comum) → 422 "Itens relacionados não são comparados: …". |
| `rotatividade` | `{"inicial", "final"}`: duas competências existentes, a final depois da inicial. Só na planilha com identificador individual; na base do Brasil → 422 com o motivo da indisponibilidade. |
| `premissas` | Só nas planilhas (seção "Planilhas enviadas"); na base do Brasil → 422 "Na base do Brasil, as premissas vêm do perfil oficial: …". |
| `rotulos` | Só nas planilhas; na base do Brasil → 422 "Na base do Brasil, os rótulos são fixos …". Desde 07/11/2026 (item 1 do comando de 06/11/2026), também `todo`: `{"nome", "artigo"}`, o nome do todo dado no painel Colunas (até 60 caracteres) e o artigo que ele pede (`""`, `"o"`, `"a"`, `"os"` ou `"as"`); outro artigo, nome que não seja texto ou sem `nome` → 422. Sem nome, não há todo, e os textos dizem "toda a base". |

No nível `estados`, `base`, `referencia`, `consulta`, `faixas_distancia`, `rotatividade`, a condição e a ordenação por
`distancia_km` são recusados com o motivo (estados não têm um ponto único; a base vale só para municípios; os estados
escolhidos vão em `estados`). Desde 09/11/2026 (comando V22), `conjuntos` de estados entram (acima); até então, "Conjuntos de
estados não estão disponíveis no gráfico".

No nível `brasil` (24/10/2026), pela matriz da decisão D3, valem os valores (densidade e quantidade), a mudança
(`competencia_inicial`) e a tendência (`tendencia`): `base`, `conjuntos`, `referencia`, `consulta`, `faixas_distancia` e `rotatividade` são
recusados com o motivo ("No nível Brasil, a unidade é o país inteiro: base vale só para municípios."; "Não se aplica: as
distâncias usam a localização de cada município, e o Brasil não tem um ponto único."), e também `grupos`, `grupos_mapa`,
`faixas`, `condicoes`, `ordenar` e `comparar` ("Não se aplica: a distribuição agrupa vários territórios, e o Brasil é um
só."). O total do Brasil não é a soma dos estados nem dos municípios e não aparece com eles no mesmo gráfico (RQ-DAD-30).

### Universo das análises

`grupos`, `grupos_mapa`, `faixas`, `faixas_distancia`, `condicoes` e `ordenar`, e as contagens de `tendencia`, valem no
**universo**: os municípios base (ou as unidades base da planilha) ou, no nível estados, os estados escolhidos (todos, sem a
lista `estados`); no nível Brasil, o Brasil. Membros da referência fora da base não entram no universo: os campos por item
deles vêm `null`. A `tendencia` por item é calculada para todos os itens, inclusive conjuntos (CAP-AGR-01 por competência;
membros com registro diferentes na janela → `INCOMPARABILIDADE`, pela entrada, como pede F-05b). A comparação aceita
qualquer item da resposta.

**Os conjuntos nas comparações** (08/11/2026, comando de 08/11/2026; antes, os conjuntos ficavam fora do universo, com os
campos `null`, nos dois modos de referência):
- **Como entram:** em `condicoes`, `ordenar`, `faixas`, `faixas_distancia` e nas contagens de `tendencia`, cada conjunto entra
  como um território a mais, depois das unidades, com o valor dele (`painel._comparaveis`):
  - no indicador (densidade, quantidade e população) e na variação, o da soma dos membros (CAP-AGR-01), o mesmo do gráfico,
    exato pela quantidade e pela população;
  - na distância, a menor, a do membro mais próximo da referência (`distancia_km`), com a referência desse membro, nos dois
    modos (a referência fixa e a Escolha dos territórios).
- **Sem valor avaliável** (sem registro, membro sem distância), o conjunto é não avaliável, com o motivo, nunca zero. O
  conjunto igual à referência fica fora, como os membros dela.
- **Os grupos por posição** (`grupos` e `grupos_mapa`, CAP-DIS-02) continuam só com as unidades: calculam cortes a partir da
  distribuição delas, e o conjunto não ganha classe. Os cortes não mudam quando se cria ou se desfaz um conjunto.
- **`por_tipo`:** com conjuntos na comparação, cada bloco traz as mesmas contagens separadas por tipo; sem conjuntos, o bloco
  fica como antes, sem `por_tipo`. O formato é `{"unidades": {…}, "conjuntos": {…, "com_membros_na_analise": [ids]}}`, e os
  totais do bloco somam os dois tipos (`universo` incluído). As contagens de cada bloco:
  - `condicoes`: `contagens` e `universo`;
  - `ordenacao`: `universo`, `ordenados`, `nao_avaliaveis` e `selecionados`;
  - `faixas` e `faixas_distancia`: `contagens`, `fora`, `nao_avaliaveis` e `universo`;
  - `tendencia`: `universo`, `avaliaveis`, `nao_avaliaveis`, `contagens` e `familias`.
- **A dupla contagem:** `com_membros_na_analise` lista os conjuntos com membros que também estão no universo como unidades (o
  conjunto que não fica no lugar dos membros). Nas contagens, entram o conjunto e esses membros, com possível dupla
  contagem, e a nota diz isso ("Membros de … também estão na análise: nas contagens, entram o conjunto e esses membros
  (possível dupla contagem).").
- **As notas e a memória:** as notas de cada bloco dizem como os conjuntos entram ("Os conjuntos entram nas condições como
  territórios a mais, …"). A chave da memória (`_reaproveitar`) leva os conjuntos (o id, o nome e os membros).

### Níveis na mesma seleção (comando V22)

Desde 09/11/2026 (comando V22, decisão 3 e seção 2): a seleção pode reunir estados como unidade (`estados_unidade`), municípios
(`base`) e conjuntos — de municípios e de estados — num só pedido do nível municípios (`painel._compute_niveis`). O motor calcula
cada nível pelo caminho dele, com as mesmas funções de sempre: os municípios e os conjuntos de municípios como no pedido só deles;
os estados como no nível estados (a contagem estadual de médicos únicos; numa planilha, os grupos pelas unidades deles) e os
conjuntos de estados pela soma das fontes estaduais. Depois, junta as respostas, sem recalcular nenhum número
(`painel._juntar_niveis`):
- **`itens`:** os municípios e os conjuntos de municípios primeiro, depois os estados e os conjuntos de estados.
- **`niveis`:** `["municipios", "estados"]`. **`por_nivel`:** os blocos de cada nível (`grupos`, `grupos_mapa`, `faixas`,
  `condicoes`, `ordenacao`, `ordem_do_indicador`, `tendencia`, `contexto`, `notas`…), com `itens_de` (a posição do primeiro item
  do nível em `itens`) e `itens_quantos`. No topo, os blocos do nível municipal, como sempre: um cliente que não conhece
  `por_nivel` lê os municípios como antes.
- **Medidas de posição:** quantis, ordenação, grupos por posição e faixas ficam dentro de cada nível, nunca misturando estados e
  municípios (RQ-DAD-30). Com um só estado como unidade, os grupos por posição ficam só nos municípios.
- **`comparar`:** só entre itens do mesmo nível; misturar → 422 "A comparação põe lado a lado territórios do mesmo nível: …".
- **`limitacoes`** traz `NIVEIS_TERRITORIAIS_DIFERENTES`; as notas trocam "Estados e municípios nunca são somados entre si nem
  misturados nos mesmos grupos por posição." (o texto desde 10/11/2026; antes, "… não aparecem juntos no mesmo gráfico nem são
  somados entre si.") pela nota dos níveis ("Estados como unidade e municípios na mesma análise (comando V22): cada nível vem da própria
  fonte … e nunca é somado ao outro; …"). A chave de execução é a das duas respostas.
- **`resumo`:** desde 10/11/2026, uma frase de abertura com o que o gráfico tem em cada nível ("Em junho de 2024, o gráfico tem
  35 municípios, 12 conjuntos e 2 estados como unidade.") e, depois, a frase de cada nível, sem repetir a competência nem a
  contagem ("Entre os municípios, a densidade vai de …"; "Entre os estados como unidade, …"; com um estado só, "Estado como
  unidade: Pará (PA), densidade de …"), com os caminhos levados à resposta inteira e as contagens por nível (`resumo.contagens`
  com `municipios` e `estados`), conferida como sempre (`resumo_painel.summary_por_nivel`). Até 10/11/2026, a frase inteira de
  cada nível, uma depois da outra.
- **Análise Espacial** (`referencia` ou `consulta`): a distância é medida de cada município (CAP-ESP-02), e os estados como
  unidade e os conjuntos de estados ficam de fora, em **`fora_da_analise`** (`[{"id", "rotulo", "tipo", "motivo"}]`, com o motivo
  "Fora da Análise Espacial: o estado como unidade não tem um ponto único, …"), com a nota de quantos ficaram de fora; os itens são
  os da resposta municipal.
- **Rotatividade:** a interface não manda os estados como unidade nem os conjuntos de estados (a rotatividade acompanha pessoas em
  cada unidade) e diz quais ficaram de fora.
- **Conversa:** os fatos de ordem e os extremos que a conversa lê (`_conversation_units`) são os do primeiro nível.

As competências devolvidas por `/api/inspect` (`periods` e `preflight.values.periods`) vêm na ordem da data real desde
09/11/2026 (comando V22, seção 4; `semantic_bridge.ordem_cronologica`: os números pelo valor, "2014-6" antes de "2014-10"); antes,
na ordem do arquivo.

### Resposta 200 da página única

Topo: as chaves do contrato de 21/10 e, sempre:

| Campo | Conteúdo |
|---|---|
| `nivel`, `indicador` | Os do pedido. |
| `rotulos` | `{"unidade": {singular, plural, genero}, "grupo": {singular, plural, genero}}` e, numa planilha com o nome do todo, `"todo": {nome, artigo}` (07/11/2026). Base do Brasil: município/municípios e estado/estados. Planilha: os recebidos ou, sem eles, unidade/unidades e grupo/grupos. `genero` é `"m"` ou `"f"`. Os textos do motor que falam do todo de uma planilha usam o nome ("na Solária", "da Solária") ou, sem ele, "toda a base" (até 07/11/2026, "toda a planilha"). |
| `disponibilidade` | O que a fonte permite, com o motivo: `{"distribuicao", "densidade", "espacial", "tendencia", "rotatividade", "estados", "grupos"}`, cada um `{"disponivel": bool, "motivo": texto, "pendencia": null \| {chave, opcoes, texto}}`. `motivo` é vazio quando nada limita; pode vir preenchido com `disponivel: true` (por exemplo, menos de quatro competências: só a mudança). `grupos` é a bolha do nível de cima (estados no Brasil; nas planilhas, sempre indisponível). |
| `contexto` | `{"brasil": {rotulo, competencia, densidade, quantidade, populacao, competencia_populacao, avaliabilidade, motivo, nota, regra_populacao}}` na base do Brasil: a taxa nacional da competência (`territorial_levels.national_reference`, a mesma de `metadata.referencia_nacional` da análise de densidade), sem classificar nada. Indisponível: os valores `null`, `avaliabilidade` `"NAO_AVALIAVEL"` e o `motivo`. Nas planilhas e no nível Brasil (o item já é o total nacional), `{"brasil": null}`. Desde 05/11/2026 (seleção territorial unificada), no nível municípios da base do Brasil, sem a Escolha dos territórios, mais duas chaves, aditivas: `brasil_completo` (booleano: a base cobre todos os municípios da versão, pelo pedido `todos`, por todos os estados inteiros ou pela lista completa; então a contagem nacional de `brasil` é o total individualizado da abrangência) e `estados` (os estados inteiros na base, reconhecidos pelos códigos, qualquer que seja a forma do pedido; com exclusões, nenhum): `[{id: "uf:13", rotulo, competencia, quantidade, populacao, densidade, avaliabilidade, motivo, regra: "UF-CONTAGEM-ESTADUAL-1"}]`, com a contagem estadual de médicos únicos e a população do estado da mesma conta do nível estados (`_state_measures`, UF-CONTAGEM-ESTADUAL-1 e UF-POP-MUNICIPIOS-1). Com o Brasil completo, `estados` fica vazio. Nada é somado: a contagem do estado não é a soma dos municípios, e a soma dos estados não é pedida. Os totais não entram na chave do cálculo. |
| `sessao` | `{"registrado": bool, "result_id": texto \| null, "motivo": texto \| null}` (seção "Sessão"). |
| `resumo` | A frase-resumo do motor (23/10/2026; seção "Frase-resumo"). Omitido só se a composição falhar. |
| `ordem_do_indicador` | Só no nível estados (06/11/2026, item 7 do comando de navegação por níveis), aditiva: `{"atributo": "densidade" \| "quantidade", "ordem": "desc", "itens": [{"id": "uf:53", "posicao": 1}, …]}`, os estados do maior para o menor valor do indicador, com as posições de CAP-SUB-02 (`_ranked`/`ranking_of`: valores iguais na mesma posição, sem desempate artificial; a sequência dos empatados é a do nome) e os não avaliáveis no fim, com `posicao` `null`. A lista ordenada da tela estreita e os destaques das bolhas seguem esta ordem; a tela não ordena. Não entra na chave do cálculo. |
| `versao_base` | Base do Brasil: a versão verificada; planilha: o SHA-256 do arquivo enviado. |
| `dominios.tendencia` | Com `tendencia`: `[mínimo, máximo]` das observações devolvidas (ou `null`). |
| `dominios.serie` | Com `serie` (24/10/2026): `[mínimo, máximo]` dos valores observados no intervalo (ou `null`). |

Quando pedidos:

| Campo | Conteúdo |
|---|---|
| `tendencia` | O resumo do motor (`trend.summarize`): `capacidade`, `versao_metodo`, `desfecho` (`RES-VAL`, `RES-LIM`, `RES-SCL` ou `BLQ-MET`), `bloqueio`, `unidades_total`, `avaliaveis`, `nao_avaliaveis`, `contagens` (por classe), `sem_classificacao_por_motivo`, `nao_avaliaveis_por_motivo`, `familias`, `classes` ([{codigo, rotulo, familia}], a ordem da legenda), `rotulos_familia`, `rotulos_nao_avaliavel`, `rotulos_motivo`; e `indicador`, `unidade_valor`, `unidade_tempo`, `janela` ({periodos, inicio, fim, intervalos, intervalo_constante, serie_anual, serie_anual_disponivel, competencias_serie_anual}) e `universo`. As contagens são do universo. |
| `grupos` | `{tipo, k, atributo, cortes, rotulos, contagens, universo, classificados, nao_avaliaveis}`. `cortes` são os k − 1 pontos de corte do motor; `rotulos` e `contagens` vão do 1º ao k-ésimo grupo. |
| `grupos_mapa` | A mesma estrutura de `grupos`, com o mesmo cálculo (seção "Grupos do mapa"); `null` quando menos de duas unidades do universo têm valor do `indicador`. |
| `faixas`, `faixas_distancia` | `{atributo, capacidade, limites, convencao, rotulos, contagens, fora, nao_avaliaveis, universo}`. `atributo` é o `indicador` ou `distancia_km`; `capacidade`, `CAP-DIS-03` ou `CAP-ESP-03`; `limites` em texto decimal com ponto, sem arredondar (`["0", "100.5", "1000"]`); `rotulos` com vírgula, como na análise ("0 a <100,5", "100,5 a 1000"); `fora` e `nao_avaliaveis` são contagens; com conjuntos na comparação (08/11/2026), também `por_tipo`. |
| `condicoes` | `{contagens: {ATENDE, NAO_ATENDE, NAO_AVALIAVEL}, universo, combinacao: "E", descricao, definicao: [{atributo, operador, valor, texto}]}`; com conjuntos na comparação (08/11/2026), também `por_tipo` (seção "Universo das análises"). |
| `ordenacao` | `{atributo, ordem, primeiros, universo, ordenados, nao_avaliaveis, selecionados, empates_no_corte, ids_selecionados}`; sem `primeiros`, `selecionados` e `ids_selecionados` são `null`; com conjuntos, também `por_tipo`. |
| `comparacao` | `{indicador, itens: [{id, rotulo, tipo, valor, avaliavel, motivos}], maior, menor, diferencas, relacoes, notas}`. Dois itens: `diferencas` = [{a, b, relacao, diferenca}], A e B em ordem de nome, relação A/B (`MAIOR`, `MENOR` ou `IGUALDADE`) e diferença assinada A − B. Três: `relacoes` = [{id, valor, proximo_valor_maior, mesmo_valor}] e `diferencas` vazia (sem diferenças automáticas entre pares, AT-84). `maior` e `menor` são listas de ids (empate: mais de um). Com menos de dois itens com valor, as listas ficam vazias, com a nota. |
| `rotatividade` | `{inicial, final, universo, avaliaveis, nao_avaliaveis}`. |
| `serie` | Com `serie` (24/10/2026; seção "Série temporal"): `{janela: {inicio, fim, competencias}, competencias, indicador, unidade_valor, itens_com_valor, itens, rotulo_itens}`. |
| `referencia` | Com a Escolha dos territórios (27/10/2026; seção "Escolha dos territórios"): `{tipo: "consulta", consulta, base_texto, texto, contagens: {base, referencia}, membros, origem}`. Com membros escolhidos, a forma do contrato de 21/10. |

Itens: os campos do contrato de 21/10 e, sempre, `grupo_territorial` (base do Brasil: o prefixo IBGE do estado, como
`"13"`; planilha: o valor da coluna `grupo_territorial` ou `null`; estados e conjuntos: `null`). No nível estados, o item
é `tipo: "estado"`, `id: "uf:13"`, `rotulo: "Amazonas (AM)"`, `uf: "AM"`, sem `membros`, com `distancia_km` nulo. No nível
Brasil, um item só: `tipo: "brasil"`, `id: "br"`, `rotulo: "Brasil"`, `uf: null`, com a contagem da fonte nacional, a
população BR-POP-JUNHO-1 e a densidade (sem registro ou sem a população, não avaliável, com o motivo, nunca zero), e
`distancia_km` nulo; a nota do método diz que o total do Brasil não é a soma dos estados nem dos municípios. Nas
planilhas, o item da unidade continua `tipo: "municipio"` (o código do nível; o nome vem de `rotulos`), com `uf: null`.

Por item, quando pedidos (o campo vem em todos os itens; `null` fora do universo ou quando não se aplica):

| Campo | Forma |
|---|---|
| `referencia_mais_proxima` | Com `referencia` por membros: `{id, rotulo, empate}`, o membro da referência à menor distância; `empate` lista todos os membros à mesma menor distância (vazia sem empate); `id` é o primeiro deles na ordem da referência. `null` sem distância avaliável, nos conjuntos e com a Escolha dos territórios. |
| `referencia_do_item` | Com a Escolha dos territórios (27/10/2026): a mesma forma, `{id, rotulo, empate}`, com a referência mais próxima do item (nunca ele mesmo) e as empatadas. `null` sem distância avaliável e nos conjuntos. |
| `serie` | Com `serie` (24/10/2026): `{observacoes: [{competencia, valor}], comparavel, motivo}`, uma observação por competência do intervalo, na ordem dele; `valor` é `null` sem valor (nunca zero). `comparavel` é falso no conjunto com membros diferentes no intervalo, com o `motivo` ("Série não comparável: …; cada valor vale isoladamente e os pontos não são ligados (INCOMPARABILIDADE)"). |
| `tendencia` | `{classe, familia, rotulo, motivo, motivo_texto, avaliavel, observacoes, velocidades}`. `classe`: CategoriaTendencia (`CRESCIMENTO`, `CRESCIMENTO_ACELERADO`, `CRESCIMENTO_DESACELERADO`, `DECLINIO`, `DECLINIO_ACELERADO`, `DECLINIO_DESACELERADO`, `SEM_CLASSIFICACAO`) ou `null`; `familia`: `CRESCIMENTO`, `DECLINIO`, `NENHUMA` ou `null` (não avaliável); `rotulo`: o rótulo DA-15 ("Desaceleração do crescimento", "Não avaliável: série insuficiente"); `motivo`: `SERIE_ESTAVEL`, `MUDANCA_DE_DIRECAO`, `SERIE_INSUFICIENTE`, `INCOMPARABILIDADE` ou `null`; `motivo_texto`: o texto do motivo ("3 de 4 observações necessárias"); `observacoes`: [{competencia, valor}] do indicador nas competências com valor (também nos não avaliáveis); `velocidades`: as velocidades do motor (variação do indicador por `unidade_tempo`, o mês nas competências AAAAMM) entre observações consecutivas, na ordem de `observacoes`; vazia quando não avaliável. As observações também desenham os períodos do meio da visão Trajetória. |
| `grupo` | `{indice, rotulo}` (`indice` de 1 a k, "2º quartil"). |
| `grupo_mapa` | Com `grupos_mapa`: a mesma forma de `grupo` (`{indice, rotulo}`); `null` fora do universo, sem valor do `indicador` ou com `grupos_mapa` nulo. |
| `faixa`, `faixa_distancia` | `{indice, rotulo}` (`indice` a partir de 1), `"fora"` (fora de todas as faixas) ou `null` (não avaliável). |
| `condicoes` | `{situacao, por_condicao}`. `situacao`: `ATENDE`, `NAO_ATENDE` ou `NAO_AVALIAVEL` (nunca tratado como não atende). `por_condicao`: [{estado, valor, motivos}], na ordem de `condicoes.definicao`; `motivos` em códigos (`SEM_REGISTRO_OBSERVADO`, `SEM_INFORMACAO_ESPACIAL`, `DEPENDENCIA_NAO_AVALIAVEL`…). |
| `ordem` | `{posicao, selecionado}`: posição com empates na mesma posição (1, 1, 3), `null` quando não avaliável; `selecionado` é `null` sem `primeiros`. Com empate no corte, todos os empatados entram (`empates_no_corte`, `EMPATE_NO_CORTE`). |
| `rotatividade` | Unidades: `{inicial, final, coorte_inicial, permanencia, saida, permanencia_percentual, saida_percentual, avaliavel, motivo}`; unidade sem registro numa das competências fica não avaliável, com o motivo, nunca 0% ou 100%. Conjuntos: `null`. |

`notas` e `limitacoes` ganham as notas de cada análise pedida (método da tendência, pontos de corte, faixas, condições,
ordenação, comparação, coorte, estados e a linha de contexto) e `EMPATE_NO_CORTE`.

Exemplo de pedido (base do Brasil, municípios do Amazonas, Manaus como referência, tendência nos junhos de 2021 a 2024):

```json
{"nivel": "municipios", "indicador": "densidade", "competencia": "202406", "base": {"municipios": {"estados": ["13"]}},
 "referencia": {"membros": ["code:130260"]}, "tendencia": {"competencias": ["202106", "202206", "202306", "202406"]},
 "grupos": {"tipo": "quartis"}, "condicoes": [{"atributo": "densidade", "operador": "<", "valor": 1},
 {"atributo": "distancia_km", "operador": ">", "valor": 150}], "ordenar": {"atributo": "densidade", "ordem": "desc",
 "primeiros": 10}, "comparar": ["code:130260", "code:130420"]}
```

Um item da resposta, com a base versionada de 22/10/2026 (Tefé; valores em precisão integral, como saem do motor):

```json
{"id": "code:130420", "tipo": "municipio", "rotulo": "TEFE (AM)", "uf": "AM", "populacao": 79278, "quantidade": 69,
 "densidade": 0.8703549534549307, "distancia_km": 521.2473967291248,
 "inicial": {"populacao": null, "quantidade": null, "densidade": null},
 "variacao_percentual": {"populacao": null, "quantidade": null, "densidade": null},
 "avaliavel": {"densidade": true, "distancia": true, "variacao": null}, "motivos": [], "referencia": false,
 "grupo_territorial": "13",
 "referencia_mais_proxima": {"id": "code:130260", "rotulo": "MANAUS (AM)", "empate": []},
 "tendencia": {"classe": "SEM_CLASSIFICACAO", "familia": "NENHUMA", "rotulo": "Sem classificação",
   "motivo": "MUDANCA_DE_DIRECAO", "motivo_texto": "Mudança de direção", "avaliavel": true,
   "observacoes": [{"competencia": "202106", "valor": 0.9451476793248945},
                   {"competencia": "202206", "valor": 0.9620253164556962},
                   {"competencia": "202306", "valor": 0.9113924050632911},
                   {"competencia": "202406", "valor": 0.8703549534549307}],
   "velocidades": [0.0014064697609001407, -0.004219409282700422, -0.0034197876340300326]},
 "grupo": {"indice": 3, "rotulo": "3º quartil"},
 "condicoes": {"situacao": "ATENDE", "por_condicao": [
   {"estado": "ATENDE", "valor": 0.8703549534549307, "motivos": []},
   {"estado": "ATENDE", "valor": 521.2473967291248, "motivos": []}]},
 "ordem": {"posicao": 28, "selecionado": false}}
```

E os blocos do topo do mesmo pedido (trechos):

```json
{"grupos": {"tipo": "quartis", "k": 4, "atributo": "densidade",
            "cortes": [0.6706122929221101, 0.8547902785270952, 1.0599827223506684],
            "rotulos": ["1º quartil", "2º quartil", "3º quartil", "4º quartil"], "contagens": [16, 15, 15, 16],
            "universo": 62, "classificados": 62, "nao_avaliaveis": 0},
 "condicoes": {"contagens": {"ATENDE": 37, "NAO_ATENDE": 25, "NAO_AVALIAVEL": 0}, "universo": 62, "combinacao": "E",
               "descricao": "(densidade < 1 por 1.000 habitantes E distância à referência mais próxima > 150 km)",
               "definicao": [{"atributo": "densidade", "operador": "<", "valor": 1,
                              "texto": "densidade < 1 por 1.000 habitantes"},
                             {"atributo": "distancia_km", "operador": ">", "valor": 150,
                              "texto": "distância à referência mais próxima > 150 km"}]},
 "ordenacao": {"atributo": "densidade", "ordem": "desc", "primeiros": 10, "universo": 62, "ordenados": 62,
               "nao_avaliaveis": 0, "selecionados": 10, "empates_no_corte": false,
               "ids_selecionados": ["code:130353", "code:130260", "…"]},
 "comparacao": {"indicador": "densidade",
                "itens": [{"id": "code:130260", "rotulo": "MANAUS (AM)", "tipo": "municipio",
                           "valor": 2.074847150002237, "avaliavel": true, "motivos": []},
                          {"id": "code:130420", "rotulo": "TEFE (AM)", "tipo": "municipio",
                           "valor": 0.8703549534549307, "avaliavel": true, "motivos": []}],
                "maior": ["code:130260"], "menor": ["code:130420"],
                "diferencas": [{"a": "code:130260", "b": "code:130420", "relacao": "MAIOR",
                                "diferenca": 1.204492196547306}],
                "relacoes": [], "notas": ["Entre dois objetos: A e B em ordem de nome, relação A/B e diferença assinada A − B."]},
 "tendencia": {"capacidade": "CAP-TEN-01", "versao_metodo": "CAP-TEN-01/DA-15/1", "desfecho": "RES-VAL", "bloqueio": null,
               "unidades_total": 62, "avaliaveis": 62, "nao_avaliaveis": 0,
               "contagens": {"CRESCIMENTO": 17, "CRESCIMENTO_ACELERADO": 4, "CRESCIMENTO_DESACELERADO": 1, "DECLINIO": 0,
                             "DECLINIO_ACELERADO": 2, "DECLINIO_DESACELERADO": 0, "SEM_CLASSIFICACAO": 38},
               "familias": {"CRESCIMENTO": 22, "DECLINIO": 2, "NENHUMA": 38}, "indicador": "densidade",
               "unidade_valor": "por 1.000 habitantes", "unidade_tempo": "mês",
               "janela": {"periodos": ["202106", "202206", "202306", "202406"], "inicio": "202106", "fim": "202406",
                          "intervalos": [12], "intervalo_constante": true, "…": "…"},
               "universo": 62, "…": "…"},
 "contexto": {"brasil": {"rotulo": "Brasil (total nacional)", "competencia": "202406", "densidade": 2.363750757054573,
                         "quantidade": 502495, "populacao": 212583750, "competencia_populacao": "202406",
                         "avaliabilidade": "AVALIAVEL", "motivo": null, "nota": "…", "regra_populacao": "BR-POP-JUNHO-1"}},
 "sessao": {"registrado": false, "result_id": null, "motivo": "Sem sessão: o pedido não trouxe o cabeçalho X-ADT-Session."}}
```

### Escolha dos territórios (`consulta`, 27/10/2026)

Comando do responsável (Seleção de Territórios, 27/10/2026), no lugar do território de referência por elegibilidade de
24/10/2026: na análise espacial, a base e a referência são escolhidas do mesmo jeito, num objeto de consulta serializável,
em três etapas: de onde partir, filtros por indicador combinados por E e a escolha (todos os que atendem ou só os
marcados). A distância de cada município da base vai sempre até a referência mais próxima, sem ele mesmo, e aparece no
eixo X do resultado (a consulta não filtra pela distância; para isso, as Condições). Só na página
única (com `nivel`) e só no nível municípios (nos níveis estados e Brasil, a recusa de sempre, com o motivo). Com `consulta`,
`base` é a **seleção prévia** (a escolha da Seleção de Territórios), lida só por `partir_de` `"selecao_previa"`, e os itens
são os municípios que a consulta seleciona; `referencia` não vai junto (→ 422 "Com a Escolha dos territórios, a referência
vem da consulta: não envie referencia junto com consulta.").

```json
{"consulta": {"base": {"partir_de": {"tipo": "regioes", "regioes": ["Norte"], "ufs": []},
                       "filtros": [{"indicador": "densidade", "operador": "<", "valor": 0.5}],
                       "escolha": {"modo": "todos", "municipios": []}},
              "referencia": {"partir_de": {"tipo": "ufs", "regioes": [], "ufs": ["12"]},
                             "filtros": [{"indicador": "densidade", "operador": ">", "valor": 2}],
                             "escolha": {"modo": "todos", "municipios": []}},
              "distancia": {"medida": "geodesica", "ate": "referencia_mais_proxima"}}}
```

- **Forma:** `base` e `referencia` obrigatórios, cada um `{partir_de, filtros, escolha}` (sem `partir_de` ou com outra chave →
  422 "Base da consulta inválida: use {"partir_de", "filtros", "escolha"}." ou "Referência da consulta inválida: …"; a consulta
  com outra chave → 422 "Consulta inválida: use {"base": …}"). `distancia` é opcional e, nesta versão, só
  `{"medida": "geodesica", "ate": "referencia_mais_proxima"}` (outra → 422 "Distância da consulta não suportada: nesta versão,
  só a linha reta (geodésica) até a referência mais próxima, …").
- **`partir_de`:** `{"tipo", "regioes", "ufs"}` (CAP-UNI-01). `tipo`: `pais` (a base inteira; numa planilha, ela inteira),
  `regioes` (só na base do Brasil, as Grandes Regiões pelo primeiro dígito do código IBGE: "Norte", "Nordeste", "Sudeste",
  "Sul" e "Centro-Oeste"), `ufs` (os prefixos IBGE; numa planilha, os valores da coluna `grupo_territorial`) ou
  `selecao_previa`; só na referência, também `mesma_uf_da_base` e `mesma_regiao_da_base` (na base → 422 "A base não tem as
  opções relativas (mesmo estado ou mesma região de cada município da base): elas valem só na referência."). As listas vão
  sem repetir e só com o tipo delas (→ 422 "Base da consulta: regioes vale só com o tipo regioes."); vazias, deixam o lado
  pendente ("escolha ao menos uma região", "escolha ao menos um estado"); desconhecidas → 422 "Regiões inexistentes na
  consulta: …" ou "Estados inexistentes na consulta: …". Regiões numa planilha → 422 "As regiões (Norte, Nordeste, Sudeste,
  Sul e Centro-Oeste) existem só na base do Brasil."; o grupo numa planilha sem a coluna-mãe → 422 "A planilha não tem a
  coluna de província (papel grupo_territorial): parta da planilha inteira ou da seleção prévia.".
- **`filtros`:** até 12 `{"indicador", "operador", "valor"}`, CAP-SUB-01 atômicos combinados por E, pela mesma árvore das
  Condições (`parse_tree`, valores exatos, três estados). `indicador`: `densidade` (por 1.000 habitantes), `populacao`
  (habitantes) ou `quantidade`, com `<`, `<=`, `>` ou `>=` (outro → 422 "Operador do filtro não reconhecido: use <, <=, > ou
  >=."), iguais nos dois lados. `distancia` → 422 "O filtro de distância saiu da Escolha dos territórios: a distância até a
  referência mais próxima de cada município da base aparece no eixo X do resultado; para filtrar por ela, use as Condições."
  (o filtro da base existiu em `63d492c` e saiu no mesmo dia, a pedido do responsável; as Condições com `distancia_km` valem
  com a consulta). `valor`: número não negativo ou texto com vírgula ou ponto decimal; `null`
  (ou vazio) deixa o lado pendente ("preencha o valor do filtro") e não corta nada. Densidade ou população numa planilha sem
  população → 422 com o motivo.
- **`escolha`:** `{"modo": "todos"}` (o padrão) ou `{"modo": "marcados", "municipios": [...]}` (ids da base, como em
  `base.ids`); a lista no modo todos → 422 "… a lista de marcados vale só no modo marcados."; marcados vazios deixam o lado
  pendente ("marque ao menos um município").
- **Pendências:** o que só falta completar não é erro de forma: vai em `pendencias` de cada lado na rota 4, e a rota 1
  recusa com a primeira (→ 422 "Base incompleta: escolha ao menos uma região." ou "Referência incompleta: …"). Cada lado
  depende só das próprias etapas.
- **Seleção** (as regras do comando): cada lado é quem está em `partir_de` E atende a todos os filtros com valor (o não
  avaliável nunca entra nem vira "não atende") E, no modo marcados, está entre os marcados.
- **Distância:** para cada município da base com coordenada válida, a geodésica de Karney (no elipsoide do referencial) até a
  referência mais próxima, **sem ele mesmo** (`nearest_reference.extreme_exact`, com todos os empates exatos; CAP-ESP-02, o
  mínimo do conjunto completo). Com `mesma_uf_da_base` ou `mesma_regiao_da_base`, contam só as referências do estado (ou da
  região) do município; a lista das referências não muda. Como no conjunto de referência, uma referência do recorte sem
  coordenada válida deixa a distância não avaliável, sem trocar pela mais próxima entre as demais ("Distância não avaliável em
  junho de 2024: sem coordenada válida na referência MANACAPURU (AM) (SEM_INFORMACAO_ESPACIAL); a mais próxima não é escolhida
  entre as demais (DEPENDENCIA_NAO_AVALIAVEL)"); recorte sem outra referência também, com o motivo ("Sem referência no recorte:
  nenhum outro município da referência no mesmo estado (Roraima) em junho de 2024 (DEPENDENCIA_NAO_AVALIAVEL,
  CONJUNTO_REFERENCIAS_VAZIO)"), nunca distância zero: o município continua na base, com a distância não avaliável. Num
  conjunto, a distância não se aplica (cada membro tem a sua). As distâncias ficam na memória do pedido pelas referências, pelo
  recorte e pelos alvos. Para separar os municípios pela distância, as Condições (`condicoes` com `distancia_km`), com os três
  estados: quem não tem distância fica `NAO_AVALIAVEL`, nunca "não atende".
- **Resposta:** os itens são os municípios da base (as referências não entram como itens); por item, `referencia_do_item`. No
  topo, `referencia` com `tipo: "consulta"`: `consulta` (a normalizada, sem as pendências, com os valores dos filtros como
  números), `base_texto` e `texto` (cada lado em palavras, com as condições como nas Condições: "da Região Norte com densidade
  < 0,5 por 1.000 habitantes e população > 20000 habitantes"), `contagens` (`base` e `referencia`, cada uma com `partir_de`,
  `filtros`, `final` e `nao_avaliaveis`), `membros` (as referências que ficaram como a mais próxima de algum município, na ordem do
  código, com `id`, `rotulo`, `uf`, `populacao`, `quantidade` e `densidade` na competência, lidos das mesmas medidas dos itens)
  e a `origem` em palavras ("Para cada município da base, o município mais próximo entre os municípios do estado escolhido
  (Acre) com densidade > 2 por 1.000 habitantes (N municípios em junho de 2024); o próprio município não é a sua referência.
  Os filtros são escolha do usuário e não têm caráter normativo"). A frase-resumo cita a referência mais próxima; com a base
  vazia, "nenhum município na base.".
- **Pedido antigo:** `referencia` com `relacao`, `delimitacao` ou `condicao` (o território de referência por elegibilidade de
  24/10/2026, com o "mais distante") → 422 "O território de referência por elegibilidade foi substituído pela Escolha dos
  territórios: envie a referência em consulta.referencia (partir_de, filtros e escolha)."; a referência por membros
  (`{membros}`) continua no contrato.

### Série temporal (24/10/2026)

Pedido do responsável (segunda rodada de 24/10/2026, item 12): a visão Série temporal da Análise de Tendência mostra a série
histórica completa, lida dos dados, ou o intervalo escolhido. `serie: {"competencias": [...]}` pede o valor observado do
`indicador` de cada item em cada competência do intervalo, nos três níveis (municípios e conjuntos, estados, Brasil), pelas
mesmas funções da tendência (`data_contract.prepare` nas linhas do intervalo; nos estados, a fonte estadual; no Brasil, a fonte
nacional e BR-POP-JUNHO-1), **sem método novo**: a classificação (CAP-TEN-01) não é chamada, não há linha ajustada e nada é
preenchido (competência sem valor fica `null`, nunca zero). O método (`SERIE-OBSERVADA-1`) entra na chave de execução. Os
valores são os mesmos das observações da tendência na mesma janela (conferido nos testes, também com a base
versionada).

- **Conjuntos:** a soma dos componentes em cada competência, como na tendência; com membros diferentes no intervalo
  (CAP-AGR-01, F-05b), `comparavel: false` e o motivo: os valores valem isoladamente, e a tela não os liga (RQ-REP-15).
- **Topo:** `serie` com o intervalo (`janela`), o número de competências, o indicador, a unidade dos valores e quantos itens
  têm algum valor; `dominios.serie`; a nota "Série temporal de junho de 2019 a junho de 2024 (6 competências): o valor
  observado da densidade em cada competência, pela mesma preparação da análise; sem classificação, sem linha ajustada e sem
  preencher lacunas (competência sem valor fica sem ponto)." e, na frase-resumo, " Série temporal de junho de 2019 a junho de
  2024: 6 competências.".
- **Na tela:** sem intervalo escolhido, a tela pede todas as competências da base (do primeiro ao último período que ela tem),
  e a competência do pedido é a última do intervalo.

### Grupos do mapa (`grupos_mapa`, 23/10/2026)

O mapa da página única deixa de perguntar "Como pintar o mapa?" e pinta, por padrão, os 5 grupos iguais (quintis) de
CAP-DIS-02. Para a troca de vista entre o gráfico e o mapa continuar sem pedir cálculo (RQ-REP-06), a tela pede os grupos
do mapa junto com a análise, numa chave própria, `grupos_mapa`, sem mudar o que o gráfico, a frase-resumo, a tabela e o
CSV mostram.

- **Pedido:** `"grupos_mapa": {"tipo": "quartis" | "quintis" | "decis"}`, validado como `grupos` (tipo inválido → 422
  "Grupos por posição inválidos (grupos_mapa): use {"tipo": "quartis", "quintis" ou "decis"}."). Vale nos dois níveis
  (municípios ou unidades da planilha, e estados), com qualquer outra chave, e pode vir junto com `grupos`: cada um é
  calculado à parte. Sem `nivel` (contrato de 21/10), é chave desconhecida, como as demais da página única.
- **Resposta:** no topo, `grupos_mapa`, com a mesma estrutura de `grupos` (`{tipo, k, atributo, cortes, rotulos,
  contagens, universo, classificados, nao_avaliaveis}`); em cada item, `grupo_mapa`, com a mesma forma de `grupo`
  (`{indice, rotulo}` ou `null`).
- **Cálculo:** o de `grupos`, sem método novo: a mesma função (`painel._groups`, pela distribuição de `main._compute` e os
  cortes de `main.distribution_cuts`, Hyndman–Fan tipo 7), as mesmas regras de empate (valores iguais no mesmo grupo) e de
  não avaliáveis (fora dos grupos) e a mesma memória da versão (`_reaproveitar(ctx, "grupos", …)`): com o mesmo tipo,
  universo e indicador, um vem do outro, sem recalcular, e `grupos_mapa` é igual a `grupos` do mesmo pedido.
- **Com menos de duas unidades com valor do `indicador` no universo:** `grupos_mapa` vem `null`, e `grupo_mapa` também, em
  todos os itens; o pedido não falha. `grupos`, nesse caso, continua recusado (422 "Os grupos por posição (CAP-DIS-02)
  exigem pelo menos dois municípios …"), porque foi pedido pela pessoa; `grupos_mapa` é pedido pela tela em todo pedido.
- **O resto da resposta não muda:** sem `grupos_mapa`, a resposta é a de antes (nem chave nova no topo, nem campo novo nos
  itens, e a mesma `chave_execucao`). Com ele, só se somam `grupos_mapa` e `grupo_mapa`, e a `chave_execucao` muda (o tipo
  pedido entra no pedido normalizado): as notas, as limitações, os domínios, a frase-resumo (`resumo` e as contagens que
  ela copia, `painel.summary_facts`) e a sessão continuam os mesmos. O CSV da tela é montado com todos os campos dos itens
  (`csvDaResposta`): para ele não mudar, a tela precisa deixar `grupo_mapa` de fora quando pedir os grupos do mapa.

Exemplo (Amazonas, junho de 2024, com a base versionada de 22/10/2026):

```json
{"nivel": "municipios", "indicador": "densidade", "competencia": "202406", "base": {"municipios": {"estados": ["13"]}},
 "grupos_mapa": {"tipo": "quintis"}}
```

```json
{"grupos_mapa": {"tipo": "quintis", "k": 5, "atributo": "densidade",
                 "cortes": [0.6535938011172193, 0.7713405825684332, 0.942585407617734, 1.138824760941643],
                 "rotulos": ["1º quintil", "2º quintil", "3º quintil", "4º quintil", "5º quintil"],
                 "contagens": [13, 12, 12, 12, 13], "universo": 62, "classificados": 62, "nao_avaliaveis": 0},
 "itens": [{"id": "code:130420", "rotulo": "TEFE (AM)", "…": "…", "grupo_mapa": {"indice": 3, "rotulo": "3º quintil"}},
           "…"]}
```

### Tendência na janela: a classe segue DA-15 (diagnóstico de 23/10/2026)

A classe de cada item é a de CAP-TEN-01 com os rótulos de DA-15, sem mudança (SPEC, CAP-TEN-01 e AT-53): as velocidades
são a variação do indicador por unidade de tempo (o mês nas competências AAAAMM) entre observações consecutivas, e
**basta uma velocidade positiva e uma negativa na janela** para a série ficar sem classificação por mudança de direção
(`SEM_CLASSIFICACAO`, `MUDANCA_DE_DIRECAO`). Janelas longas reúnem mais oscilações e, por isso, quase não têm classe.
Diagnóstico de 23/10/2026 com a base versionada (somente leitura), na densidade: com as 22 competências (janeiro e junho
de 2014 a 2024), os 62 municípios do Amazonas ficam todos sem classificação por mudança de direção (desfecho `RES-SCL`;
Manaus tem 17 subidas e 4 descidas); com os últimos 4 junhos (2021 a 2024), 17 `CRESCIMENTO`, 4
`CRESCIMENTO_ACELERADO`, 1 `CRESCIMENTO_DESACELERADO`, 2 `DECLINIO_ACELERADO` e 38 `SEM_CLASSIFICACAO`; o Brasil
inteiro, com as 22, 5.563 `SEM_CLASSIFICACAO` e 7 `CRESCIMENTO`; os 27 estados, com as 22, 21 `SEM_CLASSIFICACAO` e 6
`CRESCIMENTO` (até a correção da base de 25/10/2026, 22 e 5: a Paraíba ficava sem classificação pela queda de junho de 2016,
efeito da população errada do 251365). Em todos esses casos, quem fica sem classificação fica por mudança de direção. A ausência generalizada de
classe em janelas longas vem da regra, não de falha no cálculo, e o método não muda.
`backend/tests/test_painel_tendencia.py` confere cada desfecho de AT-53 num catálogo sintético e esse diagnóstico com a
base versionada (job `dados-reais`).

Desde 24/10/2026, a tela pede a tendência com os **últimos 4 períodos** do ritmo escolhido no campo Período (anual: 06/2021 a
06/2024; semestral: 01/2023 a 06/2024, na base do Brasil), em `tendencia.competencias`, como qualquer janela: o motor e o
contrato não mudam (o motor aceita de 2 a 80 competências; com menos de 4, a tendência recebe o bloqueio do método). Na
tela não há janela longa: a conversa pede o ritmo, e
uma janela que chegue à tela por ela vale pelo ritmo dos intervalos dela ([área de análise](PAINEL_INTEGRADO_INTERFACE.md),
[conversa no gráfico](CONVERSACAO_INCREMENTO_FN.md)). Os rótulos dos dois do declínio usam "de" desde 24/10/2026
("Aceleração de declínio" e "Desaceleração de declínio"; divergência aprovada da SPEC, que diz "do declínio"); os códigos não
mudam.

### Planilhas enviadas

Planilhas de qualquer país, com a estrutura da base do Brasil e a nomenclatura própria (distrito, condado, província,
região…). Só no formato com `nivel`, e só no nível municípios.

- **`mapping`:** o de `/api/inspect`, confirmado na tela (painel "Colunas"). Papéis: `territory` e `period` obrigatórios;
  `territory_id`, `category`, `count`, `population`, `latitude`, `longitude` e `identity` (identificador individual, que
  conta pessoas distintas quando não há `count` e permite a rotatividade) quando existem; e o papel próprio do gráfico
  **`grupo_territorial`**, a coluna-mãe opcional (província, estado, região), lida como o nível superior 1 de
  `describe_hierarchy` e `territory_catalog`, como no fluxo clássico: o motor o recebe em `hierarchy_columns`, não como
  papel da análise. Na base do Brasil, `grupo_territorial` é recusado (o grupo é o estado do código IBGE).
  - Desde 07/11/2026 (item 1 do comando de 06/11/2026: até dois níveis de grupo), o papel **`grupo_territorial_superior`**: a
    coluna acima do grupo (a região acima do distrito), lida como o nível superior 2 (`hierarchy_columns.territorio_superior_2`).
    Exige `grupo_territorial` (sem ele → 422 "A coluna d… (grupo_territorial_superior) fica acima d…: escolha antes a coluna
    d… (grupo_territorial).") e outra coluna (→ 422 "… precisa ser diferente das colunas de …, do código e d…"). Na base do
    Brasil, recusado como o grupo. O nível de cima existe com a hierarquia consistente: cada grupo dentro de um valor só da
    coluna de cima; senão, `disponibilidade.regioes` falsa, com o motivo ("A coluna da macrorregião põe a mesma província em
    mais de uma macrorregião (…): sem uma hierarquia consistente, não há nível das macrorregiões.").
  - Ids das unidades: `code:<código>` quando o código está escolhido; senão `name:<nome>` (a identidade de `row_ids`).
  - Em `base.municipios`, `estados` traz os valores do grupo (`"Província Norte"`), e `ids` os ids das unidades. Unidade com
    mais de um valor de grupo na planilha não entra na escolha pelo grupo.
  - Papel desconhecido → 422; coluna inexistente → 422 "A coluna associada não existe nesta base: …".
- **D1, sem afrouxar:** um papel só vale reconhecido por regra conclusiva ou escolhido pela pessoa
  (`premissas.confirmed_roles`, como `confirmed_roles` em `/api/analyze`); coluna só sugerida → pendência `confirmed_roles`.
  O pedido passa pelo mesmo portão de `/api/analyze` (o pré-exame `preflight` da análise de densidade, ou de quantitativos
  sem população), com as mesmas mensagens.
- **`premissas`:** as escolhas da pessoa sobre a planilha, com os nomes das opções de `/api/analyze`: `confirmed_roles`
  (lista de papéis), `count_unit` (`pessoas`, `vinculos`, `postos` ou `outro`), `custom_count_unit`, `crs`,
  `number_format` (`decimal_comma` ou `decimal_point`), `object_declaration` (com coluna de categoria) ou
  `category_constant` (sem ela), `duplicate_policy` (`remove_exact`) e `component_columns`. Chave desconhecida → 422
  "Premissa não reconhecida no gráfico: …". As premissas da análise (`*_confirmed`) continuam aplicadas pelo backend
  (`analysis_premises`), nunca enviadas pela tela.
- **`rotulos`:** `{"unidade": {"singular", "plural", "genero"?}, "grupo": {...} | null}`, textos de até 40 caracteres; desde
  07/11/2026, também `todo` (`{"nome", "artigo"}`) e `grupo_superior` (o nível de cima, com a forma do grupo; sem ele, "região"),
  devolvidos na resposta quando recebidos. Numa planilha, a disponibilidade traz `regioes` (o nível de cima: verdadeira só com a coluna
  dele e a hierarquia consistente; senão, o motivo); na base do Brasil, a chave não vem.
- **`total_informado`** (desde 07/11/2026, item 1.4c do comando de 06/11/2026; RQ-GOV-22; em `/api/painel` e em
  `/api/painel/lugar`, só numa planilha): `{"quantidade": <inteiro positivo>, "competencia": <uma competência da planilha>,
  "fonte": <texto de até 120 caracteres>}`, o total do todo informado pela pessoa no painel Colunas. Sem o identificador
  individual, ele fica no lugar da soma das unidades, só no todo e só nessa competência: `origem: "informado"`, `contagem:
  "VALOR_FORNECIDO_PELO_USUARIO"`, `limitacoes: ["VALOR_FORNECIDO_PELO_USUARIO"]`, `fonte_do_total` e o motivo "Total
  informado por você (fonte: …), sem validação externa; …"; a população continua a soma das unidades, e a densidade sai dos
  dois. Os grupos não mudam; noutra competência, a soma; com o identificador em todas as linhas, as pessoas únicas; a variação
  entre origens diferentes não é avaliável (INCOMPARABILIDADE). Forma inválida → 422 ("… número inteiro positivo",
  "Competência do total informado inexistente …", "Diga a fonte do total informado …"); na base do Brasil → 422 "Na base do
  Brasil, o total vem da fonte nacional: não envie total_informado.".
  Sem `genero`, o motor o deduz da primeira palavra só para a concordância dos artigos (feminino em -a, -ade, -ção, -são e
  -gião). Todas as mensagens, notas e motivos que citariam "município" ou "estado" usam esses rótulos, com o gênero de
  cada um ("Distritos base (2024): 2 de 2 com registro", "Províncias inexistentes na planilha …", "A coluna da província
  (grupo_territorial) precisa ser diferente da coluna de distritos e do código."). Desde 23/10/2026, também o motivo da
  distância indisponível no nível de cima segue a estrutura reconhecida: na base do Brasil, "No nível dos estados, a
  distância não se aplica: os estados não têm um ponto único. Abra os municípios de um estado para usar a análise
  espacial."; numa estrutura de distritos e províncias, "No nível das províncias, … Abra os distritos de uma província …".
  Só os textos do nível `estados`, que existe apenas na base do Brasil (com a fonte estadual), citam o nível por esse nome
  ("O nível estados existe só na base do Brasil, …").
- **Sem população:** `disponibilidade.densidade` indisponível, densidade e população `null`; só o indicador `quantidade`.
- **Grupo:** sem um valor próprio de cada grupo, não há bolha de grupo (somar as unidades seria CAP-AGR-01, com possível
  dupla contagem); `disponibilidade.grupos` explica. O nível `estados` é só da base do Brasil.
- **Distância:** exige latitude e longitude e o referencial confirmado em `premissas.crs`: SIRGAS 2000 (`SIRGAS2000`,
  `SIRGAS 2000`…) ou, desde 22/10/2026, WGS 84 (`WGS84`, `WGS 84`…), cada um no seu elipsoide e sem converter um no outro;
  sem `crs`, pendência `crs` (opções `SIRGAS2000` e `WGS84`); com outro referencial, `disponibilidade.espacial` indisponível com o motivo
  e o pedido com `referencia` recusado (422 "Referencial geodésico informado não suportado …"), sem presumir nem
  transformar. O separador decimal é verificado nos dados (vírgula aplicada só com evidência); misto → pendência
  `number_format`.
- **Rotatividade:** só com `identity` (identificador individual); sem ele, `disponibilidade.rotatividade` indisponível.
  Os identificadores nunca voltam na resposta.
- **Contexto do Brasil:** não se aplica (`contexto.brasil` nulo).

Exemplo (`mapping` e `options`):

```json
{"territory": "distrito", "period": "ano", "category": "categoria", "count": "quantidade", "population": "populacao",
 "latitude": "latitude", "longitude": "longitude", "grupo_territorial": "provincia"}
```

```json
{"nivel": "municipios", "indicador": "densidade", "competencia": "2024",
 "rotulos": {"unidade": {"singular": "distrito", "plural": "distritos"},
             "grupo": {"singular": "província", "plural": "províncias"}},
 "premissas": {"count_unit": "pessoas", "crs": "SIRGAS2000"},
 "base": {"municipios": {"estados": ["Província Norte"]}}, "referencia": {"membros": ["name:Alto Rio"]}}
```

### Pendências

Escolha pendente (ChoiceRequired) responde 422 com o texto em `detail` e a pendência estruturada, para a tela oferecer a
escolha e repetir o pedido com `options.premissas`:

```json
{"detail": "Escolha a unidade de contagem: pessoas, vínculos, postos ou outra.",
 "pendencia": {"chave": "count_unit", "opcoes": ["pessoas", "vinculos", "postos", "outro"],
               "texto": "Escolha a unidade de contagem: pessoas, vínculos, postos ou outra."}}
```

| `chave` | Quando | `opcoes` |
|---|---|---|
| `count_unit` | Planilha com quantidade, sem a unidade de contagem. | `pessoas`, `vinculos`, `postos`, `outro` |
| `crs` | Distância numa planilha sem o referencial confirmado. | `SIRGAS2000`, `WGS84` |
| `number_format` | Coordenadas com separador decimal não verificável nos dados. | `decimal_comma`, `decimal_point` |
| `confirmed_roles` | Coluna mapeada só sugerida (sem regra nem escolha). | os papéis a escolher, como `["territory_id"]` |
| `object_declaration` ou `category_constant` | Objeto de análise não reconhecido (com ou sem coluna de categoria). | `[]` (texto livre) |
| `duplicate_policy` | Linhas idênticas em todas as colunas. | `remove_exact` |
| `component_columns` | Várias linhas por território, período e categoria. | `[]` (a tela oferece as colunas da planilha) |
| `null` | Escolha que a tela não resolve (por exemplo, o referencial que a versão da base do Brasil não estabelece, ou a ordem de um critério). | `[]` |

Com mais de uma escolha pendente, `detail` traz todas, e `pendencia`, a primeira. O formato de 21/10 também devolve
`pendencia` nos seus 422 de escolha pendente (o `detail` não muda).

### Frase-resumo (23/10/2026)

Toda resposta da página única (municípios, unidades da planilha, estados ou o Brasil) traz `resumo`, uma frase em palavras do que o
gráfico mostra, composta pelo motor (`backend/resumo_painel.py`) no modelo da frase-resumo de `/api/analyze`
(`result_summary.py`, decisão D7) e da verificação de segmentos da conversa (`result_conversation.verify_segment`):

Municípios do Amazonas em junho de 2024, com a base versionada de 22/10/2026 (trechos; texto de 24/10/2026):

```json
{"versao": 1,
 "texto": "Em junho de 2024, o gráfico tem 62 municípios. A densidade vai de 0,36 a 2,15 por 1.000 habitantes. Referência de contexto: a taxa do Brasil (total nacional) é de 2,36 por 1.000 habitantes.",
 "partes": [{"texto": "Em "}, {"texto": "junho de 2024", "segmento": 0, "tipo": "PARAMETRO", "caminho": ["competencia"]},
            {"texto": ", o gráfico tem "},
            {"texto": "62", "segmento": 1, "tipo": "VALOR", "caminho": ["resumo", "contagens", "unidades"]}, "…"],
 "segmentos": [{"tipo": "PARAMETRO", "formato": "competencia", "caminho": ["competencia"], "texto": "junho de 2024"},
               {"tipo": "VALOR", "formato": "numero", "caminho": ["resumo", "contagens", "unidades"], "texto": "62"},
               {"tipo": "VALOR", "formato": "numero", "caminho": ["itens", 50, "densidade"], "texto": "0,36", "casas": 2},
               {"tipo": "VALOR", "formato": "numero", "caminho": ["itens", 47, "densidade"], "texto": "2,15", "casas": 2},
               "…"],
 "contagens": {"unidades": 62, "conjuntos": 0, "sem_valor": 0},
 "nota": "Frase composta só com valores, relações e contagens do motor, copiados da resposta e conferidos; nada é calculado na tela."}
```

`formato` diz a regra de apresentação do segmento: `numero` (com `casas` nas medidas contínuas), `texto` (nome ou nota,
como estão na resposta), `competencia` (a competência por extenso, "junho de 2024") ou `relacao` (a relação do motor na
comparação).

**Com conjuntos no gráfico** (08/11/2026, comando de 08/11/2026 e decisão do responsável na mesma rodada):
- **A faixa de valores** continua só com as unidades e diz isso, com o nome de cada extremo: "Entre os municípios, a densidade
  vai de 8 (MANACAPURU (AM)) a 25 (MANAUS (AM)) por 1.000 habitantes."; antes, "A densidade vai de 8 a 25 por 1.000
  habitantes.", como continua sem conjuntos.
- **As contagens das condições, das faixas e da tendência** dizem quantos são unidades e quantos são conjuntos, copiados de
  `por_tipo`: "atendem, 3 (2 municípios e 1 conjunto); não atendem, 2 (1 município e 1 conjunto)".
- **A dupla contagem:** com membros de conjuntos também na análise, a frase acrescenta "Há membros de conjuntos também na
  análise: nas contagens, entram o conjunto e esses membros."

- **Só cópias verificadas:** cada número e cada nome da frase é um segmento com o caminho na própria resposta
  (`caminho`), conferido antes de a frase sair (`resumo_painel.verify`); se um segmento não confere, a frase é omitida.
  Nada é calculado no compositor: as contagens de itens (`contagens`) e as unidades de menor e de maior valor vêm do motor
  (`painel.summary_facts`); classes, grupos, faixas e condições são as contagens das análises; as relações da comparação
  são as que o motor devolveu (`comparacao.diferencas`, `maior` e `menor`).
- **Conteúdo, na ordem das análises pedidas:** itens no gráfico e de quanto a quanto vai o indicador entre as unidades
  (distribuição); grupos por posição e faixas, com as contagens; a variação desde a competência inicial (mudança); a
  referência e de quanto a quanto vai a distância, com as faixas de distância e a nota da linha reta (TPL-11, análise
  espacial); a janela e a contagem por família de classe, ou o bloqueio do método (tendência); quantos atendem e não
  atendem e quantos estão sem dado (condições); os valores comparados e a relação do motor (comparação: entre dois itens, a
  relação A/B e a diferença A − B; entre três, o maior e o menor valor, sem diferenças entre pares); de quanto a quanto
  vai a permanência da coorte inicial, em % (rotatividade); "soma das contagens dos componentes, com possível dupla
  contagem" (conjuntos); a nota da fonte estadual (estados); e, com a densidade na base do Brasil, a taxa nacional como
  referência de contexto ("Referência de contexto: a taxa do Brasil (total nacional) é de 2,36 por 1.000 habitantes."). Os
  grupos que pintam o mapa (`grupos_mapa`) não entram: a frase é a mesma com ou sem eles.
- **Um território só** (24/10/2026; `summary_facts` devolve o item único em `unico`, a direção da mudança em `direcao` e,
  quando a variação não é avaliável, o motivo em `motivo_variacao`): a frase é individual, sem contagens nem amplitudes. O
  nome, a competência e o valor; a variação com a direção do motor (CAP-TMP-01: aumento, redução ou sem mudança; não
  avaliável, "o valor inicial é zero." ou "falta o valor numa das duas competências."); e a classe da tendência (sem
  classificação, o motivo em palavras; não avaliável, o texto do catálogo). Porto Alegre, na base versionada, com a
  tendência anual: "PORTO ALEGRE (RS), em junho de 2024: densidade de 9,40 por 1.000 habitantes. Entre junho de 2021 e junho
  de 2024, a variação da densidade foi de 25,96% (aumento). Tendência de junho de 2021 a junho de 2024: Aceleração do
  crescimento. Referência de contexto: a taxa do Brasil (total nacional) é de 2,36 por 1.000 habitantes." O Brasil como
  unidade, sem a linha de contexto: "Brasil, em junho de 2024: densidade de 2,36 por 1.000 habitantes. Entre junho de 2021 e
  junho de 2024, a variação da densidade foi de 19,18% (aumento). Tendência de junho de 2021 a junho de 2024: Aceleração do
  crescimento."
- **Vários territórios** (24/10/2026): com os extremos de mesmo valor, o valor comum sai uma vez (no catálogo dos testes, "A
  densidade é de 8 por 1.000 habitantes em todos."), nunca "de X a X"; as contagens que são zero (sem valor, sem variação avaliável, sem distância,
  sem dado, fora das faixas, não avaliáveis) ficam de fora; na tendência, só as famílias com territórios. Os 27 estados, com a
  tendência anual: "… Variação da densidade entre junho de 2021 e junho de 2024: de 15,89% a 46,93%. Tendência de junho de
  2021 a junho de 2024: 26 na família do crescimento e 1 sem classificação. …".
- **Redação (as regras de `tests/test_result_summary.py`):** o texto fixo não usa LEX-DES, LEX-NORM nem LEX-CAU; LEX-CMP
  só nas relações copiadas do motor; LEX-TEN só com a tendência; a taxa do Brasil nunca é "acima" ou "abaixo", nem
  classifica ou colore os itens. Nomes das unidades pelos rótulos da fonte ("distritos", "províncias").
- **Números (RQ-REP-05):** duas casas nas medidas contínuas, contagens inteiras com separador de milhar, mais casas só
  quando o valor arredondaria para zero ou para preservar a relação entre os valores comparados na mesma frase (de
  quanto a quanto, os itens da comparação); a escala e a unidade junto da densidade ("por 1.000 habitantes"), "km" na
  distância e "%" na variação e na permanência.
- **Falha e privacidade:** uma falha ao compor nunca derruba a resposta (registrada no log, o campo é omitido). A frase
  vai para a tela e para a sessão com o resultado; não entra em contexto nenhum enviado ao provedor de IA.

### Sessão

Com o cabeçalho `X-ADT-Session`, a página única grava o resultado do gráfico na sessão para o Histórico e para a
conversa (`conversation_session.record_panel`), com um contexto próprio (`origem: "painel"`), sem chamar
`sessions.capture`: o contexto da conversa não é substituído.

- `sessao.result_id` lê o resultado em `GET /api/session/result/{result_id}`: a resposta inteira, com `result_id` e
  `metadata` (`operation: "painel"`, `validity`, `execution_key`, `method_version`, `created_at`). A conversa reconhece a
  mesma base e responde que a leitura conversacional do gráfico ainda não está implementada, sem calcular nem chamar o
  provedor.
- A revisão (`context_revision`) precisa ser a atual da sessão; com revisão antiga, o cálculo volta inteiro e
  `sessao.registrado` é falso, com o motivo ("O contexto mudou durante a resposta. …").
- Cada pedido do gráfico grava um resultado; ficam os 8 mais recentes do gráfico (`PANEL_KEEP`), e os mais antigos saem
  primeiro, também para abrir espaço nos limites da sessão (64 resultados, 32 MB). Os resultados de `/api/analyze` nunca
  saem por isso.
- Sem o cabeçalho: `{"registrado": false, "result_id": null, "motivo": "Sem sessão: …"}`. Sem `nivel` (contrato de
  21/10), nada é gravado e a resposta não traz `sessao`.

### Desvios em relação ao contrato de 22/10/2026

O contrato entre as frentes (seção 3) descreve os campos em parte; o que vale é o descrito acima. As diferenças e as
precisões:

- **Pedido:**
  - **formato decidido por `nivel`:** sem `nivel`, o contrato de 21/10, sem mudança; a página única envia sempre `nivel`;
  - **`indicador`** (obrigatória) entra em `options`: o contrato não diz a que indicador valem `grupos`, `faixas`,
    `tendencia`, `comparar` e `ordenar.atributo = "variacao"`;
  - **`premissas` e `rotulos` só nas planilhas:** na base do Brasil, 422 (o referencial e as demais premissas vêm do
    perfil oficial; o exemplo `premissas: {"crs": "SIRGAS2000"}` do contrato vale para a planilha). Os nomes são os das
    opções de `/api/analyze`, com `confirmed_roles`, `count_unit`, `custom_count_unit`, `object_declaration`,
    `category_constant`, `duplicate_policy` e `component_columns` além de `crs` e `number_format`;
  - **`comparar`** aceita só ids presentes na resposta e recusa itens relacionados;
  - **nível estados** recusa `base`, `conjuntos` (sem agregação de estados no gráfico), `referencia`, `faixas_distancia`,
    `rotatividade` e a distância em condições e ordenação.
- **Por item:**
  - `tendencia` traz também `familia` e `motivo_texto`; `velocidades` é a lista de números alinhada às observações;
  - `grupo.indice` vai de 1 a k; `faixa` e `faixa_distancia` são `{indice, rotulo}` (`indice` a partir de 1), `"fora"`
    ou `null` (não avaliável ou fora do universo);
  - `referencia_mais_proxima` traz `empate`, a lista dos membros à mesma menor distância (vazia sem empate);
  - `condicoes.por_condicao` é `[{estado, valor, motivos}]`, na ordem de `condicoes.definicao` do topo;
  - `ordem` é `{posicao, selecionado}`;
  - `rotatividade` tem os nomes `inicial`, `final`, `coorte_inicial`, `permanencia`, `saida`, `permanencia_percentual`,
    `saida_percentual`, `avaliavel` e `motivo`;
  - novo, sempre: `grupo_territorial`; nas planilhas, a unidade continua `tipo: "municipio"`.
- **No topo:**
  - `tendencia` é o resumo inteiro do motor (`janela` é um objeto; `contagens` é por classe), mais `indicador`,
    `unidade_valor`, `unidade_tempo` e `universo`;
  - `grupos`, `faixas`, `faixas_distancia`, `condicoes` e `ordenacao` trazem os campos a mais listados acima (universo,
    rótulos, limites, definição, selecionados); `fora` e `nao_avaliaveis` das faixas são contagens;
  - `comparacao` traz `indicador`, `relacoes` e `notas`; `maior` e `menor` são listas (empate); entre três itens, sem
    `diferencas` (AT-84);
  - `contexto.brasil` traz também `rotulo`, `competencia_populacao`, `avaliabilidade`, `motivo`, `nota` e
    `regra_populacao`, e é `null` nas planilhas;
  - `disponibilidade` ganha `distribuicao`, `densidade` e `grupos` (pedido de 22/10 sobre as planilhas) e o campo
    `pendencia` em cada entrada;
  - `sessao` ganha `motivo`;
  - novos: `nivel`, `indicador`, `rotulos` e `dominios.tendencia`.
- **Pendência:** a forma do contrato; `chave` pode ser `null` (escolha que a tela não resolve), e o formato de 21/10
  também a devolve.
- **Sessão:** `record_panel` em vez de `record_result`: a mesma conferência de revisão e os mesmos limites, mas o
  gráfico, que grava a cada pedido, guarda só os 8 resultados mais recentes, sem descartar os de `/api/analyze`.
- **Universo:** grupos, faixas, condições, ordenação e as contagens da tendência valem só nos itens base do nível.
- **Planilhas:** `versao_base` é o SHA-256 do arquivo enviado; `rotulos` aceita `genero`.

### Desvios em relação ao contrato de 23/10/2026 (mapa e frase-resumo)

O contrato entre as frentes (`frontend/src/mapaContrato.ts`, `DadosDoMapa`) vale como está; as precisões:

- **Mapa:** `sem_coordenada` cobre também a unidade do catálogo sem registro na competência (motivo
  `SEM_REGISTRO_OBSERVADO`), para que todo id de item tenha ponto ou motivo; `geo_version` (opcional, base Brasil) recusa
  o pedido se a camada complementar mudou depois da preparação, como em `POST /api/painel` com referência; o motivo vem
  em texto com o código entre parênteses, como os motivos dos itens.
- **Frase-resumo:** além de `texto`, o resumo traz `partes`, `segmentos`, `contagens`, `versao` e `nota` (seção
  "Frase-resumo"); no contrato de 21/10 (sem `nivel`), a resposta não muda.
- **Grupos do mapa:** com menos de duas unidades com valor do indicador, `grupos_mapa` vem `null` (e `grupo_mapa` nulo nos
  itens), sem recusar o pedido, porque a tela pede os grupos do mapa em todo pedido; `grupos` continua recusado nesse
  caso (seção "Grupos do mapa").

### Desempenho

- Uma preparação por competência pedida, sobre as linhas da competência e da categoria; na base Brasil verificada, a
  preparação da competência, as coordenadas da competência e as séries da tendência dos municípios (por janela e itens)
  ficam na memória da versão (`request_memo.per_source`, nas condições de U8 em `Docs/OTIMIZACAO_LATENCIA.md`, só sobre a
  cópia íntegra marcada).
- A tendência prepara numa só passagem as linhas da janela, só dos itens pedidos; distâncias vetorizadas
  (`nearest_exact`).
- A resposta já sai em tipos JSON nativos e é serializada direto, sem a conversão genérica do FastAPI e, desde
  23/10/2026, sem a conferência de referências circulares do `json` (os mesmos bytes).

Desde 23/10/2026 (meta de 0,4 a 0,8 s no servidor), sem mudar número nenhum:

- **Reaproveitamento entre pedidos** (`painel._reaproveitar`, sobre a mesma memória da versão, nas condições de U8): as
  distâncias até a referência, as condições, os grupos por posição (os de `grupos` e os do mapa, `grupos_mapa`, leem a
  mesma memória), as faixas, a ordenação, a tendência por item (nível municípios) e a linha de contexto do Brasil ficam
  guardadas por versão da base e da camada de coordenadas, com a chave de tudo de que cada cálculo depende (nível,
  mapeamento, competência, categoria, universo, itens, referência, janela, indicador, competência inicial e a definição da
  análise). Quando só a ordenação muda, o resto vem do pedido anterior; mudar o universo, a competência ou a referência
  recalcula o que depende deles. Cada pedido recebe cópia própria; planilhas enviadas nunca ficam guardadas.
- **Grupos por posição em bloco:** a distribuição de `main._compute` monta o detalhamento pelas colunas, sem uma
  `Series` por município (`iterrows`), com os mesmos valores, na mesma ordem (também em `/api/analyze`).
- **Variação exata em inteiros:** a variação percentual de `temporal_change.change` sobre pares de inteiros
  (`painel._percent`), sem um `Fraction` por operação; o float publicado é a divisão inteira com arredondamento correto
  (o mesmo de `float(Fraction)`), e o valor exato lido pela ordenação é o `Fraction` do mesmo par.
- **Ordenação:** `combined_criteria.ranking_of` recebe os avaliáveis já na ordem dela (`painel._ranked`, com o float do
  valor à frente na chave, monótono no valor exato; em float igual, decide o valor exato) e só confere a sequência.
- **Linhas da competência e chave de execução:** as posições das linhas por competência e categoria (`_row_positions`) e
  o resumo das linhas lido pela chave de execução (`_rows_hash`) ficam na memória da versão; as premissas do perfil
  oficial também (`_official_settings`); a condição de cada coordenada é lida uma vez por pedido. O quadro guardado da
  base Brasil já fica consolidado, e a cópia própria de cada pedido não refaz a consolidação (cerca de 50 ms a menos em
  todo pedido à base Brasil, em qualquer rota).
- **Compressão gzip** (`GZipMiddleware` do FastAPI, nível 1, a partir de 64 KB, para o cliente que aceita gzip, como o
  navegador): os 10,7 MB do pedido "com tudo" vão em 2,2 MB, com cerca de 0,08 s para comprimir. Descomprimido, o corpo é
  o mesmo byte a byte; nada depende do corpo cru (a tela e os roteiros de navegador leem o JSON já descomprimido).
- **Conferência:** o script de medição (`backend/tests/bench_painel.py`, não é teste) compara o SHA-256 canônico de cada
  corpo com o da medição anterior: nos casos da tabela e em outras 76 respostas (estados, conjuntos, planilhas, erros e
  sequências que mudam uma análise por vez), as respostas são as do código anterior, salvo o campo novo `resumo`. Os
  testes de `backend/tests/test_painel_desempenho.py` conferem cada atalho com o caminho que ele substitui.

Medição local de 23/10/2026 com a base versionada, as duas versões no mesmo ambiente, em rodadas alternadas (antes: o
código de `9f0c595`; depois: o atual): mediana de 10 pedidos depois do primeiro (duas rodadas de 5), no servidor de
teste (`TestClient`, que aceita gzip como o navegador: o tempo inclui comprimir e descomprimir), sem o aquecimento da
base (`ADT_AQUECIMENTO=0`). O primeiro pedido é o primeiro do caso no processo, na ordem da tabela (os casos anteriores
já deixaram parte da memória da versão). Este ambiente é mais lento que o de 22/10/2026: o pedido "com tudo", no código
anterior, levou 1,98 s aqui e 1,58 s lá.

| Pedido | Antes: tempo (primeiro pedido) | Depois: tempo (primeiro pedido) | Resposta | Transferido |
|---|---|---|---|---|
| Contrato de 21/10: todos os municípios, variação e referência | 0,76 s (1,23 s) | 0,38 s (1,02 s) | 2,6 MB | 0,6 MB |
| Página única: todos os municípios, distribuição | 0,35 s (0,37 s) | 0,18 s (0,29 s) | 2,4 MB | 0,2 MB |
| Página única: 27 estados (E1) | 0,22 s (0,20 s) | 0,10 s (0,10 s) | < 0,1 MB | < 0,1 MB |
| Página única: 27 estados, tendência de 11 junhos e quartis | 0,25 s (0,30 s) | 0,12 s (0,13 s) | < 0,1 MB | < 0,1 MB |
| Página única: Amazonas (62), tendência de 11 junhos e condições | 0,25 s (0,38 s) | 0,09 s (0,18 s) | 0,1 MB | < 0,1 MB |
| Página única: todos, tendência de 11 junhos e condições | 1,03 s (1,87 s) | 0,53 s (1,99 s) | 9,4 MB | 1,9 MB |
| Página única: todos, tendência de 22 competências e condições | 1,18 s (3,35 s) | 0,72 s (2,86 s) | 13,4 MB | 3,0 MB |
| Página única: todos, com tudo (variação, tendência, quintis, faixas, faixas de distância, condições, ordenação e comparação) | 1,98 s (1,84 s) | 0,76 s (0,87 s) | 10,7 MB | 2,2 MB |
| Página única: todos, tendência de 11 junhos e condições, com sessão | 1,39 s (1,25 s) | 0,73 s (0,98 s) | 9,4 MB | 1,9 MB |
| Mapa: coordenadas de todos os municípios (rota nova) | — | 0,11 s (0,12 s) | 0,3 MB | < 0,1 MB |

Todos os pedidos repetidos ficaram dentro da meta. Ficaram acima dela:

- **O primeiro pedido com a tendência de todos os municípios** (2,0 s com 11 junhos; 2,9 s com 22 competências): é o
  cálculo frio do motor, uma vez por versão e janela — a preparação das linhas da janela (`data_contract.prepare`, 61
  mil ou 122 mil linhas), a classificação (`trend.classify_frame`) e o resumo das linhas lido pela chave de execução —,
  mais, no mesmo pedido, as condições (`combined_criteria.evaluate`) e as distâncias (`nearest_exact`) ainda não
  guardadas. Nenhuma delas mudou: são as funções das análises, e acelerá-las é mudar o motor comum, fora desta rodada. O
  primeiro pedido do processo também calcula o catálogo territorial e as coordenadas da competência (cerca de 0,3 s); o
  aquecimento na partida (U11) faz só a inspeção.
- **O tamanho da resposta com a tendência:** 9,4 MB a 13,4 MB, por causa das observações e velocidades de cada
  município, que continuam na resposta (o contrato não muda). Serializar leva 0,2 s a 0,3 s e comprimir, cerca de
  0,1 s; com 22 competências, o pedido repetido fica em 0,72 s, perto do limite.
- **A gravação na sessão** acrescenta cerca de 0,2 s com 9,4 MB: a sessão serializa o resultado inteiro para conferir
  a integridade (`conversation_session.record_panel`).
