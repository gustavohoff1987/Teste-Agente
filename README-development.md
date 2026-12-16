# Teste Agente — Portal Experimental

Experimento isolado de desenvolvimento para o **Agente Diagnóstico Territorial da Força de Trabalho na Saúde**.

- **Interface:** React + TypeScript + Tailwind numa **página única de análise** (desde 22/10/2026). Primeiro, o aceite de privacidade. No alto, o nome do agente e o banner "Transforme dados em diagnósticos territoriais."; abaixo dele, à esquerda, com os dados prontos, três ações: Nova sessão, Nova análise e Histórico. Antes dos dados, a área central mostra só o nome da plataforma, "Diagnóstico Territorial da Força de Trabalho na Saúde" (desde a segunda rodada de 24/10/2026; antes, "… em Saúde"), "Escolha seus dados para começar" e duas entradas, "Usar dados do Brasil" e "Enviar meus dados" (24/10/2026), as mesmas da conversa; "Enviar meus dados" abre sempre a mesma janela de envio, com o modelo de planilha (XLSX) para consultar ou baixar. Com dados em uso, a barra da fonte mostra o resumo e "Trocar", que traz as duas entradas de volta; a análise em uso continua até a nova fonte ficar pronta. Depois, a área de análise: uma linha de abas com a **Seleção de Territórios** (o conjunto analisado, compartilhado por todas as análises; desde 09/11/2026, pelo comando V22, uma árvore Brasil → região → estado → município, em linhas compactas e recolhidas, em que o botão com a seta abre e fecha (a seta para baixo com o nível fechado e para cima com ele aberto, desde 18/11/2026) e a caixa marca os municípios, com a marcação parcial à vista; "Só o estado", em cada estado, põe o estado na seleção como uma unidade (uma bolha, com a fonte estadual), e os municípios dele ficam esmaecidos e bloqueados; "Só os estados", nas regiões e no Brasil, faz isso com todos; à direita, "Territórios selecionados", com o mapa da seleção, a lista (os territórios individuais, os estados como unidade, como "Pará (estado)", e os conjuntos) e três ações: **Confirmar seleção** (vai à análise aberta), **Aplicar critérios de seleção** (onde procurar abre no país todo, o resultado entra no lugar da seleção, o padrão, ou junto com ela, e as competências aparecem na ordem da data) e **Agrupar territórios selecionados** (por escolha livre ou por proximidade, só com os selecionados; os não agrupados continuam individuais; um conjunto de estados soma as fontes estaduais); estados como unidade e municípios podem estar na mesma seleção, cada nível com os próprios grupos por posição, ordenação e legenda, sem mistura; a dica de um conjunto lista todos os integrantes, e a Análise Espacial conta "2 conjuntos e 4 territórios individuais" e foca uma base com a referência e a distância, esmaecendo as demais; o "Ver por" (de 06 a 09/11/2026) e os modos "Marcar na lista", "Por critérios" e "Agrupar territórios" (de 07 a 09/11/2026) saíram; os totais individualizados do Brasil, pela fonte nacional, e de cada estado inteiro, pela fonte estadual, continuam; o Juntar saiu das Ferramentas das análises em 06/11/2026, e a tabela dos Detalhes tem a busca; [Seleção de Territórios](Docs/PAINEL_INTEGRADO_INTERFACE.md#seleção-do-comando-v22-09112026)) e as quatro análises (**Análise de Distribuição**, **Análise Espacial**, **Análise de Tendência** e **Análise de Rotatividade**, botões só com o nome), cada uma com "Entenda esta análise" (recolhido por padrão desde 25/10/2026) e os ajustes dela; no alto da área, fixos e lado a lado, **Desfazer** (a seta curva do desfazer; um desfazer sequencial de toda a interação, como o Ctrl+Z; até 25/10/2026, "Voltar", com a seta ←) e **Limpar seleção** (tira os territórios sem apagar os dados); logo abaixo, desde 06/11/2026, a **trilha** do lugar em uso ("Brasil › Pará › MARABA (PA)"), igual em todas as abas, em que cada parte leva àquele nível, e, no alto de cada aba de análise, a **faixa do lugar**, com os números prontos do motor (no todo, 502.495 médicos, 212,6 milhões de habitantes, 2,36 por 1.000 e a variação da densidade desde jun/2021; num estado, os dele, com o Brasil como referência: "Pará 1,19 · Brasil 2,36"); tocar num estado desce até ele, e tocar num município abre o cartão dele, com as barras do município, do estado e do Brasil; uma seleção só vale para todas as abas e para a conversa (a base da Análise Espacial é sempre a seleção em uso, e a janela Escolha dos territórios escolhe a referência), e um resultado de outra seleção fica esmaecido, com "Esta análise ainda é de {lugar}" e "Atualizar"; uma pergunta não é comando ("Quantos médicos tem em Marabá?" recebe os números do motor e o destaque do lugar, sem mudar a tela, com "Abrir" ou, fora da análise em uso, "Ir para", e "Adicionar à seleção"), e a conversa só diz "Abri" com o lugar conferido na tela; no celular, com os estados como unidade, a Distribuição abre na lista ordenada pelo motor (uma linha por estado, com o ponto na escala, o valor e a linha do Brasil), com o controle "Lista | Bolhas", e nas bolhas dos estados os nomes ficam só nos 3 maiores e nos 3 menores (e nos marcados e no tocado); o gráfico de bolhas, as funções e os Detalhes ([área de análise](Docs/PAINEL_INTEGRADO_INTERFACE.md#navegação-por-níveis-a-trilha-a-faixa-do-lugar-e-o-cartão)). Os dados carregados abrem sem territórios escolhidos: a área abre a Seleção e espera a escolha. A conversa fica numa caixa flutuante com o rosto do agente, sempre na página, e muda o gráfico ("mostre o Pará", "compare Manaus e Tefé"); desde 05/11/2026, a resposta que diz o que foi feito só aparece depois de a área confirmar o pedido, com o cálculo do motor ([confirmação de execução](Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md#confirmação-de-execução-05112026)); desde 28/10/2026, o pedido de proximidade com uma condição ("o de menor densidade e o mais próximo dele com densidade de no mínimo 1,5 por mil habitantes") vira a Escolha dos territórios da Análise Espacial, e a conversa lê a referência mais próxima calculada pelo motor ([diálogo governado](Docs/DIALOGO_GOVERNADO.md#proximidade-pela-conversa-28102026)). O desenho tem duas vistas da mesma análise, o gráfico e o mapa (Gráfico | Mapa | Lado a lado; [mapa](Docs/MAPA_DA_PAGINA_UNICA.md)), com a frase-resumo do motor abaixo do título; sem cor própria da análise, o mapa pinta os 5 grupos iguais (quintis) do motor e abre com contexto em volta dos pontos. A página segue o esquema de cor do aparelho (modo escuro, sem botão), e a impressão é sempre clara ([modo escuro](Docs/PAINEL_INTEGRADO_INTERFACE.md#modo-escuro)). A letra é a Inter, embutida no próprio app (nenhuma requisição externa), numa escala de pixels inteiros que não deixa texto abaixo de 12 px, salvo rótulos em caixa alta e números de eixo (11,5 px); a marca diz "da Força de Trabalho na Saúde" em 14 px, no turquesa da identidade ([tipografia](Docs/PAINEL_INTEGRADO_INTERFACE.md#tipografia), 28/10/2026). Não há catálogo de análises, preparação nem tela de resultados: as telas clássicas saíram do produto em 22/10/2026, e o motor (`/api/analyze` e as capacidades) continua. Veja [Interface conversacional integrada](Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md).
- **Histórico:** "Nova análise" guarda a análise em exibição no Histórico e recomeça com os mesmos dados, sem territórios escolhidos; o Histórico reabre a análise guardada como estava, sem recalcular. A investigação progressiva com diagnósticos compostos saiu em 22/10/2026 (histórico em [investigação territorial progressiva](Docs/ANALISE_EXPLORATORIA_INTEGRADA.md)).
- **Motor:** Python + FastAPI; as dez capacidades do contrato conversacional, a referência geográfica mais próxima (Bloco 2, Etapa 1) e os critérios combinados com réguas, rankings e recortes (Bloco 2, Etapa 2) são determinísticos.
- **Conversa opcional:** integração experimental com Gemini para propor interpretações de solicitações. A API de LLM não recebe a base, não executa análises nem confirma parâmetros automaticamente.
- **Documento de referência:** IMPLEMENTATION_SPEC.md v1.2.4, **apenas para os contratos metodológicos e semânticos**. A interface e a arquitetura física são novas, independentes das diretrizes de UX daquele projeto.
- **Gemini não é requisito para o funcionamento analítico.** Sem chave, as orientações locais sobre capacidades, importação, privacidade e conceitos continuam disponíveis; a interpretação aberta pelo Gemini requer configuração. Todas as capacidades analíticas continuam operacionais. Esta integração é apenas a primeira iteração e **não representa conformidade integral com a governança de LLM da SPEC**.

## Executar localmente

Requer Python 3.11+ e Node.js 20+.

Terminal 1:
```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Terminal 2:
```bash
cd frontend
npm install
npm run dev
```

Abrir `http://localhost:5173`. O Vite encaminha `/api` ao FastAPI local.
Documentação da API: `http://localhost:8000/docs`. Desde 01/11/2026, `ADT_DOCUMENTACAO_DA_API=0` desliga `/docs`, `/redoc` e
`/openapi.json`; a imagem do contêiner de produção já vem assim ([hospedagem](#hospedagem-cloud-run-e-github-pages)).

## Duas formas de carregar dados

**Dados do Brasil** verifica e disponibiliza as três fontes conjuntamente em
uma sessão lógica: `Dados_Brasil.xlsx` (nacional), `Dados_Estados_Brasil.csv` (estadual: médicos
únicos por UF, desde 19/10/2026) e `Dados_Municipios_Brasil.csv` (municipal). O usuário não precisa
escolher os arquivos separadamente, e os registros das fontes não são concatenados. A base é examinada
uma vez, no recorte municipal, com o bloco dos níveis (Brasil, estados e regras de cada análise); uma nova
análise não recarrega a base. Na página única, o gráfico começa pelos 27 estados, e um clique num estado
abre os municípios dele; nunca os 5.570 municípios de início ([área de análise](Docs/PAINEL_INTEGRADO_INTERFACE.md)).
A API de análise (`/api/analyze`) continua aceitando a seleção de níveis em `options.abrangencia` (Brasil,
estados e municípios): sem seleção vale o padrão de cada análise (o Brasil em quantitativos, evolução
temporal e relatórios; todos os municípios nas demais), mistura de estados e municípios em distribuição,
ranking e agregação, ou territórios de menos, volta como escolha pendente, com o motivo, e o backend
resolve a rota e confere o pedido; nada é calculado na tela. A caixa **Abrangência territorial** das telas
clássicas, que montava essa seleção numa lista vertical, saiu em 22/10/2026.

As fontes mantêm suas granularidades: não há junção de linhas nem soma automática de pessoas
entre municípios, e o total do Brasil nunca é a soma municipal. **Brasil, estados e municípios**
(19/10/2026) são níveis da base oficial na API (`options.abrangencia`), sempre em blocos separados e
nunca somados entre si: o Brasil é a contagem nacional, com densidade pela população municipal de
junho do mesmo ano (regra governada BR-POP-JUNHO-1: 2,3638 por 1.000 habitantes em junho de 2024; em
2015, falta o 430607 em junho e a população soma os 5.569 municípios com registro, com limitação); o
estado é a contagem de médicos únicos da fonte estadual (regra UF-CONTAGEM-ESTADUAL-1: quem atua em
mais de um município do estado conta uma vez; nunca a soma dos municípios), com densidade pela
população da própria competência, a soma dos seus municípios pelo prefixo do código IBGE (regra
UF-POP-MUNICIPIOS-1: São Paulo, junho de 2024, 148.909 ÷ 45.973.194 × 1.000 = 3,2390); sem algum
município do estado na competência, a população não é estimada e a densidade do estado fica não
avaliável (DENOMINADOR_AUSENTE), com a contagem preservada. Quem atua em mais de um estado conta em
cada um: a soma dos estados (539.090 em junho de 2024) não é o total do Brasil (502.495), e a
agregação de estados é sempre a soma dos componentes, com possível dupla contagem. A conversa marca
estados ("Quantos médicos havia em Minas Gerais em junho de 2024?", "estados da Região Norte") e
pergunta quando o nome também é de município ("São Paulo"). Nas
densidades da base oficial, o resultado de `/api/analyze` traz a taxa nacional como referência de contexto
(`metadata.referencia_nacional`, com a série nacional em `metadata.referencia_nacional.serie`), que não
classifica nem colore os municípios. A marca dessa referência na legenda do mapa, nas barras e no cabeçalho
do resultado saiu com as telas clássicas em 22/10/2026. Detalhes:
[abrangência territorial](Docs/ABRANGENCIA_TERRITORIAL.md). Na agregação
municipal da base oficial, o total é a soma dos componentes, sempre rotulada como possível
dupla contagem; em bases importadas, a soma dos componentes também é a premissa padrão da
agregação, com nota e a limitação SOMA_COM_POSSIVEL_DUPLA_CONTAGEM, e o usuário pode escolher
outro total (pessoas distintas pelo identificador, quando houver).

A plataforma reconhece automaticamente as associações e significados da base Brasil
quando a fonte é a base oficial íntegra (estrutura esperada e categoria única MEDICINA) do
perfil governado (`backend/brazil_catalog_profile.py`). O perfil vale **campo a campo**: cada
papel cuja coluna ainda é a canônica fica reconhecido pelo perfil, e mudar uma coluna tira só
aquele papel (as premissas que dependem dele passam à camada genérica). A unidade de contagem do
catálogo é pessoas por território/período, só com a contagem do perfil; isso **não** implica
identidade única entre municípios ou meses. Nenhum perfil é aplicado ao upload do usuário, a
estruturas desconhecidas ou a categorias inesperadas.

**Sem confirmações de colunas e campos** (decisão do responsável pelo produto, 19/10/2026), em
nenhuma análise e em nenhuma base. O usuário só **escolhe** colunas e parâmetros. Um papel fica
estabelecido por regra conclusiva (alias governado; período AAAAMM composto e validado; latitude e
longitude com nome do vocabulário e valores num formato decimal único), pelo perfil oficial ou pela
escolha no seletor do painel "Colunas" (planilhas enviadas). Sugestões não conclusivas (código territorial,
UF, região, padrão de contagem, categoria sugerida pelo cabeçalho) deixam o seletor vazio, com a sugestão
no topo marcada "(sugerida)"; escolher a coluna a estabelece, e uma sugestão nunca é usada sem escolha. Na
API, o objeto de análise é o texto informado e o período único é uma opção de período (a página única pede o
objeto só quando a planilha não tem coluna de categoria, e não oferece o período único); o separador decimal das coordenadas é verificado nos dados (só vira escolha quando
o formato é misto); o referencial continua um parâmetro. As antigas declarações viram **premissas** aplicadas pelo backend
(`backend/analysis_premises.py`), com origem (`PERFIL_GOVERNADO`, `VERIFICADA_NOS_DADOS`,
`PREMISSA_DA_ANALISE`, `DECLARADA_PELO_USUARIO`), nota em "Método e limitações" e limitação
quando cabível; um valor `false` explícito na API continua recusando a premissa. Na rotatividade,
unidade sem registro em um dos períodos fica não avaliável (SEM_REGISTRO_OBSERVADO). O contrato da
API mantém `confirmed_roles` (papéis escolhidos), `needs_confirmation` (escolha pendente) e
`confirmed`; cada requisito traz `kind` (`escolha` ou `dados`) e `step`. Valor fora da faixa não
impede o reconhecimento da coluna de coordenada. Na análise espacial, coordenada ausente, não
numérica ou fora dos intervalos deixa só aquele território não avaliável (RQ-DAD-25: linha com
"Distância (km)" vazia e "Condição" "Não avaliável: coordenada inválida" ou "… ausente"); um território de referência sem coordenada válida é recusado com "O território de referência
não tem coordenada válida na competência escolhida. Escolha outro território de referência.", e
coordenadas válidas diferentes para o mesmo território pedem "Escolha uma competência no período da
análise.". Na base oficial, a análise espacial pede uma competência.

**Premissas internas da base oficial.** Com o perfil governado reconhecido, a interface não
pede ao usuário as confirmações de comparabilidade. O backend as resolve e registra a origem de
cada uma em "Método e limitações" e nas opções exportadas (`governed_premises`). Comparabilidade
temporal, comparabilidade entre municípios, populações municipais sem sobreposição e agregação
como soma dos componentes são regras do perfil, decididas pelo responsável pelo produto em
18/10/2026. A identidade territorial ao longo do tempo só vale depois de verificada nos dados:
cada código IBGE mantém o mesmo nome em todas as competências. Sem essa evidência, a premissa não é
aplicada e a análise temporal fica impedida com o motivo. Nas análises de distância da versão governada (análise espacial, referência
mais próxima e critérios com distância), também são internos o referencial SIRGAS 2000, regra do
perfil porque a fonte não declara o referencial, e a vírgula como separador decimal das
coordenadas, verificada nos dados. Em bases importadas e nos papéis que saíram do perfil, as mesmas
condições são premissas da análise (`analysis_premises`), com nota, sem caixas de declaração.
Detalhes em [validação da base Brasil](Docs/DADOS_BRASIL_VALIDACAO.md#premissas-internas-da-base-oficial).

Na abertura, a caixa da conversa pergunta o que a pessoa quer analisar e se prefere começar com os
dados do Brasil ou enviar os seus, com os dois botões; a escolha também vale por mensagem ("usar dados
do Brasil", "enviar meus dados"). A pergunta sobre o conteúdo dos dados brasileiros consulta
`/api/brazil/description`, que verifica as fontes e devolve apenas informações agregadas sobre período,
categorias e recortes, sem enviar registros ao Gemini. Pedidos explícitos sobre estados e municípios
mudam o gráfico ("mostre o Amazonas", "compare Manaus e Tefé"), sem solicitar detalhes sobre os
arquivos internos.

Períodos são apresentados em português (por exemplo, junho de 2024).
Quantitativos e relatórios podem mostrar vários períodos **separadamente**; análises
temporais podem restringir a seleção a múltiplos períodos. A agregação territorial
continua restrita a uma competência, para não tratar pessoas observadas em meses
diferentes como pessoas únicas. Fora do perfil governado, as premissas metodológicas são aplicadas
pelo backend e registradas no resultado; nenhuma confirmação é pedida.

**Enviar meus dados** aceita CSV, XLS e XLSX de qualquer país, até 15 MB (15.000.000 bytes; até 01/11/2026, 30 MB), com a
escolha da aba quando o arquivo tem mais de uma. O limite é conferido na tela, antes do envio ("Arquivo acima de 15 MB, o limite
desta versão; a planilha não foi processada."), e pelo backend, independentemente da tela ("Arquivo acima do limite de 15 MB;
nenhum dado foi analisado.", HTTP 413). O backend também recusa, antes de ler, o XLSX cujo conteúdo descompactado cresce de
forma desproporcional ao arquivo (mais de 100 vezes, com um piso de 10 MB, ou mais de 150 MB) e o CSV com mais de 6 milhões
de células, com o motivo e o texto da TPL-13; a planilha malformada continua recebendo "Não foi possível interpretar este
arquivo Excel…". A planilha é lida com a estrutura da base do Brasil: unidade territorial (município,
distrito, condado…), código, grupo territorial (estado, província…), período, categoria, quantidade, população,
latitude e longitude, e o identificador individual para a rotatividade. O painel curto **"Colunas"**, no alto da
página, mostra o que foi reconhecido e pede só as escolhas que faltam:
- as colunas ambíguas, com a sugestão no topo, marcada "(sugerida)", nunca usada sem escolha;
- o que a quantidade conta (pessoas, vínculos, postos ou outra unidade, descrita);
- sem coluna de categoria, quem são os trabalhadores contados (por exemplo, médicos), que vira o objeto da análise;
- os nomes da unidade e do grupo, no singular e no plural, sugeridos pelo nome da coluna ("distrito" e
  "distritos", "província" e "províncias"). Eles valem nos textos da página, das exportações e da conversa, com a
  concordância do gênero (comuna é feminino: "Todas que atendem", "cada uma ligada à sua referência", "As demais"): com
  uma planilha, os textos não chamam as unidades e os grupos de "município", "estado" ou "UF", nem a planilha de "Brasil",
  e o lugar de uma planilha inteira é o nome do todo dado no painel Colunas (com o artigo: "da Solária", "de Portugal") ou,
  sem ele, "Toda a base" (desde 07/11/2026; antes, "Toda a planilha"); o gênero da unidade e do grupo também é escolhido no
  painel. Ficam, de propósito, a escolha "Usar dados do Brasil", os
  exemplos do painel "Colunas", as chaves do contrato da API no JSON dos parâmetros e os "três estados" da avaliação das
  condições, que não são territórios. No CSV, a coluna do grupo leva o nome dele (por exemplo, "Condado") onde a base do
  Brasil tem "UF"; com o mesmo nome da unidade (o modelo sugere "território" para as duas), "Território (grupo)". Desde
  28/10/2026, o roteiro de navegador `ui_planilha_ficticia.py` confere isso com uma planilha fictícia feita do modelo
  (comunas e condados inventados, sem nenhum nome do Brasil);
- com latitude e longitude, o referencial em que as coordenadas foram coletadas: SIRGAS 2000 ou WGS 84 (este desde
  22/10/2026, pelo Adendo REF-20261022 da SPEC), e o sistema não converte um no outro: a distância é calculada no
  elipsoide do referencial informado (GRS80 ou WGS 84); com outro, ou sem saber qual é, a análise espacial fica
  indisponível, com o motivo, e nada é presumido. A base do Brasil continua em SIRGAS 2000.

O painel mostra também cada análise que a planilha permite ou não, com o motivo (sem as coordenadas não há
análise espacial; sem o identificador individual não há rotatividade). As duas fontes usam o mesmo motor, as mesmas
exportações e a mesma verificação contextual do agente. Nenhum registro é enviado ao provedor de IA. Detalhes em
[interface conversacional](Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md#fonte-de-dados).

### Teste de navegação conversacional

Com as dependências de `backend/requirements-ui.txt` instaladas e depois de `npm run build`
em `frontend/`, execute na raiz:

```bash
python backend/tests/run_ui_checks.py --suite conversa
```

O executor sobe o servidor local com o catálogo sintético do Bloco 1, roda o roteiro
`ui_conversa_grafico.py` e encerra o servidor. O teste bloqueia requisições externas e verifica as
respostas locais, a escolha da fonte pela conversa, os pedidos que mudam o gráfico com o contexto do
gráfico, os esclarecimentos pendentes e uma planilha enviada pela conversa, sem nada calculado pela
conversa. Também é executado no job `ui-conversational` do CI. As bases brasileiras reais não participam
desse teste: elas são verificadas pelos jobs `dados-reais` e `ui-block1` (suíte
`base-versionada`). Ver [Testes](#testes) e [Política dos dados do Brasil](#política-dos-dados-do-brasil).

### Origem da base Brasil (administração)

O backend lê diretamente os três arquivos versionados na raiz deste repositório,
`Dados_Brasil.xlsx`, `Dados_Estados_Brasil.csv` e `Dados_Municipios_Brasil.csv`, conferindo a cada
requisição o tamanho e o SHA-256 de cada um contra o manifesto governado `dados/brasil/manifesto.json`. Não há cópia
intermediária nem fallback: `.local/` não é lida. Arquivo alterado ou manifesto ausente,
desatualizado ou inválido tornam a base indisponível, com o motivo; o upload continua
funcionando. A API rejeita uma versão diferente daquela inspecionada pela interface.

```bash
python backend/brazil_data.py diagnostico          # origem física, versão e integridade
python backend/brazil_data.py manifesto            # identidade atual dos arquivos versionados
python backend/brazil_data.py manifesto --gravar   # só ao atualizar os arquivos, com revisão no Git
python backend/build_state_source.py <planilha.xlsx> [--gravar]  # fonte estadual a partir da planilha de médicos únicos
```

A fonte estadual vem da planilha de médicos únicos por estado entregue pelo responsável pelo produto
(aba "Estados", uma coluna por UF e uma linha por competência). `build_state_source.py` confere a
estrutura (título e subtítulo que declaram a contagem distinta dentro da UF, as 27 UFs, competências
AAAAMM únicas e contagens inteiras positivas) e grava os mesmos valores, sem somar nem estimar, no
formato das demais fontes; qualquer divergência recusa a conversão sem gravar.

Para responder mais rápido, o backend guarda por processo o quadro interpretado de cada versão verificada
e, sobre ele, os resultados que dependem só da versão: perfis das colunas, pré-exame, perfil da fonte e
catálogo territorial. A integridade continua conferida a cada requisição, antes de qualquer reaproveitamento.
Cada requisição recebe a sua cópia. Uma versão nova nunca reaproveita a anterior, e uploads nunca são guardados.
`ADT_BRASIL_CACHE_MAX_MB=0` desliga tudo isso. Ao iniciar, o servidor também faz a primeira inspeção da base e carrega a
biblioteca conversacional; desde 01/11/2026, esse aquecimento termina antes de a porta abrir (no Cloud Run, com cobrança por
requisição, só há CPU garantida na partida e durante as requisições), e a duração vai para o log do servidor. Até então, ele
corria em segundo plano, com a primeira requisição à base esperando o aquecimento em curso. `ADT_AQUECIMENTO=0` desliga o
aquecimento. Desde 19/11/2026 (PA-01), a imagem do contêiner leva prontos, para a base e o código dela, os resultados que o
aquecimento e o primeiro uso das ferramentas calculavam: os quadros das fontes, os resultados da versão, a base das séries, as
calibrações do Detector, as retroprojeções do Simulador e os quadros comparativos da data padrão (`backend/produtos_prontos.py`,
gerados num passo do `Dockerfile`, em `/app/prontos`, que o serviço só lê). O aquecimento os carrega antes da inspeção, só com a
mesma chave (a versão da base verificada pelo manifesto, a camada de coordenadas, o código e as bibliotecas) e com o SHA-256 do
arquivo conferido; sem eles, com outra chave ou com `ADT_BRASIL_CACHE_MAX_MB=0`, tudo é calculado como antes, com os mesmos
resultados. Nada é gravado em execução, e o log diz se os produtos foram usados. Medições e salvaguardas:
[otimização de latência](Docs/OTIMIZACAO_LATENCIA.md).

Uma instalação externa continua possível para outra infraestrutura: `ADT_BRASIL_DATA_DIR`
aponta para uma pasta preparada por `python backend/install_brazil_data.py --source .
--destination <pasta nova>` (o instalador copia apenas a versão governada e recusa sobrescrever).
Ela só é aceita com a versão governada ou com a versão fixada exatamente em
`ADT_BRASIL_DATA_VERSION`; versão divergente é recusada. Não coloque cópias no diretório público
do frontend. O diagnóstico técnico também está em
`GET /api/brazil/source` e na área “Diagnóstico técnico da fonte” da interface (sem conteúdo).

Para a operação online, a imagem do contêiner leva os arquivos versionados e o manifesto, com o mesmo contrato de versão,
integridade e granularidade ([hospedagem](#hospedagem-cloud-run-e-github-pages)). Os dados continuam fora dos arquivos
públicos do frontend. A preparação da implantação está pronta desde 01/11/2026 (Fase 1, em
[Docs/implantacao/](Docs/implantacao/RELATORIO_IMPLANTACAO.md)); o provisionamento e a publicação (Fase 2) dependem de
autorização do responsável, operação por operação, e não foram executados.

Campos `periodo_ano` e `periodo_mes` são preservados e compõem **Período (ano e mês)**
em memória, no formato AAAAMM (ano × 100 + mês), reconhecido por regra conclusiva: componentes
inválidos são rejeitados na importação. Se a base já tiver outra coluna de período reconhecida pelo
nome, a composição fica como sugestão. A transformação e a versão da base constam em **Método e
parâmetros**. Cabeçalhos antigos continuam suportados.

Limitações verificadas nas fontes de 10/10/2026: não há população ou coordenadas no
recorte nacional (a densidade do Brasil usa a população municipal de junho, por regra governada;
ver [abrangência territorial](Docs/ABRANGENCIA_TERRITORIAL.md)), nem identificadores individuais em
qualquer recorte. A fonte estadual também não tem população: a do estado é a soma dos seus municípios
na competência, incompleta em seis pares de estado e competência (RO, MG e SP em janeiro de 2015; RS em
junho de 2015 e janeiro de 2020; SC em janeiro de 2017), em que a densidade do estado não é avaliada.
No Distrito Federal, de janeiro de 2014 a junho de 2017, a contagem estadual supera a do seu único
município na fonte municipal; as duas fontes entram como estão, com nota no resultado. Há 132 linhas
municipais com coordenadas fora dos intervalos válidos na fonte original (seis municípios nos
22 períodos). Com a camada geográfica complementar oficial incorporada (ver os dez pontos
abaixo), as análises espaciais da base Brasil municipal usam, somente nesses 132 registros, o
ponto oficial da sede municipal: a análise espacial (distância a um território de referência) da
base completa em uma competência passou a ser executável, e a referência mais próxima e os
critérios avaliam os 5.570 municípios. Bases importadas não recebem o complemento; nelas, ponto
inválido continua não avaliável (`COORDENADA_INVALIDA`), só naquele território. Rotatividade não pode ser calculada
dessas contagens. Nenhum registro foi corrigido ou excluído nos arquivos.
Detalhes e cobertura: [validação da base Brasil](Docs/DADOS_BRASIL_VALIDACAO.md).

### Política dos dados do Brasil

Caracterização das bases, por decisão do responsável pelo produto em 02/11/2026:

> As bases de dados utilizadas pelo Agente Diagnóstico Territorial da Força de Trabalho na Saúde são constituídas por
> informações agregadas, de natureza pública, que não expõem dados pessoais ou sensíveis de cidadãos.

Situação vigente desde 02/11/2026:

1. **Versionamento.** `Dados_Brasil.xlsx` e `Dados_Municipios_Brasil.csv` estão versionados
   na raiz do repositório desde o commit `a202be1` (12/10/2026), e
   `Dados_Estados_Brasil.csv` desde 19/10/2026. SHA-256 dos arquivos versionados:
   `7caa74d7a49f2f7cd2adf87b1c0546f7755ec0291dcb0ffbfae7c387dceb91d3` (nacional),
   `7f64a828389d91228b30247787817701c8ffccdeee8b81234282c77926f936bc` (estadual) e
   `4a81a28b7c1d5c1d7f10201666e51776effbeb6308c53cb6fc9702f0e6a5502d` (municipal, desde 13/11/2026, quando a
   coluna de população passou a ser a série do Ministério da Saúde e 19 municípios tiveram o nome corrigido,
   a pedido do responsável pelo produto; de 25/10 a 13/11/2026, `d244906e6d09…`, com a correção da linha do
   251365 em junho de 2016; antes, `89c027c90a2d…`). A fonte da população, os valores conferidos e a lista dos
   nomes estão em [Docs/DADOS_BRASIL_VALIDACAO.md](Docs/DADOS_BRASIL_VALIDACAO.md).
2. **Originais preservados.** O aplicativo nunca altera esses arquivos. O instalador relê os
   bytes da origem depois da cópia, e os testes reais comparam o SHA-256 dos originais antes
   e depois de cada execução.
3. **Integridade obrigatória.** O backend usa os arquivos versionados somente quando
   tamanhos e SHA-256 correspondem ao manifesto governado `dados/brasil/manifesto.json`. Com
   arquivo alterado ou manifesto ausente, desatualizado ou inválido, a base Brasil fica
   indisponível e o upload continua funcionando.
4. **Sem cópias silenciosas.** `.local/` não é lida; uma instalação externa
   (`ADT_BRASIL_DATA_DIR`) só é usada quando configurada explicitamente e com a versão governada
   ou fixada em `ADT_BRASIL_DATA_VERSION`.
5. **Cópias fora do Git.** Instalações e cópias em `.local/` continuam ignoradas pelo Git (regra
   `.local/` do `.gitignore`).
6. **Fora do frontend público.** Arquivos e cópias não ficam em `frontend/` nem são servidos
   ao navegador, que recebe apenas resultados calculados pela API.
7. **Nenhum registro ao Gemini.** O provedor de IA nunca recebe arquivos, linhas, registros
   individuais, identificadores, nomes de campos, de arquivos ou de planilhas, nem credenciais.
   Desde 26/10/2026 (autorização D do responsável pelo produto; Adendo PAR-20261026 da SPEC), ele
   recebe a mensagem depois da triagem determinística (`backend/triagem.py`), a janela recente da
   conversa triada, estados técnicos enumerados e, para conversar sobre a tela, os resultados
   agregados efetivamente exibidos (territórios, indicadores, valores com as unidades, períodos,
   classes, notas e a frase-resumo do motor), montados pelo backend (`backend/contexto_conversa.py`).
   Nunca a base inteira.
8. **Repositório público.** O repositório `gustavohoff1987/Teste-Agente` é público. O GitHub Pages
   da interface e as proteções dos ambientes da implantação (revisor obrigatório e regras de
   etiqueta) dependem disso no plano gratuito do GitHub; os workflows protegidos param, sem
   chamadas nem envio, se ele não estiver público ([hospedagem](#hospedagem-cloud-run-e-github-pages)).
9. **Origem, natureza, cobertura e limitações.** Procedência: dados oficiais do Ministério da
   Saúde, com extração autorizada; os arquivos chegaram ao repositório no commit `a202be1`.
   Natureza: os arquivos versionados e os resultados servidos pelo backend são agregados por
   território e competência, sem registros individuais nem identificadores; a redistribuição
   desses agregados está permitida. Cobertura: 22 competências (janeiro
   e junho de 2014 a 2024), 22 linhas nacionais, 594 estaduais (27 UFs × 22 competências) e
   122.534 municipais, 5.570 municípios por código IBGE, categoria MEDICINA, quantidade e população
   estimada sem ausências. Correção registrada: em 25/10/2026, a pedido do responsável, a linha do
   251365 (SANTAREM, PB) em junho de 2016 deixou a região, a UF, a coordenada e a população de
   Santarém (PA) pelas da PB, com a estimativa do IBGE de 2016 (2.685 habitantes). A fonte estadual
   foi gravada por `build_state_source.py` a partir da
   planilha `medicos_unicos_municipios_estados_201401_202406.xlsx` (SHA-256 `51aa58879efc…`),
   entregue pelo responsável pelo produto em 19/10/2026, que não fica versionada. Limitações:
   sem população e coordenadas no recorte nacional; sem identificadores individuais; seis
   municípios com coordenadas fora do intervalo em todas as competências da fonte original
   (substituídas nas análises espaciais pela camada complementar oficial); oito municípios com
   coordenadas válidas que mudam entre competências; coordenadas com vírgula decimal e sem
   referencial geodésico declarado na fonte; nomes homônimos exigem o código. Evidências:
   [validação da base Brasil](Docs/DADOS_BRASIL_VALIDACAO.md),
   [proposta de acesso aos dados reais](Docs/OTIMIZACAO_LATENCIA.md#11-proposta-separada-acesso-seguro-aos-dados-reais-no-claude-code-web)
   e [Bloco 2, Etapa 1](Docs/BLOCO2_ETAPA1_REFERENCIAS_PROXIMIDADE.md).

### Origem, integridade e coordenadas — dez pontos (Bloco 2, Etapa 2)

1. **Onde estão versionados.** `Dados_Brasil.xlsx` e `Dados_Municipios_Brasil.csv`, na raiz do
   repositório, com `Dados_Estados_Brasil.csv` desde 19/10/2026; identidade em
   `dados/brasil/manifesto.json` (versão `faa54169c5b6…`, desde a troca da população de 13/11/2026; antes,
   `c4d82eeee4e4…`, da correção de 25/10/2026, `68944004901c…` e, antes da fonte estadual, `819cf4628bff…`).
2. **Caminho usado pelo backend.** Os próprios arquivos da raiz do repositório; uma pasta
   externa apenas com `ADT_BRASIL_DATA_DIR` explícito e versão governada ou fixada.
3. **Prova de integridade.** Tamanho e SHA-256 de cada arquivo conferidos a cada requisição
   contra o manifesto governado; a versão inspecionada precisa coincidir com a analisada.
4. **Cópias antigas.** Não são lidas: `.local/` é ignorada pelo carregador e o teste com uma
   cópia antiga divergente comprova; o instalador só copia a versão governada.
5. **Camada complementar de coordenadas.** Arquivo versionado
   `dados/brasil/complemento_coordenadas.json` (versão 1, SHA-256 `1929129964a0…`; até 13/11/2026,
   `4fac87444778…`; até 25/10/2026, `5db726905a91…`), validado a cada leitura e aplicado só ao ler coordenadas
   da base Brasil municipal, na versão da fonte a que se refere (`Dados_Municipios_Brasil.csv`, SHA-256
   `4a81a28b7c1d…`; até 13/11/2026, `d244906e6d09…`; até 25/10/2026, `89c027c90a2d…`; sempre com os mesmos
   seis pontos), apenas onde o ponto original
   é inválido; os arquivos originais e as bases importadas não são alterados. Desde 15/11/2026 (decisão do responsável na
   revisão final do comando V23), o Detector de Sinais e o Simulador de Cenários leem as coordenadas da mesma forma (antes,
   liam a fonte sem a camada, e os seis municípios ficavam sem ponto nas duas ferramentas).
6. **Municípios e competências.** Ananás/TO (170100), Pescaria Brava/SC (421265), Balneário
   Rincão/SC (422000), Jaraguari/MS (500490), Campestre da Serra/RS (430367) e Águas de
   Lindóia/SP (350050), nas 22 competências de janeiro e junho de 2014 a 2024 (132 registros).
7. **Fonte geográfica oficial — incorporada.** IBGE, Censo Demográfico 2022 — Localidades do
   Brasil: `BR_localidades_2022.gpkg` (SHA-256 `d057a1638b16…`; pacote
   `Localidades_Brasil_gpkg.zip`, SHA-256 `1d96d5f0b379…`; `gpkg_contents.last_change`
   2025-11-14T05:05:46.920Z), geometria pontual da sede municipal (`CT_LOCALIDADE` = Cidade,
   `SCT_LOCALIDADE` = Sede Municipal), SIRGAS 2000 (EPSG:4674 em `gpkg_spatial_ref_sys`),
   exatamente um registro de sede por município. As coordenadas foram extraídas e verificadas
   pelo usuário no exemplar do GeoPackage que ele forneceu; **não houve autenticação
   independente do arquivo junto ao servidor do IBGE** (o acesso a `*.ibge.gov.br` é bloqueado
   neste ambiente).
8. **Premissa humana.** Uma coordenada fixa por município nas 22 competências
   (`COORDENADA_FIXA_2014_2024`), decisão metodológica do usuário, sem comprovação independente
   de estabilidade histórica e sem extensão a outros municípios.
9. **Rastreio de versões e proveniência.** Versão da base pelo manifesto; identificador, versão,
   SHA-256 e proveniência oficial da camada (produto, arquivo e SHA-256 do GeoPackage, referencial,
   ponto e declaração de verificação) nos metadados (`complemento_geografico`) e na chave de
   execução das análises espaciais (não nas demais); municípios, linhas e coordenadas
   complementadas nos metadados e na coluna “Coordenada complementada (camada oficial)”;
   resultado espacial de outra versão da camada não é retomado em silêncio e preparação antiga é
   recusada. Para outra versão da fonte municipal, a camada é registrada como `incompativel` e não
   é aplicada.
10. **Limitações geográficas que permanecem.** A coordenada dos seis municípios é a mesma nas 22
    competências por premissa do usuário, não por comprovação de estabilidade histórica; bases
    importadas não recebem o complemento; oito municípios têm coordenadas válidas que mudam entre
    competências (cada competência usa a sua); a fonte original não declara referencial (na
    versão governada, SIRGAS 2000 é premissa interna do perfil, decidida pelo responsável pelo
    produto; a camada oficial é SIRGAS 2000); a distância é geodésica direta,
    sem trajeto, tempo ou acesso.

## Conversação com Gemini — iteração 2 contextual (opcional)

A página única (22/10/2026) tem, no alto, o nome do agente, a navegação (Nova sessão, Nova análise e Histórico) e a fonte dos dados; abaixo, a área de análise. A conversa fica numa caixa flutuante com o rosto do agente, sempre na página: arrasta-se com o mouse ou o teclado, guarda a posição e se minimiza; no celular, fica ancorada embaixo. Desde 04/11/2026, ela cabe inteira na janela em qualquer altura, com o campo de envio sempre à vista e a rolagem por dentro. Desde 26/10/2026, a caixa mostra a conversa inteira, em ordem: as mensagens da pessoa, exatamente como ela escreveu, à direita, e as respostas do agente, à esquerda, com rolagem própria e o campo de mensagem sempre à vista ([interface conversacional](Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md#histórico-da-conversa)). A conversa age sobre o gráfico: o campo `painel` da resposta do intérprete vira um pedido para a área de análise, que pede os números ao motor. Não há "Início", "Resultados", preparação nem escolha entre análise independente e composição.

“Histórico” reabre as análises da sessão como estavam, sem recalcular. “Nova análise” guarda a análise em exibição no Histórico e volta ao começo do gráfico com os mesmos dados. “Nova sessão” sempre pede confirmação, oferece o CSV (valores do motor, em precisão integral) e a impressão da análise em exibição e lembra que outra análise precisa ser reaberta pelo Histórico para ser exportada. Confirmar encerra a sessão no servidor e recarrega a interface, descartando arquivos, referências, conversa e análises em memória. Se o encerramento falhar, a tela mantém o conteúdo e informa o erro. Antes de importar arquivos ou enviar mensagens, o usuário confirma a declaração de privacidade. O pop-up de início traz só essa declaração ("Declaro que não compartilharei dados pessoais ou sensíveis, seja por meio dos arquivos enviados ou das mensagens inseridas no chat.") e o botão "Li e concordo"; depois de uma sessão encerrada, o aviso de descarte aparece acima dela. O prazo da sessão não é exibido. O aceite vale para a sessão da aba; após o encerramento, o aceite é solicitado novamente. Se o navegador bloquear o armazenamento de sessão, o aceite permanece em memória até recarregar a página.

**Com base carregada:** pedidos reconhecidos pela gramática local seguem para `POST /api/exploration/interpret`; os demais seguem para `POST /api/llm/interpret-context`. Os dois levam em `options` o contexto do gráfico em exibição: os territórios na tela (`territory_ids`), a família, o indicador e a competência; esses valores ficam no backend local. Orientações de catálogo são atendidas localmente, inclusive durante uma pergunta pendente sobre municípios. No modo de importação, o arquivo é reenviado **somente ao backend Python local**; no modo Brasil, o navegador envia apenas a referência ao catálogo, recorte e versão. O backend revalida a estrutura, os mapeamentos, as escolhas, as premissas e a matriz de aplicabilidade. O Gemini recebe a mensagem depois da triagem, um resumo controlado de estados técnicos (papéis reconhecidos/escolhidos e disponibilidade das capacidades) e, com a janela da conversa (`turnos`) ou na página única, o cartão do contexto: a tela, o resultado agregado em exibição, a conversa recente e as funcionalidades da página. Nomes de campos, nomes de arquivo e linhas da base não são enviados; territórios, categorias e períodos que a pessoa escreveu ficam na mensagem, porque a interpretação precisa deles (RQ-DAD-20 e RQ-DAD-39).

O Python também confronta deterministamente os períodos e categorias explicitamente propostos com os valores da base. Isso **não cria equivalências semânticas**: correspondência é literal após normalização básica de caixa e acentos, e o mês por extenso com ano e o ano sozinho viram as competências AAAAMM da base, como na gramática local ("junho de 2024" é 202406; um ano com várias competências fica em escolha, sem a pergunta de período inexistente); o nível territorial solicitado é o da abrangência territorial (base oficial) ou da coluna territorial escolhida (base importada), registrado como "Definido na abrangência territorial", sem pedido de confirmação. Uma interpretação não calcula nada: vira um pedido ao gráfico, e os números vêm do motor. Trocar a fonte invalida interpretações e pendências daquela fonte; a conversa e as análises do Histórico permanecem na memória da aba (as de outra fonte ficam listadas e reabrem com a fonte delas). Alterações de parâmetros e recorte invalidam respostas ainda em trânsito e exigem nova revalidação no backend.

**Sem base carregada:** o comportamento de primeira iteração continua disponível em `POST /api/llm/interpret`, mas a proposta é explicitamente preliminar e não verifica a existência dos valores sugeridos.

**Na página única de análise (desde 22/10/2026):** a conversa mexe no gráfico de bolhas. Quando o pedido toca o gráfico ("mostre o Pará", "use Belém como referência", "os 5 municípios com maior densidade", "compare Manaus e Tefé", "tendência anual", "volte aos estados"), as três rotas devolvem o campo `painel`: o comando com família, indicador, nível, municípios, competência, janela, referência, função, seleção, ordenação, condições e grupos. A conversa só interpreta; os números vêm do motor quando a tela aplica o comando. O estado do gráfico chega em `options`, e o pedido seguinte parte dele. Ambiguidades viram alternativas em botões, sem mudar o gráfico. Nas planilhas de outros países, as respostas usam os nomes das unidades e do grupo (distrito, província). Nenhum arquivo, registro ou nome de campo vai ao provedor; vão os resultados agregados em exibição. Formato e frases na seção "Conversa no gráfico" de [Docs/CONVERSACAO_INCREMENTO_FN.md](Docs/CONVERSACAO_INCREMENTO_FN.md).

**Confirmação de execução (05/11/2026).** A resposta que diz o que foi feito ("Mostrei", "Ordenei", "Troquei", "Abri",
"Reabri") só aparece depois de a área de análise confirmar que o pedido está na tela, com o cálculo do motor. Interpretar ou
emitir o comando não é execução: cada pedido da conversa tem um id e um desfecho, que a área informa quando de fato o mostra
(`concluido`) ou não consegue:
- `parcial`: parte do pedido foi recusada pela área ("O pedido foi feito só em parte. Não foi possível: … Na área de análise
  está agora: …");
- `pendente`: falta algo para o cálculo; sem territórios, "O pedido não foi concluído: ainda não há territórios escolhidos, e
  nada foi calculado. Escolha os territórios na Seleção de Territórios ou me diga quais quer ver…";
- `recusado`: nada pôde ser aplicado ("… Nada mudou na área de análise.");
- `falhou`: o motor não respondeu com o resultado ("O pedido não foi concluído: <motivo>. O gráfico não foi atualizado.");
- `substituido` e `interrompido`: outra mudança tomou o lugar dele, ou a área recomeçou antes do fim.

Enquanto a área calcula, a caixa mostra "Aplicando o pedido na área de análise…". Depois de 20 s sem desfecho, a resposta diz
que o pedido ainda não terminou, sem dizer que foi feito; o desfecho, quando chega, entra numa mensagem nova ("Pronto, o pedido
anterior foi concluído. …"). A associação entre o comando e o que foi aplicado é verificável: a mensagem do agente leva o pedido,
a situação e o resultado do motor (`data-pedido`, `data-execucao` e `data-resultado`, o id do resultado guardado na sessão), e a
área, o último desfecho e o resultado em exibição (`data-pedido-da-conversa`, `data-desfecho` e `data-resultado`). Valem também
a vista ("ver no mapa", com os pontos do mapa recebidos), "Entenda esta análise" aberto pela conversa e "volte ao resultado
anterior" (a reabertura confirmada pela área). A continuação de uma resposta ("assim que o gráfico estiver pronto, comparo …")
só segue com o pedido concluído. A conversa só lê o desfecho da área: nada é calculado nela, e o LLM não informa estados de
execução (a conferência de fidelidade já recusava ações ditas pelo modelo sem comando). Os controles da área, o Desfazer, o
Histórico e a memória da conversa continuam como antes; desde 05/11/2026, o painel Ordenar aberto mostra também a ordenação
que a conversa aplicou. Detalhes em [interface conversacional](Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md#confirmação-de-execução-05112026).

A conversa **não envia os arquivos CSV/Excel, seus campos ou registros ao Gemini**. Desde 26/10/2026, as mensagens passam pela triagem determinística das quatro classes de RQ-DAD-20 (`backend/triagem.py`): identificadores (CPF, e-mail, telefone, sequências longas de dígitos, valores de colunas sem papel autorizado) e nomes sem evidência viram marcadores numerados por tipo ([CPF_1], [ENTIDADE_PROTEGIDA_1]…); nomes de campo e de arquivo viram [CAMPO_n] e [ARQUIVO_n]; a negação, os verbos, os operadores, os períodos, as comparações e os territórios da base ficam ("Não era isso que eu queria.", "Município.", "Caiu em 2023?" chegam inteiros). A mensagem na tela nunca muda. Isso ainda **não implementa a triagem integral** de estados e autorizações da SPEC v1.2.4. Não utilize dados pessoais ou sensíveis na conversa.

O LLM classifica também intenções conversacionais e perguntas sobre o agente. Saudações e agradecimentos têm texto fixo, sem consumo de franquia; ajuda, importação, privacidade, limites e explicação de densidade têm o texto do catálogo local, que, com o Gemini disponível, é a referência e a reserva da resposta que ele redige (abaixo). Perguntas como “O que é possível fazer nessa página?” recebem a orientação correspondente, sem substituir a resposta pela apresentação inicial. A fonte atual aparece no alto da página, num resumo de uma linha, com "Trocar".

Para pedidos analíticos, o contrato admite uma proposta única ou até cinco candidatas de operação/indicador, cada alternativa ancorada em trecho literal do pedido sanitizado atual. Leituras materialmente diferentes geram escolhas em botões na conversa, sem selecionar uma automaticamente. Com base disponível, a escolha explícita prepara a operação no backend e muda o gráfico; sem base, fica guardada até a escolha dos dados. Depois de validar a capacidade, o Python resolve os nomes municipais da manifestação original contra o catálogo **somente localmente**, incluindo paráfrases como “coloque Manaus e Tefé lado a lado”. Se só um município for informado numa comparação, pergunta qual outro; “analise dois municípios também” pede os nomes e aproveita a mensagem seguinte, sem escolher os primeiros municípios da base. Homônimos e trechos de recorte não reconhecidos continuam exigindo esclarecimento. O texto exibido vem de templates locais ou da redação do Gemini aprovada na conferência de fidelidade; **nenhum resultado factual, limiar ou cálculo vem do LLM**. Essa ampliação é parcial: ver [conversação incremental](Docs/CONVERSACAO_INCREMENTO_FN.md).

A evolução autorizada do diálogo está registrada em [Evolução conversacional](Docs/EVOLUCAO_CONVERSACIONAL_20261016.md). A interface usa contexto temporário verificado no backend para seleção, parâmetros, possibilidades do pré-exame e referências a resultados. “Esses municípios”, correções de indicador e inclusão de município reaproveitam o contexto do gráfico. “E agora?” informa o contexto sem calcular. Densidade, quantitativos e comparação territorial já admitem perguntas sobre o resultado apresentado, com origem verificada, preservação das notas e explicações metodológicas pelo catálogo PT. “Explique de maneira mais simples” reduz a expansão metodológica, conservando fatos e limitações. Relação não calculada oferece preparação de comparação. As demais leituras analíticas conversacionais permanecem limitadas; os controles da área de análise continuam disponíveis. EN não está autorizado nesta integração.

**Continuidade da conversa (21/10/2026).**
- Um pedido sem territórios usa os já escolhidos, e a resposta diz quais.
- Um pedido só com o período ("E nos últimos 5 anos?") continua a análise ativa.
- "Últimos N anos" é contado até o último período da base e até hoje, pela data local do navegador (AT-34). Se as
  duas contagens dão as mesmas competências, o período é aplicado; se divergem, a conversa oferece as duas leituras,
  sem escolher.
- O pedido feito antes da escolha dos dados é reinterpretado quando a base fica pronta, e os municípios citados nele
  vão para o gráfico. Desde 26/10/2026, o pedido de análise feito antes da escolha recebe na hora, sem o provedor, o
  lembrete de escolher os dados (os do Brasil ou os seus, em CSV ou Excel), com os dois botões da escolha em destaque; quando
  a base fica pronta, ele segue pelo caminho completo ("Com os dados prontos, sigo com o seu pedido."). Desde 05/11/2026,
  um pedido que cita um estado, uma região ou o próprio Brasil escolhe na hora os dados do Brasil, como o botão, porque o
  pedido os identifica sem dúvida: "Para analisar o Acre, vou usar os dados do Brasil. Estou preparando os dados e, em
  seguida, sigo com o seu pedido. Se preferir analisar os seus dados, use “Trocar”, no alto da página, e escolha “Enviar meus
  dados”." De 28/10 a 05/11/2026, o mesmo pedido recebia a oferta dos dados do Brasil, com o botão na resposta, e "sim" os
  escolhia. Com dúvida sobre a fonte, a escolha continua sendo pedida: os dados da pessoa citados recebem a oferta do envio;
  sem lugar do Brasil, ou só com o nome de um município (não há catálogo de cidades antes da base, CFG-TER), o lembrete de
  escolher os dados; os dados do Brasil citados como fonte, num pedido afirmativo, são escolhidos, como pelo botão. Perguntas
  de conceito, sobre o agente e conversa, mesmo com um lugar, e a fonte negada ou numa pergunta seguem como antes (correção
  de 29/10/2026). Se a preparação dos dados do Brasil escolhidos pela conversa falha, a conversa diz isso, com o pedido
  guardado, e "usar dados do Brasil" tenta de novo.

Essas continuações não chamam o provedor de IA. Detalhes em
[interface conversacional](Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md).

**Ajustes da conversa (26/10/2026).**
- **Comparação indireta:** "compare o de maior e o de menor densidade", "compare os extremos", "compare os dois maiores" e
  "qual a diferença entre o maior e o menor?" identificam os territórios pelas ordens do motor sobre o gráfico em exibição
  (com os empates) e abrem a comparação, sem pedir os nomes; com um estado citado que não está no gráfico, primeiro os
  municípios dele, e a tela segue sozinha com a comparação quando o motor calcula (`continuar`).
- **Exemplos sem lugares:** a orientação da caixa e as respostas dão exemplos do que cada análise faz, alternados conforme
  a conversa avança, sem nomes de lugar ("os 5 municípios com maior densidade", "use como referência o município de maior
  densidade").
- **Histórico e visual:** letra maior, balões com contorno, a hora em cada mensagem, parágrafos separados e exemplos em
  destaque; numa resposta longa, a pergunta fica à vista no alto, com o começo da resposta abaixo; a caixa é maior.
- **Destaque no gráfico:** com uma comparação em exibição, as demais bolhas esmaecem (o esmaecimento pelos territórios base
  da Análise Espacial saiu com eles em 27/10/2026, com a Escolha dos territórios).
- **Tempo:** a parte local de uma pergunta caiu para dezenas de milissegundos ([latência](Docs/OTIMIZACAO_LATENCIA.md),
  seção 4.10); nenhuma chamada nova ao provedor começa depois de 20 s do pedido; a tela avisa aos 12 s e aos 45 s e
  interrompe a espera aos 100 s, com aviso cordial.

Com o gráfico na tela, "agora a tabela" responde que a tabela fica em Detalhes, logo abaixo do gráfico (ou do mapa), com
os mesmos valores do motor. Desde 23/10/2026, "ver no mapa" troca o gráfico pelo mapa, a segunda vista do gráfico, e
"volte ao gráfico" desfaz: a conversa manda à área o pedido `{ vista }`, sem recalcular (RQ-REP-06). Onde o mapa não está
disponível (numa planilha sem latitude e longitude; na visão Série temporal; até 06/11/2026, também nos estados, que desde então
aparecem no mapa como uma bolha no ponto de desenho do servidor), a resposta é o motivo informado pela área, e nada muda. Pedidos com a vista junto ("mostre o Pará no mapa", "onde ficam os municípios com
menos de 1 médico por mil?") mudam o recorte e a vista de uma vez. "O que esse gráfico mostra?", "resuma o gráfico" e
"o que estou vendo?" são respondidos na tela com a frase-resumo verificada do motor, como veio, sem o intérprete nem o
provedor de IA; desde 26/10/2026, "explique o resultado" vai ao gestor de diálogo (abaixo). "Volte ao resultado anterior" (ou "à seleção anterior") reabre a análise anterior
do Histórico, com os mesmos dados, sem recalcular (RQ-LIN-20). A interface reconhece as formas diretas; as demais chegam
ao intérprete, que as devolve como atos `show_map`, `show_chart`, `show_table` e `previous_result`, com as mesmas
respostas. Perguntas conceituais sobre os pontos de corte e as
classes da distribuição (CAP-DIS-02) e sobre a referência mais próxima (CAP-ESP-02) passam a ser respondidas com as
formas governadas do catálogo PT, como densidade, distância e agregação. Desde 26/10/2026, as fichas de método
(`backend/definicoes.py`) dão também a formulação autorizada, em linguagem simples, da tendência e de cada classe (os
textos de "Entenda esta análise"), da velocidade, da variação, da comparação, da régua e da rotatividade; o Gemini pode
explicá-las com outras palavras, sob o controle de fidelidade do Adendo PAR-20261026 (abaixo).

**Diálogo governado (26/10/2026).** Na página única, um gestor de diálogo no backend local (`backend/dialogo.py`) responde
antes da gramática e do provedor, sem calcular nada:
- resposta escrita a um esclarecimento ("Município.", "a do Pará", "a de janeiro"), como o clique na alternativa, e a
  informação dada antes de uma pergunta encadeada, lembrada;
- continuidade: correções ("Não, o estado."; "Não, eu queria a evolução"), "não era isso que eu queria" e "desfaz" (a tela
  volta ao estado do gráfico de antes da última mudança da conversa), "volta para a comparação anterior", trocas, inclusões,
  retiradas e "todos";
- perguntas sobre o resultado em exibição ("qual deles tem a maior densidade?", "e em relação à população?", "qual a
  diferença?"), com os valores e a ordem do motor, sem mudar o gráfico;
- explicação progressiva em quatro registros (objetivo, simples, didático e técnico), com a memória do tópico; numa classe
  da Tendência, a tela abre "Entenda esta análise" com a classe destacada;
- verificações ("isso significa que melhorou?", "qual foi a causa dessa queda?"), respondidas com os fatos e as regras
  governadas (CFG-NOR, TPL-06 com EXC-03, TPL-11), conferindo antes a premissa da pergunta;
- perguntas sobre a tela (dados, territórios, seleção, mapa, relatório, análise anterior, o que mudou, por que algo não
  aparece) e recusas naturais, com alternativa, às tentativas de mudar valores, criar classificações, trocar o método,
  afirmar juízos ou delegar escolhas.

Todo número, classe e relação da resposta do gestor é copiado da resposta do motor e conferido antes de aparecer. A tela
envia a memória da conversa (`conversa`), a janela das mensagens recentes (`turnos`) e o resultado em exibição
(`displayed_result_id`); o backend monta com eles o cartão triado do contexto.

**Gemini conversa, motor decide (26/10/2026).** Com o Gemini disponível, as perguntas de conversa (sobre o resultado, um
conceito, a tela, uma verificação, o funcionamento do agente) vão a ele com o cartão do contexto e a resposta verificada do
gestor e do catálogo; ele redige a resposta com as palavras dele, no registro pedido. O texto só aparece se passar na
conferência de fidelidade (`backend/fidelidade.py`): números e nomes do contexto, ordens e classes do motor, nenhuma
relação calculada pelo modelo ("o dobro", "três vezes maior"), nenhum número de exemplo documentado usado como valor,
ressalvas obrigatórias, juízo, causa, acesso, destaque e previsão só como ressalva negativa, e, ao explicar um conceito, os
elementos essenciais da ficha de método sem as afirmações que ela proíbe (distância por estrada, densidade como
suficiência, variação como causa, grupos de tamanho igual, critério de classe diferente do motor). A frase copiada da
resposta verificada ou de uma ficha não conta como afirmação nova. Violação leva a nova tentativa com a lista das violações,
até 2 regenerações (desde 26/10/2026, nenhuma chamada nova, de redação ou regeneração, começa depois de 20 s do pedido);
persistindo, aparece a resposta verificada, com a mensagem de TPL-08. Os comandos do gráfico, as
respostas a esclarecimentos, desfazer, voltar e as recusas de governança continuam determinísticos. Em geral há uma chamada
por pergunta: o texto que vem com a interpretação é conferido primeiro. Sem o provedor, a resposta verificada responde,
sem chamada. `ADT_DIALOGO=0` desliga o gestor; `ADT_CONVERSA_GEMINI=0`, só a redação pelo Gemini. Arquitetura, regras e
avaliação: [diálogo governado](Docs/DIALOGO_GOVERNADO.md).

**Biblioteca de Inteligência Conversacional** (20/10/2026): a cada mensagem que chega ao provedor, o intérprete
recebe até cinco turnos de trajetórias sintéticas da biblioteca (`backend/biblioteca_conversacional/`), escolhidos
localmente pela mensagem, pela mensagem anterior e pelo estado verificado da conversa, e triados pelas mesmas
regras das mensagens do usuário (nenhum identificador, campo ou arquivo da base). Os exemplos só mostram como mensagens
parecidas se mapeiam no contrato; não trazem fatos, métodos nem respostas, e a resposta do provedor passa pelas mesmas
validações. A resposta da API identifica os exemplos usados (`biblioteca`). `ADT_BIBLIOTECA_CONVERSACIONAL=0` desliga
a biblioteca e restaura o pedido anterior. Formato, manutenção e avaliação:
[Biblioteca conversacional](Docs/BIBLIOTECA_CONVERSACIONAL.md).

### Chave Gemini permanente no Windows (configuração única)

A aplicação aceita `GEMINI_API_KEY` de duas fontes, por esta ordem:
1. **Variável de ambiente do servidor ou hospedagem:** tem prioridade, adequada para publicação.
2. **Arquivo `backend/.env` local:** carregado automaticamente ao iniciar o FastAPI, útil no desenvolvimento.

O arquivo `.env` é **texto puro com segredo**, por isso não deve ser compartilhado, enviado ao ChatGPT, incluído em capturas nem publicado. Está excluído do Git por `.gitignore`; somente `backend/.env.example` (sem chave) é versionado. Preserve as permissões de acesso à sua conta Windows.

Após atualizar o repositório, abra um PowerShell na pasta `backend`:

```powershell
cd "C:\Users\User\Desktop\Github\Teste-Agente\backend"
py -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

No Bloco de Notas, localize `GEMINI_API_KEY=` e **cole sua chave existente depois do sinal de igual**, sem espaços extras. Salve e feche. **Não envie capturas desta tela nem cole a chave no chat.**

Reinicie o backend (encerre o Uvicorn anterior com Ctrl+C, se necessário):

```powershell
py -m uvicorn main:app --reload --port 8000
```

No navegador abra a aplicação; para conferir sem expor a credencial, em outra janela PowerShell execute:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/llm/status
```

O campo `configured: True` indica que o backend encontrou uma chave, **não garante que a Google ainda aceite a chave ou que haja quota gratuita**. A validação real requer uma solicitação à API.

Se `configured: False` persistir, confirme se o arquivo está precisamente em `backend/.env`, se o `GEMINI_API_KEY` foi preenchido e se o servidor foi reiniciado. Não é necessário criar uma nova chave diariamente.

**Alternativa sem arquivo persistente:** uma variável `GEMINI_API_KEY` definida manualmente no PowerShell ainda funciona e tem prioridade, mas dura somente naquela sessão de terminal. Para produção, cadastre a chave como **segredo do ambiente da hospedagem**, não envie `.env` à plataforma nem configure a chave no React.

O backend utiliza por padrão `gemini-3.5-flash-lite`. Os limites e o faturamento do Google variam e não são verificados pelo protótipo; nada aqui habilita faturamento. Desde 26/10/2026 **não há teto local de chamadas** (o antigo limite de 20 saiu): o consumo é só monitorado (`GET /api/llm/status`: chamadas do dia e desfechos), e os limites são os do provedor. Um 429 (`RESOURCE_EXHAUSTED`) põe o provedor em espera pelo tempo que ele informa (`RetryInfo`; cota por minuto ou de tokens) ou, na cota diária, até a virada do dia no fuso do Pacífico; uma falha temporária (5xx, tempo esgotado, rede) põe uma espera curta. Durante a espera nenhuma chamada sai, e nada é repetido sozinho.

O timeout técnico do cliente HTTP do Gemini é de **75 segundos** (desde 21/10/2026; antes, 22).
Esse prazo vale por operação de conexão, leitura, escrita e espera por conexão do HTTPX, não como limite
global de duração da conversa. Não há nova tentativa automática. Desde 26/10/2026, a conversa nunca mostra código HTTP
nem mensagem técnica: as rotas da conversa respondem com o campo `indisponibilidade`, e o histórico mostra a comunicação
cordial como resposta do sistema, com o título "Assistente conversacional temporariamente indisponível". Com o limite de
consultas confirmado pelo provedor: "O limite de consultas ao assistente conversacional foi atingido neste momento. Você pode
continuar utilizando normalmente as análises e funcionalidades disponíveis por meio dos botões e controles da plataforma. O
recurso de conversa poderá ser utilizado novamente quando o serviço estiver disponível."; nas demais causas (chave ausente
ou recusada, tempo esgotado, rede, falha do provedor): "O recurso de conversa não está disponível neste momento. Você pode
continuar utilizando as funcionalidades e análises disponíveis por meio dos botões e controles da plataforma." A causa
técnica fica no diagnóstico (`/api/llm/status` e o log do servidor); desde 01/11/2026, a chave recusada pela API como inválida
(HTTP 400, `API_KEY_INVALID`, a resposta real a uma chave errada) conta como problema de configuração, como 401 e 403, com a
mesma espera de 5 minutos. Uma saída fora do contrato, depois de 2 regenerações,
recebe uma resposta de reserva ("Não consegui interpretar este pedido com segurança…"). Os controles, as análises e o
histórico continuam. O prazo da sessão continua sendo 1.800 segundos.
Medições de recuperação local, tamanho do pedido e espera remota, com e sem exemplos:
[diagnóstico de latência do Gemini](Docs/DIAGNOSTICO_LATENCIA_GEMINI_20261021.md).

Rotas experimentais: `GET /api/llm/status` (nunca retorna a chave), `POST /api/llm/interpret` (sem base) e `POST /api/llm/interpret-context` (multipart, com base validada apenas pelo Python). A transcrição permanece na memória da aba. O backend mantém contexto técnico e referências a resultados em sessão temporária, sem banco ou gravação em disco, isolada por token opaco. Encerrar sessão ou completar 1.800 segundos sem interação efetiva elimina o contexto; polling não renova o prazo. Reiniciar o backend também elimina as sessões. Testes offline utilizam respostas simuladas do provedor; a CI **não faz chamadas reais e não precisa de chave**. Falhas de conexão ou cota aparecem como aviso cordial no histórico, sem alterar o motor analítico. A validação com o Gemini real é feita fora da CI, numa amostra pequena e delimitada (`scripts/validar_gemini_real.py`, com `GEMINI_API_KEY`). Ver [evolução conversacional](Docs/EVOLUCAO_CONVERSACIONAL_20261016.md).

### Fronteira da SPEC

Referências: FN-INT-01/02 (propostas interpretativas), CFG-AMB e CFG-OPC (ambiguidade e opções), RQ-DAD-20 e RQ-PRV-02 (privacidade), INV-02/03/16 (autoridade factual), RQ-ESC-01/04 (escopo FTS), RQ-GOV-14 (decisões e confirmações), C-04 (verificação determinística), RQ-ARQ-06 (minimização), RQ-ORQ-01 (planos governados). FN-INT-01/02/03 e FN-META-01 têm cobertura **parcial**; alternativas ancoradas e orientações de catálogo não equivalem ao fluxo normativo completo de estados, CFG-DOC/V-16 e validações exaustivas. FN-INT-04 e CAP-SIN-01 têm cobertura **parcial** (desde 26/10/2026, a explicação verificada do resultado do gráfico e a redação da conversa pelo Gemini sob a conferência de fidelidade, com paráfrase metodológica controlada pelo Adendo PAR-20261026, no [diálogo governado](Docs/DIALOGO_GOVERNADO.md)); FN-ORQ-01 continua pendente. Antes de alegar conformidade integral, essas lacunas precisam ser implementadas e auditadas.

## Hospedagem: Cloud Run e GitHub Pages

Preparação de 01/11/2026 (Fase 1). O que foi feito, o que foi medido e o que depende do responsável pelo produto ficam em
[Docs/implantacao/](Docs/implantacao/RELATORIO_IMPLANTACAO.md); nada foi publicado. O serviço de análise (o backend) vai para o
Google Cloud Run, numa instância de 1 vCPU e 2 GiB (mínimo 0, máximo 1, cobrança por requisição), e a interface, para o GitHub
Pages: desde 04/11/2026 em `https://diagnostico-territorial.github.io/`, publicada pelo repositório de destino. A primeira
publicação, em `https://gustavohoff1987.github.io/Teste-Agente/`, foi retirada na D-3 (07/11/2026). O navegador chama o
serviço por HTTPS noutro endereço.

- **Contêiner:** `Dockerfile` na raiz, com Python 3.11 slim fixado por digest e as dependências exatas de
  `backend/requirements-conteiner.txt`; usuário sem privilégios; um processo Uvicorn em `0.0.0.0:$PORT`; encerramento limpo
  com SIGTERM; verificação de saúde por `/api/health`. O `.dockerignore` deixa de fora `.env`, testes, interface e o histórico
  do Git. A imagem é construída e verificada só no GitHub Actions.
- **Configuração:** `ADT_ALLOWED_ORIGINS` (na hospedagem, desde 07/11/2026, só `https://diagnostico-territorial.github.io`, a
  publicação da interface; de 04/11/2026 a 07/11/2026, também `https://gustavohoff1987.github.io`, a primeira publicação, já
  despublicada; antes, só a primeira; sem a variável, o servidor local do Vite). O CORS aceita só os cabeçalhos que a interface envia (`Content-Type` e `X-ADT-Session`), com a
  pré-verificação válida por 2 h (antes, 10 min e qualquer cabeçalho). `ADT_DOCUMENTACAO_DA_API=0` (já na imagem) desliga a
  documentação da API. `GEMINI_API_KEY` vem do Secret Manager. Na interface, `VITE_API_BASE_URL` (o endereço do serviço) e,
  no build do Pages do destino, `ADT_BASE_DA_PAGINA=/`; o CI também confere o build em `/Teste-Agente/`.
- **Partida:** o aquecimento (a inspeção da base do Brasil e a biblioteca conversacional) termina antes de a porta abrir.
  Desde 19/11/2026 (PA-01), ele começa pelos produtos prontos da imagem, gerados na construção: a inspeção e o primeiro uso do
  Detector e do Simulador deixam de calcular o que depende só da base e do código. No job `conteiner`, a partida e os primeiros
  usos são medidos com e sem os produtos, na mesma imagem.
- **Proteção de carga** (`backend/carga.py`): o pedido acima de 15 MB mais a margem do formulário é recusado com 413 antes de
  qualquer leitura. As operações pesadas (exame, pré-exame, análise, gráfico, mapa, contagens da escolha dos territórios e a
  descrição da base) correm em vagas, fora do laço de eventos: 2 ao mesmo tempo, até 8 na fila, até 20 s de espera
  (`ADT_PESADAS_SIMULTANEAS`, `ADT_PESADAS_FILA`, `ADT_PESADAS_ESPERA_S`). Nas rotas da conversa, a leitura da base também
  ocupa uma vaga, mas a espera pelo Gemini não. Cada sessão tem até 6 pedidos pesados ou da conversa em andamento
  (`ADT_PEDIDOS_POR_SESSAO`). Sem vaga, a resposta é 503 com `ocupado: true`, `tente_em` e a mensagem cordial ("O Agente
  Diagnóstico Territorial da Força de Trabalho na Saúde está atendendo muitas solicitações neste momento…"), legível pelo
  navegador. O pedido abandonado na fila sai sem calcular. Nenhum limite encerra uma sessão: só o pedido novo é recusado. Os
  contadores ficam na memória do processo e recomeçam com o contêiner. O CORS não é autenticação: a API continua acessível
  diretamente, e nada aqui confia em cabeçalhos de IP enviados pelo cliente.
- **Estados da conexão** (`frontend/src/conexao.ts` e `AvisoDaConexao.tsx`), sem códigos HTTP, mensagens do provedor, valores
  ou detalhes da infraestrutura. A. Serviço inacessível: depois de uma tentativa curta (as respostas da plataforma sem CORS
  chegam como falha de rede), o título "Serviço temporariamente indisponível" e o texto institucional, no diálogo de abertura
  ou no alto da página; a interface continua abrindo pelo Pages. B. Partida a frio: a verificação que demora mais de 3 s, ou a
  primeira que falha, mostra que o serviço está iniciando. Desde 19/11/2026 (PA-02), os pedidos da página esperam o serviço
  responder antes de sair, com esse aviso, até o prazo da verificação: um clique em "Dados do Brasil" durante a partida conclui
  sem erro e sem segundo clique; se o serviço ficar indisponível, eles falham como antes, com o aviso A. O pedido que só lê ou
  calcula (as leituras, o exame da base do Brasil, o painel, o Detector, o Simulador, a análise, a descrição da base e a criação
  da sessão) e falha por rede espera o serviço responder de novo e se repete sozinho uma vez (DA-26); depois, o erro aparece como
  antes. Nunca se repetem sozinhos a conversa (cada repetição gastaria cota do Gemini e poderia duplicar a mensagem), os eventos
  da sessão, o pré-exame de planilha, qualquer envio de arquivo, o pedido que a própria página cancela e as respostas legíveis do
  serviço, inclusive o ocupado; a consulta e os eventos da sessão saem na hora, como antes. C. Ocupado: a resposta do próprio
  serviço no limite mostra o aviso de ocupado, que sai quando uma rota que espera vaga ou conta nos pedidos da sessão volta a responder (as operações pesadas e
  a conversa) ou 20 s depois do último ocupado; a verificação de saúde e a consulta da sessão respondem mesmo no limite e não o
  tiram. O gráfico e o mapa tentam de novo sozinhos (até 2 vezes, no tempo indicado), e a conversa mostra o aviso na própria
  conversa. D. A conversa sem o Gemini continua como antes. E. A sessão expirada ou perdida (inclusive num reinício do
  serviço) recarrega com o aviso de sempre, distinto de A. F. Os erros de validação mostram a mensagem própria, sem "(HTTP
  nnn)" no fim (antes, com o código). G. Novas tentativas automáticas a 5, 10, 20, 40, 60 e 120 s, em pausa com a aba oculta,
  o botão "Tentar novamente" e o aviso "Conexão restabelecida." quando o serviço volta. A consulta da sessão a cada 30 s não
  mudou. O título da página e o rodapé trazem o nome oficial completo. Desde 15/12/2026, o rodapé traz também "Versão
  1.0.0" (a mesma do serviço, em `/api/health`, e de `frontend/package.json`) e o link "Código-fonte (AGPL 3.0)", para o
  repositório, numa nova aba; antes, "Protótipo experimental v0.1", sem link.
- **Sessões:** continuam em memória, sem banco. Os resultados guardados têm teto de 32 MiB por sessão e de 128 MiB no total,
  em JSON (antes, 256 MiB): no CI, com as sessões no teto antigo e dois XLSX de 15 MB ao mesmo tempo, a memória chegou a 89,6%
  dos 2 GiB; com o teto novo, a 72,7%. No teto, o gráfico é calculado e mostrado, sem a referência para a conversa, e nenhuma
  sessão é encerrada. Com mínimo 0 instâncias, uma sessão pode se perder antes dos 30 minutos (instância encerrada por
  ociosidade ou trocada pela plataforma, nova revisão, falta de memória, suspensão pela trava de gastos); a interface mostra o
  aviso de sessão expirada ou indisponível. É divergência aprovada da RQ-FLX-17 desde 02/11/2026 (opção a: registrada, sem
  alteração do código; [registro de comportamento](Docs/REGISTRO_DE_COMPORTAMENTO.md)).
- **Workflows:** `ci.yml` (job `conteiner`); `validacao-gemini-real.yml`, `imagem.yml` e `teste-gatilho.yml`, só por
  etiqueta, cada um com a sua proteção ([providências](Docs/implantacao/PROVIDENCIAS_DO_RESPONSAVEL.md) e
  [roteiro da Fase 2](Docs/implantacao/ROTEIRO_FASE2.md)); o `pages.yml` saiu na D-3 (07/11/2026). Nos dois primeiros, o
  job `conferir-protecao` encerra a execução
  antes de qualquer chamada, envio ou publicação se o repositório não estiver público (desde 02/11/2026), se o ambiente não
  existir, não tiver revisor obrigatório ou aceitar outras etiquetas ou ramos, ou se o commit não pertencer ao ramo de
  preparação.
- **Publicação da interface (desde 04/11/2026; a única desde a D-3, em 07/11/2026):** a interface na raiz, em
  `https://diagnostico-territorial.github.io/`, construída pelo repositório da organização a partir de um commit
  verificado deste ramo, sem credencial entre repositórios ([roteiro](Docs/implantacao/ROTEIRO_FASE2.md), M-0 a M-5).
  Da M-3 (04/11/2026) até a D-2 (07/11/2026), o CORS do serviço aceitou as duas origens; desde a D-2, só esta.
- **Testes:** `backend/tests/test_hospedagem.py` e `test_implantacao.py` (pytest), `frontend/tests/conexao.test.mjs` e os
  roteiros `ui_hospedagem.py`, `ui_conexao.py` e `ui_sessao.py` (job `conteiner`).

## Testes

As regras de trabalho para pessoas e agentes (Claude, Codex e outros) estão em
[`AGENTS.md`](AGENTS.md). O CI é o único ambiente de verificação (seção 4 do `AGENTS.md`): roda todos
os jobs em todo push e precisa terminar em PASS. Antes do push, rodam só checagens de segundos
(compilação do Python alterado, TypeScript sem build e, depois do commit, a governança). Os comandos
abaixo reproduzem o CI localmente e só rodam por pedido explícito do responsável pelo produto, ou,
para diagnosticar uma falha que o log do CI não explica, só o teste que falhou. Na raiz:

```bash
(cd backend && python -m pytest -q)                                   # backend
(cd backend && ADT_REAL_DATA_DIR="$(cd .. && pwd)" python -m pytest -q -rs)  # com a base versionada: nada pulado
(cd frontend && npm ci && npm run build)                              # TypeScript e build
python backend/tests/run_ui_checks.py                                 # todas as jornadas de navegador
python backend/tests/run_ui_checks.py --roteiro ui_pagina_unica.py    # só os roteiros indicados
python .github/scripts/verificar_governanca.py                        # registro de comportamento e jornadas no CI
```

Quando pedido, o script `python scripts/verificar_tudo.py` roda todas essas verificações
na ordem e termina com um resumo do que passou, falhou ou ficou de fora, e por quê; os logs ficam em `.local/verificacao/`. Os testes
com dados reais só rodam quando a mudança toca o motor, a API ou os dados (`--dados-reais sim` força),
e o script decide sozinho a dispensa do `npm ci` descrita abaixo (`--npm-ci` força). No Windows, ele
já define `PYTHONUTF8=1` e uma pasta temporária gravável para o pytest. A governança confere os
commits; depois do commit, rode-a de novo antes do push.

Localmente, o `npm ci` pode ser dispensado quando `package.json` e `package-lock.json` não mudaram
desde o último `npm ci` bem-sucedido; basta o `npm run build`. O CI sempre roda o `npm ci`.

Para a conferência visual, `python scripts/capturar_telas.py` sobe o servidor de testes com a base
versionada e percorre a página única: a abertura, os estados, o Amazonas e a comparação pedidos pela
conversa, o Histórico, o diálogo de Nova sessão, o painel "Colunas" de uma planilha de distritos e o
celular. As capturas ficam em `.local/capturas/`. Rode depois do `npm run build`; nada vai para o
provedor de IA e nenhum dado é alterado.

No Windows (PowerShell), defina `$env:ADT_REAL_DATA_DIR` com o caminho completo da raiz do
repositório. Sem o Google Chrome instalado, defina `ADT_BROWSER_CHANNEL=chromium` para as jornadas.

O workflow `.github/workflows/ci.yml` roda no push e em pull requests. Nenhuma verificação chama o
provedor real de IA.

| Job | O que verifica |
|---|---|
| `backend` | Suíte pytest. Os testes de dados reais são pulados aqui e rodam em `dados-reais`. |
| `dados-reais` | Integridade da base Brasil versionada (tamanho e SHA-256 contra `dados/brasil/manifesto.json`) e a suíte completa com os dados reais. Falha se algum teste for pulado. |
| `frontend` | TypeScript e build de produção. |
| `ui-conversational` | A conversa agindo no gráfico, sem provedor de IA (suíte `conversa`). |
| `ui-block1` | A página única com o catálogo sintético do Bloco 1 (suíte `bloco1`, inclusive o modo escuro e a planilha fictícia feita do modelo), a conversa com Gemini simulado (`gemini-simulado`) e a página com a base versionada (`base-versionada`, com a confirmação de execução dos pedidos da conversa em `ui_execucao_conversa.py`, desde 05/11/2026). |
| `governanca` | Toda mudança de comportamento está em [`Docs/REGISTRO_DE_COMPORTAMENTO.md`](Docs/REGISTRO_DE_COMPORTAMENTO.md) ou foi declarada sem alteração, e todo roteiro de navegador roda no CI. |
| `conteiner` | Desde 01/11/2026: a sintaxe dos workflows (actionlint); a imagem do contêiner construída (sem envio a registro) e verificada nas condições do Cloud Run (1 CPU, 2 GiB sem swap, `/tmp` em memória), com as medições de partida, memória, análises (idênticas, bit a bit, à referência calculada na própria imagem com o código e os dados do commit, e equivalentes à referência no runner, com diferença relativa de até 1e-9 só nos números decimais, desde 07/11/2026), planilhas, sessões, Gemini simulado e concorrência (artefato `medicoes-do-conteiner`); o padrão de chave do Google na imagem, nos builds e nos artefatos; e, pelo navegador, a interface como no GitHub Pages com o serviço noutro endereço (suíte `conteiner`) e a sessão temporária (suíte `sessao`). Ver [hospedagem](#hospedagem-cloud-run-e-github-pages). |
| `resumo` | Quadro único com o resultado de todos os jobs. Falha se qualquer um falhar. |

As jornadas de navegador rodam pelo executor único `backend/tests/run_ui_checks.py`. Ele prepara
os catálogos, sobe e encerra os servidores locais, roda cada roteiro isolado e, no final, lista
o resultado de todos. Uma falha não esconde as seguintes. Um push novo no mesmo ramo cancela a
execução anterior do CI, e o resultado exibido é sempre o do estado mais recente. Medições de
tempo (`backend/tests/bench_*.py`) ficam fora do CI.

Os roteiros de navegador que saíram estão registrados em
[`backend/tests/legado/`](backend/tests/legado/README.md): os anteriores à interface conversacional
(15/10/2026) e os 16 do fluxo clássico (22/10/2026). Lá estão o motivo, o mapa do que cobriam, onde a
cobertura está hoje e as lacunas que ainda precisam de roteiros novos. Desde 16/12/2026, a pasta guarda só esse
registro: os arquivos dos roteiros foram apagados e continuam no histórico do Git. A preparação em três etapas saiu
da interface com as telas clássicas; [preparação guiada](Docs/PREPARACAO_GUIADA.md) fica como histórico.

## Ponte semântica e habilitação de análises

O motor `backend/semantic_bridge.py` reutiliza regras de reconhecimento governado da SPEC para propor a associação entre **nomes originais das colunas** e papéis analíticos internos, sem exigir renomeação pelo usuário. Correspondências não conclusivas (por exemplo, "Total de médicos únicos") ficam como sugestão no topo do seletor, que permanece vazio até a escolha do usuário, e não autorizam deduções de unicidade. O exame automático `/api/inspect` fornece candidatos, perfis de colunas e uma matriz inicial; `/api/preflight` a recalcula após esclarecimentos. O endpoint `/api/analyze` **revalida** a habilitação antes da execução.

**Experimento híbrido:** os botões das análises na área de análise ainda diferem do canal conversacional normativo da SPEC; a interpretação com LLM não substitui os gates nem autoriza execução. Ver `Docs/SEMANTIC_BRIDGE_ADAPTACOES.md` para rastreabilidade, divergências e limitações.

Exemplo de CSV com `0`, `Competência`, `Total de médicos únicos`: a coluna `Competência` é reconhecida como período, `Total de médicos únicos` é **sugerido** como quantitativo (sem entrar no mapeamento); o cabeçalho `0` não é presumido território. Na API (`/api/preflight` e `/api/analyze`), depois de escolher a coluna de contagem e a unidade e de informar o objeto de análise, quantitativos e série temporal podem ficar disponíveis **sem inventar território nem população**; a comparabilidade temporal é premissa da análise, registrada no resultado. Densidade continuará indisponível sem o denominador e recorte apropriados. A página única desenha unidades territoriais: no painel "Colunas", as colunas da unidade territorial, do período e da quantidade são obrigatórias, e uma planilha sem elas não chega ao gráfico.

## Validação local e resolução de registros múltiplos

Municípios ou outras unidades com o mesmo nome podem representar lugares distintos. No painel "Colunas", escolha a coluna da unidade territorial e, no seletor do código, a coluna que distingue essas unidades (a coluna de código aparece como sugestão no topo, mas só vale depois de escolhida). O nome continua sendo apresentado junto ao código. O aplicativo não confere códigos em cadastros externos.

A unidade da contagem deve ser escolhida. Profissionais distintos em um município, categoria e período não implicam aditividade entre recortes. Na API, cópias idênticas só são removidas por escolha explícita (`duplicate_policy`); componentes desagregados exigem a escolha das dimensões que os distinguem (`component_columns`), e a soma das partes vira premissa com nota (e a limitação de possível dupla contagem quando a unidade é pessoas). Essas duas escolhas ficavam na preparação das telas clássicas, que saiu em 22/10/2026; o painel "Colunas" não as oferece. População repetida no mesmo território e período é utilizada uma vez; conflitos impedem o cálculo.

O CSV contém todos os resultados, com precisão numérica preservada. “Método e parâmetros” exporta as associações, escolhas, premissas aplicadas, filtros, versão do método e identificação do conteúdo analisado. PDF usa a impressão do navegador e abrange a apresentação visível.

Na raiz do repositório, em PowerShell:

```powershell
py -m pip install -r backend/requirements-test.txt
$env:ADT_REAL_DATA_DIR = 'C:\Users\User\Desktop\Dados_Brasil'
py -m pytest -q
```

Os testes reais leem os arquivos somente em leitura e verificam seus hashes antes e depois. Sem a variável, eles são omitidos. Como a base Brasil está versionada na raiz do repositório, `ADT_REAL_DATA_DIR` pode apontar para a própria raiz. É assim que o job `dados-reais` do CI executa os 58 testes reais em todo push, sem nenhum teste pulado (ver [Testes](#testes)).

O antigo gate de Densidade pelo navegador (`ui_smoke.py`, upload do CSV municipal com conferência linha a linha) usava a interface anterior à conversacional, foi movido para [`backend/tests/legado/`](backend/tests/legado/README.md) em 15/10/2026 e apagado em 16/12/2026 (o registro do que cobria continua no README de lá). Hoje, a conferência de todas as linhas contra aritmética independente roda no job `dados-reais`, e a página única com a base versionada roda pelo navegador na suíte `base-versionada` (job `ui-block1`). Capturas das jornadas ficam em `.local/ui-validation/`, ignorada pelo Git.

## Referência geográfica mais próxima (Bloco 2, Etapa 1)

Para cada município-alvo, indica a referência autorizada geograficamente mais próxima, com
código, distância geodésica direta em quilômetros (Karney, no elipsoide do referencial: GRS80 no
SIRGAS 2000 ou WGS 84 no WGS 84, sem arredondamento no cálculo) e cobertura das referências. A capacidade continua na API
(`/api/analyze`); o cartão **Referência mais próxima** saiu da interface com as telas clássicas em
22/10/2026. Na página única, desde 27/10/2026 (comando Seleção de Territórios), a análise espacial usa a **Escolha dos
territórios**: a base e a referência são territórios irmãos, escolhidos do mesmo jeito, cada um com o mesmo seletor em três
etapas: **Partir de** (todo o país, uma ou mais regiões, um ou mais estados ou a seleção prévia, a escolha da Seleção de
Territórios; só na referência, também "conforme a base": a mesma UF ou a mesma região de cada município da base), **Filtrar
por** (opcional: densidade, população e quantidade, combinados por E) e **Escolher** (todos que atendem ou só os marcados). A janela tem a frase-resumo fixa no alto ("{Base} → referência:
{Referência}", montada por modelo, nunca pelo LLM; a referência diz de quem é a mais próxima e entre quais, como "o mais
próximo de cada um, entre os municípios da Bahia com densidade acima de 1,5"), as abas "1 Base" e "2 Referência" e o rodapé
com "Calcular" e a linha de estado; toda contagem e prévia vem do motor (`POST /api/painel/territorios`). Na Referência, o
conjunto aparece como candidatos ("175 candidatos"), e a janela diz quais ficaram como referência no resultado ("Ficou como
referência 1 dos 175 candidatos: ITAGUACU DA BAHIA (BA), o mais próximo de PILAO ARCADO (BA)."). A distância é sempre a geodésica de cada
município da base até a referência mais próxima, nunca ele mesmo ([área de análise](Docs/PAINEL_INTEGRADO_INTERFACE.md) e
[painel integrado](Docs/PAINEL_INTEGRADO.md)); ela aparece no eixo X do resultado, e a janela não filtra por ela (o filtro de
distância da base saiu no mesmo dia, a pedido do responsável; para separar pela distância, as Condições). O município sem
referência no próprio recorte continua na base, com a distância não avaliável e o motivo, "sem referência no recorte"
(CAP-ESP-02), nunca zero. Uma referência pelo nome, pedida na conversa, vira os marcados da Referência. No gráfico, cada
referência entra como bolha de contexto no início do eixo (0 km), com os valores do motor, e uma linha tracejada liga cada
município da base à sua referência mais próxima (até 30 ligações); no mapa, as ligações e a referência dentro do quadro, com o
nome; acima do desenho, a frase com a base, as referências e as distâncias. De 24 a 26/10/2026, valeu o **Território de
referência** (primeiro os elegíveis por delimitação e condição, depois o mais próximo ou o mais distante deles), com os
**Territórios base** escolhidos um a um; o "mais distante" saiu com a Escolha dos territórios.
Na API, as referências são definidas pelo usuário, por lista de municípios (nome ou código) ou por
critério simples de densidade (operador e valor por 1.000 habitantes, sem valor sugerido).
O período é escolhido explicitamente. Na versão governada da base Brasil, o referencial
SIRGAS 2000 e a vírgula decimal das coordenadas são premissas internas, registradas nas notas do
resultado; em bases importadas e em outras versões, o referencial é escolhido explicitamente, SIRGAS 2000
ou WGS 84 (nenhum referencial é presumido), e o separador decimal das coordenadas é verificado nos dados, com
nota (só vira escolha quando o formato é misto). Nenhum referencial é transformado: na base do Brasil, outro
referencial informado é recusado, com o motivo.
Referências ou alvos sem coordenada válida
ficam registrados como não avaliáveis, com `minimo_completo` e `minimo_avaliaveis`
distintos, empates preservados e ausência nunca convertida em zero. A distância não
representa trajeto viário, tempo de deslocamento nem acessibilidade. O LLM não escolhe
referências nem recebe esta capacidade. Detalhes, testes e desempenho:
[Bloco 2, Etapa 1](Docs/BLOCO2_ETAPA1_REFERENCIAS_PROXIMIDADE.md).

## Critérios combinados, réguas e rankings (Bloco 2, Etapa 2)

A capacidade de critérios combinados (API `/api/analyze`) aplica condições simultâneas sobre densidade por 1.000
habitantes, quantidade, população, distância à referência mais próxima, pertença a uma lista de
territórios e UF, com `<`, `≤`, `>`, `≥`, `=`, `≠` combinados por E, OU e NÃO em três estados
(`ATENDE`, `NAO_ATENDE`, `NAO_AVALIAVEL`; indeterminação nunca vira “não atende”). Cada condição
tem uma régua com indicador, unidade, operador, valor, universo, competência/categoria e origem
“escolha do usuário”; não há pontos de corte padrão nem caráter legal, sanitário ou científico.
O resultado separa quem atende, não atende e não é avaliável (com motivos por condição),
permite ordenar (posições 1, 2, 2, 4), selecionar os N primeiros com os empatados no corte e
definir faixas `[a, b)` com o último intervalo fechado. A distância
usa o mínimo do conjunto completo de referências; o mínimo entre as avaliáveis e a restrição às
referências de elegibilidade confirmada exigem aceitação explícita e ficam rotulados. Na página única,
as condições e a ordenação ficam nas funções Condições e Ordenar da área de análise; o cartão
**Critérios combinados**, a comparação com o conjunto anterior, o JSON técnico e a reutilização do
conjunto como seleção territorial ou referências saíram com as telas clássicas em 22/10/2026. Na conversa,
pedidos como “Mostre os municípios com menos de 2 médicos por mil habitantes”, “Agora considere
também distância superior a 150 km”, “Ordene esses municípios pela distância” e “Mostre os 20
primeiros” são estruturados por um canal determinístico
(o LLM não recebe a capacidade), com perguntas quando há ambiguidade material. Detalhes, testes e
desempenho: [Bloco 2, Etapa 2](Docs/BLOCO2_ETAPA2_CRITERIOS_INTEGRACAO.md).

## Evolução temporal e tendência (CAP-TMP-01 e CAP-TEN-01)

A evolução temporal traz, por território e categoria, a mudança entre a primeira e a última
competência (inicial, final, variação absoluta e percentual, a **direção da mudança** — Aumento,
Redução ou Sem mudança — e a condição, com base zero quando o inicial é 0) e a **tendência** da SPEC
(CAP-TEN-01, DA-15): Crescimento, Aceleração do crescimento, Desaceleração do crescimento, Declínio,
Aceleração de declínio, Desaceleração de declínio ou Sem classificação (mudança de direção ou série
estável), com o motivo e o número de observações. A classificação usa aritmética exata (a densidade
é recalculada como quantidade × 1.000 / população), sem imputar competências ausentes e com o tempo
transcorrido entre elas; com menos de quatro competências a etapa recebe BLQ-MET com os textos do
catálogo, e a mudança continua disponível. Contagens por classe, velocidades e janela ficam em
`metadata.tendencia` e `metadata.mudanca`, fora do contexto enviado à IA. Na página única, a análise
Tendência mostra as visões Tendência (as classes), Trajetória (a mudança, com os períodos do meio) e Série temporal (a série
histórica completa, lida dos dados, ou o intervalo escolhido, sem classificação; desde a segunda rodada de 24/10/2026, no
lugar de Classes, Mudança e Séries); desde 23/10/2026, a aba explica em palavras o que significa cada
classe, e a tela diz por que cada unidade ficou sem classificação (uma única mudança de direção basta, pela regra DA-15; com
as 22 competências da base versionada, isso valia para todos os municípios do Amazonas). Desde 24/10/2026, o campo Período
escolhe o ritmo, anual ou semestral, e a análise usa os últimos 4 períodos dele (o mínimo da regra: 4 períodos, 3 avanços),
sem janela longa (na conversa, um período sem ritmo vira a pergunta "anual ou semestral?"); desde a segunda rodada de
24/10/2026, a análise abre no anual e no gráfico, com a explicação num painel à direita, de largura ajustável; a visão
Tendência é um quadro de setas, como um painel de cotações, com uma linha por unidade, uma seta por
avanço (alta, queda ou pausa, pelo sinal do motor), o último valor, a variação e a classe, na coluna "Tendência"
([área de análise](Docs/PAINEL_INTEGRADO_INTERFACE.md)). Os rótulos dos dois do declínio usam "de" desde 24/10/2026
(divergência aprovada da SPEC, que diz "do declínio"). Os selos, o filtro por família, a caixa Período
com o atalho "Série anual (junho)", os pequenos múltiplos e os halteres da aba Gráficos saíram com as
telas clássicas em 22/10/2026. Detalhes,
contagens com os dados reais e testes: [Evolução temporal e tendência](Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md).

## Comparação territorial com competência dos valores (CAP-CMP-01 com CAP-TMP-01 e CAP-TEN-01)

Desde 19/10/2026 (decisão D6), a comparação aceita um período ou uma janela de períodos. A opção
`comparison_values_period` da API (a **competência dos valores**, que precisa estar na janela de
`period_filters` ou ser o `period_filter`) faz as relações da CAP-CMP-01 (par A/B com relação e diferença
assinada A − B; três ou mais com valores iguais e próximo valor maior, sem diferenças entre pares, AT-84) usarem
só essa competência, no formato de sempre em `rows`, com a cardinalidade do conjunto pedido. Em `detail_rows`
vem um registro por território: quantidade, população e densidade na competência dos valores, a condição e,
com duas ou mais competências, a mudança entre a primeira e a última (CAP-TMP-01: inicial, final, variação
absoluta, direção e condição) e a tendência (CAP-TEN-01: classe, motivo e observações), pela mesma
`temporal_change.evolution` da evolução temporal; **sem variação percentual, razão nem diferença percentual
automáticas**. A janela exige as premissas temporais da evolução (aplicadas pelo backend). O resultado traz
`metadata.comparacao` (competência dos valores, janela, grupos de relação por nível e objetos sem relação),
`metadata.tendencia` e `metadata.mudanca` (com a janela), e as métricas "Territórios comparados" e
"Competências na janela". Com os níveis da base oficial, as relações ficam só dentro do mesmo nível; o Brasil
fica lado a lado, sem relação, e o estado com suporte variável na janela não recebe tendência
(INCOMPARABILIDADE). Sem a opção, a comparação segue o caminho anterior (relações em cada competência). A
chave de execução muda com a opção e com a versão do método de tendência. Na página única, a função
Comparar põe 2 ou 3 itens lado a lado, com maior, menor e diferença vindos do motor
([área de análise](Docs/PAINEL_INTEGRADO_INTERFACE.md)); a tela clássica da comparação (série anual de
junho, a frase "Valores lado a lado em …", os halteres, os selos e o mapa do par) saiu em 22/10/2026. Na
conversa, a relação de valores iguais (IGUALDADE) aparece na resposta ("O valor de A é igual ao de B."); antes, sumia.
Detalhes: [Evolução temporal e tendência](Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md) e
[abrangência territorial](Docs/ABRANGENCIA_TERRITORIAL.md).

## Mapas e exploração visual integrada (Bloco 3)

**Até 22/10/2026**, a tela de resultados tinha as abas **Mapa**, **Gráficos** e **Tabela**, que
representavam o mesmo resultado: o mapa de pontos (canvas, com seleção, zoom e escala de cor), barras,
linhas, o pirulito do ranking, a faixa da distribuição, os blocos dos níveis e o cabeçalho do resultado
com a frase-resumo, os indicadores e a procedência. Essas visualizações saíram do produto com as telas
clássicas; a análise na tela é o gráfico de bolhas da página única
([área de análise](Docs/PAINEL_INTEGRADO_INTERFACE.md)). Desde 23/10/2026, o mapa voltou como segunda vista do mesmo
resultado ([mapa da página única](Docs/MAPA_DA_PAGINA_UNICA.md)): pontos na sede municipal (ou na coordenada da planilha),
cor da camada do gráfico ou, sem cor própria da análise, os 5 grupos iguais (quintis) do motor, sem pergunta (desde
23/10/2026; a pergunta "Como pintar o mapa?" saiu), tamanho com área proporcional, enquadramento inicial com contexto em volta
dos pontos, régua que esmaece e as mesmas funções do gráfico. Desde 25/10/2026, o mapa mostra todas as unidades em análise, também
as que o gráfico deixa de fora por falta do valor que as posiciona (sem distância até a referência, por exemplo), e o gráfico diz
quem ficou de fora, pelo nome ("Fora do gráfico, …"). Vendo por estado, desde 06/11/2026, cada estado é uma bolha no ponto de
desenho que o servidor calcula (a média das coordenadas das sedes dos municípios dele, só para desenhar; divergência aprovada de
RQ-REP-07 só para isto, sem ladrilhos nem limites); até essa data, o mapa ficava desligado nos estados, com o atalho para os
municípios. A frase-resumo voltou abaixo do título, feita
pelo motor da página única (`resumo` em `/api/painel`).

O que continua na API (`/api/analyze`):
- o contrato de apresentação (`metadata.representacao`) com as colunas representáveis (rótulo, unidade,
  natureza e capacidade de origem) e as coordenadas autorizadas de cada território na competência do
  resultado, pela mesma regra das análises espaciais, respeitando a competência e a camada complementar
  governada;
- a frase-resumo determinística do motor (`metadata.representacao.resumo`: só cópias verificadas de caminhos
  do resultado, sem LEX-DES, LEX-NORM nem LEX-CAU, sem "acima" ou "abaixo" da taxa nacional e fora do
  contexto da IA);
- as métricas do motor por análise (desde 19/10/2026, decisão D7): evolução temporal (séries, aumento,
  redução, sem mudança e mudança não avaliável entre os extremos), comparações (territórios comparados e
  competências na janela), agregação (territórios agregados), distribuição ("Unidades classificadas" e
  classes), ranking (ordenados e não avaliáveis), rotatividade (coortes avaliáveis e sem registro em um dos
  períodos), relatório de quantidade (registros territoriais) e, na rota de níveis, registros avaliáveis e
  não avaliáveis de cada nível; a descrição da densidade é "Densidade de pessoas por 1.000 habitantes.";
- na evolução temporal, selos, contagens e velocidades da tendência em `metadata.tendencia`.

Nenhuma classe, quebra ou quantil é criada na tela. Não há limites de UF nem mapas coropléticos (malha
oficial indisponível neste ambiente). Histórico do Bloco 3, testes do contrato e desempenho:
[Bloco 3](Docs/BLOCO3_MAPAS_VISUALIZACOES.md).

**Gráfico de bolhas: motor (21/10/2026) e página única (22/10/2026):** o gráfico de bolhas é admitido pelo
Adendo BOL-20261021 da SPEC. O motor serve `POST /api/painel` e `POST /api/painel/referencias`: população,
quantidade e densidade de cada município e de conjuntos agregados, distância até a referência e variação
percentual. Desde 22/10/2026, o pedido com `nivel` (página única de análise) aceita também planilhas enviadas,
com rótulos próprios (distritos, províncias…), e traz os estados, a tendência, os grupos por posição, as faixas,
as condições, a ordenação, a comparação, a rotatividade (só com identificador individual), a disponibilidade de
cada análise, a linha de contexto do Brasil e o registro do resultado na sessão; desde 24/10/2026, também o nível
`brasil` (o país inteiro como uma unidade, com o total da fonte nacional; desde 06/11/2026, só na API: a interface usa o Brasil
como referência fixa) e, no nível `estados`, a escolha de alguns estados (`estados`); sem `nivel`, vale o contrato de 21/10.
Desde 06/11/2026, `POST /api/painel/lugar` devolve os números do lugar em uso (o Brasil pela fonte nacional e o estado pela
estadual, com a variação e a série), e `POST /api/painel/mapa` com `grupos: true`, o ponto de desenho de cada estado. Rotas, campos e regras em [painel integrado](Docs/PAINEL_INTEGRADO.md). Na tela, desde 22/10/2026,
esse gráfico é a área de análise da página única, a única forma de análise da interface: as telas clássicas
("Todas as análises" e "Outras análises") saíram do produto. Detalhes em
[área de análise](Docs/PAINEL_INTEGRADO_INTERFACE.md). Desde 23/10/2026, `POST /api/painel/mapa` devolve as
coordenadas autorizadas de cada unidade (a sede municipal em SIRGAS 2000, com a camada complementar, ou, nas planilhas,
latitude e longitude no referencial confirmado); toda resposta da página única traz `resumo`, a frase-resumo do motor só
com cópias verificadas (desde 24/10/2026, individual quando há um território só, com o valor, a variação e a direção dela e a
classe da tendência; com vários, sem faixas artificiais nem contagens zeradas); e as respostas grandes vão comprimidas (gzip).

## Detector de Sinais Territoriais (comandos V22 e V23)

O botão **Detector de Sinais**, na navegação principal, **compara cada território da seleção com o que é comum na própria
base**: territórios de tamanho parecido e só o que veio antes de cada data. Vale para **qualquer base**: a do Brasil e, desde
14/11/2026 (comando V23), uma planilha enviada, lida com o mesmo mapeamento de colunas das análises. Antes da ferramenta, o
**perfil da base** diz o que o Agente leu dela (datas e intervalos, série anual, portes, grupo de cima, população, coordenadas, o
que a contagem conta e os nomes) e resume **"com esta base, dá para… / não dá para…"**, com o motivo: numa planilha sem
população, por exemplo, os sinais por habitante ficam "Indisponível nesta base", e numa base curta o crítico fica "sem
comparações suficientes", com os números. Com uma planilha, nenhum texto usa "médicos", "município", "estado", "junho" ou
"Brasil" que não venha dela, a contagem leva o nome dos trabalhadores informado no envio (por exemplo, "enfermeiros"; desde
15/11/2026) e o grupo de cima entra como unidade pela soma das unidades dele (desde 15/11/2026). A primeira tela é uma lista de cinco
colunas (Território · Sinal · Alerta · Por quê · Último registro), em que **cada sinal com nível tem uma linha**, do mais grave
ao menos grave, com o nome do sinal, o nível, o tipo de critério e a frase do motor (desde 18/11/2026; antes, quatro colunas e
só o sinal principal); o resumo dos níveis no alto, clicável, os contadores e as páginas contam territórios; os filtros numa
linha (Até, Nível, Sinal e Buscar) e as visões Lista, Mapa e Gráfico, em que a dica nomeia o sinal e diz quantos outros sinais
com nível o território tem. Na base do Brasil, o Mapa tem as divisas da malha municipal do
IBGE (um arquivo versionado da interface, pedido só quando o mapa abre): as dos estados sempre, e as dos municípios ao aproximar
o mapa num estado (desde 15/11/2026). As duas ferramentas leem as coordenadas como as análises (desde 15/11/2026): nos seis
municípios em que a fonte traz o ponto fora do intervalo válido, vale a sede municipal da camada oficial do IBGE, e o mapa tem
os 5.570 pontos. Sempre que um sinal não é avaliado, não é calculável ou está indisponível, a frase dele diz o motivo. Cada território tem **um nível só** — **moderado, elevado ou
crítico**, o maior entre os seus 12 sinais, sem soma nem índice —, sempre escrito e com o tipo de critério: "comparado com a
base" (raro entre as mudanças anteriores de territórios do mesmo porte: 1 em cada 20, 100 ou 1.000) ou "limite fixo" (um limite igual para todos; até 18/11/2026, "por convenção", que continua sendo o valor do campo `criterio`; as exportações também dizem "limite fixo"). Quando a
base não tem comparações bastantes, a tela diz **"sem comparações suficientes"**, com os números; um conjunto não tem nível; os
estados como unidade têm régua própria. O fato observado sempre aparece. "Raro" quer dizer incomum nesta base, não
comprovadamente pior: o nível não é juízo de desassistência nem de prioridade (divergência aprovada da SPEC, só nesta
ferramenta). O detalhe de um território traz a série e os 12 sinais em quatro grupos (Quantos há, Como mudou, Comparado com
outros, Onde fica), mais Juntos; em cada sinal, o nível, uma frase e o **"Entenda"** (duas ou três frases e um exemplo com
números; abre com o mouse, com um toque ou pelo teclado). "Ajustar critérios" mostra os limites em frases, com os campos dentro
delas: trocar um valor torna a configuração exploratória, e "Voltar ao padrão" fica sempre à vista. O método e a técnica (os
12 sinais, a régua, os parâmetros, a régua da data e o monitoramento) estão na **ficha metodológica em PDF** ("Ficha
metodológica (PDF)", numa nova aba; desde 18/11/2026, no lugar de "Como foi calculado"), e os números da data e da base em uso,
em "Exportar o método (JSON)"; junto da lista ficam as ressalvas de leitura ("raro" não quer dizer pior, a distância só como
contexto, os estados como unidade e os conjuntos). Os sinais comparados em 2
anos só calculam a variação em trechos com população comparável, lidos da própria base (com a população do Ministério da Saúde,
desde 13/11/2026, a base inteira é um trecho só). Nos detalhes, "Abrir no Simulador" e "Simular recuperação" levam o território
ao Simulador de Cenários (também com uma planilha). Os cálculos são do motor (`POST /api/detector`), sem o provedor de IA. Regras, rota, estudo de
calibração e limitações: [Docs/DETECTOR_DE_SINAIS.md](Docs/DETECTOR_DE_SINAIS.md); a referência metodológica é
[Docs/DETECTOR_E_SIMULADOR_V3.md](Docs/DETECTOR_E_SIMULADOR_V3.md) (a [V2.2](Docs/DETECTOR_E_SIMULADOR_V2_2.md) continua valendo
no que a V3 não muda).

## Simulador de Cenários Territoriais (comandos V22 e V23)

O botão **Simulador de Cenários**, na navegação principal, monta cenários hipotéticos para os territórios de uma **seleção
local** (uma cópia da seleção principal, que só volta a ela por "Aplicar à seleção principal"). Vale para a base do Brasil e,
desde 14/11/2026 (comando V23, Proposta V3, Parte C), para uma planilha enviada, com os nomes dela (numa planilha só com anos,
as datas do cenário são anos). Ele abre em **modo simples,
numa tela só**: o território, o que testar (só continuar como vinha, acrescentar, retirar ou chegar a uma meta) e até quando; o
resultado traz o gráfico, a frase fixa, três números e os "Entenda" da forma de projetar e da faixa. "Continuar como vinha" usa
**a forma de projetar que a própria base escolheu**: o Agente refaz no passado as projeções que teria feito, confere com o que
aconteceu depois e fica com a forma que errou menos que manter o último valor (na base do Brasil, o crescimento recente do
estado, nos municípios, e a taxa composta, nos estados; sem história bastante, mantém o último valor). A **faixa de 8 em cada
10** (ou de 5, ou de 9) vem da mesma retroprojeção e é conferida no tempo: "conferida", "provisória" ou "indisponível", com o
motivo. No título, um **"(Entenda)"** geral explica a ferramenta, e um **"Voltar ao padrão"** só, sempre à vista, devolve as
premissas ao padrão (desde 15/11/2026). A avaliação dos métodos no histórico da base (como cada forma de projetar se saiu no
passado) e o método estão na **ficha metodológica em PDF** ("Ficha metodológica (PDF)", numa nova aba), e os números da base em
uso, em "Exportar a avaliação dos métodos (JSON)" (desde 18/11/2026, no lugar de "Como os métodos se saíram no passado" e da
linha de versões). Em **"Avançado"** ficam as quatro etapas de antes, com **as premissas em frases, com os
campos dentro delas**: os territórios, a janela histórica e o método da base do cenário (a
persistência, a persistência com o crescimento recente do estado ou da base toda, a taxa composta, a tendência linear robusta, a
tendência log-linear ou uma taxa informada pela pessoa), as intervenções (acréscimos e retiradas de médicos, com a permanência
como hipótese) e a data final, em qualquer mês. Os resultados separam o observado, a base do cenário, a intervenção e, quando
sustentada, a faixa. Cada cenário traz o texto fixo "Cenário hipotético, não é previsão: …"; nada é previsão, observação atual
nem recomendação de provimento. A média aritmética das taxas aparece só como descrição do passado. O Brasil pode entrar como
território, só no Simulador, pela contagem nacional. Cada cenário pode ser comparado com **referências**
(um município, um estado, o Brasil, um conjunto ou um valor da pessoa; fixas ou dinâmicas; pela diferença, pela razão ou pela
taxa por 1.000 habitantes — com a população igual à do último registro ou, como hipótese da pessoa, crescendo x% ao ano), com
a diferença, o índice e o alcance ("não alcança no horizonte simulado", sem data inventada), e pode
ter um **planejamento inverso**: o menor número inteiro de médicos por evento que alcança uma meta hipotética (um número, o
patamar anterior ou uma referência), como conta condicional, nunca como plano. O Detector de Sinais abre o Simulador com o
território e o contexto ("Abrir no Simulador" e "Simular recuperação"). O Simulador é a exceção aprovada à exclusão de projeção
da SPEC, só nesta ferramenta: o assistente de conversa continua recusando previsões livres e indica o Simulador (desde
15/11/2026, também com uma planilha enviada). Os cálculos são do motor (`POST /api/simulador`), sem o provedor de IA. Métodos, rota, estudo de retroprojeção
e limitações: [Docs/SIMULADOR_DE_CENARIOS.md](Docs/SIMULADOR_DE_CENARIOS.md).

## Escopo e limitações do protótipo

A interface é a página única de análise (22/10/2026): a Seleção de Territórios e o gráfico de bolhas com a Análise de Distribuição, a Análise Espacial, a Análise de Tendência e a Análise de Rotatividade e as funções da área de análise, guiado também pela conversa. O motor implementa percursos iniciais para densidade, quantitativos, distribuição por quantis, comparação, mudança temporal, agregação, distância geodésica, ordenação, coortes, tabelas/relatório básico, referência geográfica mais próxima, critérios combinados com rankings e faixas, e o contrato de representação (`metadata.representacao`).

**Não declara conformidade integral com a SPEC.** Ainda são necessários, entre outros: suporte a várias bases e planilhas auxiliares simultâneas; normalização completa de tabelas largas e dados individualizados; versão integral do catálogo de significados e vocabulário governado; todos os tratamentos de ambiguidade e estados de autorização; seleção territorial avançada (parcialmente atendida: desde 05/11/2026, a árvore única com estados e municípios; desde 06/11/2026, a navegação por níveis, com o Brasil como referência fixa e a trilha, no gráfico da página única; desde 09/11/2026, o estado como unidade na própria árvore, no lugar do Ver por, e estados e municípios na mesma seleção, cada nível pela própria fonte; Brasil, estados e municípios na API de análise; ver [abrangência territorial](Docs/ABRANGENCIA_TERRITORIAL.md)); regras de comparabilidade longitudinal; PDF gerado diretamente por servidor e relatório consolidado HTML; limites territoriais oficiais e mapas coropléticos; cobertura exaustiva dos cenários de aceite; escala de grandes bases. As análises de comparação, tendência e rotatividade produzem resultados preliminares que exigem significados semânticos autorizados antes de uso substantivo.

**Divergências da SPEC decididas pelo responsável pelo produto** (registradas em [Docs/REGISTRO_DE_COMPORTAMENTO.md](Docs/REGISTRO_DE_COMPORTAMENTO.md); a SPEC não foi alterada):
- o aviso de prazo da sessão (RQ-FLX-19, TPL-09, AT-44) não é exibido no início da sessão; o pop-up traz só a declaração de privacidade (19/10/2026);
- nenhuma confirmação de colunas e campos (19/10/2026): a proposta não é apresentada para confirmação e a escolha no seletor substitui a confirmação (RQ-DAD-05, RQ-DAD-06); coordenadas sem confirmação, com o seletor vazio quando o reconhecimento não é conclusivo (RQ-DAD-25, na parte "requer confirmação do usuário"; a validade por elemento segue a SPEC); a identidade da pessoa (contagem de pessoas distintas e rotatividade) é estabelecida pela coluna de identificador individual, escolhida no seletor ou reconhecida pelo nome do vocabulário, sem regra de identidade autorizada nem declaração (RQ-DAD-35, CAP-ROT-01); aditividade e comparabilidade viram premissas com nota e limitação, e, na base importada, o significado longitudinal da chave territorial é verificado nos dados, não estabelecido por regra, metadado ou confirmação (RQ-DAD-36, CFG-TER); a interação "Confirmar significado de campo" da tabela de interação (L274) não existe;
- a densidade do Brasil de 2015 (regra BR-POP-JUNHO-1) é avaliável com limitações (`POPULACAO_NACIONAL_PARCIAL`): a população de junho soma os 5.569 municípios com registro, sem o 430607, enquanto o numerador continua sendo a contagem nacional inteira, em vez de NAO_AVALIAVEL por DENOMINADOR_AUSENTE e sem exclusão do ausente (CAP-IND-02 L1742, DA-10, INV-04, AT-08; a densidade parcial da CAP-AGR-01, L1751, exige o mesmo suporte no numerador e no denominador) (19/10/2026);
- o nível do alerta (moderado, elevado, crítico) do Detector de Sinais Territoriais, com critérios padrão pré-configurados (por limite fixo ou pela raridade na própria base), quando CFG-NOR (4.4.19) não traz critério normativo pré-configurado; vale só no Detector, e o assistente continua recusando "crítico" sem critério (10/11/2026, decisão D-A; desde 13/11/2026, com os nomes moderado, elevado e crítico, "alerta" para os três níveis e "sem comparações suficientes" no lugar de "sem classificação");
- o Simulador de Cenários Territoriais projeta cenários hipotéticos, quando a SPEC exclui "projeção ou previsão (Caso 4)" da FAM-08 e o AT-04 manda não projetar; vale só na ferramenta determinística, com o texto fixo de cenário, e o assistente continua recusando previsões livres (9/11/2026, decisão 2 do comando V22; implementado em 10/11/2026).

Uploads são processados em memória por requisição e não são persistidos pelo aplicativo. O arquivo é reenviado a cada análise; o limite é de 15 MB (15.000.000 bytes) por arquivo desde 01/11/2026 (antes, o limite experimental de 30 MB), e cada nova análise lê o arquivo de novo (a leitura de um XLSX é bem mais lenta que a de um CSV do mesmo tamanho; medições em [Docs/implantacao/](Docs/implantacao/RELATORIO_IMPLANTACAO.md)). Evite bases pessoais e sensíveis no protótipo. Para arquivos muito grandes, será preciso processamento incremental/local, sessão segura e proteção de dados aprofundada.

Amostras da interface são exemplos ilustrativos, **não diagnósticos reais**. Métodos não podem inventar limiares normativos nem presumir unicidade dos profissionais no agregado.
