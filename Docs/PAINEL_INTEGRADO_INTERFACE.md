# Área de análise da página única

Decisões do responsável pelo produto de 22/10/2026: uma análise integrada, sem duas telas. A página é sempre a análise. Desde
23/10/2026, uma linha de abas reúne a **Seleção de Territórios** (o conjunto analisado, compartilhado por todas as análises) e as
quatro análises com os nomes padronizados: **Análise de Distribuição**, **Análise Espacial**, **Análise de Tendência** e
**Análise de Rotatividade**. As abas aparecem quando os dados estão prontos (24/10/2026). Cada aba abre com a apresentação do
que ela faz (nas análises, desde 24/10/2026, em "Entenda esta análise", recolhido por padrão desde 25/10/2026), mesmo quando a análise não pode ser
executada com os dados; as análises mostram os ajustes delas no mesmo painel. Há um indicador único, funções comuns a todas as análises e,
abaixo, os Detalhes. Desde a segunda rodada de 24/10/2026, **Desfazer** (até 25/10/2026, "Voltar") e **Limpar seleção** ficam
fixos no alto da área, lado a lado, em todas as abas (seção "Desfazer e Limpar seleção"). Desde 06/11/2026, logo abaixo deles,
a **trilha** do lugar em uso ("Brasil › Pará › MARABA (PA)"), igual em todas as abas, e, no alto de cada aba de análise, a
**faixa do lugar**, com os números do todo ou do estado (seção "Navegação por níveis"; desde 09/11/2026, comando V22, sem o "Ver
por": o estado como unidade fica na árvore da Seleção). O desenho é o gráfico de bolhas e, desde 23/10/2026, também o mapa, como segunda vista da mesma análise
(Gráfico | Mapa | Lado a lado). No gráfico, o eixo Y é o indicador; o eixo X só aparece com a análise espacial. Este documento descreve a área de análise. O motor e as rotas
(`/api/painel`, `/api/painel/referencias`, `/api/painel/mapa`, desde 27/10/2026, `/api/painel/territorios` e, desde 06/11/2026,
`/api/painel/lugar`) estão em [Painel integrado de bolhas](PAINEL_INTEGRADO.md); a
estrutura da página (cabeçalho, fonte de dados, Histórico e conversa) fica no [`README-development.md`](../README-development.md) (na
abertura, em "Interface" e "Histórico") e nos documentos da interface e da conversa.

Código: `frontend/src/AreaDeAnalise.tsx` (a área e o estado), `PainelChart.tsx` (bolhas, dica e legendas), `MapaAnalise.tsx`
(o mapa) e `transicaoVistas.ts` (a troca animada entre o gráfico e o mapa), montados pelo contrato de `mapaContrato.ts`,
`PainelTerritorios.tsx` (Seleção de Territórios; desde 09/11/2026, comando V22, a árvore e o painel direito com o mapa da
seleção e as três ações: "Aplicar critérios de seleção", em `SelecionarPorCriterios.tsx`, e "Agrupar territórios selecionados", em
`AgruparSelecionados.tsx`, com a escolha livre de `AgregarTerritorios.tsx` e o mini mapa dos conjuntos de `MapaDosConjuntos.tsx`;
de 07 a 09/11/2026, os modos "Marcar na lista", "Por critérios" e "Agrupar territórios"), `FaixaDoLugar.tsx` (desde 06/11/2026: a
trilha, a faixa do lugar e o cartão do território; o "Ver por" dela saiu no comando V22), `EscolhaDosTerritorios.tsx` (a janela Escolha dos territórios da Análise
Espacial), `PainelSeries.tsx` (visão Série temporal da tendência), `PainelSetas.tsx`
(quadro de setas da tendência, na visão Tendência), `PainelRotatividade.tsx` (barras de
100%), `PainelGavetas.tsx` (painéis das funções), `PainelRuler.tsx` (régua), `PainelDetalhes.tsx` (tabela, não avaliáveis e
método), `painelModel.ts` (modelo puro), `painelApi.ts` (cliente do motor, único lugar com os nomes de campos) e `analise.css`.
A estrutura da página (`App.tsx`) monta a área direto, sem invólucro. No código e nos testes, os identificadores da área
começam por `analise-` (`data-testid="area-de-analise"`, `analise-...`); os do mapa, por `mapa-`.

## Como a página monta a área

```ts
<AreaDeAnalise
  fonte={null | { tipo: "brasil" | "arquivo", apiBase, datasetVersion, sheet, mapping, arquivo, nome, geoVersion?, premissas?, rotulos? }}
  periodos={string[]} categorias={string[]} categoria={string}
  niveis={bloco "niveis" da inspeção (base do Brasil)} municipios={catálogo das unidades}
  pedido={{ id, pedido } | null}        // comando da conversa: cada id novo é aplicado uma vez
  restaurar={EstadoSalvo | null}        // Histórico: reabre sem recalcular
  onContexto={c => ...}                 // a cada mudança do que está na tela
  onSalvar={e => ...}                   // a cada cálculo do motor
  onEscolherFonte={tipo => ...}         // "Usar dados do Brasil" e "Enviar meus dados" (abre a janela de envio), na abertura e no "Trocar"
  trocandoFonte={boolean}               // "Trocar" pedido na barra da fonte: a escolha volta à área, com "Cancelar"
  onCancelarTroca={() => ...}
  onDesfecho={d => ...}                 // desde 05/11/2026: o desfecho de cada pedido da conversa, quando a área o mostra
  onRestaurado={ok => ...}/>            // desde 05/11/2026: a reabertura do Histórico confirmada
```

- **Fonte:** `null` é a abertura (E0). A troca de fonte (outra versão, outra planilha) recomeça a área. "Nova análise" remonta a
  área (`key`): os mesmos dados, sem territórios escolhidos.
- **Entradas dos dados** (24/10/2026): só duas, "Usar dados do Brasil" e "Enviar meus dados", na área central
  (`analise-abertura`, com `analise-fonte-brasil` e `analise-fonte-arquivo`) e na conversa, com as mesmas ações; não há botões
  de fonte no alto da página. "Enviar meus dados" abre a **janela de envio** (`envio-de-dados`, em `JanelaDeEnvio.tsx`), a mesma
  em todas as entradas (a abertura, a conversa, o "Trocar" da fonte e o "Enviar meus dados" da Rotatividade): o que enviar (CSV,
  XLS ou XLSX, até 15 MB, uma linha por território, categoria e período), "Escolher o arquivo" (`envio-escolher-arquivo`) e o
  **modelo de planilha** (`envio-modelo`), com as colunas descritas e "Baixar o modelo de planilha (XLSX)"
  (`envio-modelo-baixar`); "Cancelar" (`envio-cancelar`) fecha sem mudar nada. O arquivo escolhido segue a preparação de sempre
  (as validações de formato e de tamanho, a aba e o painel Colunas). O botão "Modelo de planilha XLSX" da abertura
  (`analise-fonte-modelo`) e o da conversa saíram: o modelo fica na janela de envio. O "Trocar" da barra da fonte traz as mesmas
  duas entradas de volta à área (`analise-troca-fonte`: "Escolha a nova fonte. A análise atual continua à vista até a nova fonte
  ficar pronta.", com `analise-troca-cancelar`). A troca só vale quando a nova fonte fica pronta: com "Cancelar", na janela ou
  na preparação, ou com um arquivo recusado, a fonte e a análise em uso continuam como estavam.
- **Contexto (`onContexto`):** família, indicador, nível, universo, as unidades à vista (`idsNaTela`), competência, janela,
  referência e o título; desde 23/10/2026, também a vista em exibição (`vista`: `grafico`, `mapa` ou `lado`), a frase-resumo
  do motor que está na tela (`resumo`) e se o mapa pode aparecer (`mapaDisponivel`), com o motivo quando não pode
  (`motivoSemMapa`). Só é chamado quando algo muda.
- **Histórico (`onSalvar` e `restaurar`):** cada cálculo entrega `{titulo, definicao, resposta, quando}`. A `definicao` guarda o
  pedido, a família calculada, a chave do pedido e o estado visual (escala, régua, seleção e, desde 23/10/2026, a vista do
  desenho; o campo da cor contínua do mapa continua no estado, sempre falso, desde que a escolha saiu); `restaurar` com esse
  objeto reabre a análise sem novo pedido ao motor, na vista em que foi guardada. Trocar a vista depois do cálculo atualiza o
  estado guardado da mesma análise. Um estado de antes, sem esses campos, reabre no gráfico.
- **Conversa (`pedido`):** os campos do objeto `painel` da conversa (família, indicador, nível, municípios, competência, janela,
  visão da tendência, referência, função, seleção, ordenação, condições, grupos e, desde 23/10/2026, a vista: `vista: "mapa"`
  para "ver no mapa", `"grafico"` para "volte ao gráfico"). Cada campo é validado; o que não vale vira um aviso
  ("A competência … não existe nesta base"), nunca um erro. "Junte Manaus, Iranduba e Manacapuru" cria o conjunto, e "agregue
  Marabá e Parauapebas como Carajás" (desde 07/11/2026, também "agrupe"), o conjunto com o nome (desde 06/11/2026, no lugar dos
  membros, como em Agrupar territórios);
  "compare Manaus e Tefé" pede a comparação; uma família indisponível fica de fora, com o motivo. O mapa é conferido na análise que
  resulta do pedido: "mostre os municípios do Amazonas no mapa" abre o mapa; desde 06/11/2026, vendo por estado na base do
  Brasil, também (cada estado no ponto de desenho do servidor); quando o mapa não existe, o aviso diz o motivo ("Mapa: …"). O
  pedido do nível `brasil` (o Brasil como unidade, de 24/10 a 06/11/2026) leva ao todo, vendo por estado. Numa planilha sem população, um pedido pela densidade fica na quantidade, com o motivo.
  Um pedido feito antes dos dados é aplicado quando a base fica pronta. Desde 05/11/2026, a área informa o desfecho de cada
  pedido (`onDesfecho`, com o id do pedido): `concluido` quando tudo o que ele trouxe está na área e o motor calculou a
  definição que resultou dele (com a vista do mapa, também os pontos do mapa); `parcial` com os avisos acima e o resto à vista
  (também quando o motor recusa os pontos do mapa pedido: o mapa fica à vista, com o alerta, e o motivo vai como "Mapa: …");
  `pendente` quando falta algo para o motor calcular (sem territórios, "Selecione os territórios que deseja analisar."); `recusado`
  quando nada pôde ser aplicado; `falhou` com o erro do motor (depois das novas tentativas do ocupado); `substituido` quando uma
  mudança feita na área, ou um pedido novo, toma o lugar dele antes do fim. O desfecho é conferido depois do render com as
  mudanças do pedido e com a área estável, e traz o título e o resultado do motor em exibição (`sessao.result_id` e
  `chave_execucao`). A raiz da área leva `data-pedido-da-conversa`, `data-desfecho` e `data-resultado` (o resultado em exibição).
  A conversa só diz que fez o pedido com `concluido` ([confirmação de execução](INTERFACE_CONVERSACIONAL_INTEGRADA.md#confirmação-de-execução-05112026)).
  O painel Ordenar aberto mostra a ordenação aplicada pela conversa ou pelo Desfazer (antes, os campos dele ficavam com a
  escolha anterior).
- **Nomenclatura territorial:** `fonte.rotulos` (`{unidade: {singular, plural}, grupo: {singular, plural} | null}`) ou os
  `rotulos` da resposta do motor. Na base do Brasil, município e estado; numa planilha, o que a pessoa confirmou (distrito,
  província…). Nenhum texto da área fixa "município" ou "estado": título, subtítulo, lista de territórios, resumo da seleção, dica, tabela,
  Detalhes, exportação e mensagens saem dos rótulos, com concordância simples ("Todas as províncias", "Ver os 12 distritos",
  "Cada bolha é uma comuna"). O gênero é o informado (`genero`) ou, sem ele, deduzido pela terminação.

## Estados da tela

| Estado | O que aparece |
|---|---|
| E0, antes dos dados | Desde 24/10/2026, só a identificação e a escolha dos dados, mais acima e centradas, sem números nem bolhas de exemplo: o título com o nome da plataforma, "Diagnóstico Territorial da Força de Trabalho na Saúde" (`analise-titulo`; até a segunda rodada de 24/10/2026, "… em Saúde"), "Escolha seus dados para começar" (`analise-abertura-chamada`), uma frase ("Use os dados do Brasil, já preparados, ou envie a sua planilha em CSV ou Excel.") e os botões "Usar dados do Brasil" e "Enviar meus dados". Sem as abas e sem Nova sessão, Nova análise e Histórico, que aparecem com os dados prontos. A escolha da análise antes dos dados (a "intenção") saiu. |
| E1, dados carregados sem seleção | Sem seleção automática (23/10/2026), na base do Brasil e na planilha: a aba Seleção de Territórios aberta, com a lista; nada é pedido ao motor até a escolha, e nenhum resultado anterior fica à vista. Nas análises, antes da escolha: "Os dados do Brasil foram carregados e estão prontos para a análise." (ou "A planilha foi carregada…"), "Selecione os territórios que deseja analisar." e "Abrir a Seleção de Territórios". Na Análise Espacial, desde 27/10/2026, a janela Escolha dos territórios abre também antes da escolha; desde 06/11/2026, a base é a seleção em uso e, sem ela, fica incompleta, com o caminho para a Seleção de Territórios (até essa data, a base partia de todo o país); só as contagens da janela são pedidas ao motor. |
| E1, estados | Os estados em bolhas (`nivel: "estados"`), escolhidos na Seleção (desde 05/11/2026, a unidade de análise Estados, com estados inteiros marcados na árvore; sem nada marcado, todos) ou pela conversa ("todos os estados"), com a linha de contexto do Brasil e a instrução "Clique num estado para ver os municípios dele". |
| E2, unidades na Distribuição | As bolhas das unidades escolhidas no eixo do indicador. |
| E3, outra família | Análise espacial, Tendência ou Rotatividade. |
| E4, função em uso | Um painel lateral aberto (no celular, sobe da base da tela). |

O estado vai em `data-estado` da área; a vista do desenho em exibição, em `data-desenho` (`grafico`, `mapa` ou `lado`).

## Seleção de Territórios

Pedido do responsável (22/10/2026): a escolha precisa ser visível e didática, sem adivinhar onde clicar e sem depender de
digitar o nome de um município. Desde 23/10/2026, a lista fica na aba **Seleção de Territórios**, a primeira da linha das
análises (`analise-aba-territorios`, com o resumo da seleção em `analise-aba-territorios-resumo`). Desde 24/10/2026, a aba é só
da seleção (`PainelTerritorios.tsx`): encontrar, navegar entre os níveis, marcar e desmarcar, ver o que está marcado e corrigir
ou limpar. O gráfico, o mapa, a frase-resumo e os Detalhes ficam nas análises (na Seleção, `analise-resultados` fica oculto).
A aba começa com uma orientação curta, sempre à vista: "Escolha os territórios que entram nas análises. A seleção vale para
todas elas e pode ser mudada a qualquer momento." As instruções sobre as caixas e os textos técnicos saíram. Cada aba de
análise mostra o resumo da seleção (`analise-selecao-resumo`) com "Alterar a seleção" (`analise-selecao-alterar`), que volta à
Seleção. A Escolha dos territórios da Análise Espacial (desde 06/11/2026, a referência e os filtros da base, sobre a seleção em
uso; de 27/10 a 06/11/2026, a base e a referência, com a seleção como uma das opções de partida) e o período da Análise de
Tendência continuam dentro de cada análise.

### Seleção do comando V22 (09/11/2026)

Comando V22 do responsável (9/11/2026, seções 2 a 7 e 11; decisões 3, 4 e 5): a árvore sempre à vista, o estado como unidade na
própria árvore e, à direita, os territórios selecionados com o mapa da seleção e três ações. Onde diverge, esta seção substitui a
descrição de 05 a 09/11/2026 que vem depois dela (marcada como histórico).

- **A árvore** (`analise-arvore`): Brasil → região → estado → município, em linhas compactas. A linha do Brasil (`analise-raiz`)
  tem a seta (`analise-raiz-ver`), a caixa (`analise-raiz-caixa`), o nome, o resumo do universo carregado
  (`analise-raiz-universo`: "5.570 municípios | 27 UFs", contado da base carregada, nunca fixo; numa planilha, "16 comunas | 4
  condados") e "Só os estados" (`analise-raiz-so-estados`). Abaixo, as regiões, na ordem Norte, Nordeste, Centro-Oeste, Sudeste e
  Sul, recolhidas de início (`analise-regiao`, com `data-aberta` e `data-situacao`): a seta (`analise-regiao-ver`), a caixa
  (`analise-regiao-todos`), o nome, as contagens ("7 UFs · 450 municípios", `analise-regiao-contagem`) e "Só os estados"
  (`analise-regiao-so-estados`). Cada estado (`analise-grupo`, com `data-aberto`, `data-unidade` e `data-situacao` inteiro,
  parcial, nenhum ou unidade) tem a seta (`analise-grupo-ver`), a caixa de três estados (`analise-grupo-todos`), o nome, a contagem
  (`analise-grupo-contagem`) e "Só o estado" (`analise-grupo-so-estado`). A seta só abre e fecha, nas regiões e nos estados, de
  forma independente, e recolher não muda a seleção (recolher uma região fecha também a lista aberta de um estado dela); as
  regiões abertas continuam abertas ao voltar à Seleção; a caixa só marca, e marcar não abre. A lista dos municípios de um estado abre
  abaixo da linha dele, numa caixa com rolagem própria, para a linha seguinte continuar perto. A orientação diz "O botão com a
  seta abre e fecha a lista; a caixa marca os municípios. “Só o estado” põe o estado na seleção como uma unidade, com a fonte
  estadual." (`analise-territorios-instrucao`). Até 699 px de largura e no toque, a seta, a caixa e "Só o estado" têm 40 px.
- **O botão de abrir e fechar** (AJ-01, 18/11/2026): nos três níveis que se abrem (o Brasil, as regiões e os estados; também na
  linha de um estado achado pela busca, `analise-busca-grupo-ver`), a seta fica num botão com cara de botão — fundo na cor de
  destaque (`--cor-destaque`), cantos arredondados, 34 px (40 px até 699 px de largura e no toque) — e é vertical: **para baixo com
  o nível fechado e para cima com ele aberto** (`data-seta` "baixo" ou "cima"). A seta usa a cor sobre o destaque
  (`--cor-sobre-tinta`): branca no claro e escura no escuro, onde o botão fica num tom claro. O botão fica a 3:1 ou mais do fundo
  da linha, e a seta, do botão, nos dois esquemas (WCAG 2.2, critério 1.4.11); sob o mouse, o fundo escurece no claro e clareia
  no escuro (`--cor-destaque-realce`), e o foco tem o contorno de todos os botões. A mecânica, os atributos de acessibilidade
  (`aria-expanded`, `aria-controls` e o nome "Abrir …" ou "Fechar …"), o teclado (Enter e Espaço) e os identificadores são os de
  antes; em tela estreita, a seta continua na linha da caixa. Até 18/11/2026, a seta era um ícone para a direita num botão
  transparente, que girava para baixo quando o nível estava aberto.
- **O estado como unidade** (decisão 3): "Só o estado" põe o estado na seleção como uma unidade (uma bolha, com a contagem
  estadual de médicos únicos), num só passo do Desfazer; os municípios dele que estavam marcados saem e, enquanto isso, ficam
  esmaecidos e bloqueados (`data-bloqueada`, com o motivo no título e na lista do estado). Desligar tira o estado e deixa os
  municípios livres, sem nenhum marcado. "Só os estados", nas linhas de região e do Brasil, põe como unidade todos os estados
  daquele nível (de novo, tira todos). Marcar a caixa de uma região ou do Brasil marca os municípios dos estados que não estão como
  unidade. Os municípios dos estados de um conjunto de estados também ficam bloqueados ("no conjunto …"). Com um conjunto de
  municípios que tenha membros no estado, "Só o estado" avisa e não muda nada: o estado inteiro não é somado aos municípios dele
  (RQ-DAD-30). Numa planilha com a coluna-mãe, "Só o condado" e "Só os condados" (os nomes da base) e, com o grupo de cima, "Só a
  zona" (`analise-regiao-so-regiao`): a zona como uma unidade, que não se mistura com outros níveis.
- **A busca** (`analise-busca`), acima da árvore: os estados encontrados (`analise-busca-grupo`) com as duas ações, a caixa (os
  municípios) e "Só o estado"; os municípios, com a caixa.
- **Territórios selecionados** (`analise-selecionados`, à direita): o resumo (`analise-selecionados-resumo`), o mapa da seleção
  (`analise-mapa-selecao`: o mesmo mini mapa dos conjuntos, sem estado próprio; os territórios individuais em pontos cheios, cada
  estado como unidade e cada conjunto num contorno tracejado com o nome, e os integrantes no título do contorno), a lista (os
  estados com os municípios marcados, "Pará · 142 de 144 municípios", com as etiquetas, "Ver todos os N" e "Ver mais N estados" nas
  listas grandes; os estados como unidade, "Pará (estado) · uma bolha, com a fonte estadual", `analise-selecionado-estado`, com o ×;
  os conjuntos, `analise-selecionado-conjunto`, com "Ver os municípios" — a composição completa —, o ✎ e o ×), os totais
  individualizados e as três ações (`analise-selecao-acoes`): **Confirmar seleção** (`analise-confirmar-selecao`; decisão 4: vai à
  análise aberta; a seleção já vale na hora, com o Desfazer, e não existe seleção pendente), **Aplicar critérios de seleção**
  (`analise-aplicar-criterios`) e **Agrupar territórios selecionados** (`analise-agrupar-selecionados`, com dois ou mais
  territórios). Uma ação aberta ocupa o lugar do painel, com a árvore à vista; concluir ou cancelar volta à lista. Mapa, lista,
  contadores, árvore e o que vai às análises são a mesma seleção.
- **Aplicar critérios de seleção** (`analise-criterios`): os critérios de antes, sem o passo de agrupar, que passou ao
  agrupamento. "Onde procurar" abre em o país todo (decisão 5; `analise-criterios-onde-todo`), com as regiões, os estados e os
  marcados como opções. A competência dos critérios lista as competências na ordem da data (jan/2014, jun/2014, … jun/2024; o
  motor também as devolve assim em `/api/inspect`, `periods` e `preflight.values.periods`). O resultado entra no lugar da seleção
  atual (o padrão: os estados como unidade e os conjuntos de antes saem, como diz `analise-criterios-uso-texto`) ou junto com ela;
  junto, os municípios de um estado como unidade e os membros de um conjunto da seleção não entram, e o aviso diz quantos ficaram de
  fora e por quê. Um pedido da conversa com distância entre os membros ("… a até 200 km entre si") abre os critérios com "Depois,
  agrupar por proximidade a até 200 km" (`analise-criterios-agrupar-depois`): usado o resultado, "Agrupar territórios
  selecionados" abre por proximidade, com essa distância.
- **Agrupar territórios selecionados** (`analise-agrupamento`, com `data-modo`; `AgruparSelecionados.tsx`): "Por escolha livre"
  (`analise-agrupar-livre`) e "Por proximidade" (`analise-agrupar-proximidade`). Na escolha livre, só os territórios selecionados
  são candidatos (a janela de antes, `analise-agregar`: a busca, a lista de um estado, o mini mapa, o nome e "O conjunto fica no
  lugar dos membros"); com estados como unidade, a escolha entre municípios e estados (`analise-agrupar-nivel-municipios` e
  `analise-agrupar-nivel-estados`): um conjunto de estados soma as fontes estaduais e diz isso no rótulo ("soma das contagens
  estaduais"). Por proximidade, a distância máxima entre os membros (`analise-agrupar-km`), com a prévia do motor sobre os
  municípios selecionados (todos a até X km entre si, pela geodésica de sempre), os conjuntos com o nome editável e "Usar cada
  conjunto como um território" (`analise-agrupar-usar`): cada conjunto entra no lugar dos membros, e os que ficaram sem conjunto
  continuam selecionados, cada um como território individual (a pergunta "Levar também os N sem conjunto" saiu). Agrupar não traz
  territórios de fora da seleção. Cada conjunto guarda o id estável, o nome, os membros, a versão da composição (que sobe a cada
  edição) e quais membros saíram da seleção.
- **Níveis na mesma seleção** (seção 2 do comando): estados como unidade, municípios e conjuntos juntos. O pedido vai no nível
  municípios com `estados_unidade` ([Painel integrado](PAINEL_INTEGRADO.md#níveis-na-mesma-seleção-comando-v22)); o motor calcula
  cada nível à parte, e a Distribuição mostra uma legenda por nível (`analise-legenda-nivel-unidades` e
  `analise-legenda-nivel-estados`), os estados com "(estado)" no nome e grupos por posição, ordenação e quantis só dentro de cada
  nível. Uma análise que não vale para um nível diz quais territórios ficaram de fora e por quê (`analise-fora-da-analise`; na
  Análise Espacial, os estados como unidade, que não têm um ponto único). A trilha de uma seleção mista é "Brasil › Seleção"; no
  mapa, cada estado como unidade fica no ponto de desenho dele.
- **Dicas** (seção 6 do comando): a dica de um conjunto, no gráfico e no mapa, traz o nome e todos os integrantes ("Carajás
  (MARABA, PARAUAPEBAS) — PA"; com muitos, o título rola por dentro) e "contagem: soma das contagens dos componentes" (num conjunto
  de estados, "das contagens estaduais"); um estado como unidade, "(estado)" e "fonte estadual (médicos únicos no estado)".
- **Análise Espacial** (seções 6 e 7 do comando): com conjuntos na base, a Escolha dos territórios conta "3 conjuntos" ou "2
  conjuntos e 4 territórios individuais" (nunca "Base 0 municípios"), e a frase da base diz "Territórios da seleção prévia"; a
  frase-resumo diz "de cada território". Os conjuntos da base são territórios-base como os outros: a referência e a distância pelo
  membro mais próximo (do motor), com a ligação no gráfico e no mapa, e a linha acima do desenho conta "Base: 35 territórios
  individuais e 12 conjuntos · cada um ligado … (o conjunto, pelo membro mais próximo)". O foco: clique, toque ou Enter numa bolha
  da base (a dica diz "Destacar a referência e a distância", no lugar de "Abrir") destaca a base, a referência dela, a ligação e a
  distância do motor (sem recálculo para o desenho) e esmaece as demais relações sem apagá-las (`analise-foco-espacial`, com "Limpar o foco",
  `analise-foco-limpar`); focar outra base troca o foco, e o mapa acompanha o gráfico (e o contrário). Na Análise Espacial e na
  Rotatividade, o título fala só do que a análise mede (sem os estados como unidade, que ficam no aviso).
- **Saíram:** o "Ver por" (na Seleção e na faixa do lugar; `opcoesVerPor` ficou em `painelModel.ts`, sem uso na tela), os modos
  "Marcar na lista", "Por critérios" e "Agrupar territórios" e o "Agrupar os marcados", os avisos coletivos ("Todos os municípios
  da Região Norte desmarcados…", `analise-selecao-aviso`; o Desfazer continua no alto), o botão "Ver a Análise de Distribuição"
  (`analise-ver-analise`) e o agrupamento por proximidade dentro dos critérios. Continuam como descritos abaixo: os totais
  individualizados, o mini mapa dos conjuntos, a regra com a seleção ("Reaplicar em outra competência"), o conjunto (a soma do
  motor, a ressalva, o ✎ e o ×, o mesmo nome em todo lugar), o toque nas bolhas (a bolha de um estado abre os municípios dele), a
  abertura sem territórios e a seleção vazia.

#### Ajustes de 10/11/2026 (conferência da pausa 1)

Pedidos pelo responsável ao conferir as capturas da etapa 2; onde divergem, valem sobre o texto acima e sobre o histórico abaixo.

- **Subtítulo:** nomeia os tipos presentes no desenho (`umDeCadaTipo`, em `painelModel.ts`): "Cada bolha é um município, um
  conjunto ou um estado (como unidade). O tamanho mostra a população."; só com municípios, como antes. Na Análise Espacial com
  conjuntos na base, "a distância até a referência mais próxima de cada território" (no subtítulo e na nota abaixo do gráfico).
- **Título:** o lugar inclui os conjuntos, numa lista só, como o resumo da seleção (`lugarDoUniverso`): "Densidade de médicos em
  35 municípios do Amazonas, em 12 conjuntos, no Pará (estado) e na Bahia (estado) · junho de 2024"; na Análise Espacial (que
  deixa os estados de fora), "· 35 municípios do Amazonas e 12 conjuntos ·"; só com conjuntos, "em 3 conjuntos".
- **Notas dos estados** (abaixo do gráfico, no nível dos estados): "… os dois níveis nunca são somados nem misturados nos mesmos
  grupos." (base do Brasil e planilha), no lugar de "nunca aparecem juntos".
- **Legenda por nível:** a camada dos municípios é "Municípios:" (os conjuntos ficam fora dos grupos por posição).
- **Contadores:** na Escolha dos territórios, com conjuntos na base, a seleção em uso (`territorios-base-contagem-partir`), o que
  resta depois dos filtros (`territorios-base-contagem-filtros`) e a prévia contam "12 conjuntos e 35 territórios individuais",
  como o passo "Base". Na árvore, o estado com municípios em conjuntos diz "35 de 62 municípios · 27 em conjuntos"
  (`analise-grupo-contagem`, com `data-em-conjuntos`), a lista dele repete ("35 de 62 municípios marcados; 27 em conjuntos."), e
  cada um desses municípios leva a marca "em conjunto" (`analise-unidade-em-conjunto`, com o nome do conjunto no título e em
  `data-conjunto`); na lista dos selecionados, "Amazonas · 35 de 62 municípios · 27 em conjuntos".
- **Sem seleção:** o resumo do painel direito (`analise-selecionados-resumo`) diz "Nenhum território selecionado", como a barra
  do alto (antes, "Nenhum município marcado").
- **Foco da Análise Espacial:** a distância uma vez, no formato da tela ("… · 769,16 km"). "Exata" quer dizer a distância do
  motor, sem recálculo para o desenho; a precisão integral vai no CSV.
- **Frase-resumo da seleção mista:** uma frase de abertura e, depois, a de cada nível
  ([Painel integrado](PAINEL_INTEGRADO.md#níveis-na-mesma-seleção-comando-v22)).
- **Nomes sem sobreposição:** no gráfico (`posicionarRotulos` com `omitir`), o nome que cobriria outro dos dois lados da bolha
  não é desenhado e fica na dica; garantem o lugar, nesta ordem, a bolha sob o mouse ou o foco, as marcadas e as destacadas pela
  conversa, as referências, os conjuntos e os demais (`g.analise-rotulos` traz `data-omitidos`, e a nota dos símbolos diz "os
  nomes que cobririam outros ficam só na dica de cada bolha"). Nos mini mapas (`MapaDosConjuntos.tsx`), o nome de um conjunto é
  desenhado por cima dos pontos, com halo, acima do contorno ou, sem lugar ali, abaixo dele; não cobre outro nome nem pontos em
  destaque e, sem lugar, fica só na dica do contorno (`analise-mapa-nomes-na-dica`, na legenda).
- **Caixa da conversa minimizada:** só o botão redondo com o rosto do agente, sem texto (10/11/2026, conferência da pausa 2 do
  comando V22; antes, o rosto, "Assistente" e o botão que a abria), para não cobrir campos nem botões da página. O botão se chama
  "Abrir a conversa"; com um pedido em curso, o nome diz que o agente está interpretando o pedido e o botão ganha o anel do
  destaque. Arrastar o botão move a caixa, e o clique a abre. No canto de sempre, o painel direito
  da Seleção e o painel lateral das análises terminam acima dela (a variável `--espaco-da-conversa`).

### Ferramentas do comando V22

Acima das abas, a linha "Ferramentas" (`analise-ferramentas-novas`) traz os botões das ferramentas do Eixo II do comando V22. Cada
uma abre no lugar do painel da aba e do desenho da análise (`analise-ferramenta-painel`; `area-de-analise` leva `data-ferramenta`)
e fecha quando a pessoa escolhe uma aba, vai à Seleção de Territórios ou faz um pedido pela conversa. Desde o comando V23
(14/11/2026), **as duas ferramentas abrem com qualquer base**: a do Brasil ou uma planilha enviada. Com uma planilha, o
**Simulador de Cenários** vale nos dois modos (o simples e o avançado), com os nomes dela, e também quando ela só traz o ano (as
datas do cenário são anos). O botão dele só fica desligado, com o motivo (`analise-ferramentas-motivo`), quando a planilha não
tem datas que o Agente reconheça: "O Simulador de Cenários precisa de datas na planilha que o Agente reconheça (AAAAMM, AAAA-MM,
AAAA-MM-DD ou só o ano)." O texto não cita o Brasil: com uma planilha, nenhum texto à vista usa o vocabulário da base brasileira
(regra de 28/10/2026).

Antes da ferramenta aberta vem o **perfil da base** (`perfil-da-base`; `frontend/src/PerfilDaBase.tsx`): o que o Agente leu da
base (datas e intervalos, série anual, portes, grupo de cima, população, coordenadas, o que a contagem conta e os nomes) e o
resumo "Com esta base, dá para" / "Não dá para", com o motivo. Numa planilha (uma base nova), ele aparece aberto; na base do
Brasil, fechado, e só é pedido ao motor quando a pessoa o abre (`POST /api/detector` com `{"perfil": true}`). Com uma planilha,
as ferramentas avaliam as unidades e os conjuntos: o grupo de cima como unidade fica fora, com o aviso
(`detector-aviso-da-selecao`).

- **Detector de Sinais** (`analise-ferramenta-detector`): [Detector de Sinais Territoriais](DETECTOR_DE_SINAIS.md). Usa a seleção
  em uso. Desde 13/11/2026 (comando V23, Proposta V3), a primeira tela é uma lista, com o resumo dos níveis clicável, os
  filtros numa linha (Até, Nível, Sinal e Buscar) e as visões Lista, Mapa e Gráfico; os níveis são moderado, elevado e crítico,
  sempre escritos. Desde 18/11/2026 (AJ-04), a lista tem cinco colunas (Território · Sinal · Alerta · Por quê · Último registro),
  com cada sinal com nível numa linha (o território é um `tbody` com uma linha por sinal; o nome e o último registro ocupam as
  linhas dele), e a dica do mapa e do gráfico nomeia o sinal; desde o AJ-08, os detalhes que a lista pede para as frases ficam
  guardados por pedido, com a lista, na memória da tela (voltar a um pedido já visto não os pede de novo), e cada cabeçalho da lista
  fica numa linha quando a área dela tem pelo menos 1.100 px (consulta de contêiner em `.detector-rolagem`); desde o AJ-03, "Como foi calculado" saiu da tela (o método está na
  ficha metodológica em PDF, `frontend/public/fichas/`, aberta pelo link "Ficha metodológica (PDF)"; os números, em "Exportar o
  método (JSON)"), e os "Entenda" dos cabeçalhos da lista são escritos pela página. O "Ver explicação completa" do `Entenda`
  pode ser um link (`completaHref`), que abre a ficha numa nova aba, na seção certa (`frontend/src/fichas.ts`, com a base da
  página). Dentro dele, o gráfico de bolhas, o mapa
  de pontos e a Série temporal são os componentes do Agente (`PainelChart`, `MapaDosConjuntos` e `PainelSeries`), com os
  valores, os níveis e as coordenadas do motor do Detector; o `MapaDosConjuntos` ganhou, para isso, a pintura por território
  (`pintura`, com a cor e o raio de cada ponto) e o nome de cada grupo de cima junto aos pontos dele (`grupos`).
- **"Entenda"** (`frontend/src/Entenda.tsx`, 13/11/2026): o botão das explicações curtas das ferramentas. Fica escondido e abre
  com o mouse (ao passar por cima), com um toque ou pelo teclado (ao receber o foco; Enter ou Espaço fixam); fecha ao sair (o
  mouse deixa o botão e a caixa, o foco sai deles, Esc ou um toque fora). A caixa (`role="note"`) é desenhada por cima da página,
  na posição do botão, e cabe na largura do celular; traz duas ou três frases, um exemplo com números e "Ver explicação
  completa". Os `data-testid` têm o prefixo de quem usa (`detector-entenda`, `detector-entenda-botao`, `detector-entenda-caixa`,
  `detector-entenda-exemplo` e `detector-entenda-completa`).
- **Simulador de Cenários** (`analise-ferramenta-simulador`): [Simulador de Cenários Territoriais](SIMULADOR_DE_CENARIOS.md).
  Desde 14/11/2026 (Proposta V3, Parte C), abre no **modo simples, numa tela só** (o território, o que testar e até quando; o
  resultado traz o gráfico, a frase fixa, três números e os "Entenda" da forma de projetar e da faixa); as quatro etapas ficam em
  "Avançado". Trabalha numa **seleção local**, cópia da seleção em uso, guardada na área enquanto a fonte for a mesma (sair e
  voltar não a perde, nem os cenários). A seleção em uso só muda por "Aplicar à seleção principal", que é um passo do Desfazer ("Aplicar a
  seleção do Simulador") e deixa a ferramenta aberta.
- **Do Detector para o Simulador** (11/11/2026): "Abrir no Simulador" e "Simular recuperação", nos detalhes de um território do
  Detector, trocam a ferramenta aberta e põem no Simulador uma seleção local só com aquele território (o município, o estado
  como unidade ou o conjunto, com a composição e a versão que ele tem na seleção em uso), sem mudar a seleção em uso. Se o
  conjunto já não está na seleção, a área avisa e não abre.

### Até 09/11/2026: a seleção unificada, o Ver por e os modos (histórico)

O que segue descreve a Seleção de 05 a 09/11/2026. O comando V22 substituiu o Ver por, os modos, os avisos coletivos, o botão
"Ver a …" e a pergunta dos sem conjunto (seção acima); o que não foi substituído continua valendo.

**Seleção unificada** (05/11/2026, comando do responsável; no lugar dos três níveis separados de 24/10/2026, o Brasil, os estados
e os municípios, um por vez, em que selecionar o Brasil mostrava uma unidade só e selecionar estados mostrava só os estados): um só
componente hierárquico, com multisseleção (`PainelTerritorios.tsx`; as regras puras em `painelModel.ts`: `normalizarArvore`,
`unidadesPossiveis`, `escolhaDaArvore`, `escolhaDaUnidade`, `unificarEscolha`, `gruposParciais` e `limparEscolha`). O que a árvore
marca é sempre um conjunto de municípios (`base`); o que cada ponto da análise representa (a **unidade de análise**) é uma escolha
à parte, explícita, para não confundir o estado como unidade com o estado como agrupamento de municípios. Nenhum nível é somado a
outro (RQ-DAD-30): os níveis continuam universos separados; só a escolha ficou numa árvore.

**Duas áreas lado a lado** (segunda rodada de 24/10/2026, `analise-territorios-colunas`): à esquerda, cerca de metade da
largura, a orientação curta (`analise-territorios-instrucao`), a busca no alto e a árvore (`analise-territorios-lista`); à
direita, o que já está na análise, em tempo real (`analise-selecionados`, "Na análise"), presa abaixo dos controles do alto
enquanto a árvore rola. Abaixo de 900 px, as duas áreas ficam uma sobre a outra, e o que está na análise vem antes da árvore: o
resumo, a unidade de análise e os totais sempre à vista, e a lista do que está marcado com rolagem própria (no máximo 30% da altura
da tela).

- **A árvore** (`analise-arvore`): no alto, a raiz **Brasil** (`analise-raiz`, com a caixa `analise-raiz-caixa`: "Brasil · todos os
  5.570 municípios, em 27 estados"); abaixo, os estados (`analise-grupo`, com `data-situacao` inteiro, parcial ou nenhum), cada um
  com a caixa de três estados (`analise-grupo-todos`: inteiro, em parte, com o traço, ou nada), o nome inteiro, que quebra a linha
  em vez de cortar, a contagem ("62 municípios", "3 de 144 municípios", "todos os 62 municípios"; `analise-grupo-contagem`) e o
  botão da lista (`analise-grupo-ver`, "Municípios" com a seta; no celular estreito, só a seta, com o nome acessível "Ver os 62
  municípios do Amazonas"). A lista abre no lugar, na própria árvore (um estado aberto por vez; `data-aberto`), com quantos estão
  marcados, "Marcar todos os municípios do Pará" e "Desmarcar os municípios do Pará", os atalhos pela letra inicial acima de 120
  municípios, as caixas e, no fim, "Fechar a lista dos municípios do Pará" (`analise-grupo-voltar`); abrir e fechar a lista não
  muda a seleção. No celular, a caixa e o botão da lista têm 40 px de altura (alvo de toque). Desde 07/11/2026 (item 3 do comando
  de 07/11/2026), os estados ficam dentro das regiões, como nas planilhas de dois níveis: Brasil › região › estado › município.
  Cada região (`analise-regioes`, `analise-regiao` com `data-situacao`) tem a caixa de três estados (`analise-regiao-todos`: marcar
  a região marca todos os estados dela, com o aviso "Todos os municípios da Região Norte marcados."; desmarcar tira), o nome e as
  contagens ("7 estados · 450 municípios", `analise-regiao-contagem`), com os estados dela abaixo, nas linhas de sempre. O "Ver
  por", a trilha e a faixa do lugar continuam como antes (a região não vira um nível da trilha na base do Brasil). Os
  comportamentos:
  - **Brasil:** marcar a raiz marca todos os municípios da base nacional; desmarcar, tira tudo.
  - **Um estado:** a caixa do estado marca todos os municípios dele; vários estados reúnem os municípios de cada um.
  - **Exclusões:** desmarcar um município de um estado inteiro, ou do Brasil marcado, deixa os demais marcados (o estado fica
    "em parte"); marcar o último que faltava devolve o estado inteiro.
  - **Combinações:** estados inteiros e municípios de estados diferentes, juntos; marcar em outro estado soma ao que já estava
    marcado.
  - **Equivalências completas:** os municípios de um estado marcados todos, um a um, viram o estado inteiro; todos os estados
    inteiros viram o Brasil inteiro; um estado inteiro absorve os seus municípios avulsos (`normalizarArvore`, nada se sobrepõe).
- **Ver por** (06/11/2026, comando do responsável, item 2; no lugar de "Cada ponto da análise é", de 05/11/2026; `analise-nivel`,
  com `analise-nivel-estados` e `analise-nivel-municipios`, só na base do Brasil): o nível que cada ponto mostra, só entre os
  níveis abaixo do lugar em uso (`opcoesVerPor`). No todo (o Brasil inteiro) e numa seleção só de estados inteiros: **Estado**
  (cada ponto é um estado inteiro, com a contagem estadual de médicos únicos, que é a do estado inteiro) e **Município** (cada
  ponto é um município, o padrão: selecionar um estado mostra os municípios no gráfico, no mapa e nos Detalhes); sem nada
  marcado, as mesmas duas, e Estado é o atalho de todos os estados. Num estado ("Brasil › Pará"), num município ou numa seleção
  livre, só o município vale, e o controle não aparece. O Brasil deixou de ser opção: o todo é a referência fixa de toda análise
  (decisão do responsável de 06/11/2026; de 24/10 a 06/11/2026, "Brasil" era uma unidade de análise, com um ponto só). Uma mudança
  na árvore mantém o Ver por enquanto ele vale; senão, ele volta a Município, com o aviso. Chegar ao Brasil inteiro pela raiz da
  árvore leva a ver por estado ("Brasil inteiro: ver por estado. Para ver os municípios, use o Ver por."). O mesmo Ver por aparece
  na faixa do lugar, no alto das abas de análise (`analise-ver-por`). Um pedido da conversa e a reabertura do Histórico deixam a
  árvore igual ao que está na análise (`unificarEscolha`): os estados pedidos como unidades ficam marcados inteiros; uma análise
  guardada com o Brasil como unidade reabre no todo, vendo por estado.
- **Totais individualizados** (`analise-abrangencia`, `PainelAbrangencia.tsx`; no que está na análise, compacto, e no alto do
  resultado, abaixo da frase-resumo): com os municípios como unidade e uma abrangência completa, os totais das fontes
  individualizadas, do motor (`contexto.brasil_completo` e `contexto.estados` de `/api/painel`; Docs/PAINEL_INTEGRADO.md): com o
  Brasil inteiro, "Brasil inteiro: 502.495 médicos na contagem nacional · 2,36 por 1.000 habitantes" (a fonte nacional); com
  estados inteiros, cada um ("Amazonas (AM), estado inteiro: 5.990 médicos na contagem estadual (pessoas distintas no estado) ·
  1,40 por 1.000 habitantes"; a fonte estadual, `analise-abrangencia-total`, com `data-fonte` e `data-quantidade`), até 6 à vista e
  os demais em "Mais N estados inteiros". A nota diz que o total vem da fonte, em que quem atua em mais de um município conta uma
  vez, e não é a soma dos municípios, que continuam com os próprios valores; com mais de um estado, que quem atua em mais de um
  estado conta em cada um e que os totais dos estados não são somados. Um estado marcado só em parte não tem total ("Sem total
  individualizado, porque não está inteiro: Pará (1 de 144); cada município mostra o próprio quantitativo.",
  `analise-abrangencia-parciais`). Nenhum total é somado na tela, e nenhum total é inferido do nome de um conjunto. Sem nada
  completo na abrangência, o quadro não aparece; com a Escolha dos territórios da Análise Espacial, também não (a base pode ter
  os filtros da consulta).
- **Busca, no alto da área da esquerda** (`analise-busca`): "Buscar município ou estado", pelo nome ou pelo código. Na base do
  Brasil, o nome anterior de um município continua achando-o (desde 13/11/2026, quando 19 municípios passaram ao nome oficial
  do IBGE): "Parati" acha PARATY (RJ), e o que aparece é sempre o nome atual. Vale para todas as buscas por nome (a árvore, a
  seleção por critérios, o agrupar, a Escolha dos territórios, a tabela, o mapa, o Detector, o Simulador e a conversa); os nomes
  anteriores ficam numa tabela do motor (`backend/nomes_anteriores.py`). O resultado
  (`analise-busca-resultado`) traz os estados (com a caixa e o botão da lista) e os municípios encontrados, com as caixas; a busca
  não muda a seleção.
- **Uma ferramenta por vez** (07/11/2026, item 1 do comando de 07/11/2026; no lugar das Ferramentas da Seleção de 06 e
  07/11/2026, os botões Buscar, Agregar territórios e Selecionar por critérios, cujos painéis abriam empilhados acima da árvore e
  podiam ficar abertos juntos): no alto da coluna da esquerda, um seletor com três modos (`analise-selecao-modos`,
  `role="radiogroup"`): "Marcar na lista" (`analise-modo-lista`, o de início), "Por critérios" (`analise-modo-criterios`) e
  "Agrupar territórios" (`analise-modo-agrupar`). Só o modo escolhido aparece (`analise-modo-lista-conteudo`,
  `analise-modo-criterios-conteudo` e `analise-modo-agrupar-conteudo`): nunca dois formulários abertos ao mesmo tempo, nem
  formulário e árvore juntos; "Na análise", à direita, fica sempre à vista. "Marcar na lista" é a orientação, a busca e a árvore
  (o botão Buscar saiu: a caixa de busca já está ali); nos outros dois modos, o formulário ocupa o lugar da árvore. Trocar de modo
  não apaga o que foi preenchido no outro; só "Cancelar" apaga. Concluir ("Usar como seleção", "Usar cada conjunto como um
  território", "Criar conjunto" ou "Salvar conjunto") ou cancelar volta a "Marcar na lista", com o resultado já marcado na árvore
  e em "Na análise". O que abria os painéis abre o modo correspondente, preenchido como antes: o pedido pela conversa, "Usar como
  seleção" das Condições e "Reaplicar em outra competência" abrem "Por critérios"; o ✎ de um conjunto em "Na análise" e
  "Agrupar os marcados" abrem "Agrupar territórios".
- **Agrupar os marcados** (07/11/2026, item 9.2; `analise-agrupar-marcados`): em "Marcar na lista", vendo por município, com dois
  ou mais marcados (até 500), o botão "Agrupar os marcados (5)" abre "Agrupar territórios" com eles já escolhidos.
- **O mini mapa dos conjuntos** (07/11/2026, itens 7.1, 7.3, 7.6, 7.8 e 7.9 do comando de 07/11/2026; `MapaDosConjuntos.tsx`,
  `analise-mapa-conjuntos`): no alto de "Por critérios" e de "Agrupar territórios", logo abaixo do seletor de modos, e em "Ver os
  conjuntos no mapa", em "Na análise". Desenha, com as mesmas coordenadas do mapa da análise (só para desenhar; distâncias e
  extensões vêm sempre do motor), os territórios de onde procurar em cinza claro (`analise-mapa-ponto` com `data-papel="fundo"`),
  os que atendem em destaque (`atende`), os membros de cada conjunto em pontos cheios (`membro`), dentro do contorno tracejado do
  conjunto (a envoltória dos pontos, com folga; `analise-mapa-contorno`, com `data-nome`), com o nome dele junto ao contorno
  (`analise-mapa-nome-conjunto`), e os que ficam sem conjunto vazados (`sem`), com o nome ao lado (desde o comando V22, um nome que
  cobriria outro já posto fica só no título do contorno ou do ponto, ao passar o mouse; o nome do conjunto não sai do mapa); a barra de escala do tamanho da
  distância escolhida (`analise-mapa-escala`); a legenda "tracejado: conjunto · vazados: sem conjunto"; e o nome de cada município
  ao passar o mouse ou tocar. Cada conjunto se distingue pelo contorno e pelo nome, não só pela cor. Enquanto a prévia está
  incompleta, o último resultado válido fica esmaecido (`data-esmaecido="true"`). Sem nada para desenhar, uma orientação
  (`analise-mapa-conjuntos-vazio`: "O mapa aparece com o primeiro escolhido ou com a lista de um estado aberta."; em "Por
  critérios", "O mapa aparece com onde procurar escolhido.").
- **Por critérios** (07/11/2026, item 6 do comando de 06/11/2026, decisão 4 do responsável, com o nome "Selecionar por
  critérios"; desde 07/11/2026, itens 1, 2, 4, 5, 7 e 9.1 do comando de 07/11/2026, um dos modos, com os passos, a prévia ao vivo e
  o mini mapa no alto): o modo (`analise-criterios`) em que a pessoa diz tudo, e nada é sugerido (o valor de cada critério e as
  distâncias começam vazios). No alto, fixos enquanto o formulário rola (em tela estreita, abaixo de 640 px, só a linha-resumo
  fica fixa), a linha-resumo (`analise-criterios-resumo`: "40 atendem · 9 conjuntos · o maior com 90 km · 16 sem conjunto"; sem
  agrupar, "89 atendem") e o mini mapa. Logo abaixo, com conjuntos, a lista recolhida ("Ver os 9 conjuntos",
  `analise-criterios-ver-conjuntos`); aberta, cada conjunto (`analise-criterios-grupo`) mostra o nome, editável ("Nome do
  conjunto", `analise-criterios-grupo-nome`; vazio ou repetido, o aviso, e "Usar cada conjunto como um território" fica inativo),
  quantos são, a extensão de ponta a ponta e os nomes dos membros. Depois, os passos numerados:
  1. **Onde procurar**, sempre completo, com os nomes da base: o todo ("Brasil" ou o nome do todo de uma planilha,
     `analise-criterios-onde-todo`); uma ou mais regiões (o grupo de cima: no Brasil, Norte, Nordeste, Sudeste, Sul e Centro-Oeste;
     numa planilha, quando ela tem os dois níveis de grupo; `analise-criterios-onde-regioes`, com as caixas
     `analise-criterios-onde-regiao`); um ou mais estados (os grupos, quando a base os tem; `analise-criterios-onde-estados`, com as
     caixas `analise-criterios-onde-estado`); e os marcados na lista, com quantos são ("Os marcados na lista (144)",
     `analise-criterios-onde-marcados`; vendo por estado, os estados marcados), sempre à vista: sem marcados, inativa, com o botão
     "Marcar na lista" (`analise-criterios-ir-lista`), que troca de modo sem perder o rascunho. O lugar em uso na trilha vem
     pré-escolhido (o estado ou a região dele; antes, a opção "O lugar em uso: …", e, aberto direto, só o todo). Uma região vai
     ao motor como os estados dela (`partir_de` `ufs`).
  2. **Critérios** (com a competência dos critérios, `analise-criterios-competencia`, a da análise de início): os critérios, que
     valem juntos, com o mesmo construtor das Condições (CAP-SUB-01: indicador, comparação e valor, até cinco;
     `analise-criterio`), e a distância opcional "Só os que ficam a até uma distância de um município (em linha reta)", pela busca
     (TPL-11; `analise-criterios-com-distancia`). Agrupando, os critérios de valor são opcionais (item 9.1, "2. Critérios
     (opcionais ao agrupar)"): dá para agrupar só pela distância os territórios de onde procurar (os municípios do Pará a até
     50 km entre si).
  3. **Agrupar por proximidade (opcional)**: "Não agrupar" (`analise-criterios-nao-agrupar`, o de início) ou "Agrupar os que
     ficam perto uns dos outros" (`analise-criterios-agrupar`); escolhido agrupar, o campo "Distância máxima entre os membros do
     conjunto (km)" (`analise-criterios-agrupar-km`: fora de qualquer rótulo de caixa, da largura dos outros campos e vazio; até
     07/11/2026, o campo ficava dentro do rótulo da caixa e pegava a regra das caixas de marcar, com 16 px de largura), com a linha
     "Todos os territórios de um conjunto ficam a até essa distância uns dos outros." Os conjuntos são todos a até X km entre si
     (RQ-CAP-13, versão 2.0; antes, em cadeia), pela distância geodésica entre as sedes, calculados pelo motor
     ([Painel integrado](PAINEL_INTEGRADO.md), Rota 6): nenhum conjunto passa de X km de ponta a ponta.

  A prévia se atualiza sozinha: cada mudança no onde procurar, nos critérios, na competência ou nas distâncias pede a prévia de
  novo ao motor (`POST /api/painel/criterios`), com espera curta (300 ms) e o pedido anterior cancelado; o botão "Ver a prévia"
  saiu (antes, a prévia só aparecia embaixo, depois dele, num mapa de 220 × 150 px). Enquanto falta algo ou um valor está
  incompleto ("0," no meio da digitação), o mini mapa mantém o último resultado válido, esmaecido, e a linha de estado diz o que
  falta ("Falta o valor do critério 1.", "Falta a distância do agrupamento.", "Escolha ao menos uma região."). Tudo vem do motor; a
  tela só desenha.

  O **rodapé**, fixo (`analise-criterios-rodape`), reúne a linha de estado (`analise-criterios-estado`: "89 municípios atendem aos
  critérios (densidade abaixo de 0,5 em jun/2024).", com os sem o dado para avaliar), as escolhas e as saídas, cada uma um passo
  do Desfazer: "Usar como seleção (89)" (`analise-criterios-como-selecao`), em que os que atendem viram a seleção, vendo por
  município; com conjuntos, "Usar cada conjunto como um território" (`analise-criterios-como-grupos`), em que cada conjunto vira
  um território no lugar dos membros, com o nome da lista, e os sem conjunto entram como municípios; e "Cancelar"
  (`analise-criterios-cancelar`), que apaga o rascunho e volta à lista. Com algo já na análise, a pessoa escolhe se o resultado
  entra "No lugar da seleção atual" (`analise-criterios-no-lugar`, o padrão, como antes) ou "Junto com a seleção atual"
  (`analise-criterios-junto`: os conjuntos novos se somam aos que já existem, e as unidades às já marcadas; os membros que estavam
  na seleção saem dela e voltam quando o conjunto é desfeito; antes, o resultado sempre substituía tudo, também os conjuntos
  criados antes). Com conjuntos, a caixa "Levar também os 16 sem conjunto" (`analise-criterios-sem-conjunto`, marcada, como
  antes); desmarcada, só os conjuntos entram. Os nomes são "Conjunto" e a letra (A, B, C…; depois de Z, AA, AB…; antes, "Grupo
  1", "Grupo 2"…): no lugar da seleção atual, recomeçam em A; junto com ela, continuam da próxima livre entre os conjuntos da
  análise; nenhum repete o de outro conjunto. Com mais conjuntos do que a análise aceita (50, contando, junto, os que já estão
  nela), a linha de estado avisa ("São 62 conjuntos e a análise aceita até 50: refine os critérios ou diminua a distância."), e
  "Usar cada conjunto como um território" fica inativo, com o mesmo motivo (antes, o botão aparecia, e o clique mostrava "A
  análise já tem 50 grupos…", sem nada acontecer). As notas do motor ficam em "Notas do motor", recolhidas.

  A regra fica com a seleção que ela produziu, quando o resultado entra no lugar da seleção atual: em "Na análise", a linha
  "Seleção por critérios: densidade abaixo de 0,5 em jun/2024 (89)" (`analise-selecao-regra`) com "Reaplicar em outra
  competência" (`analise-criterios-reaplicar`, que reabre o modo com a mesma regra e onde ela procurou: os estados, também os de
  uma região, ou "A seleção em que a regra procurou", mesmo que a seleção em uso já seja a do resultado), na trilha, no método e
  nos Detalhes; mudar a seleção à mão (também tirar ou pôr membros de um conjunto; renomeá-lo, não) tira a regra de vista; junto
  com a seleção atual, a regra não fica (a seleção não é só o que ela produziu). A palavra "cluster" não aparece. Pela conversa
  (desde 07/11/2026, parte C), "municípios com menos de 0,5 médico por mil habitantes a até 200 km entre si" (também "uns dos
  outros") abre este modo, preenchido e com a prévia já pedida ao motor, sem mudar a análise: só "Usar como seleção" ou "Usar cada
  conjunto como um território", no rodapé, aplicam ([Conversa no gráfico](CONVERSACAO_INCREMENTO_FN.md)). Das Condições (desde
  07/11/2026, parte D), "Usar como seleção" abre o modo do mesmo jeito, com as condições aplicadas como critérios e os marcados na
  lista como onde procurar.
- **Agrupar territórios** (06/11/2026, item 5 do comando de navegação por níveis, com o nome "Agregar territórios", no lugar do
  Juntar, que saiu das Ferramentas das análises; desde 07/11/2026, itens 1, 7.8 e 8 do comando de 07/11/2026, um dos modos, com o
  verbo "agrupar" e o resultado "conjunto", no lugar de "agregar" e "grupo"): o modo (`analise-agregar`, com o título "Agrupar
  territórios" ou, ao editar, "Editar o conjunto") tem, no alto, a linha-resumo (`analise-agregar-resumo`: "5 municípios · 42 km
  de ponta a ponta", com a extensão medida pelo motor a cada mudança, com espera curta e o pedido anterior cancelado, e o que
  mudou, "Moju entrou no conjunto.") e o mini mapa, que também é um jeito de escolher: os escolhidos em pontos cheios, dentro do
  contorno tracejado do conjunto; em cinza claro, para situar, os demais municípios do estado aberto na lista e dos estados dos já
  escolhidos; tocar num ponto cinza põe o município no conjunto, e tocar num ponto cheio tira; no computador, o nome aparece ao
  passar o mouse. Abaixo, a mesma busca da Seleção (`analise-agregar-busca`: digitar e marcar; cada resultado com a caixa e o
  estado, "PARAUAPEBAS (PA) · Pará") e a lista de um estado para marcar (`analise-agregar-grupo`, "Ou marque na lista de um
  estado"; numa planilha sem grupos, "Ou marque na lista"), que segue sendo o caminho pelo teclado; os escolhidos em etiquetas com
  o × ("Escolhidos", `analise-agregar-membro`), o "Nome do conjunto" (a sugestão "Conjunto" e a próxima letra livre, editável; um
  nome igual ao de outro conjunto da análise, sem distinguir maiúsculas, mostra "Já existe um conjunto com esse nome na análise.",
  `analise-agregar-nome-repetido`, e não deixa criar), a opção "O conjunto fica no lugar dos membros" (marcada) e, no rodapé,
  "Criar conjunto" (com dois ou mais escolhidos) e "Cancelar". Vale juntar municípios de estados diferentes. O conjunto é um
  território da análise, com a soma das contagens e das populações dos membros calculada pelo motor (CAP-AGR-01) e a ressalva da
  soma (G3, `RESSALVA_DA_SOMA`); o método da soma não mudou com o nome. Com a opção marcada, os membros que estavam na seleção saem
  dela (a mesma exclusão da árvore: o Pará inteiro sem PARAUAPEBAS e MARABA fica "Pará · 142 de 144 municípios"), e o conjunto
  fica no lugar deles: ninguém aparece duas vezes no mesmo gráfico; desmarcada, aparecem os dois. O conjunto guarda quais membros
  saíram da seleção: ao desfazê-lo (×, "Desfazer o conjunto Carajás") ou editá-lo (✎, "Editar o conjunto Carajás": o mesmo modo,
  com "Salvar conjunto": o nome e os membros), só esses voltam (um membro de outro estado, que não estava na seleção, não entra
  nela). O nome novo vale em todo lugar: os mini mapas, o mapa da análise, os gráficos, "Na análise", os Detalhes e a conversa.
  Na trilha, um conjunto com membros de um mesmo estado fica dentro dele ("Brasil › Pará"); com membros de estados diferentes, em
  "Brasil › Seleção". Nas análises, o conjunto é um território como os outros (Régua, Condições, Ordenar, Comparar, Exportar); na
  Análise Espacial, com a Escolha dos territórios, ele tem a distância pelos membros (seção "Análise Espacial"). Criar, editar e
  desfazer um conjunto são passos do Desfazer. Até 50 conjuntos na análise ("A análise já tem 50 conjuntos, o máximo: desfaça um
  deles para agrupar outro."). Na conversa, "agrupe Marabá e Parauapebas como Carajás" (também "agregue" e "junte") cria o mesmo
  conjunto, com a confirmação conferida ("Agrupei MARABA (PA) e PARAUAPEBAS (PA) como Carajás, …"; o selo "conferido: está na
  tela" só com o resultado em tela).
- **Na análise** (`analise-selecionados`, a área da direita): o resumo do que está marcado (`analise-selecionados-resumo`:
  "Todos os estados (27)", "Bahia e Santa Catarina", "Amazonas (62 municípios)", "63 municípios de 2
  estados", "PORTO ALEGRE (RS)", "Nenhum município marcado"), o botão da análise em uso ("Ver a Análise de Distribuição",
  `analise-ver-analise`), o Ver por e os totais. Abaixo (`analise-selecionados-itens`), o que entra, agrupado por
  estado (`analise-selecionado`): o estado inteiro numa linha ("Amazonas · todos os 62") e, quando são só alguns, cada município
  como uma etiqueta com o × dele (`analise-selecionado-unidade`, "Tirar ABAIRA (BA)"), com "Pará · 142 de 144 municípios" na
  linha do estado (desde 06/11/2026, com o nome da unidade; antes, "142 de 144"; com muitas etiquetas, elas rolam numa caixa
  baixa, para o que vem abaixo continuar à vista); cada estado com o × que o tira inteiro (`analise-selecionado-tirar-grupo`); o
  Brasil inteiro numa linha ("Todos os municípios do Brasil (5.570)"), com o ×; os conjuntos (`analise-selecionado-conjunto`,
  desde 06/11/2026, com a marca "grupo"; desde 07/11/2026, item 8.1, "conjunto"; antes, os conjuntos do Juntar, só com o nome e o
  ×): "Carajás · conjunto · 2 municípios · 894 médicos · 1,52 por mil", com a marca "conjunto", o número de unidades, os
  profissionais e a densidade que o motor devolveu, o ✎ que edita o conjunto ("Editar o conjunto Carajás") e o × que o desfaz
  ("Desfazer o conjunto Carajás"); "Ver os conjuntos no mapa" (`analise-ver-conjuntos-no-mapa`, desde 07/11/2026, item 7.9), que
  abre o mini mapa com todos os conjuntos da seleção, de "Por critérios" ou de "Agrupar territórios", cada um com o contorno e o
  nome, sem sair da Seleção; e a ressalva da soma abaixo (`analise-selecionado-ressalva`). Uma unidade marcada sem um grupo da lista
  (numa planilha, sem o valor da coluna-mãe) aparece numa linha à parte. Sem nada marcado, "Nenhum município marcado ainda: marque
  na lista (o Brasil, um estado inteiro ou abra a lista dele; ou use a busca).". O mesmo resumo, em poucas palavras, aparece no
  título das análises, no resumo de cada aba e ao lado dos controles do alto (`analise-controles-territorios`; `resumoDoUniverso`).
- **O que mudou, em palavras:** o que marca ou desmarca muitos de uma vez (a raiz, a caixa de um estado inteiro, os comandos da
  lista de um estado, o × que tira os municípios de um estado, os atalhos da unidade de análise) diz o que mudou
  (`analise-selecao-aviso`: "Municípios da Bahia desmarcados. Para desfazer, use o botão Desfazer, no alto."; "Todos os estados
  marcados, como unidades. …"). Toda mudança da Seleção, uma a uma ou coletiva, também o × de uma unidade e a troca da unidade de
  análise, pode ser desfeita pelo Desfazer do alto (seção seguinte).
- **No gráfico e no mapa** (06/11/2026, comando do responsável, item 3): tocar (ou Enter) numa bolha de estado abre os municípios
  dele ("Brasil › Pará"; a árvore marca o estado inteiro, e o Ver por volta a Município); tocar num município abre o lugar dele
  ("Brasil › Pará › MARABA (PA)", com o cartão do território, seção "Navegação por níveis"). A dica da bolha sob o mouse ou em foco
  mostra a ação ("Ver os N municípios", "Abrir MARABA (PA)"). Com a Comparar aberta (a escolha de itens em curso; até
  06/11/2026, também com a Juntar), tocar marca e desmarca, como antes; a caixa da tabela dos Detalhes também marca. Voltar é pela trilha: o aviso diz "Mostrando os
  municípios do Amazonas. Para voltar, toque em Brasil na trilha, no alto." (até 06/11/2026, "Para voltar aos estados, use
  Desfazer, no alto."); o Desfazer continua desfazendo cada passo, mas não é o caminho para mudar de nível.
- **Planilhas:** sem a unidade de análise (Brasil e Estados), com os mesmos passos e a nomenclatura da planilha (a busca "Buscar
  distrito ou província"). Com coluna-mãe (o papel `grupo_territorial`), a árvore tem a raiz no nome do todo (desde 07/11/2026; sem ele, "Toda a base"; antes, "Toda a planilha") ("todos os 4
  distritos") e os grupos como os estados, com o grupo de cada unidade vindo do catálogo do pré-exame (`parents`, desde
  23/10/2026); todos os grupos inteiros só viram "toda a planilha" quando juntos cobrem todas as unidades dela. Sem coluna-mãe, a
  lista das unidades em ordem alfabética, com as caixas, "Marcar todos os condados" e "Desmarcar os condados". Sem a lista das
  unidades (quando o catálogo do pré-exame não veio, por exemplo com nomes que não permitem escolher uma a uma), "Marcar todos"
  continua valendo para a planilha inteira, e o resumo fica "Todos os condados", sem um número. Desde 07/11/2026 (item 1 do
  comando de 06/11/2026; antes, não havia bolhas de grupo nas planilhas), com a coluna-mãe, o "Ver por" oferece o grupo e a
  unidade ("Condado | Comuna"): vendo por grupo, cada grupo é uma bolha com os valores do motor pelas unidades dele (as pessoas
  únicas, com o identificador individual; senão, a soma), e a nota do gráfico diz a origem, com a ressalva da soma ("Cada
  condado vem das comunas dele: a soma. O total corresponde à soma…"), e o aviso, "Ver por condado: cada ponto é um condado
  inteiro, pelas comunas dele." (na base do Brasil, "… com a contagem estadual de médicos únicos."). Numa planilha, marcar o
  todo continua mostrando as unidades (na base do Brasil, o todo vê por estado); os grupos aparecem pelo "Ver por". Com o grupo
  de cima (desde 07/11/2026, item 1 do comando: até dois níveis de grupo; papel `grupo_territorial_superior` no painel Colunas),
  o "Ver por" oferece os três níveis, do mais alto ao mais baixo ("Zona | Condado | Comuna"; no comando, "Região | Distrito |
  Concelho"; `analise-nivel-regioes`), no todo, sem nada escolhido e numa seleção de grupos de cima inteiros: vendo por zona,
  cada zona é uma bolha com os valores do motor pelas comunas dela (nunca a soma dos condados), a nota "Cada zona vem das
  comunas dela: a soma." com a ressalva, o aviso "Ver por zona: cada ponto é uma zona inteira, pelas comunas dela." e o resumo
  "Todas as zonas (2)"; tocar na bolha de uma zona mostra as comunas dela. Os grupos de cima vêm do catálogo (o segundo valor
  da hierarquia de cada unidade) e só existem com a hierarquia consistente (o motor diz o motivo em
  `disponibilidade.regioes`); sem a coluna de cima, nada muda. Na Seleção (desde 07/11/2026, parte C2), a árvore tem uma
  seção por grupo de cima (`analise-regioes`, `analise-regiao` com `data-situacao`), com a caixa de três estados
  (`analise-regiao-todos`: marcar a zona marca os condados dela; desmarcar tira) e as contagens ("2 condados · 8 comunas",
  `analise-regiao-contagem`), e os condados da zona abaixo, com as linhas de sempre. O mapa do nível de grupo de uma
  planilha não existe ainda (os grupos não têm um ponto de desenho), e o atalho leva às unidades no mapa. No pedido, `base.municipios.estados` leva os valores do grupo, e `ids`,
  `code:<código>` ou `name:<nome>`.
- **Abertura:** a base do Brasil e a planilha abrem sem territórios marcados (23/10/2026); a área abre a Seleção.
- **Sem unidades marcadas,** nada é pedido ao motor, e o gráfico, o mapa e a frase-resumo da seleção anterior saem da tela;
  a área pede a escolha.

### Desfazer e Limpar seleção

Pedido do responsável (24/10/2026, segunda rodada, no lugar do Voltar só das navegações e dos Desfazer da primeira rodada): dois
controles globais, sempre à vista e lado a lado, no alto da área (`analise-controles-globais`, `role="toolbar"`), fixos ao rolar
a página (sem rolar até eles), em todas as abas, com os dados prontos. Ao lado deles, o resumo do que está na análise
(`analise-controles-territorios`).

- **Desfazer** (`analise-desfazer`, a seta curva do desfazer, ↶, o ícone universal do Ctrl+Z): um desfazer sequencial de toda a
  interação na área. Até 25/10/2026, chamava-se "Voltar" (`analise-voltar`), com a seta ←; o nome e a seta pareciam levar ao
  começo da sessão, e o responsável pediu o nome e o símbolo do desfazer (25/10/2026). Cada ação reversível guarda o estado de antes: marcar ou desmarcar territórios (uma a uma, coletivas, o × da lista
  da direita), pôr ou tirar estados como unidade ("Só o estado" e "Só os estados", desde 09/11/2026; até então, trocar o Ver
  por), abrir e fechar a lista de um estado, abrir um estado ou um município pela bolha, ir a um
  lugar pela trilha, o atalho do mapa, Limpar seleção, agrupar, editar e desfazer um conjunto, usar o resultado de "Por critérios", trocar de aba (também a ida à Seleção pelo "Alterar a seleção"), mudar
  um ajuste (o indicador, a categoria, a competência, os grupos e as faixas, o período, a visão, o intervalo da série, a
  Escolha dos territórios calculada), a régua, as condições, a ordenação, a comparação, o filtro da classe, "Mostrar só quem atende",
  os itens marcados no desenho, Limpar filtros, a escala e a vista do desenho, um pedido da conversa e a reabertura do
  Histórico. Cada Desfazer desfaz um passo, na ordem inversa, e devolve a seleção, a aba, a lista aberta, os ajustes, os filtros
  e a vista de antes; o arraste da régua, com passos seguidos em menos de 0,9 s, vira um passo só. A pilha guarda até 80 passos
  (`empilharPasso`). O botão diz o que vai desfazer no `title` e no nome acessível ("Desfazer: abrir a Análise de Tendência",
  `textoDoDesfazer`); os passos de um território só começam pelo verbo, e o nome fica como é ("Desfazer: desmarcar PARINTINS
  (AM)", "Desfazer: tirar MANAUS (AM)", "Desfazer: marcar Amazonas"); sem nada a desfazer, fica desligado, com "Nada para
  desfazer ainda". Depois de desfazer, o aviso diz o que foi desfeito ("Desfeito: limpar seleção.", `textoDoDesfeito`). O
  histórico não é o do navegador e não sai da área: recomeça com outra fonte de dados ou com Nova análise. Os passos desfeitos
  não são refeitos (não há "Refazer").
- **Limpar seleção** (`analise-limpar-selecao`, a vassoura; o nome é exatamente "Limpar seleção"): desde 05/11/2026, com a
  seleção unificada, tira a seleção inteira (a árvore, os estados como unidades, o Brasil inteiro e os conjuntos), e a unidade de
  análise volta a Municípios (`limparEscolha`; até 05/11/2026, decisão 5 de 25/10/2026, cada nível guardava a sua escolha, e o botão
  tirava só a do nível em uso, ficando desligado no nível Brasil). A base carregada e os ajustes das análises continuam. Os desenhos
  que dependem da seleção saem, a comparação sai com os itens, e o aviso diz "Seleção limpa: nenhum território na análise. A base
  de dados continua carregada. Para desfazer, use o botão Desfazer.". Sem nada marcado, fica desligado ("Nenhum território
  selecionado."). É o único "limpar a seleção" da área.
- **Limpar filtros** (`analise-limpar-filtros`, o filtro riscado, na barra das funções das análises): continua tirando a régua,
  as condições, a ordenação, a comparação, o filtro da classe e os itens marcados no desenho, sem mexer nos territórios nem nos
  ajustes; ele só aparece com algum filtro em uso, e o Desfazer devolve os filtros ("Desfazer a limpeza",
  `analise-desfazer-filtros`, saiu).
- **Fechar a lista** (`analise-grupo-voltar`, no fim da lista aberta de um estado; até 05/11/2026, "Voltar aos estados", maior e
  preenchido, quando a lista tomava o lugar da lista dos estados): só fecha a lista.

### Navegação por níveis: a trilha, a faixa do lugar e o cartão

Comando do responsável de 06/11/2026, itens 2 e 3 (`FaixaDoLugar.tsx`; as regras puras em `painelModel.ts`: `lugarDaTrilha`,
`opcoesVerPor`, `desdeDaFaixa`, `populacaoResumida`, `textoDaReferencia` e `nomeCurtoDoNivel`). Decisão do responsável da mesma
data: o todo deixa de ser uma unidade de análise e passa a ser a referência fixa de toda análise.

- **A trilha** (`analise-trilha`, logo abaixo de Desfazer e Limpar seleção, igual em todas as abas, também na Seleção): o lugar em
  uso, do todo à unidade ("Brasil", "Brasil › Pará", "Brasil › Pará › MARABA (PA)"). Cada parte (`analise-trilha-parte`, com
  `data-chave` todo, grupo, unidade ou selecao) leva àquele nível: o Brasil, ao todo, vendo por estado; o estado, a ele inteiro,
  vendo por município. A parte atual fica marcada (`aria-current="location"`); um estado só em parte ("Brasil › Pará", com
  alguns municípios do Pará) continua tocável e leva ao estado inteiro. Escolhas livres que tocam mais de um estado ficam
  "Brasil › Seleção"; tudo dentro de um estado só, "Brasil › Pará". A seleção de "Por critérios" (desde 07/11/2026,
  item 6 do comando de 06/11/2026) leva a regra na parte da seleção, "Brasil › Seleção: densidade abaixo de 0,5 em jun/2024
  (89)", enquanto a seleção for a que a regra produziu (com os conjuntos, "Seleção: densidade abaixo de 0,5, agrupados a até 200
  km entre si em jun/2024 (89)"; até o item 4.4 do comando de 07/11/2026, "… uns dos outros"). Sem nada escolhido, "Brasil", com a dica de tocar no nome ou
  usar a Seleção. Ir pela trilha é um passo do Desfazer ("Desfazer: ir para Brasil na trilha"): tocar em Brasil volta ao todo
  sem o Desfazer, e um Desfazer, em seguida, volta ao lugar de antes. A conversa que muda o que está na análise ("Mostre o Pará")
  move a trilha do mesmo jeito. Com dois níveis de grupo numa planilha (desde 07/11/2026, parte C2 do item 1), a trilha passa
  pelo grupo de cima (`data-chave="regiao"`): "Solária › Zona Serrana › Alto Vésper › Vesperina" (no comando, "Portugal › Norte
  › Braga › Barcelos"); a zona inteira, ou tudo dentro de uma zona só, é "Solária › Zona Serrana" (em parte, tocável, como o
  grupo); tocar na zona leva às comunas dela, com o aviso "Zona Serrana: todas as comunas dela." (de 07 a 09/11/2026, o "Ver
  por" dentro da zona tinha o condado e a comuna; desde o comando V22, "Só o condado" e "Só os condados" na árvore); a faixa mostra os números da zona, pelas comunas (`POST /api/painel/lugar` com `regiao`), e o
  todo como referência. Numa planilha, a trilha começa no nome do todo do painel Colunas ou, sem ele, em "Toda a base"
  (desde 07/11/2026; antes, "Toda a planilha"). Com a coluna-mãe, a trilha de uma planilha também passa pelo grupo ("Solária ›
  Norte", "Solária › Norte › comuna", desde 07/11/2026; antes, sem o grupo); tocar no todo leva a todas as unidades (na base do
  Brasil, ao todo vendo por estado), e o aviso diz "Solária: todas as comunas."
- **A faixa do lugar** (`analise-faixa`, no alto de todas as abas de análise, com `data-lugar` e `data-grupo`): o nome do lugar,
  a competência (no formato curto do resumo da fonte, "jun/2024") e, de 06 a 09/11/2026, o Ver por; no todo, os números do Brasil: profissionais (502.495 médicos em junho de 2024), a população em poucas
  palavras ("212,6 milhões", com o número inteiro ao lado), a densidade por 1.000 habitantes (2,36) e a variação da densidade
  desde o primeiro dos últimos 4 períodos anuais até a competência da análise ("Desde jun/2021", a mesma janela com que a
  Tendência abre; sem 4 períodos anuais, a variação não aparece). Num estado, os números dele (o Pará: 10.307 médicos, 1,19) e,
  abaixo, o todo como referência ("Pará 1,19 · Brasil 2,36", `analise-faixa-referencia`); numa seleção livre, só a referência do
  todo, sem nenhuma soma. Os números vêm prontos do motor (`POST /api/painel/lugar`, [Painel integrado](PAINEL_INTEGRADO.md)):
  o Brasil pela fonte nacional (BR-POP-JUNHO-1) e o estado pela contagem estadual de médicos únicos (UF-CONTAGEM-ESTADUAL-1),
  nunca a soma dos municípios; a variação é a do motor (CAP-TMP-01). Pôr ou tirar os estados como unidade não os pede de novo. Cada número
  (`analise-faixa-numero`) leva `data-chave` e `data-valor` (o valor do motor, em precisão integral). Desde 07/11/2026 (item 1.4
  do comando), também numa planilha: o todo pelo nome (ou "Toda a base") e o grupo da coluna-mãe, com os números do motor pelas
  unidades e a linha `analise-faixa-origem` (`data-origem`) que diz de onde vem o total: "Total: pessoas únicas, pelo
  identificador individual (quem atua em mais de uma comuna conta uma vez)." ou "Total: a soma das comunas.", com a ressalva da
  soma; no gráfico, a linha tracejada do todo ("Solária 1,52"). Desde 07/11/2026 (item 1.4c do comando), o total do todo
  pode ser **informado pela pessoa** no painel Colunas ("Total do todo (opcional)": `colunas-total-quantidade`, e, com ele,
  `colunas-total-competencia` e `colunas-total-fonte`): sem o identificador individual, ele fica no lugar da soma, só no todo e
  só na competência indicada; a faixa diz "Total: informado por você (fonte: …), sem validação externa; a população é a soma
  das comunas." (`data-origem="informado"`), e a linha do todo usa o mesmo total. Os grupos continuam pelas unidades; noutra
  competência, a soma; com o identificador, as pessoas únicas (a ordem do comando).
- **O cartão do território** (`analise-cartao`, no lugar dos números da faixa, no nível da unidade): a quantidade e a população
  da unidade e as barras da densidade dela, do estado e do Brasil (`analise-cartao-barra`, com `data-chave` unidade, grupo e
  todo; o comprimento acompanha o valor do motor, sem classe nem posição); na Análise Espacial, também a distância até a
  referência mais próxima. Com um território só, a Distribuição mostra o cartão no lugar do gráfico (`analise-cartao-no-lugar`), e
  o mapa continua mostrando onde ele fica.
- **As linhas de referência:** no gráfico, a linha do todo fica tracejada, com o nome e o valor ("Brasil 2,36",
  `analise-contexto-brasil`); dentro de um estado, também a linha dele ("Pará 1,19", `analise-linha-grupo`). Na Série temporal
  da Tendência, as linhas tracejadas do Brasil e do estado (`analise-serie-referencia`), com os valores de cada competência
  (só na densidade). Todos os valores, do motor.
- **Vendo por estado:** o mapa existe (cada estado é uma bolha no ponto de desenho calculado no servidor; seção "Vista do
  desenho" e [Mapa da página única](MAPA_DA_PAGINA_UNICA.md)); a Análise Espacial mostra só "A Análise Espacial mede distâncias
  entre municípios." e o botão "Ver os municípios destes estados" (`analise-espacial-grupos`, `analise-espacial-ver-unidades`),
  que põe os municípios desses estados no lugar deles (desde o comando V22; antes, trocava o Ver por) e abre a Escolha dos
  territórios; o gráfico, o título e os ajustes não aparecem nessa aba.
- **Os estados em tela estreita** (06/11/2026, item 7 do comando; `ListaDosGrupos.tsx`): no celular (até 639 px, `useNarrow`),
  vendo por estado, a Distribuição mostra por padrão a lista ordenada (`analise-lista-grupos`): uma linha por estado
  (`analise-lista-grupo`, a linha inteira é o alvo do toque, 40 px), na ordem do motor (`ordem_do_indicador`, CAP-SUB-02, sem
  mostrar as posições; resposta do responsável na consulta da mesma data, "Ordem do motor"), com a sigla (ou o nome, sem sigla),
  um ponto na escala do indicador (a partir do zero), o valor e a marca tracejada do todo, com "Brasil 2,36" no alto
  (`analise-lista-todo`). Tocar numa linha desce até o estado. O controle "Lista | Bolhas" (`analise-grupos-vista`) troca para as
  bolhas. Nas bolhas dos estados (no computador e no celular), os nomes ficam só nos destaques: os 3 maiores e os 3 menores pela
  ordem do motor, com os empates no corte (`destaquesDaOrdem`), os marcados e o tocado (antes, as 27 siglas ficavam sempre à
  vista); o nome deslocado para não cobrir outro ganha a linha guia até a bolha (`analise-rotulo-guia`), e o contorno dos rótulos
  é de 3 px, opaco, na cor da superfície do gráfico, nos modos claro e escuro, como os outros rótulos do desenho (desde
  18/11/2026, AJ-13: sobre uma bolha de tom parecido, a leitura depende dele; de 06/11/2026 até então, era fino, 2 px, e
  translúcido, a 60%; antes, 3 px opacos).
- **O destaque da resposta de valor** (06/11/2026, item 4.2): a pergunta "Quantos médicos tem em Marabá?" não muda a análise; a
  conversa responde com os números do motor e pede o destaque (`destacar`), e a área põe o lugar em destaque no gráfico em uso
  (o anel e o nome, com as demais bolhas esmaecidas; `data-realce` na bolha) e no mapa (o anel e o nome dos marcados), enquanto a
  análise não muda. "Abrir" e "Ir para" levam a trilha ao lugar, com a mesma referência na Análise Espacial; a conversa só diz
  "Abri MARABA (PA)." com o lugar conferido na tela (a trilha e os itens do gráfico, `lugarConfere`).
- **A proteção** (06/11/2026, item 4.6): quando o resultado à vista é de outra seleção — o cálculo da seleção em uso ainda não
  chegou (depois de 0,7 s, para não piscar a cada mudança) ou falhou —, a aba diz de que lugar ele é ("Esta análise ainda é do
  Pará: o cálculo da seleção em uso ainda não chegou.", `analise-desatualizada`, `deOndeEhOResultado`), com "Atualizar"
  (`analise-atualizar`, que pede de novo), e o desenho fica esmaecido (`data-desatualizada`), em vez de exibi-lo como atual.
- **Até 06/11/2026:** com a unidade de análise Brasil (decisões D3 e D4, 24/10/2026), a análise usava o país inteiro como uma
  unidade (`nivel: "brasil"`): uma bolha, a Tendência nacional, sem Grupos e faixas, com as funções desligadas, exceto Exportar, e o
  mapa e a Análise Espacial desligados ("O Brasil, como unidade, não tem um ponto no mapa…"). A interface não oferece mais esse
  nível: uma análise guardada com ele reabre no todo, vendo por estado, e o pedido da conversa pelo Brasil leva ao mesmo lugar. O
  motor continua aceitando `nivel: "brasil"` na API ([Painel integrado](PAINEL_INTEGRADO.md)). Os totais individualizados (o
  total nacional ao lado dos municípios, com o Brasil inteiro marcado) continuam.

## Abas, apresentação e ajustes de cada análise

Desde 23/10/2026, uma linha de abas (`role="tablist"`, "Seleção de territórios e análises"): a Seleção de Territórios e as
quatro análises, nesta ordem e na mesma linha (no celular, roláveis). Desde 24/10/2026, as abas aparecem só com os dados
prontos. A aba escolhida se liga a um painel colado nela (`analise-aba-painel`, `role="tabpanel"`, com `data-aba`), que começa
pela **apresentação** (`analise-apresentacao`): um título e um ou dois parágrafos, em linguagem simples, só sobre o que a área
faz, com os nomes territoriais da fonte (municípios e estados; distritos e províncias…), sem códigos internos. Na Análise de
Tendência, a apresentação lista o que significa cada classe (`analise-apresentacao-classes`, "O que significa cada classe").
Depois da apresentação, nas análises, vêm os ajustes (`analise-ajustes`, com `data-familia`), só o que vale para aquela análise,
e o resumo da seleção.

**"Entenda esta análise"** (24/10/2026): nas quatro análises, a apresentação fica num bloco recolhível (`analise-entenda`, um
`<details>` com o botão `analise-entenda-botao`), recolhido por padrão desde a primeira visita (25/10/2026, pedido do
responsável, para não ocupar espaço; antes, abria na primeira visita de cada aba, menos na Tendência), para os resultados
ficarem no alto; se a pessoa o abre ou fecha, a aba guarda a escolha na sessão. Na Seleção de Territórios, a orientação curta
continua sempre à vista.

**Toda aba abre** (23/10/2026), mesmo a de uma análise que não pode ser executada com os dados: as abas não ficam mais
desabilitadas (`data-disponivel` diz se a análise se executa). Nesse caso, o painel mostra a apresentação e o motivo
(`analise-familia-motivo`, "Indisponível com estes dados: …", com "Enviar meus dados" quando é o caso e "O desenho abaixo
continua com a <análise>"), sem os ajustes, e o desenho fica com a última análise executada; nada é pedido ao motor. Exemplo: a
Análise de Rotatividade com a base do Brasil, que tem contagens e não pessoas identificadas.

| Análise | Ajustes dentro dela |
|---|---|
| Análise de Distribuição | Indicador, Categoria (com mais de uma), Competência, Grupos e faixas |
| Análise Espacial | Indicador, Categoria, Competência, Territórios (a frase da consulta calculada, ou "nenhuma ainda", e o botão "Escolha dos territórios", que abre a janela) |
| Análise de Tendência | Indicador, Categoria, Período (Anual ou Semestral, com as 4 competências usadas; abre no Anual; o ritmo que a base não tem fica desligado, com o motivo) e Visão (Tendência, no quadro de setas, Trajetória e Série temporal; "Primeira", "Última" e "Reproduzir" só na Trajetória). Na Série temporal, o Intervalo da série no lugar do Período |
| Análise de Rotatividade | Períodos inicial e final da coorte e Categoria, sem indicador |
| Vendo por estado (E1), na Distribuição e na Rotatividade (que espera os municípios) | Indicador, Competência, Grupos e faixas (o desenho é a distribuição); na Tendência, os da Tendência; na Análise Espacial, nenhum: só a mensagem e o botão "Ver os municípios destes estados" (06/11/2026) |

O texto das apresentações tem medida de leitura limitada, entrelinha folgada, justificação com hifenização na tela larga (no
celular, alinhado à esquerda) e a mesma hierarquia em todas as abas.

- **Indicador** (Densidade ou Quantidade): um só para todas as abas. A escolha acompanha a pessoa ao trocar de aba e fica sempre
  à vista; quem escolheu Quantidade na Distribuição encontra Quantidade marcada na Tendência. Numa planilha sem população, o
  botão Densidade fica desligado, com o motivo à vista e no `title` ("Sem população na planilha: só a quantidade."): o motor
  recusa a densidade sem população.
- **Categoria:** quando a fonte tem mais de uma, fica junto do indicador.
- **Competência:** na Distribuição, na Análise espacial e nos estados (a mais recente, dita no título).
- **Escala:** sai dos ajustes, porque muda só o desenho ("como ver"): fica na barra das funções, junto da escolha da vista, e
  aparece só quando se aplica (no gráfico, fora da Rotatividade, do quadro de setas e da visão Série temporal; o mapa não tem
  escala própria). É linear, a
  partir do zero; a logarítmica fica só por escolha da pessoa e só com todos os valores positivos (Parte 13, L1994). A escala
  logarítmica automática de 22/10/2026 saiu.

O que cada análise mostra:

- **Distribuição** (base, sempre ativa): grupos por posição (nenhum, quartis, quintis ou decis; CAP-DIS-02) ou faixas digitadas
  pela pessoa (CAP-DIS-03, limites como "0; 1; 2; 5"). O grupo e a faixa de cada bolha, os cortes e as contagens vêm do motor.
  Até cinco grupos ganham cor; nos decis, só as linhas de corte.
- **Análise espacial:** acrescenta o eixo X, a distância em linha reta (km) de cada município da base até a referência mais
  próxima. Desde 27/10/2026 (comando Seleção de Territórios), a janela **"Escolha dos territórios"**
  (`EscolhaDosTerritorios.tsx`, `analise-referencia`; no lugar do painel "Território de referência" de 24/10/2026) escolhe a
  referência. **Uma seleção só** (06/11/2026, item 4.1 do comando de navegação por níveis): a base é sempre a seleção em uso,
  a da trilha e da Seleção de Territórios, para todas as abas e para a conversa. A aba Base mostra a seleção
  (`territorios-base-selecao-texto`, "A base é a seleção em uso, a da Seleção de Territórios: …"), com "Alterar a seleção"
  (`territorios-base-alterar`, que leva à Seleção), os filtros sobre ela (densidade, população, quantidade) e quantos entram,
  sem "Partir de" nem "Escolher" (de 27/10 a 06/11/2026, base e referência tinham o mesmo seletor em três etapas, e a Análise
  Espacial podia calcular com uma base diferente da seleção, o que deixava o título e o gráfico num lugar e a seleção noutro).
  As equivalências: partir do país é ficar no todo, vendo por município; partir de um estado, descer até ele; regiões e
  combinações, a Seleção de Territórios (`baseNaSelecao`, `selecaoDaBase`, `consultaNaSelecao`). Sem a seleção, a base fica
  incompleta ("Base incompleta: escolha os municípios na Seleção de Territórios."), "Calcular" fica desligado e nada é pedido
  ao motor (`semTerritorios`). A janela abre sozinha ao entrar na análise sem consulta calculada e pelo botão "Escolha dos
  territórios" dos ajustes (`analise-referencia-escolher`), ao lado da frase da consulta calculada (`analise-referencia-resumo`;
  antes do primeiro cálculo, "nenhuma ainda"). Desde 28/10/2026, a conversa também preenche a consulta inteira (campo
  `consulta` do comando, conferido por `lerConsulta`): "o de menor densidade e o mais próximo dele com densidade de no mínimo
  1,5 por mil habitantes" calcula a Análise Espacial com o extremo do gráfico como base e a condição na referência, como se a
  pessoa tivesse feito a escolha na janela; desde 06/11/2026, a base pedida que não é a seleção (o extremo, os citados pelo
  nome, um estado, o país) vira a seleção, e a trilha a acompanha, e a referência que partia da seleção passa a nomear a de
  antes (o estado inteiro, o país ou os municípios dela), para continuar a mesma; sem seleção antes, ela continua na seleção,
  com o aviso "A Escolha dos territórios parte da seleção prévia: …". A área envia a consulta em exibição à
  conversa (`painel_consulta`), para "e em todo o país?" trocar só de onde a referência parte. De cima para baixo:
  1. **Contexto** (`territorios-contexto`), embaixo do título: "Categoria profissional: Médicos · Competência: junho de 2024".
  2. **Frase-resumo** fixa (`territorios-frase`), lida da consulta inteira por modelo (`fraseDaConsulta`, nunca pelo LLM):
     "{Base} → referência: {Referência}", como "Municípios do Norte com densidade abaixo de 0,5 → referência: o mais próximo
     de cada um, entre os municípios do Acre com densidade acima de 2". Cada trecho é um botão que abre a aba dele
     (`territorios-frase-base` e `territorios-frase-referencia`); o lado incompleto vira "base incompleta" ou "referência
     incompleta", destacado (`data-incompleta`). Na base, desde 06/11/2026, "Municípios da seleção prévia com {filtro} e
     {filtro}" (até essa data, "Municípios {de onde} com {filtro} e {filtro}" e, no modo marcados, os nomes). Na referência, desde 27/10/2026 (a pedido do responsável: "o mais próximo da Bahia"
     parecia o mais próximo do estado, e não de cada município da base), sempre de quem é a mais próxima e entre quais:
     "o mais próximo de cada um, entre os municípios {de onde} com {filtro}", com {de onde} "do Acre", "do Norte e do Nordeste",
     "da seleção prévia" ou "de todo o país" (numa planilha, o todo pelo nome, "da Solária", ou "de toda a base"; até 07/11/2026, "de toda a planilha") e, conforme a base, "do mesmo estado" ou "da
     mesma região" (numa planilha, "da mesma {grupo}"); com um marcado, o nome dele (conforme a base, "MANAUS (AM), para os
     municípios do mesmo estado"); com mais, "o mais próximo de cada um, entre MANAUS (AM) e BELEM (PA)" (conforme a base,
     com ", no mesmo estado" ou ", na mesma região"). Antes, "o mais próximo do Acre com densidade acima de 2", "o mais próximo,
     em qualquer estado" e "o mais próximo com densidade acima de 1,5, na mesma UF".
  3. **Abas** "1 Base" e "2 Referência" (`territorios-aba-base` e `territorios-aba-referencia`; as setas do teclado trocam),
     cada uma com um status curto (`territorios-status-base` e `territorios-status-referencia`): a contagem final do motor
     ("40 municípios" na base; na Referência, desde 27/10/2026, como candidatos: "175 candidatos") ou "incompleta". Só a aba
     ativa aparece; não há aba Distância.
  4. **Rodapé** (`territorios-rodape`): "Calcular" (`territorios-calcular`) e a linha de estado (`territorios-estado`): "A
     consulta mudou. Calcule para atualizar."; com algo pendente, o motivo ("Base incompleta: escolha ao menos uma região.") e
     "Calcular" desligado; com o resultado à vista, "Resultado em dia com a consulta.".

  O seletor de cada lado (`territorios-base-*` e `territorios-referencia-*`), com a contagem do motor depois de cada etapa
  (`contagem-partir`, `contagem-filtros` e `contagem-final`):
  1. **Partir de** (`partir-menu`): "Todo o país" (numa planilha, o nome do todo ou "Toda a base"; até 07/11/2026, "Toda a planilha"), "Uma região" e "Mais de uma região" (os
     botões das cinco regiões, `regiao-opcao`; só na base do Brasil), "Um estado" e "Mais de um estado" (os botões com as
     siglas, `uf-opcao`; numa planilha, os grupos dela) e "Seleção prévia (N)", a escolha da Seleção de Territórios, com os
     nomes (`selecao-previa`; com territórios selecionados, é a opção inicial da base; senão, todo o país). Só na referência, o
     grupo **"Conforme a base"**: "Mesma UF de cada município da base" e "Mesma região de cada município da base", com a
     explicação (`conforme-a-base`: "Para cada município da base, só conta referência no próprio estado. Ex.: um município do
     Acre só procura referência no Acre. É diferente de escolher um estado, que vale igual para todos os municípios da
     base."). A base não tem opções relativas.
  2. **Filtrar por** (opcional; os filtros valem juntos, E), igual nos dois lados: "+ Densidade", "+ População" e "+
     Quantidade" (`mais-densidade`, `mais-populacao` e `mais-quantidade`). Cada linha (`filtro`, com
     `data-indicador`) tem o indicador, o operador ("abaixo de", "até", "acima de" ou "a partir de"), o valor com a unidade
     (por 1.000 hab., habitantes ou profissionais) e o botão de remover; repetir o indicador faz uma faixa ("densidade a
     partir de 0,5 e abaixo de 1"). A densidade aceita vírgula decimal ("2,36"); a população e a quantidade, só inteiros não
     negativos ("50.000" vale 50 mil); o filtro sem valor não corta nada e deixa o lado pendente ("preencha o valor do
     filtro"). O texto de apoio: "Densidade é profissionais por 1.000 habitantes. Os filtros valem juntos (E); OU e NÃO ficam
     em Critérios combinados." Até 12 filtros por lado. O filtro de distância da base ("+ Distância", com "acima de" ou "até",
     em km), de `63d492c`, saiu no mesmo dia, a pedido do responsável: a distância até a referência mais próxima de
     cada município da base aparece no eixo X do resultado, e as Condições filtram por ela ("distância à referência mais
     próxima > 300 km", com os três estados).
  3. **Escolher:** "Todos que atendem (N)" (`todos`) ou "Só os que eu marcar" (`marcados`) (com uma unidade de nome feminino,
     desde 28/10/2026, "Todas que atendem (N)" e "Só as que eu marcar"), com a busca pelo nome (`busca`) e a
     lista só de quem passou pelas etapas 1 e 2, com o estado e a densidade (`lista` e `lista-opcao`; até 100 à vista, com
     "Mostrando 100 de N: use a busca pelo nome."); os marcados viram botões removíveis (`marcado`), e o que deixa de passar
     pelas etapas 1 e 2 fica riscado e não entra.

  Embaixo de cada aba, a prévia (`previa`): "N municípios entram na base: …" ou, na Referência, "N candidatos a referência:
  …" (até 27/10/2026, "N municípios podem ser referência: …"), com os primeiros nomes. **Candidatos e referências usadas**
  (27/10/2026, a pedido do responsável: com PILAO ARCADO (BA) sozinho na base, "175 municípios" na aba Referência parecia a
  referência, quando só o mais próximo de cada município da base é usado): o conjunto de referências (CAP-REF-01) é dito como
  candidatos, e a linha `territorios-referencia-usadas`, embaixo da prévia, diz a regra antes do cálculo ("Para cada município
  da base, só o candidato mais próximo fica como referência."; conforme a base, ", entre os do mesmo estado") e, com o
  resultado em dia, quais o motor usou (`referencia.membros`, CAP-ESP-02): "Ficou como referência 1 dos 175 candidatos:
  ITAGUACU DA BAHIA (BA), o mais próximo de PILAO ARCADO (BA)." ou, no exemplo do comando (Norte abaixo de 0,5; Acre acima
  de 2), "Ficaram como referência 2 dos 3 candidatos: CRUZEIRO DO SUL (AC) e RIO BRANCO (AC), cada um o mais próximo de algum
  município da base." (sem candidatos, "Sem candidatos, nenhum município da base tem referência."). Na aba Referência, também a nota "Distância em linha reta
  (geodésica) até a referência mais próxima de cada município da base." (`territorios-nota-distancia`), a nota TPL-11 e as
  faixas de distância opcionais (CAP-ESP-03, `analise-faixas-distancia`). Toda contagem, prévia e lista vem do motor (`POST /api/painel/territorios`, pedida 250 ms depois
  da última mudança); a tela não seleciona, não conta e não mede distância. A consulta é um objeto só e serializável
  (`ConsultaTerritorios`, a fonte de verdade da janela e do estado salvo), e "Calcular" a leva ao motor em `options.consulta`:
  é um passo do Desfazer ("Calcular a escolha dos territórios"), e a comparação de antes sai (a base pode mudar). A janela não
  tem OU nem NÃO (ficam em Critérios combinados), ranking ou "os N primeiros", filtro de distância, o "mais distante" (saiu em
  27/10/2026, por decisão do responsável) nem outra distância que não a geodésica.

  O motor seleciona a base e a referência pela consulta (CAP-SUB-01, o E trivalente) e mede, para cada município da base, a
  geodésica até a referência mais próxima, **nunca ele mesmo** (CAP-REF-01 e CAP-ESP-02), com os empates; só a base entra no
  gráfico (as referências não são itens). Com "Conforme a base", a referência de cada município é procurada só no estado (ou
  na região) dele. Sem referência no próprio recorte, a distância fica não avaliável, com o motivo ("Sem referência no recorte:
  nenhum outro município da referência no mesmo estado (Roraima) em junho de 2024 (DEPENDENCIA_NAO_AVALIAVEL,
  CONJUNTO_REFERENCIAS_VAZIO)"), nunca zero: o município continua na base, com a distância não avaliável; fica fora do gráfico
  (sem posição no eixo da distância, dito no aviso "Fora do gráfico") e, no mapa, no lugar dele (com o filtro de distância de
  `63d492c`, ele saía da base e era listado no aviso
  `analise-sem-referencia-no-recorte`, que saiu com o filtro). Quando nenhum município da base fica com referência, o aviso
  `analise-ref-sem-resultado` diz o que aconteceu ("Nenhum município pode ser referência com esta escolha dos territórios: não
  há referência. Mude a aba Referência." ou as causas possíveis), com "Mudar a escolha dos territórios"
  (`analise-ref-sem-resultado-mudar`). Um conjunto (de "Agrupar territórios" ou de "Por critérios") tem a distância pelos membros
  (desde 07/11/2026, itens 6.1 a 6.6 do comando de 07/11/2026; antes, "Distância não se aplica ao conjunto"): cada membro vai até a
  sua referência mais próxima (CAP-ESP-02, com os empates), e o conjunto mostra a menor dessas distâncias, com a referência desse
  membro como a referência do conjunto (no empate entre membros, o de menor código), e a maior (o membro mais distante de uma
  referência), sem ponto único nem centroide; com algum membro sem a distância, o conjunto fica sem ela, com o motivo ("o membro …
  não tem a distância até a referência mais próxima…"), como com a referência fixa. Os membros entram no cálculo mesmo fora da
  base (eles saem dela quando o conjunto fica no lugar deles). A aba Base mostra os conjuntos da seleção
  (`territorios-base-conjuntos`: eles entram inteiros, e os filtros da aba Base valem só para as unidades), e uma seleção só com
  conjuntos vale como base ("A base são os conjuntos da seleção em uso."). Na tela, o conjunto mostra a referência como as
  unidades: no gráfico, a linha do membro mais próximo ao mais distante; no mapa, a ligação até a referência sai do membro mais
  próximo; na dica, "Referência mais próxima" e "Membro mais próximo da referência"; nos Detalhes, a distância ("12,50 a 40,25") e
  a referência. Desde 08/11/2026 (comando de 08/11/2026, item 1; antes, os conjuntos ficavam fora delas), o conjunto entra nas
  faixas de distância, na ordenação pela distância e nas condições de distância pela menor distância (a do membro mais próximo),
  nos dois modos, entre as unidades, com a marca e as contagens por tipo (seção "Funções"). Um pedido
  da conversa por critério ("use como referência o município de maior densidade") abre a janela na aba Referência com o filtro
  do atributo citado e, desde 25/10/2026 (decisão 4), o operador do "maior" ou "menor" ("acima de" ou "abaixo de"), sem valor: o
  valor fica com a pessoa, e nada é escolhido pela posição na ordem (CAP-REF-01 pede uma condição; CAP-SUB-01). Uma
  referência pelo nome, vinda da conversa ("distância até Manaus"), vira os marcados da Referência, a partir do país, e a base
  continua a da consulta (sem ela, a seleção prévia).

  **Base e referência no desenho** (25/10/2026, pedido do responsável; desde a Escolha dos territórios, a base é a da
  consulta): cada município da base aparece ligado à sua referência mais próxima. A referência entra como bolha de contexto
  (`analise-referencia-da-base`, uma por referência, com `data-bases`), círculo claro com a mira, no início do eixo (0 km), na
  altura do indicador dela e com o tamanho pela população dela, com os valores do motor (`referencia.membros`), o nome "·
  referência" e a dica própria ("Referência mais próxima de …", com população, profissionais, densidade e a distância até cada
  município ligado a ela, até 4); uma linha tracejada (`analise-ligacao-base`, com `data-base` e `data-referencia`) liga cada
  município à sua referência, e a distância entre os dois no eixo horizontal é a própria distância; no empate, uma linha até
  cada referência empatada (CAP-ESP-02). Até 12 municípios ligados têm o nome à vista (e até 12 referências de contexto); com
  mais, a dica. O gráfico desenha no máximo 30 ligações, das bolhas à vista (dentro da régua e dos filtros), as marcadas
  primeiro. A bolha de contexto não conta na frase-resumo, nos grupos, na régua, nos filtros, na tabela nem no CSV, e o
  município da base que também é referência de outro continua com a sua própria bolha. Acima do desenho, `analise-par-base`
  diz, com um município na base, "Base: BOA VISTA (RR) · referência mais próxima: PRESIDENTE FIGUEIREDO (AM), a 543,82 km em
  linha reta." (sem referência, o motivo do motor) e, com mais, "Base: 15 · cada um ligado à sua referência mais próxima por
  linha tracejada: …" (numa planilha de comunas, desde 28/10/2026, "cada uma ligada"), com os quatro primeiros pares (base → referência, distância) e quantos faltam; quando o gráfico liga
  menos do que os pares com referência, diz quantas ligações desenha; com vários e nenhum com referência, a linha sai (o aviso
  `analise-ref-sem-resultado` diz o motivo). O botão `analise-par-base-mudar` reabre a janela. No mapa, as ligações dos
  marcados vêm primeiro, depois as dos outros municípios da base, e a referência fica no quadro, com o nome. Os territórios
  base escolhidos um a um no painel (25 e 26/10/2026, só estado visual, com o anel e o esmaecimento das demais bolhas) saíram:
  escolher só alguns é a etapa "Escolher" da base, que o motor calcula. A nota TPL-11 aparece sempre junto. Nos estados, a
  família espera a escolha de municípios (os estados não têm coordenadas). A disponibilidade vem do motor
  (`disponibilidade.espacial`): numa planilha sem coordenadas ou sem um referencial aceito (SIRGAS 2000 ou WGS 84), a aba abre
  com a apresentação e o motivo do motor, sem os ajustes; quando o motor pede a escolha do referencial, a tela mostra as opções
  que ele mandar.
- **Tendência:** desde 24/10/2026, o campo **Período** (`analise-periodo-anual` e `analise-periodo-semestral`) escolhe o ritmo, e a
  janela são os **últimos 4 períodos** dele, contados da competência mais recente: o mínimo de DA-15 (4 períodos, 3 avanços).
  Desde a segunda rodada de 24/10/2026 (pedido do responsável, no lugar de "sem ritmo padrão"), a análise **abre no Anual**
  (`janelaPadrao`), à vista no campo, e a pessoa pode trocar pelo Semestral; sem o anual na base, abre no único ritmo que ela
  tem (RQ-GOV-14: um só valor aplicável resolve o parâmetro); sem nenhum, nada de tendência é pedido, e o aviso diz "Escolha o
  período da tendência, anual ou semestral: a análise usa os últimos 4 períodos.". Ao abrir a aba, a vista do desenho é o
  **Gráfico** (o mapa continua como alternativa, na barra do desenho). No anual, a cada passo vale a competência mais perto de
  12 meses antes; no semestral, de 6 meses antes, com folga de 2 meses (de janeiro a junho são 5 meses; de junho a janeiro, 7).
  Na base do Brasil: anual = 06/2021, 06/2022, 06/2023 e 06/2024; semestral = 01/2023, 06/2023, 01/2024 e 06/2024. Sem 4 períodos
  assim (por exemplo, uma planilha só com junhos, no semestral, ou com um ano faltando, no anual), o ritmo fica desligado, com o
  motivo à vista. O texto do campo (`analise-periodo-texto`) lista as 4 competências usadas. Os atalhos "Últimos 4 junhos",
  "Série anual de junho" e "Todas as competências" e o painel que marcava as competências uma a uma saíram. Não há janela
  longa nem outra janela: a conversa pede o ritmo ([conversa no gráfico](CONVERSACAO_INCREMENTO_FN.md)), e uma janela que chegue
  à tela por ela (ou por outra rota) vale pelo ritmo dos intervalos dela (cerca de 12 meses entre as competências, o anual;
  cerca de 6, o semestral, com a mesma folga) e passa a ser os últimos 4 períodos desse ritmo, com o aviso "A tendência usa os
  últimos 4 períodos …"; sem ritmo, a janela não muda e o aviso pede a escolha (`janelaPeloRitmo`). A janela só vale para a
  tendência: a rotatividade usa os períodos da coorte, e as outras análises, uma competência. O método não muda (CAP-TEN-01).
  **Layout** (segunda rodada de 24/10/2026): os controles (os ajustes da aba) em cima; logo abaixo, a área principal, com as
  ferramentas (régua, condições, ordenação, comparação) e o desenho em destaque; à direita, o painel **"Como ler"**
  (`analise-tendencia-lateral`, `analise-explicacao`), com o subtítulo e a frase-resumo do motor, as contagens por classe, a
  legenda e, no quadro de setas, o ritmo de variação da linha escolhida; o painel de uma função aberta fica por cima dele. Entre os
  dois, a **divisória** (`analise-divisoria`, `role="separator"`) muda a largura do painel: arrastando com o mouse ou o dedo,
  ou com as setas do teclado com o foco nela (Shift para passos maiores; Home e End vão aos limites), entre 240 px e a metade
  da área (no máximo 620 px; 340 px de início). Abaixo de 1.024 px, sem a divisória, o painel vai para baixo do desenho.
  **"Entenda esta análise"** começa recolhido desde a primeira visita, como nas outras análises, para o desenho ficar no alto.
  As visões, nesta ordem (`analise-visao-classes`, `analise-visao-mudanca` e `analise-visao-series`; os nomes de antes, Classes,
  Mudança e Séries, saíram); trocar de visão não refaz a seleção nem os ajustes:
  - **Trajetória** (no lugar da Mudança): entre a primeira e a última competência da janela (CAP-TMP-01), o cometa e a cor
    divergente contínua: azul é aumento, laranja é redução, cinza é sem mudança (V-05; nunca "crescimento"). Desde a segunda
    rodada de 24/10/2026, os períodos do meio da janela aparecem como pontos pequenos no caminho do rastro
    (`analise-trajeto-ponto`), com os valores observados do motor (sem imputar o período sem valor; sem a variação do motor,
    não há caminho, RQ-REP-15), e a dica lista o valor de cada período do meio, com ▲, ▼ ou ► desde o anterior. "Primeira" e
    "Última" alternam as posições; "Reproduzir" desliza as bolhas da primeira à última (com movimento reduzido ou no modo leve,
    o botão vira "Ir para a última", sem animação).
  - **Tendência, no quadro de setas** (24/10/2026, no lugar das bolhas; `PainelSetas.tsx`, `analise-setas`): como um painel de
    cotações, uma linha por unidade (`analise-seta-linha`), com o nome, o desenho dos períodos (um ponto por observação do
    motor e uma seta por avanço, `analise-seta`, com o sinal da velocidade do motor: para cima é alta, em azul; para baixo, queda,
    em laranja; para o lado, pausa, em cinza), o último valor e a variação entre o primeiro e o último período (CAP-TMP-01, do
    motor, com ▲ ou ▼) e a classe do motor, com o ícone da família, na coluna **"Tendência"** (desde a segunda rodada de
    24/10/2026, no lugar de "Classe (do motor)"; nenhum texto da interface fala em "motor"). A tela só posiciona e ordena: a classe e o sinal de cada seta
    são do motor (RQ-REP-02). Cada linha tem a própria escala vertical (o desenho mostra o caminho; os valores ficam ao lado, na
    dica e na tabela), com amplitude mínima de 5% do maior valor, para uma variação ínfima não parecer um salto. As linhas vêm
    agrupadas pela classe, na ordem da SPEC (os não avaliáveis no fim), e, dentro dela, pela variação, da maior para a menor; com
    a Ordenação em uso, pela posição do motor; com as Condições, a situação aparece ao lado do nome. São 50 linhas por página
    (`analise-setas-paginas`). A dica (`analise-seta-dica`), no mouse e no foco, lista cada período com o valor e o avanço até
    ele, a variação e o que a classe quer dizer; Escape fecha. Clicar na linha (ou Enter) escolhe a unidade, para Comparar e
    para o ritmo de variação dela no painel "Como ler" (antes, na visão Séries). **Ritmo de variação** (05/11/2026, no lugar do
    título "Velocidades de …"; `analise-velocidades`): o título "Ritmo de variação — " com o nome da própria linha (do município,
    do estado ou do conjunto; nunca um nome fixo), a classe da tendência, a explicação "Mostra quanto o indicador aumentou ou
    diminuiu, em média, por unidade de tempo entre os períodos observados. A comparação entre os intervalos permite identificar
    aceleração, desaceleração ou mudança de direção.", as barras e a lista das velocidades do motor, sem mudança, cada uma com o
    intervalo efetivo entre as duas observações ("+0,05 por 1.000 habitantes por mês, em média, de 06/2023 a 06/2024 (12 meses
    entre as observações)"; `data-meses`) e, com observações a mais de um mês uma da outra, a nota "As observações não são
    mensais: cada valor é a variação média por mês dentro do intervalo entre duas observações, e não uma variação observada mês a
    mês." O método (CAP-TEN-01), os valores, as classes e a unidade de tempo não mudam, e os campos internos continuam
    `velocidades`; no CSV, a coluna passa a se chamar "Ritmo de variação (variação média por unidade de tempo em cada
    intervalo)". No painel, a
    contagem por classe do motor, que também filtra (cada contagem traz no `title` o que a classe quer dizer), a legenda das
    setas (`analise-setas-legenda`) e a das famílias com as contagens. O eixo mostra os 4
    períodos. No lado a lado, a linha sob o mouse destaca o ponto no mapa, e o contrário também. A escala (linear ou logarítmica) não se
    aplica ao quadro.
  - **Classes explicadas** (23/10/2026; linguagem revista em 24/10/2026, para quem não é da estatística): a apresentação da aba
    diz o que acontece de um período para o seguinte (o indicador sobe, alta; cai, queda; ou fica igual, pausa) e, para cada
    classe de DA-15 (crescimento, aceleração e desaceleração do crescimento, declínio, aceleração e desaceleração de declínio,
    sem classificação e não avaliável), o que aconteceu com o indicador nos 4 períodos, com um exemplo curto ("Aceleração do
    crescimento: o indicador subiu em todos os períodos, e cada alta foi do mesmo tamanho ou maior que a anterior, com pelo
    menos uma maior: o crescimento ganhou ritmo. Exemplo: 10, 11, 13 e 16 (altas de 1, 2 e 3)."). Os exemplos seguem a regra
    do motor (conferidos nos testes com a mesma conta de `classify_speeds`). O texto só descreve a regra: não cria classe nem
    critério. A nota diz que, com períodos de distâncias diferentes, o tamanho de cada alta ou queda é comparado por mês, e
    termina com "A referência do método fica em Detalhes, na aba Método e procedência.", onde está a âncora do método
    (CAP-TEN-01, rótulos de DA-15); os códigos saíram da apresentação. A dica e os Não avaliáveis dizem o motivo de cada unidade sem classe em palavras, sem o código ("Sem classificação:
    entre os períodos, houve alta e queda (mudança de direção)."). Abaixo das contagens, uma nota
    (`analise-nota-sem-classificacao`) conta as unidades sem classificação por motivo, com os números do motor
    (`sem_classificacao_por_motivo`), e, quando nenhuma unidade recebeu classe, explica a regra: a classificação exige a mesma
    direção em todos os avanços, e uma única mudança de direção basta para a série ficar sem classificação; isso é o resultado
    do método, não falta de dados. O diagnóstico de 23/10/2026 (com a base
    versionada: 62 de 62 municípios do Amazonas sem classificação nas 22 competências, todos por mudança de direção; desde
    24/10/2026, a tela não pede essa janela) está em [Painel integrado de bolhas](PAINEL_INTEGRADO.md).
  - **Série temporal** (segunda rodada de 24/10/2026, no lugar da visão Séries, que mostrava só os 4 períodos da janela): a
    série histórica completa do indicador de cada unidade escolhida, lida dos dados a cada pedido (do primeiro ao último período
    que a base tem; na base do Brasil, 01/2014 a 06/2024), sem classificação e sem método novo: o valor observado em cada
    competência, pela mesma preparação da tendência (`serie` no pedido; [Painel integrado de bolhas](PAINEL_INTEGRADO.md)). O
    **Intervalo da série** (`analise-serie-intervalo`) fica no lugar do Período: "De" e "Até" (`analise-serie-inicio` e
    `analise-serie-fim`), com "Toda a série" (`analise-serie-toda`) para voltar à extensão inteira; o texto
    (`analise-serie-texto`) diz "Toda a série da base: 01/2014 a 06/2024 (22 competências)." ou "Intervalo escolhido: …".
    Linhas por competência (no tempo real entre elas), na cor única do gráfico, até 12 unidades: as marcadas (na tabela dos
    Detalhes ou, na visão Tendência, nas linhas do quadro de setas) ou, sem marcação, todas, quando são até 12 (com mais, a
    área pede a escolha, `analise-series-vazio`), com pequenos múltiplos na mesma escala acima de 4. Um ponto por valor observado; competência
    sem valor fica sem ponto, e a lacuna não é ligada; não há linha ajustada. Agregações diferentes ficam distintas: um conjunto
    com membros diferentes no intervalo fica só com os pontos, sem linha (`analise-serie-nao-comparavel`, com o motivo do
    motor, RQ-REP-15); estados e o Brasil, cada um com a série dele. A legenda (`analise-serie-legenda`) diz o que é cada
    marca. O CSV traz uma coluna por competência, e o Método, o intervalo (`analise-metodo-serie`).
  - Sem o período (nenhum ritmo na base), a Tendência e a Trajetória não são calculadas (o aviso pede a escolha); a Série
    temporal não depende dele. Com o período, a janela tem sempre os 4 períodos, e a unidade com menos de 4 observações
    válidas neles fica não avaliável, com o motivo do motor (série insuficiente).
- **Rotatividade:** só com dados enviados que tenham o identificador individual (CAP-ROT-01). Com a base do Brasil, a aba abre
  com a apresentação e o motivo ("A base do Brasil tem contagens, não pessoas: a rotatividade exige dados enviados com o
  identificador individual.") e "Enviar meus dados"; o motivo do motor (`disponibilidade`) vale quando vem. O desenho são barras
  de 100%: permanência e saída da coorte inicial, com as contagens e os percentuais do motor; "da coorte inicial" vai em todo
  rótulo. A pessoa escolhe os períodos inicial e final.

## Vista do desenho: gráfico, mapa e lado a lado

A análise tem duas vistas do mesmo resultado: o gráfico de bolhas e o mapa. A escolha fica na barra das funções, do lado direito,
colada no desenho e sempre à vista, inclusive no celular (`analise-desenho`, botões `analise-desenho-grafico`,
`analise-desenho-mapa` e `analise-desenho-lado`, com `aria-pressed`). Trocar de vista é estado visual: nada é pedido de novo ao
motor (RQ-REP-06), e seleção, régua, condições, comparação, conjuntos, dica, tabela e título são os mesmos nas duas vistas.
O desenho do mapa (pontos, cores, legendas, navegação e o que ele não mostra) está em [Mapa da página única](MAPA_DA_PAGINA_UNICA.md).

- **Vista inicial:** o gráfico. A escolha vale para a sessão da análise: não se perde ao trocar de aba, de território ou de
  competência, entra no Histórico e volta com ele. Sem o mapa disponível, aparece o gráfico, e a escolha continua guardada.
- **Lado a lado:** só com a janela de 1.600 px ou mais; gráfico e mapa ficam cada um com a metade, e o painel das funções fica
  por cima, como entre 1.024 e 1.359 px. Passar o mouse num desenho destaca o mesmo item no outro. Ao estreitar a janela, a
  escolha volta ao mapa.
- **Mapa indisponível,** com o botão desligado (`aria-disabled`, o motivo no `title`) e, ao acioná-lo, o motivo à vista
  (`analise-desenho-motivo`), como o das famílias:
  - **vendo pelos grupos numa fonte sem os pontos de desenho deles:** "No mapa desta fonte, cada ponto é um …", com o atalho
    "Ver os … no mapa" (`analise-desenho-atalho`). Na base do Brasil, desde 06/11/2026 (item 3.2 do comando; divergência
    aprovada de RQ-REP-07 só para isto), o mapa vendo por estado existe: cada estado é uma bolha no ponto de desenho que o servidor
    calcula (a média das coordenadas das sedes dos municípios dele, só para desenhar), com as sedes ao fundo; sem ladrilhos nem
    limites. Até 06/11/2026, o mapa ficava desligado nos estados, com o atalho para os municípios;
  - **na planilha sem latitude e longitude** no mapeamento (também na rotatividade): o motivo, e a tabela continua;
  - **na visão Série temporal** da tendência, que é só do gráfico ("Na visão Série temporal, cada município é uma linha no
    tempo: o mapa fica com Tendência e Trajetória.").
- **Convite:** "Ver onde ficam no mapa" (`analise-convite-mapa`) aparece com as Condições aplicadas e na Análise espacial, com o
  mapa disponível e a vista no gráfico.
- **Troca animada:** entre o gráfico e o mapa, as bolhas deslizam até o lugar de cada ponto (cerca de 0,7 s). Com movimento
  reduzido, com mais de 400 itens (modo leve) ou no lado a lado, a troca é direta.
- **Pontos do mapa:** vêm do motor (`POST /api/painel/mapa`, o mesmo formulário de `/api/painel`, com a competência e a
  categoria do que está desenhado e, nas planilhas, as premissas e os rótulos): as coordenadas autorizadas de cada unidade e as
  que não têm coordenada válida, com o motivo; vendo por estado (06/11/2026), o pedido leva `grupos: true`, e a resposta traz
  também o ponto de desenho de cada estado, com a nota do método. A tela pede quando o mapa aparece e, em segundo plano, quando o gráfico mostra
  unidades com o mapa disponível; guarda as últimas seis respostas por fonte e competência. Uma pendência do motor (por exemplo,
  o referencial de uma planilha) aparece na área do mapa, com as opções que ele mandar, como as pendências do gráfico.
- **O que a área entrega ao mapa:** todas as unidades em análise (vendo por município, sem os estados; vendo por estado, desde
  06/11/2026, os estados, cada um no ponto de desenho do servidor; os membros de cada conjunto ficam no contorno tracejado dele,
  com o nome, desde 07/11/2026, item 7.10; antes, o mesmo anel escuro em todos os membros), também,
  desde 25/10/2026, as que o gráfico deixa de fora por falta do valor que as posiciona (`itensParaOMapa`): sem distância até a
  referência, sem o valor do indicador ou sem a coorte, cada uma no lugar dela, com a pintura da camada (na análise
  espacial, o quintil do indicador) ou, sem valor nela, vazada, e com o motivo na dica. Antes, o mapa tinha os mesmos itens do
  gráfico, e quem ficava sem distância (por exemplo, BOA VISTA (RR), com a referência no mesmo estado e densidade acima da taxa
  do Brasil) sumia também do mapa, embora tivesse coordenada. O que fica fora da régua e dos filtros aparece
  esmaecido, não escondido (decisão de 23/10/2026; `dentroDosFiltros`, os mesmos filtros do gráfico); sem o valor do indicador,
  com a régua em uso, também esmaece; a pintura do gráfico quando há uma camada de cor (grupos, faixas, condições,
  ordem, classes ou variação); na Rotatividade, a permanência da coorte inicial em cor contínua (0 a 100%); sem camada de cor
  da análise (a distribuição sem grupos nem faixas e a análise espacial, sem condições nem ordenação), os **5 grupos iguais
  (quintis)** do indicador, sem pergunta (23/10/2026): o pedido ao motor leva `grupos_mapa: {tipo: "quintis"}` junto com a
  análise, e o mapa pinta cada ponto pelo `grupo_mapa` do motor, com a legenda dos quintis (rótulos e contagens do motor). O
  gráfico, a frase-resumo, a tabela e o CSV não mudam com eles; sem os grupos na resposta (uma análise guardada antes, ou menos
  de duas unidades com valor), a cor única do gráfico (a unidade sem o valor do indicador, vazada). O tamanho pela população (densidade), pela quantidade ou pela coorte
  inicial; o valor do Brasil só como marca de contexto; a mesma dica do gráfico; a referência e as ligações ilustrativas, até
  30: as dos marcados primeiro e, desde 25/10/2026, as dos outros municípios da base (com a Escolha dos territórios, toda unidade
  em análise é da base), até a referência mais próxima de cada um; o enquadramento
  inicial cobre também as referências desenhadas, e a que fica fora do resultado ganha o nome quando uma ligação chega até
  ela. A pergunta "Como pintar o mapa?" (quintis, faixas ou cor
  contínua) saiu em 23/10/2026.
- **Não avaliáveis:** com o mapa à vista, as unidades sem coordenada válida ficam fora do mapa (no gráfico, continuam) e entram
  em Não avaliáveis, no aspecto "Sem coordenada válida para o mapa", com o motivo do motor.
- **Fora do gráfico** (25/10/2026): com o gráfico à vista, as unidades (e os conjuntos) que ele não pode desenhar, por falta do
  valor que as posiciona, ficam ditas acima do desenho, pelo nome (`analise-fora-do-grafico`, `textoForaDoDesenho`): "Fora do
  gráfico, sem distância até a referência: BOA VISTA (RR). O motivo está em Não avaliáveis, nos Detalhes; no mapa, o município
  aparece no lugar dele." Os motivos são três: sem valor do indicador na competência, sem distância até a referência e sem coorte
  inicial avaliável; até cinco nomes por motivo, com "e mais N". Não aparece quando nenhum território ficou com referência (o
  aviso `analise-ref-sem-resultado` diz o que aconteceu), na Série temporal nem com só o mapa à vista.
- **Depois da primeira vez,** o mapa continua montado (oculto) enquanto houver mapa: volta como foi deixado, com o zoom.

## Eixos, marcas e cores

- **Eixo único (Distribuição, Tendência na Trajetória e estados):** Y é o indicador. Na visão Tendência, o quadro de
  setas (acima) substitui as bolhas, com a escala própria de cada linha. As bolhas se espalham na horizontal só como arranjo, para
  não se sobreporem, e a nota diz "a posição horizontal é só arranjo". Arranjo exato até 400 bolhas (o gráfico cresce na altura
  se precisar); acima disso, ou se não couber, o arranjo leve, numa faixa limitada da largura, com bolhas semitransparentes (salvo
  com a cor dos grupos ou das faixas; veja "Modo leve", abaixo).
- **Análise espacial:** X = distância até a referência (km), Y = indicador. Sem reta de tendência nem correlação.
- **Tamanho:** população, com área proporcional (raio pela raiz quadrada: o raio máximo, de 12 a 34 px conforme a largura, vai
  para a maior população do resultado) e diâmetro mínimo visível (raio de 4 px); legenda com três populações redondas (1, 2 ou
  5 × 10ⁿ), todas na proporção exata desde 25/10/2026 (`valoresDaLegendaDeTamanho`): a referência que ficaria abaixo do mínimo
  visível, e por isso seria desenhada maior do que a área dela, dá lugar ao menor número redondo que já alcança o mínimo (em
  Roraima, com BOA VISTA, 200 mil, 50 mil e 10 mil habitantes, no lugar de 5 mil). A conferência de 25/10/2026, com os 15
  municípios de Roraima, achou o raio de cada bolha igual ao da área proporcional à população, com duas casas. Desde 05/11/2026,
  o desenho da legenda tem a largura do rótulo mais longo (`geometriaDaLegendaDeTamanho`; antes, 78 px fixos, e "500 mil hab."
  passava do desenho), não encolhe, e o texto "Área proporcional à população…" desce para a linha de baixo quando não cabe ao
  lado: nas telas estreitas (320 e 390 px), os rótulos não ficam mais por cima do texto. O mesmo vale para a legenda do mapa.
- **Linhas de referência,** finas e sólidas: o contexto do Brasil na densidade ("Brasil · 2,36", que não classifica nada), os
  cortes dos grupos ou os limites das faixas, os limites da régua e as faixas de distância.
- **Cores,** uma camada de cada vez (condições, depois ordenação, depois a da família), conferidas com o validador da skill de
  visualização: série única em azul-petróleo `#008b9e`; famílias da tendência `#2a78d6`, `#eb6834` e `#1baf7a` (conferidas em
  todos os pares); grupos e faixas na rampa ordinal azul (de 2 a 5 tons, `--ordinal`), com a ponta junto da superfície a 2:1 ou
  mais como desenhada, a 88% de opacidade (desde o AJ-12, 18/11/2026; no modo leve, só nos tons da rampa em uso, desde o AJ-16 e
  o AJ-22); mudança no divergente azul e laranja com
  o zero cinza. Texto sempre em tinta, nunca na cor da série. O verde-água fica abaixo de 3:1 na superfície clara: a legenda, a
  contagem e a tabela dão o valor por outro caminho. Esses são os valores do modo claro; no escuro, os mesmos matizes em passos
  escolhidos para a superfície escura (seção "Modo escuro").
- **Símbolos:** anel escuro no conjunto ("soma das contagens dos componentes, com possível dupla contagem"), mira na referência,
  bolha vazada tracejada quando a camada de cor não tem valor (o motivo vai para Não avaliáveis).
- **Rótulos diretos seletivos:** siglas dos estados, itens destacados, conjuntos, referência, os N primeiros da ordenação (até 12)
  e a bolha sob o mouse ou em foco. Desde 05/11/2026, o nome que não cabe nem à direita nem à esquerda da bolha (gráfico estreito,
  no celular) fica centrado acima dela, dentro da área de desenho, sem cobrir o título do eixo vertical.
- **Estados e municípios** nunca no mesmo eixo nem somados; o modo Agrupar territórios junta municípios, e criar um conjunto leva a
  análise aos municípios.
- **Modo leve:** acima de 400 bolhas, uma camada de círculos simples que não muda ao passar o mouse; só as bolhas em destaque
  ganham o desenho completo. A régua só esconde; as posições não mudam. Sem animação. A tabela mostra 100 linhas por vez. As
  bolhas ficam a 62% de opacidade, pela sobreposição de milhares delas: na cor única, a transparência mostra onde há muitas
  (o azul-petróleo passa, a 2,28:1 da superfície no claro e a 2,99:1 no escuro). **Quando a cor da bolha é um tom da rampa em
  uso** (grupos ou faixas de 1 a 5 tons: os quartis, os quintis e as faixas digitadas até 5), **88%, como no modo normal** (desde
  18/11/2026: AJ-16, com a regra exata do AJ-22; `tonsDaRampa` e `opacidadeNoLeve`): a 62%, a ponta das rampas ficava a 1,70:1 da
  superfície no claro e a 1,74:1 no escuro, abaixo dos 2:1, e, onde as bolhas se sobrepõem, a transparência somava tons da mesma
  rampa, numa mistura que parecia outro grupo; a 88%, 2,17:1 e 2,30:1, os números do AJ-12. **Ficam a 62%**, como a cor única: os
  decis e as faixas com mais de 5 rótulos (a cor única, com as linhas de corte, porque mais de cinco tons não se distinguem) e o
  cinza das bolhas de fora das faixas digitadas. O AJ-16 decidia pela camada em uso e levava também esses três casos a 88%; o
  AJ-22 decide pela cor de cada bolha. A pintura apagada (35%), a vazada (inteira) e o esmaecer da camada inteira com o destaque
  da análise (30%) não mudam; o gráfico do Detector de Sinais, que pinta pelo nível, continua a 62%. A legenda e o mapa não mudam
  (os pontos do mapa já são opacos).

## Funções

Uma barra comum a todas as famílias; cada função abre um painel estreito ao lado do desenho (por cima da parte direita do desenho
entre 1.024 e 1.359 px e no lado a lado; na base da tela abaixo de 1.024 px). No celular, as funções ficam no botão
"Ferramentas"; a escala e a escolha da vista, na mesma linha, ficam sempre à vista.

| Função | O que faz | Pedido ao motor |
|---|---|---|
| Régua | Mostra só o que fica entre dois valores do indicador; só esconde (RQ-REP-06). Desde 08/11/2026 (comando de 08/11/2026, item 2), também os conjuntos, pelo valor de cada um (a soma dos membros; antes, ficavam sempre à vista); os membros da referência continuam sempre à vista | Nenhum |
| Condições | Separa quem atende a todas as condições, quem não atende e quem não tem dado (CAP-SUB-01, combinação "e"), com as contagens do motor; "Mostrar só quem atende" é filtro visual. Desde 07/11/2026 (item 6.10), vendo por município e com condições de indicador aplicadas, "Usar como seleção" (`analise-condicoes-usar-como-selecao`) abre "Por critérios", na Seleção, preenchido, procurando nos marcados na lista (a seleção em uso) e com a prévia; a distância até a referência fica nas Condições (em "Por critérios", a distância é até um território), com o aviso; a análise só muda com a escolha no rodapé do modo. Desde 08/11/2026 (comando de 08/11/2026), os conjuntos entram nas condições pelo valor de cada um (a soma dos membros; na distância, a menor), e cada contagem diz quantos são unidades e quantos são conjuntos ("3 atendem a todas (2 municípios e 1 conjunto)", `analise-condicoes-por-tipo`, com `data-conjuntos` em `analise-condicoes-contagem`), com a ressalva da soma e o aviso da dupla contagem (`analise-condicoes-conjuntos`); a legenda das cores faz o mesmo nas condições, nas faixas e nas classes da tendência (`data-conjuntos` em `analise-legenda-cor-item`), e os grupos por posição continuam só com as unidades | `condicoes` (as Condições); `POST /api/painel/criterios` (a prévia) |
| Ordenar | Ordem e posições do motor, empates na mesma posição, os N primeiros (CAP-SUB-02 e CAP-SUB-03). Desde 08/11/2026 (comando de 08/11/2026), os conjuntos entram na ordem pelo valor de cada um (no indicador e na variação, o da soma dos membros; na distância, a menor), entre as unidades: a lista mostra cada conjunto com a marca "· conjunto" (`data-tipo="conjunto"`), a linha "Na ordem: 24 municípios e 9 conjuntos." (`analise-ordenar-por-tipo`) e a ressalva da soma, com o aviso da dupla contagem quando os membros também estão na análise (`analise-ordenar-conjuntos`) | `ordenar` |
| Comparar | 2 ou 3 itens lado a lado, com maior, menor e diferença do motor (CAP-CMP-01) | `comparar` |
| Exportar | CSV com todos os itens do resultado, em precisão integral, com a avaliabilidade e o motivo (não muda com a vista); a coluna do grupo é "UF" na base do Brasil e, numa planilha (desde 28/10/2026), leva o nome do grupo dela ("Condado"), com o valor da coluna-mãe, ou não existe sem grupo (desde 29/10/2026, com o nome de outra coluna, como o "território" que o modelo sugere para a unidade e o grupo, "Território (grupo)"); Imprimir / PDF, com a vista em exibição (no lado a lado, as duas, uma abaixo da outra) e a frase-resumo; método e parâmetros em texto, com a frase-resumo que está na tela (numa planilha, uma linha antes dos parâmetros diz que as chaves são as do contrato da API: "nesta planilha, “municipios” são as comunas, e “estados”, os condados.") | Nenhum |

Desde 06/11/2026 (item 5 do comando de navegação por níveis), o Juntar não está nas Ferramentas: o conjunto (CAP-AGR-01, com a
soma das contagens dos componentes e possível dupla contagem, RQ-REP-14; no pedido, `conjuntos`) é criado em Agrupar
territórios (desde 07/11/2026; antes, Agregar territórios), na Seleção de Territórios (seção "Seleção de Territórios"), e é um
território como os outros nas funções.

A seleção (clique ou Enter nas bolhas com a Comparar aberta, desde 06/11/2026, porque sem ela tocar num município abre o lugar
dele; ou a caixa na tabela) destaca os itens marcados com o anel escuro e o nome; desde
25/10/2026, não esmaece os demais, que ficam com a cor inteira, como no mapa (antes, ficavam a 22% de opacidade, e, no modo
leve, a camada inteira a 30%; `opacidadeDaBolha`). Só a pintura apagada (não atende, fora dos primeiros) continua mais clara.

**Destaque da análise** (26/10/2026, pedido do responsável). Com uma comparação em exibição (2 ou 3 itens no gráfico, pelo
painel Comparar ou pela conversa, como "compare o de maior e o de menor densidade"), só os comparados ficam inteiros no
gráfico de bolhas; as demais bolhas da seleção esmaecem a 25% de opacidade (no modo leve, a camada inteira a 30%, com os
comparados redesenhados inteiros por cima). Na Análise Espacial, desde a Escolha dos territórios (27/10/2026), toda bolha é da
base: sem comparação, nada esmaece (o esmaecimento das bolhas fora dos territórios base escolhidos um a um, de 26/10/2026,
saiu com eles). A bolha sob o mouse ou o foco continua inteira enquanto ativa. Marcar, sozinho, continua sem esmaecer; o mapa não muda. Só estado visual
(`destaqueDaAnalise` e `opacidadeComDestaque`, em `painelModel.ts`; `data-destaque` em cada bolha): nada vai ao motor.
Comparar age sobre a seleção. "Limpar filtros", com a vassoura, tira de uma vez a régua, as condições, a ordenação, a
comparação, o filtro da classe e os itens marcados, e o Desfazer do alto a desfaz (seção "Desfazer e Limpar seleção"). Uma comparação só continua enquanto os itens dela estão na
análise: ao trocar o nível ou tirar um item comparado da seleção, ela sai do pedido (com ela, o motor recusaria o pedido com
"Itens da comparação fora do gráfico").

Desde a segunda rodada de 24/10/2026, o painel **Comparar** (e o **Juntar**, até sair das Ferramentas em 06/11/2026) começa
por uma orientação objetiva
(`analise-comparar-orientacao`, "Escolha dois ou três itens: clique nas bolhas do gráfico (ou nas linhas do quadro de setas) ou
marque a caixa na tabela dos Detalhes. Depois, use Comparar: o resultado diz qual é o maior, o menor e a diferença, e, no
gráfico de bolhas, os demais esmaecem para destacar os comparados." — até 26/10/2026, "…; os demais esmaecem. Depois, …",
que ainda descrevia o esmaecimento ao marcar, retirado em 25/10/2026; `analise-juntar-orientacao`) e mostram os itens escolhidos como etiquetas, cada uma com
o × (`analise-comparar-item`, `analise-juntar-item`), com o que falta ("Falta um item para comparar."). Os cartões grandes com os
valores de cada item saíram (os valores estão no gráfico, na dica e na tabela); o botão, o título do painel, o nome do conjunto
e o resultado da comparação continuam.

## Título e Detalhes

- **Título dinâmico:** "Densidade de médicos nos municípios do Amazonas · junho de 2024"; "Densidade de médicos nos estados ·
  junho de 2024"; "Densidade de médicos e distância até MANAUS (AM) · Amazonas · junho de 2024"; "Tendência da densidade de
  médicos · Amazonas · junho de 2021 a junho de 2024". "Médicos" sai da categoria MEDICINA; com outra, "profissionais de
  <categoria>". Subtítulo: "Cada bolha é um município. O tamanho mostra a população." Com uma ou duas unidades marcadas, o
  título usa os nomes delas ("… em PORTO ALEGRE (RS) · …"); no nível Brasil, "… no Brasil · …". Na visão Tendência,
  o subtítulo é "Cada linha é um município: as setas mostram a alta, a queda ou a pausa de um período para o seguinte."; na
  Trajetória, "Trajetória da densidade de médicos · Amazonas · junho de 2021 a junho de 2024", com "Cada bolha é um município. O
  tamanho mostra a população. O rastro sai do valor no primeiro período; os pontos pequenos são os períodos do meio."; na Série
  temporal, "Série temporal da densidade de médicos · Amazonas · janeiro de 2014 a junho de 2024", com "Cada linha é um
  município, com o valor observado em cada competência do intervalo."; com a Escolha dos territórios, "Densidade de médicos e
  distância até a referência mais próxima · Amazonas · junho de 2024" (o lugar é o da base da consulta: "Norte", "Acre e
  Amazonas", "Brasil", com ", com filtros" quando há filtros, ou os marcados; com a seleção prévia, o da Seleção). Numa planilha,
  o lugar da planilha inteira é o nome do todo desde 07/11/2026 (sem ele, "Toda a base"; de 28/10 a 07/11/2026, "Toda a
  planilha"; antes, "Planilha"): "Tendência da densidade de médicos · Solária · dezembro de 2022 a junho de 2024". Na Análise de Tendência, o subtítulo e a frase-resumo
  ficam no painel "Como ler", à direita do desenho.
- **Desfazer** (`analise-desfazer`) e **Limpar seleção** ficam no alto da área, fora do título (seção "Desfazer e Limpar seleção").
- **Frase-resumo** (23/10/2026), logo abaixo do subtítulo (`analise-resumo`, lida pelos leitores de tela a cada mudança): o texto
  que o motor devolve em `resumo.texto`, como veio, só com números conferidos do resultado, sem julgamento nem causa. A tela não
  escreve nem completa a frase. Ela fala do indicador do cálculo (o `indicador` da resposta): quando a troca do indicador não
  pede nada novo ao motor, a frase sai até voltar o indicador do cálculo ou chegar um cálculo novo, para nunca descrever o outro
  indicador. Vale nas duas vistas, entra na impressão e no arquivo de método e vai no contexto da conversa. Sem frase na
  resposta, nada aparece no lugar. Desde 24/10/2026, a frase de um território só é individual, e a de vários não traz faixas
  artificiais nem contagens zeradas ([Painel integrado de bolhas](PAINEL_INTEGRADO.md)).
- **O que a classe quer dizer** (24/10/2026, `analise-resumo-significado`): com a tendência de um território só, uma linha abaixo
  da frase-resumo diz a classe que o motor atribuiu e o que ela significa, no texto fixo da explicação, sem o exemplo
  ("Aceleração do crescimento: o indicador subiu em todos os períodos…"; para o não avaliável, o motivo geral). Com vários
  territórios, as contagens por classe ficam acima do quadro de setas, só com as classes que têm territórios; com um só, as
  contagens saem. A classe do filtro em uso continua à vista, mesmo sem territórios, para o filtro poder ser desligado.
- **Detalhes,** abaixo do desenho, em abas: Tabela (os mesmos itens do gráfico, na ordem do código territorial, com 100 linhas
  por página; clicar num cabeçalho só reordena, sem criar posições; desde 06/11/2026, item 5 do comando, a busca
  `analise-tabela-busca`, "Buscar na tabela", só filtra as linhas pelo nome, sem mudar a análise, e, sem linha, diz "Nenhuma
  linha com esse nome."), Não avaliáveis (por aspecto, com o motivo do motor:
  indicador, distância, variação, tendência, condições, coorte e, com o mapa à vista, coordenada do mapa) e Método e procedência
  (notas, limitações, origem da referência, TPL-11, janela, versão da base e chave de execução). Na impressão, as três partes
  aparecem. Com uma seleção de "Por critérios" em uso (desde 07/11/2026, item 6 do comando de 06/11/2026), a regra fica acima das abas
  (`analise-detalhes-regra`, "Seleção por critérios: densidade abaixo de 0,5 em jun/2024 (89)") e no arquivo de método, em
  Procedência.

## Pedido ao motor e estado visual

O cliente (`painelApi.ts`) monta o formulário de `/api/painel` (base do Brasil com `dataset=brazil`; planilha com `file`, a aba
e o mapeamento confirmado), envia as opções com as chaves do contrato e normaliza a resposta. Mudar universo, competência,
categoria, referência, janela, grupos, faixas, condições, ordenação, comparação, conjuntos ou premissas pede de novo
(com 150 ms de espera e o pedido anterior cancelado); o gráfico anterior fica à vista, mais claro, enquanto o motor responde. As
últimas seis respostas ficam na memória da tela: voltar a um estado já calculado não pede de novo. Indicador (sem grupos,
grupos do mapa, faixas, tendência, comparação ou ordenação pela variação: a resposta traz população, quantidade e densidade de
cada item, e a troca não pede nada ao motor; com os quintis do mapa no pedido, que seguem o indicador, a troca pede de novo, e a
volta a um indicador já calculado vem da memória), escala, régua, seleção, visão da tendência, primeira ou última competência,
filtros, páginas e a vista do desenho (gráfico, mapa ou lado a lado) são só estado visual. Os pontos do mapa vêm de
`POST /api/painel/mapa` (seção "Vista do desenho"), com memória própria por fonte e competência.

- **Opções enviadas:** `nivel` (`"estados"`, `"municipios"` ou, desde 24/10/2026, `"brasil"`) e `indicador` (`"densidade"` ou
  `"quantidade"`) em todo pedido, porque sem `nivel` o motor responde no contrato de 21/10, que não conhece as chaves da página
  única; no nível estados, `estados` (os prefixos dos estados marcados) quando são só alguns; no nível Brasil, só competência,
  categoria, indicador e, na tendência, a janela; `base`,
  `conjuntos`, `consulta` (desde 27/10/2026, a Escolha dos territórios, no lugar de `referencia`, que a página não manda mais:
  `{base, referencia, distancia}`, cada lado `{partir_de: {tipo, regioes, ufs}, filtros: [{indicador, operador, valor}],
  escolha: {modo, municipios}}` e a distância `{medida: "geodesica", ate: "referencia_mais_proxima"}`; `base` continua indo,
  lida como a seleção prévia), `faixas_distancia`, `competencia_inicial` e `tendencia: {competencias}` (com quatro competências
  ou mais) conforme a família; na visão Série temporal, `serie: {competencias}` (o intervalo; sem escolha, todas as
  competências da base) no lugar da janela, com a competência do pedido igual à última do intervalo; `grupos` ou `faixas` na
  Distribuição; `grupos_mapa: {tipo: "quintis"}` quando a análise não
  tem cor própria e o mapa está disponível (unidades com coordenadas, fora da visão Série temporal); `condicoes`, `ordenar` e
  `comparar` quando pedidos;
  `rotatividade: {inicial, final}`; `premissas`, só nas planilhas (na base do Brasil, o motor recusa); e, desde 24/10/2026,
  `rotulos` (os nomes da unidade e do grupo confirmados no painel Colunas), só nas planilhas, como já ia no pedido do mapa.
  Antes, sem eles, o motor respondia com "unidade/unidades", e a área e a frase-resumo trocavam os nomes da planilha pelos
  genéricos depois do primeiro cálculo.
- **Planilhas:** as premissas escolhidas no painel Colunas (unidade de contagem, referencial, separador decimal e, em
  `confirmed_roles`, as colunas que a pessoa escolheu no seletor, como no pré-exame, D1) vão em todo pedido, somadas às que a
  pessoa confirma numa pendência (um papel confirmado entra na lista `confirmed_roles`). Sem população associada, o indicador começa na quantidade: o motor
  recusa a densidade sem população.
- **Recusa (422):** a mensagem do motor aparece acima do gráfico, com "Voltar ao último gráfico calculado" e "Tentar
  novamente". Com uma pendência de premissa (`pendencia: {chave, opcoes, texto}`), a tela oferece as opções do motor, sem lista fixa;
  a escolhida vai em `options.premissas`.
- **Campos da resposta lidos:** os de sempre (`itens`, `dominios`, `referencia`, `notas`, `limitacoes`, `versao_base`,
  `chave_execucao`) e, por item, `tipo`, `tendencia`, `grupo`, `grupo_mapa`, `faixa`, `faixa_distancia`,
  `referencia_mais_proxima`, `condicoes`, `ordem` e `rotatividade` e, desde a segunda rodada de 24/10/2026,
  `referencia_do_item` (a referência mais próxima de cada município, com os empates) e `serie` (`{observacoes, comparavel,
  motivo}`); no topo, `nivel`, `indicador`, `tendencia` (com
  `sem_classificacao_por_motivo`), `serie` (o intervalo), `referencia` (desde 27/10/2026, com `tipo: "consulta"`: a consulta normalizada, a base e a
  referência em palavras, as contagens de cada etapa e os `membros` usados, com os valores), `grupos`, `grupos_mapa`, `faixas`, `faixas_distancia`,
  `condicoes`, `ordenacao`, `comparacao`, `contexto.brasil`, `disponibilidade`, `sessao`, `rotulos` e `resumo` (`{texto}`, a
  frase-resumo). De `/api/painel/mapa`: `competencia`, `referencial`, `pontos` (`[{id, lat, lon}]`; ponto sem id ou fora do
  intervalo fica de fora) e `sem_coordenada` (`[{id, rotulo, motivo}]`). Campo ausente vira vazio: a resposta de antes continua
  legível. Nos formatos do motor (`Docs/PAINEL_INTEGRADO.md`):
  - `referencia_mais_proxima.empate` lista todos os membros à mesma menor distância; cada um aparece uma vez;
  - `condicoes.por_condicao` traz o `estado` de cada condição, na ordem de `condicoes.definicao` do topo, de onde vem o texto;
  - os limites das faixas vêm em texto decimal com ponto, sem arredondar;
  - na comparação, `maior` e `menor` são listas de ids, com os valores em `itens`, e a diferença de dois itens vem em
    `{a, b, relacao, diferenca}`;
  - o motivo da tendência aparece na tela em palavras, sem o código (dica e Não avaliáveis); o código fica só no CSV
    ("Mudança de direção (MUDANCA_DE_DIRECAO)").

## Tipografia

Desde 28/10/2026 (pedido do responsável: a marca e as letras pequenas, em todas as camadas, inclusive a conversa, sem prejuízo
ao motor nem latência nova; com a auditoria independente de um agente especialista em interface):

- **Fonte:** a Inter 4, variável (eixos de peso e de tamanho óptico), embutida no próprio app em `frontend/src/tipografia/`: o
  subconjunto latino (73 KB, o único que o português usa) e o latino estendido (133 KB, baixado só quando a página tem letras dele,
  como nomes de planilhas de outros países), com a licença OFL ao lado (`LICENCA-OFL.txt`; origem: o pacote
  `@fontsource-variable/inter` 5.2.8). `font-display: swap`: o texto aparece na hora, na fonte do sistema, e troca quando a Inter
  chega (uma vez; depois, do cache). Nenhuma requisição externa (os roteiros de navegador bloqueiam a rede de fora). Antes, as folhas
  pediam a Inter sem carregá-la: cada aparelho mostrava a fonte do sistema (no Windows, a Segoe UI), e os pesos 650 e 750 viravam
  600, 700 ou 900. O tamanho óptico deixa os títulos mais justos e as letras pequenas mais abertas; por isso, o título do banner
  passou de −0,04 para −0,03 em, o nome da marca para −0,018 em e o nome da plataforma na abertura para −0,01 em. Saiu a suavização
  `-webkit-font-smoothing: antialiased`, que no Mac afina o texto escuro pequeno.
- **Escala por papéis, em pixels inteiros, com piso:** legenda 12 px (o que tinha de 10 a 11,5 px: notas, apoios, legendas, rótulos
  das abas e da janela "Escolha dos territórios"); apoio 13 px (o que tinha 12 e 12,5 px: funções, segmentos, subtítulos, avisos,
  botões); corpo 14 px (13 e 13,5 px: campos, células da tabela, apresentação, controles do alto); leitura 15 px (a frase-resumo do
  motor, com `text-wrap: pretty`, e as mensagens da conversa). Nenhum texto fica abaixo de 12 px, exceto os rótulos em caixa alta com
  espaçamento (11,5 px; 11 px no sobretítulo do banner no celular) e os números dos eixos e da rampa do mapa (11,5 px, em algarismos
  tabulares), que não crescem porque a margem do eixo e o afastamento dos rótulos são fixos. Os rótulos dos campos passam a 13 px em
  seminegrito (a hierarquia vem do peso), e, nos ajustes, os campos têm a altura do seletor segmentado vizinho (40 px), com os
  rótulos na mesma linha. Na gaveta Condições, o Indicador ocupa a linha toda, e a Condição e o Valor dividem a linha seguinte:
  com a letra maior, nenhum campo corta o texto (antes, "Densi…" e "< menor qu…" na gaveta de 340 px). No Tailwind, o `text-xs`
  passa de 12 para 13 px, e nenhuma classe de tamanho arbitrário fica abaixo de 12 px.
- **A marca:** "Agente Diagnóstico Territorial" em 20 px (antes 19), peso 750; abaixo, "da Força de Trabalho na Saúde" em 14 px
  (antes 12 px, em cinza), menor que o nome, em seminegrito, no turquesa de texto da identidade (`--cor-destaque-texto`, a 4,5:1 ou
  mais nos dois esquemas), com o "da" mais leve, no tom de apoio (`pagina-marca-de`); no celular, 17 e 13 px. O rosto do agente
  passa de 40 a 44 px, na altura das duas linhas.
- **Banner e fonte dos dados:** o sobretítulo em 11,5 px (antes 10), a descrição de 14 a 16 px (antes de 13 a 15) e o resumo da fonte
  em 15 px (antes 14).
- **Área de análise:** o título em peso 700, −0,015 em e `text-wrap: balance`; as abas dos Detalhes em 14 px; as funções com 36 px de
  altura.
- **Desenho:** os rótulos das bolhas e os títulos dos eixos em 12,5 px (antes 12), os textos das linhas em 12 px (antes 11); a largura
  estimada para afastar os rótulos (`larguraDoTexto`) usa o novo tamanho, com 16 px entre linhas de rótulos (antes 15); os nomes no
  mapa, desenhados no canvas, continuam em 12 px, agora na Inter embutida, e são medidos de novo quando a fonte chega; as legendas em
  12 px, e a legenda do tamanho mais larga (14rem), para não quebrar em quatro linhas.
- **Contraste no claro dos textos pequenos:** o turquesa da identidade dava 4,3:1 no branco como texto; os textos em turquesa
  ("Dados do Brasil prontos.", os avisos de estado, "Trocar", os botões da conversa, "Em exibição") usam o turquesa de texto (no
  Tailwind, `text-teal-texto`, pela variável `--tom-teal-texto`, igual a `--cor-destaque-texto` nos dois esquemas). O cinza dos
  cabeçalhos de tabela e do texto de exemplo dos campos passa de #6b8494 (3,9:1) a #587080; o rodapé sai do slate-400 (2,4:1) para o
  tom de apoio; o texto de exemplo dos campos (`::placeholder`) usa esse cinza, no lugar do cinza do preflight (2,5:1).
- **Conversa:** a letra das mensagens continua (15 px; 14 no celular, desde 26/10/2026), agora também nos balões do agente, que
  herdavam a classe da antiga "última resposta" (`latest-reply`): a letra deles ficava menor que a da pessoa, a resposta longa era
  cortada em 140 px (90 no celular), com rolagem dentro do balão, e a hora ficava numa coluna ao lado do texto; agora o balão mostra a
  resposta inteira, com a hora embaixo. Sobem o nome do agente no cabeçalho da caixa (15 px, antes 14), a linha de apoio dele (12 px,
  em slate-600; antes 11 px), o aviso de serviço indisponível (13 px; 12 no celular; antes 11), a hora no balão (12 px, algarismos
  tabulares), "Enter para enviar · Shift + Enter para nova linha" e "Privacidade da conversa" (12 px, antes 11 e 10) e o campo de
  mensagem (15 px; 16 no celular, onde menos que isso faz o aparelho dar zoom ao focar).
- **Desempenho:** só CSS e um arquivo de fonte servido pelo próprio app; nenhum cálculo novo no navegador nem no motor, e nenhum texto,
  valor ou fluxo mudou.

## Acessibilidade

- **Teclado:** as abas (a Seleção e as análises) e as abas dos Detalhes com setas, Home e End; da aba escolhida, Tab leva ao
  painel dela (a apresentação e os ajustes; o painel é o `tabpanel` da aba); o gráfico é uma parada de tabulação, e as setas percorrem as bolhas (de cima para baixo no eixo único; da
  esquerda para a direita com a distância), Enter ou Espaço destacam (ou abrem os municípios do estado), Esc fecha a dica; Esc
  fecha o painel lateral e devolve o foco ao botão que o abriu.
- **Dica no foco** igual à do mouse; cada bolha é um botão com um rótulo com os valores; a régua tem dois `role="slider"`.
- **Vista do desenho:** botões com `aria-pressed`; o mapa desligado continua focável (`aria-disabled`) e, acionado, mostra o
  motivo. A frase-resumo fica numa região `aria-live="polite"`.
- **Equivalentes em texto:** a tabela, os não avaliáveis, as legendas com as contagens, as notas e a frase-resumo. A identidade
  nunca depende só da cor.
- **Movimento:** com `prefers-reduced-motion`, nenhuma transição nem animação; a troca entre o gráfico e o mapa é direta.
- **Celular:** a Seleção e as análises em abas roláveis, com o painel da aba na largura toda; funções no botão "Ferramentas"; escala e
  vista sempre à vista; painel das funções na base da tela e nenhuma rolagem horizontal.
- **Modo escuro:** textos, links, avisos e botões a 4,5:1 ou mais nas superfícies escuras; o foco visível a 3:1 ou mais (seção
  seguinte).

## Modo escuro

Decisão do responsável pelo produto de 23/10/2026: a página segue o esquema de cor do aparelho (`prefers-color-scheme`), sem
botão. Com o aparelho no escuro, a página inteira fica escura: a estrutura (cabeçalho, fonte dos dados, painel Colunas), a área
de análise (abas, ajustes, territórios, funções, painéis, avisos, Detalhes), o gráfico, o mapa e o mapinha, a dica, a conversa
flutuante e os diálogos (privacidade e Nova sessão). **A impressão é sempre clara**, com o aparelho no escuro ou não. Nada muda
nos valores, nos pedidos ao motor nem nos textos, e os seletores de teste continuam os mesmos: é só a cor.

**Como funciona**

- **Variáveis de cor** em `frontend/src/styles.css`: o claro em `:root`, com os valores de antes; o escuro num bloco
  `@media screen and (prefers-color-scheme: dark)`, que vale só na tela (por isso a impressão fica clara). `analise.css` e
  `mapa.css` não têm cor fixa: usam as variáveis. Os `--tom-*` são os canais RGB das cores das classes do Tailwind; em
  `tailwind.config.js`, `white`, `ink`, `teal`, `canvas`, `line` e os tons usados de `slate`, `amber`, `rose`, `blue` e `cyan`
  leem essas variáveis (com `<alpha-value>`), e as classes existentes (`bg-white`, `text-slate-600`, `border-line`…) mudam
  sozinhas. `color-scheme` acompanha (campos, listas e barras de rolagem nativas no escuro).
- **O gráfico e o mapa** escolhem a paleta em JavaScript pelo esquema em uso (`useEsquemaDeCor`, sobre a loja de
  `esquemaDeCor.ts`): `paletaDoGrafico` (`PALETA_CLARA` e `PALETA_ESCURA`, em `painelModel.ts`) para as bolhas, as linhas, a
  grade, os eixos, as legendas, as séries e a rotatividade; `coresDoMapa` e `rampaContinua` (em `mapaModel.ts`) para o mapa, o
  mapinha e a camada da transição. A troca de esquema redesenha na hora, também o canvas do mapa. No começo da impressão
  (`beforeprint`), a troca para o claro é síncrona (`flushSync`), e o desenho vai claro para a página impressa; no fim
  (`afterprint`), volta o escuro.
- **Superfícies do escuro** (da tabela "Chart chrome & ink" da skill de visualização): página `#0d0d0d`; cartões `#171716`;
  superfície do gráfico e do mapa `#1a1a19`; elevados `#232321` (dica, painel das funções, conversa, diálogos, menu do
  Histórico, controles e cartões do mapa). Quanto mais alto, mais claro.
- **Tintas e identidade:** texto principal `#e6e5df`, corpo `#dddcd5`, secundário `#c3c2b7`, apoio `#a5a49b`; destaque
  (azul-petróleo) `#4fbdc6` e links `#6fcbd2`. Os preenchimentos com texto branco no claro (botão primário, "Começar a análise",
  "Li e concordo", enviar e o número das etapas do Simulador) viram claros com texto escuro, a 7:1 ou mais. Avisos em âmbar
  (`#f6d28a` sobre `#2a2312`, 10,8:1) e erros em rosa (`#fda4af` sobre `#2e1719`, 8,9:1).
- **O item selecionado** (desde 18/11/2026, AJ-11): no escuro, **fundo verde-azulado escuro `#1a3d3c`, texto `#e6e5df` e borda
  verde-água `#4fbdc6`** — o texto a 9,4:1 (o apoio das abas, desenhado a 78%, a 6,4:1), a borda a 5,3:1 do fundo dele e a 8:1
  do painel. Vale para as abas das análises e a da Seleção, com o traço de cima do painel da aba e, desde o AJ-15 (18/11/2026),
  o do painel das ferramentas, o mesmo no Detector e no Simulador (antes, da tinta: no escuro, um traço creme logo abaixo do
  botão já verde-azulado da ferramenta; o verde-água fica a 8:1 do painel); os controles segmentados; as
  abas e os botões pressionados da escolha dos territórios e as etiquetas dos marcados; as funções e o botão das ferramentas
  abertos; e os botões pressionados (Lista, Mapa e Gráfico e os outros secundários, as letras, "Só o estado", as ferramentas,
  os contadores de nível, os modos e os atalhos de data). O que distingue o selecionado do "passar o mouse" (`#142d2e`, perto
  do fundo novo) é a borda verde-água; onde o item não tem borda (os segmentos e o botão das ferramentas), o contorno de 1 px
  vem por dentro (`box-shadow`), sem mudar o tamanho. Antes, o selecionado usava a tinta como fundo: no escuro, um bloco creme,
  o elemento mais claro da tela (15:1 com a página), que competia com o verde-água dos botões principais. **No claro, nada
  muda.** As variáveis são `--cor-selecionado`, `--cor-sobre-selecionado`, `--cor-borda-selecionado` e `--contorno-selecionado`
  (no claro, a tinta, o branco, a tinta e nenhum contorno). Ficam como estavam o número das etapas do Simulador, o "Começar a
  análise" e os outros usos da tinta como cor de texto ou de borda: o passar do mouse dos controles do alto, as etiquetas, os
  cursores das réguas e os marcados da legenda da Série temporal e da contagem por classe de tendência — estes dois ficam junto
  das cores dos dados, onde o verde-água se confundiria com a cor única das bolhas no escuro (`#1ba3b5`), e o contorno neutro é
  o certo.

**Cores do desenho no escuro**, conferidas no validador da skill (`validate_palette.js --mode dark --surface "#1a1a19"`):

| Uso | Claro | Escuro | Validador |
|---|---|---|---|
| Série única (sem camada, "atendem", "os primeiros", permanência) | `#008b9e` | `#1ba3b5` | PASS (5,77:1) |
| Famílias da tendência | `#2a78d6`, `#eb6834`, `#1baf7a` | `#3987e5`, `#d95926`, `#199e70` | PASS em todos os pares: CVD ΔE 9,4; visão normal 20,9 |
| Setas do quadro (24/10/2026): alta e queda | `#2a78d6`, `#eb6834` | `#3987e5`, `#d95926` | PASS em todos os pares: CVD ΔE 24,7 (claro) e 26,8 (escuro); visão normal 33,6 e 31,8; ≥ 3:1 |
| Setas do quadro: pausa | `#898781` | `#898781` | 3,50:1 no claro e 4,85:1 no escuro (a forma da seta também diz a direção) |
| Grupos e faixas (2 a 5) | do claro (menor) ao escuro (maior), a partir de `#6da7ec`: 5 tons `#6da7ec` → `#0d366b` | do escuro (menor) ao claro (maior), a partir de `#1c5cab`: 5 tons `#1c5cab` → `#b7d3f6` | `--ordinal` PASS; a ponta junto da superfície, desenhada a 88% como as bolhas, a 2,17:1 no claro e 2,30:1 no escuro (desde 18/11/2026, AJ-12; antes, `#86b6ef` e `#184f95`, a 1,88:1 e 1,94:1 desenhados, abaixo dos 2:1), também no modo leve, nos tons da rampa em uso (AJ-16 e AJ-22; antes, a 62%, 1,70:1 e 1,74:1) |
| Mudança: aumento | `#9cc2ee` → `#184f95` | `#1c5cab` → `#3987e5` → `#9ec5f4` | `--ordinal` PASS |
| Mudança: redução | `#f2ad8c` → `#a8431b` | `#a8431b` → `#d95926` → `#f2ad8c` | `--ordinal` PASS; entre os braços, CVD ΔE 21,8 nos começos e 14,3 nas pontas |
| Mudança: zero | `#c9c7bf` | `#45443f` (1,78:1; ΔL ≥ 0,09 abaixo dos começos) | — |
| Neutro ("não atendem", "demais", "fora das faixas", "saíram") | `#c9c7bf` | `#5f5e5a` (2,68:1) | ao lado da série única: CVD ΔE 18,1, visão normal 20,8 |
| Anel do não avaliável | `#898781` | `#898781` (4,85:1) | — |
| Tinta, tinta secundária, muda | `#0b0b0b`, `#52514e`, `#898781` | `#f0efec`, `#c3c2b7`, `#898781` | 15,2:1, 9,7:1 e 4,85:1 |
| Grade e eixo | `#e1e0d9`, `#c3c2b7` | `#2c2c2a`, `#383835` | recessivos, como no claro |

No escuro, a magnitude fica na luminosidade ao contrário do claro: o maior grupo, o maior aumento e a maior redução são os tons
mais claros. Como no claro, o neutro é cinza de propósito (fica abaixo de 3:1 da superfície), com o alívio da legenda com as
contagens e da tabela; o que é vazado continua tracejado, e nenhum significado depende só da cor.

**O personagem e o escurecimento forçado do navegador (05/11/2026).** Alguns navegadores e visualizadores embutidos escurecem a
página sozinhos, mesmo com o aparelho no claro (o escurecimento automático do Chrome, `chrome://flags/#enable-force-dark`, o modo
escuro forçado das WebViews de alguns aplicativos e de alguns navegadores de celular). Eles recolorem todo conteúdo vetorial, o SVG
embutido ou como imagem, e ignoram as declarações de exclusão (`color-scheme: only light`, conferido no Chromium): o personagem do
agente, que era um SVG, ficava com o cabelo claro e a pele pálida, esmaecido. Desde 05/11/2026, o personagem (`BrandAvatar.tsx`,
`marca-personagem`) é uma imagem rasterizada do mesmo desenho (`frontend/src/assets/agente.png`, 192 × 192 px, renderizada do
SVG original `frontend/src/assets/agente.svg`, sem mudar cor nem traço), que esses navegadores não recolorem: as cores originais
aparecem no claro, no escuro e no escurecimento forçado. Nada muda no tema próprio da página: com o aparelho no escuro, vale o
escuro desenhado aqui; a auditoria de contraste de 05/11/2026 (todos os textos visíveis da abertura, da Seleção, da distribuição,
da tendência e da análise espacial) não achou texto abaixo de 4,5:1 no escuro. O roteiro `ui_modo_escuro.py` confere o personagem
no escuro e num navegador à parte com o escurecimento forçado, com o controle de que a página de fato escureceu.

## Os nomes de uma planilha

Numa planilha enviada, a página fala com os nomes dados no painel "Colunas" (a unidade e o grupo, no singular e no plural)
e com o gênero deles (o informado ou, sem ele, a terminação: comuna e província, feminino; condado e distrito, masculino).

**Os três papéis dos nomes** (07/11/2026, item 1 do comando de 06/11/2026; etapa 8A): o todo, os grupos e a unidade. O painel
"Colunas" pergunta também o **nome do todo** (`colunas-todo-nome`, opcional, o nome próprio do território inteiro, como
"Portugal") e, com ele, "Como se diz" (`colunas-todo-artigo`: sem artigo, "de Portugal"; "o", "do Japão"; "a", "da Solária";
"os"; "as"); sem o nome, a tela diz **"Toda a base"** (até 07/11/2026, "Toda a planilha"). O **gênero** da unidade e do grupo
também é escolhido no painel (`colunas-unidade-genero`, `colunas-grupo-genero`: "Masculino (o, os)" ou "Feminino (a, as)"),
sugerido pela terminação, e vai sempre ao motor, para a tela e o motor concordarem igual. O todo aparece na raiz da Seleção,
na trilha ("Solária › …"), nos títulos ("nas comunas da Solária", "· Solária ·"), em "Todos os distritos da Solária (40)", na
Escolha dos territórios ("Partir de: Solária"; "entre as comunas da Solária") e na proteção ("Esta análise ainda é da
Solária"); sem o nome, "Toda a base", "da base" e "de toda a base". O motor e a conversa recebem o nome em `rotulos.todo`
(`{"nome", "artigo"}`) e dizem "na Solária" (ou "em toda a base") onde antes diziam "em toda a planilha" (a origem da referência,
"Procurar na Solária"). Os textos que nomeiam o nível seguem o nível em uso: vendo por estado, a nota da Tendência sem
classificação ("Nenhum estado recebeu classe…"), a Série temporal vazia ("Escolha até 10 estados…") e a linha de método dos
Detalhes ("Estados · competência…").
Em 28/10/2026, uma navegação simulada com uma planilha fictícia feita do modelo (16 comunas em 4 condados, nomes
inventados e conferidos contra os 5.307 nomes de municípios e estados da base do Brasil) percorreu a Seleção, as quatro
análises, as funções, os Detalhes, as exportações, a Escolha dos territórios, "Entenda esta análise" e a conversa. Ficaram
corrigidos os textos que ainda diziam o que é próprio da base do Brasil ou não concordavam com a unidade:

- a ajuda das Condições: "Separa as comunas que atendem a todas as condições escolhidas, as que não atendem e as que não têm
  dado para avaliar." (antes, "os que não atendem");
- a Escolha dos territórios: "Todas que atendem (N)" e "Só as que eu marcar";
- a linha da base acima do desenho: "cada uma ligada à sua referência mais próxima";
- "Entenda esta análise" na Análise Espacial: "a referência mais próxima dela" (antes, "delea") e "a escolha de todas as que
  atendem ou só das marcadas";
- o lugar de uma planilha inteira nos títulos: "Toda a planilha" (antes, "Planilha"); desde 07/11/2026, o nome do todo ou
  "Toda a base";
- o CSV: a coluna do grupo com o nome dele ("Condado") e o valor da coluna-mãe (antes, "UF", vazia numa planilha); desde
  29/10/2026, quando o nome do grupo repete outro cabeçalho, como com os nomes que o modelo de planilha sugere (unidade e
  grupo "território"), a coluna é "Território (grupo)" (antes, o CSV tinha duas colunas "Território");
- o método: a linha que explica as chaves do contrato da API ("municipios", "estados") nesta planilha.

Continuam como estão, de propósito: os exemplos explicativos do painel "Colunas" ("A unidade de cada linha: município,
distrito, condado…"), a escolha "Usar dados do Brasil" (a fonte), as chaves do contrato no JSON dos parâmetros, os "três
estados" da avaliação das condições (CAP-SUB-01) e o "estado atual do gráfico" (não são territórios), e o masculino genérico
de "os dois" e "os três" quando se refere aos itens. A conversa segue a mesma regra
([CONVERSACAO_INCREMENTO_FN.md](CONVERSACAO_INCREMENTO_FN.md#planilhas-de-outros-países)).

## Limitações desta entrega e próximos passos

- A conversa e o Histórico dependem da estrutura da página (frente B1); a área entrega o contexto, o estado salvo e aplica o
  pedido.
- A Análise Espacial com só estados como unidade mostra só a mensagem e o botão que leva aos municípios (as distâncias são entre
  municípios); numa seleção mista (comando V22), os estados ficam de fora, com o motivo; a Tendência vale para os estados desde
  24/10/2026.
- O mapa vendo por estado mostra uma bolha por estado no ponto de desenho do servidor, sem limites oficiais nem ladrilhos
  (06/11/2026).
- "Aplicar critérios de seleção" (desde o comando V22; de 07 a 09/11/2026, "Por critérios") está na Seleção, na conversa e nas
  Condições ("Usar como seleção"). A distância até a referência das Condições não vai para os critérios (lá, a distância é até um
  território).
- Os conjuntos de estados existem só na base do Brasil (a soma das fontes estaduais); numa planilha, os conjuntos são de unidades.
  Na Análise de Rotatividade, os estados como unidade e os conjuntos de estados ficam de fora, com o aviso.
- O Detector de Sinais Territoriais e o Simulador de Cenários Territoriais (Eixo II do comando V22) existem desde 10/11/2026, no
  núcleo de cada um ([Detector](DETECTOR_DE_SINAIS.md); [Simulador](SIMULADOR_DE_CENARIOS.md)). Os comparativos (fenômenos 8 a
  12), as referências, o planejamento inverso e a ligação entre as duas ferramentas existem desde 11/11/2026 (etapa 5 do comando;
  [Detector e Simulador V2.2](DETECTOR_E_SIMULADOR_V2_2.md); [perfil da base](PERFIL_DA_BASE_DETECTOR_SIMULADOR.md)). Desde
  13/11/2026 (comando V23), o Detector segue a [Proposta V3](DETECTOR_E_SIMULADOR_V3.md): a régua comum por porte, os níveis
  moderado, elevado e crítico, a lista (de quatro colunas; de cinco, com um sinal por linha, desde 18/11/2026), os critérios em
  frases e o "Entenda". Desde 14/11/2026, o Simulador
  também: o modo simples, a forma de projetar escolhida pela base, a faixa de 8 em cada 10 conferida no tempo e o uso com uma
  planilha enviada (nos dois modos, também quando ela só traz o ano).
- A rotatividade depende do motor aceitar planilhas com o identificador individual em `/api/painel`.
- O modo escuro segue o aparelho, sem botão para escolher (decisão de 23/10/2026).

## Testes

- **A Seleção do comando V22 (09/11/2026, Eixo I):**
  - **pytest:** `test_painel_pagina.py` — os conjuntos de estados no nível estados (a soma das fontes estaduais, só com
    conjuntos, junto com os estados escolhidos, as recusas), os estados como unidade junto com municípios (cada nível pelo próprio
    cálculo, `niveis`, `por_nivel`, a nota e a limitação dos níveis, a frase de cada nível, as recusas: a sobreposição com o
    estado inteiro, como unidade ou num conjunto de estados, o conjunto misto, a comparação entre níveis, `estados_unidade` fora
    do nível municípios), a Análise Espacial com os estados em `fora_da_analise` e, com a base versionada, o Amazonas com o Pará
    como unidade e o conjunto do Maranhão com a Bahia; `test_split_period.py`, as competências na ordem da data;
    `test_conversa_grafico.py`, a resposta que abre "Aplicar critérios de seleção".
  - **Node:** `areaDeAnalise.test.mjs` (a seleção V22: `escolhaDaArvore`, `ativarEstados`, `desativarEstados`, as regiões, o
    formato salvo de antes, o resumo com os estados) e `painel.test.mjs` (as dicas com todos os integrantes e "(estado)",
    `montarOpcoes` com `estados_unidade` e os conjuntos de estados, a rotatividade sem os estados, `foraDaRotatividade` e o
    pedido da conversa).
  - **Navegador:** mudam de propósito os roteiros que usavam o Ver por, os modos, o botão "Ver a …" e os avisos coletivos:
    `ui_criterios.py` (os critérios pelo painel direito, onde procurar no país todo, as competências por data, o uso no lugar e
    junto, o agrupamento por escolha livre e por proximidade só com os selecionados, sem a pergunta dos sem conjunto),
    `ui_area_de_analise.py`, `ui_navegacao.py` (o todo por "Só os estados" e pela caixa do Brasil; a edição de Carajás só entre os
    selecionados), `ui_planilha_ficticia.py` ("Só os condados" e "Só a zona"), `ui_modo_escuro.py`, `ui_mapa.py`,
    `ui_pagina_unica.py`, `ui_responsivo.py` (as regiões abertas pela seta e os alvos de 40 px), `ui_conexao.py` e
    `ui_hospedagem.py`; `ui_support.py` ganhou `abrir_regiao` e `linha_do_estado`.
- **Os conjuntos nas comparações (comando de 08/11/2026):**
  - **pytest:**
    - `test_painel_pagina.py`: as condições, a ordenação, as faixas, as faixas de distância e as contagens da tendência com os
      conjuntos pelo valor de cada um e `por_tipo`; o conjunto não avaliável; o aviso da dupla contagem; os quantis sem mudança;
      a resposta de antes sem conjuntos;
    - `test_painel_resumo.py`: a faixa "Entre os municípios, …", as contagens por tipo, as ordens da conversa com o conjunto e
      as respostas de maior e menor com a marca e a ressalva;
    - `test_dialogo.py`: "compare os dois maiores" com um conjunto e com um conjunto e um membro dele;
    - `test_conversa_grafico.py`: as respostas da ordenação e das Condições com conjuntos.
  - **Node:**
    - `painel.test.mjs`: `contagemPorTipo`, a leitura de `por_tipo`, a régua com o conjunto e o número de conjuntos para a
      conversa;
    - `conversaGrafico.test.mjs`: `painel_conjuntos`.
  - **Navegador:** o passo 12 de `ui_criterios.py`, com a base versionada:
    - os cortes dos quintis com e sem um conjunto que não fica no lugar dos membros;
    - o Norte junto com dez municípios do Pará: a ordem por densidade com os conjuntos entre os municípios e a marca na lista;
    - "densidade abaixo de 0,4" com cada conjunto pelo valor e a contagem por tipo;
    - na Análise Espacial, as faixas 0; 100; 300 e a ordem pela distância.
- **Seleção por critérios de ponta a ponta (comando de 07/11/2026; antes, item 6 do comando de 06/11/2026):** pytest,
  `test_painel_pagina.py` (o motor: os critérios, a distância, os conjuntos todos a até X km entre si, com o empate pela ordem do
  código, as extensões, o agrupamento só pela distância, os textos da regra e as recusas; a distância do conjunto na Escolha dos
  territórios pelo membro mais próximo; com a base versionada, a referência do comando no Pará: os 3 conjuntos e os 3 sem
  conjunto); Node, `areaDeAnalise.test.mjs` (a regra na trilha, no método e nos Detalhes enquanto a seleção for a dela; a
  referência do conjunto na dica e a ligação do mapa saindo do membro mais próximo) e `painel.test.mjs` (os nomes "Conjunto A",
  B…, AA, sem repetir, também o nome de reserva, e o texto do limite de 50); navegador, `ui_criterios.py` (base versionada: os
  três modos, sem dois formulários nem formulário e árvore juntos; a prévia sozinha, a cada ajuste, com a linha-resumo e o mini
  mapa; o valor incompleto esmaecido; o campo de km com o número, na largura dos outros; nenhum conjunto acima de X km, cada um
  com o contorno; 0,5 → 0,7 sem clicar; "Usar como seleção (89)" com a trilha, a regra e os Detalhes; as Condições nos marcados;
  "Reaplicar" e "Usar cada conjunto como um território" no lugar e junto, com as letras recomeçando ou continuando; o Pará a até
  100 km com os conjuntos da referência do comando; o Pará só pela distância; o pedido pela conversa, sem mudar a análise até a
  confirmação; as regiões na árvore; o lugar em uso pré-escolhido; "Agrupar os marcados" com o mini mapa que escolhe; os nomes
  únicos; o contorno no mapa da análise; o exemplo do objetivo, do Norte à Análise Espacial, com a distância e a referência de
  cada conjunto; nenhum "cluster"); a conversa, em pytest, `test_conversa_grafico.py` (o pedido do comando, "selecione … do
  Amazonas …", "a até 300 km de Manaus", agrupar só pela distância, as perguntas sem sugestão, "cluster" descartado com o
  critério e a distância e a recusa EXC-05 sem eles) e, em Node, `conversaGrafico.test.mjs` (o campo `criterios` conferido campo
  a campo); "Usar como seleção" nas Condições, em Node, `areaDeAnalise.test.mjs` (`criteriosDasCondicoes`: na seleção em uso ou
  no todo, sem a distância até a referência).
- **Agrupar territórios (06/11/2026, item 5 do comando de navegação por níveis, como Agregar territórios; desde 07/11/2026, com o
  vocabulário do item 8):** Node, `painel.test.mjs` (`baseSemUnidades`, `baseComUnidades` e `membrosNaSelecao`: os membros saem
  da seleção pela exclusão da árvore, e só os que estavam nela voltam; o conjunto da conversa com o nome pedido ou "Conjunto A",
  no lugar dos membros, e o que vai ao motor sem as marcas da tela) e `conversaGrafico.test.mjs` (o nome do conjunto no pedido);
  pytest, `test_conversa_grafico.py` ("agregue … como …" e a resposta "Agrupei …, no lugar deles") e `test_contexto_conversa.py`
  (Agrupar territórios entre as funções da página, sem o Juntar); navegador, o passo 12 de `ui_area_de_analise.py` (o Juntar fora
  das Ferramentas; o modo "Agrupar territórios", com "Conjunto A", pela busca e pela lista do estado; a linha em "Na análise"; a
  busca na tabela) e o passo 14 de `ui_navegacao.py` (os três modos; o aceite com a base versionada: "Pará · 142 de 144
  municípios", "Carajás · conjunto · 2 municípios · 894 médicos · 1,52 por mil", com a ressalva; Carajás no lugar das duas no
  gráfico; o ✎ com MACAPA (AP), "Salvar conjunto" e a trilha "Brasil › Seleção"; o × ("Desfazer o conjunto …") que devolve só o
  Pará; "agregue Marabá e Parauapebas como Carajás" com o selo e "Agrupei …").
- **Os estados em tela estreita (06/11/2026, item 7 do comando):** Node, `areaDeAnalise.test.mjs` (`ordemDoIndicadorDe` e
  `destaquesDaOrdem`, com os empates no corte); navegador, o passo 13 de `ui_navegacao.py` (a 360 px, nos modos claro e escuro: a
  lista na ordem do motor, do DF, 4,41, ao MA, 1,13, com "Brasil 2,36", sem textos sobrepostos e com o alvo de 40 px; nas bolhas,
  só os destaques rotulados, sem sobreposição, e a sigla do Pará junto da bolha); pytest, `test_painel_pagina.py` (a ordem do
  motor nos estados, com o catálogo sintético e com a base versionada).
- **Pergunta não é comando (06/11/2026, item 4 do comando, parte B):** Node, `areaDeAnalise.test.mjs` (`lugarConfere`: a trilha
  e os itens do lugar pedido) e `conversaGrafico.test.mjs` (a ação `destacar` e o pedido único); navegador, o passo 12 de
  `ui_navegacao.py` (a pergunta na Análise Espacial do Pará, o destaque de Marabá sem mudar a tela, "Abrir MARABA (PA)" com a
  mesma referência em todas as abas e o selo, o Amapá com a mesma referência e "Ir para MARABA (PA)").
- **Uma seleção só e a proteção (06/11/2026, item 4 do comando, parte A):** Node, `frontend/tests/areaDeAnalise.test.mjs`: a base
  na seleção (`baseNaSelecao`, `selecaoDaBase`, `consultaNaSelecao`), a consulta inicial e a referência pelo nome com a base na
  seleção, a pendência da seleção vazia, a consulta da conversa que muda a seleção (o extremo vira a seleção, e a referência nomeia
  a de antes), o estado guardado com outra base, `semTerritorios` sem seleção e a frase da proteção (`deOndeEhOResultado`);
  `painel.test.mjs`, a base da referência pelo nome. Navegador: `ui_area_de_analise.py` (a janela sem seleção, com a base
  incompleta; a aba Base com a seleção em uso e os filtros; a proximidade pela conversa com o extremo como seleção),
  `ui_mapa.py` (só BOA VISTA na base pelo toque na bolha, com a mesma referência), `ui_planilha_ficticia.py` (a concordância de
  "Só as que eu marcar" na referência) e `ui_navegacao.py` (a proteção, com o pedido retido e com a falha simulada, e o
  "Atualizar").
- **Navegação por níveis (06/11/2026):**
  - Node: `frontend/tests/areaDeAnalise.test.mjs` cobre a trilha (`lugarDaTrilha`: o todo, o estado inteiro e em parte, o
    município com o estado, a seleção livre, a planilha), o Ver por (`opcoesVerPor`: Estado e Município no todo e sem nada
    marcado, uma opção só num estado), a faixa (`desdeDaFaixa`, `populacaoResumida`, `textoDaReferencia`, `nomeCurtoDoNivel`), o
    mapa vendo por estado (a disponibilidade, os quintis no pedido e os itens com os estados), o Brasil que deixa de ser unidade
    (o pedido da conversa e o estado salvo levam ao todo, vendo por estado) e o cliente de `/api/painel/lugar`;
    `frontend/tests/mapa.test.mjs`, a cena vendo por estado (o estado com o ponto de desenho vira ponto; as sedes ficam de
    fundo); `frontend/tests/painel.test.mjs`, o texto da Análise Espacial vendo por estado.
  - pytest: `backend/tests/test_painel_pagina.py` confere `/api/painel/lugar` (os números prontos das fontes nacional e estadual,
    iguais aos do nível estados e da linha de contexto, a variação, a série e as recusas; com a base versionada, os números de
    aceite: 502.495, 212.583.750, 2,36, a variação desde junho de 2021 e o Pará com 10.307 e 1,19); `test_painel_mapa.py`, os
    pontos de desenho dos estados (a média das sedes válidas; com a base versionada, 27 estados e o Pará com 144 sedes).
  - Navegador: o roteiro novo `backend/tests/ui_navegacao.py` (suíte `base-versionada`) percorre os aceites do comando (a faixa
    do Brasil, Ver por Estado com 27 pontos e Município com 5.570, o mapa dos estados, "Brasil › Pará" com 144 municípios e a linha
    do Pará, "Brasil › Pará › MARABA (PA)" com o cartão de 472 médicos e 1,64, a volta pela trilha sem o Desfazer e o Desfazer
    depois, a trilha igual em todas as abas, a Série temporal com as referências, a Análise Espacial vendo por estado e "Mostre o
    Pará" pela conversa). Mudam de propósito: `ui_area_de_analise.py` (o Ver por sem o Brasil, a trilha e a faixa, o mapa ligado
    nos estados, voltar pela trilha, a Comparar aberta para marcar com o Enter, o Brasil inteiro pela raiz vendo por estado);
    `ui_mapa.py` (o mapa dos estados com 27 bolhas e os quintis, o Ver por Município, o clique que marca com a Comparar aberta);
    `ui_responsivo.py` (no celular, a dica pelo foco e o toque que abre o cartão do município, dentro da janela);
    `ui_modo_escuro.py` (a trilha e a faixa no escuro, no lugar do motivo do mapa desligado); e `ui_conversa_grafico.py` ("ver no
    mapa" vendo por estado troca a vista).
- **Seleção unificada, totais individualizados e responsividade (05/11/2026):**
  - Node: `frontend/tests/areaDeAnalise.test.mjs` cobre as equivalências completas da árvore (os municípios de um estado todos
    marcados viram o estado inteiro; todos os estados inteiros, o Brasil inteiro, só quando cobrem todas as unidades; um estado
    inteiro absorve os seus avulsos), as unidades de análise permitidas pela seleção (os estados só com estados inteiros, o
    Brasil só com o Brasil inteiro, os atalhos sem nada marcado), a mudança pela árvore e pela unidade, o alinhamento dos pedidos
    da conversa e do Histórico (`unificarEscolha`), os estados em parte e o Limpar da seleção inteira (`limparEscolha`);
    `frontend/tests/painel.test.mjs`, a ressalva das somas (o texto do comando) na dica do conjunto e na limitação.
  - pytest: `backend/tests/test_painel_pagina.py` confere `contexto.estados` (a contagem da fonte estadual, a mesma do nível
    estados, pelo grupo ou pela lista completa; nada com exclusões; a densidade não avaliável com a população estadual
    incompleta) e `contexto.brasil_completo` (por todos ou por todos os estados inteiros), sem mudar os níveis estados e Brasil
    nem a chave do cálculo; com a base versionada, o Amazonas pela fonte estadual e o Brasil inteiro pela nacional (502.495 em
    junho de 2024), nenhum dos dois igual à soma dos municípios.
  - Navegador: `backend/tests/ui_responsivo.py` (suíte `base-versionada`), em 320, 360, 390, 430, 768, 1.024 e 1.440 px, no claro
    e no escuro, com o toque no celular: nada passa da largura da janela, os nomes dos estados inteiros e os alvos de toque de 40
    px, o Amazonas inteiro com um município do Pará, os totais na Seleção e no resultado, a legenda das bolhas sem textos
    sobrepostos, a dica e o ritmo de variação dentro da janela, a legenda de tamanho do mapa, a disposição de referência no
    computador e, no escuro, os textos a 4,5:1 ou mais. Os roteiros `ui_area_de_analise.py`, `ui_pagina_unica.py`, `ui_mapa.py`,
    `ui_modo_escuro.py`, `ui_planilha_ficticia.py`, `ui_conexao.py` e `ui_hospedagem.py` seguem a seleção unificada (a unidade
    Estados como atalho de todos os estados, a raiz da árvore no lugar de "Marcar todos os municípios do Brasil", a lista do
    estado aberta no lugar e o Limpar da seleção inteira).
- **Modelo puro (Node):** `frontend/tests/painel.test.mjs`. Cobre a formatação pt-BR; o tamanho pela população; o eixo Y do
  indicador com o arranjo horizontal sem sobreposição; o modo leve preso à largura; a ausência de escala logarítmica
  automática; a análise espacial; o cometa vertical só com a variação do motor; as camadas de cor (classe, grupos, faixas,
  condições e ordem); a nomenclatura territorial (municípios e estados; distritos e províncias; comunas); a escolha de
  territórios (marcar e desmarcar unidades e grupos; desde 24/10/2026, a seleção cumulativa entre estados, o que está marcado
  estado a estado, o resumo da seleção, inclusive a planilha sem a lista das unidades, e o lugar no título, com os nomes de uma
  ou duas unidades); o título; as opções do pedido com as chaves do contrato (também no nível Brasil e com os estados
  escolhidos); a comparação que sai quando os itens dela saem da análise; o que falta para pedir; a disponibilidade das famílias; o comando da conversa; a janela e as séries; a tabela em páginas; o CSV em
  precisão integral; o estado salvo; o contexto do gráfico; e a normalização da resposta no cliente. Desde 23/10/2026,
  `frontend/tests/areaDeAnalise.test.mjs` cobre os ajustes de cada análise (sem indicador na rotatividade; nos estados, os da
  distribuição), a disponibilidade do mapa com o motivo e o atalho, a pintura do mapa (a camada do gráfico, os quintis do motor
  ou a cor contínua da rotatividade, sem pergunta) e quando o pedido leva os quintis do mapa, a cor contínua e o tamanho, as
  ligações (até 30), o estado salvo com a vista (e o estado antigo sem ela), o aspecto "mapa" dos não avaliáveis, a vista
  pedida na conversa, a frase-resumo no cliente e no arquivo de método, os dados do mapa normalizados e, desde o pedido
  integrado de 23/10/2026, os nomes das abas, a abertura sem seleção, a apresentação de cada aba (base do Brasil, planilha de
  distritos e antes dos dados, sem códigos internos), o que significa cada classe da tendência, o motivo de cada unidade em
  palavras e a nota das sem classificação; desde 24/10/2026, o quadro de setas (um ponto por período, uma seta por avanço com o
  sinal do motor, a escala da linha, a lacuna sem ponto inventado e a ordem por classe), as classes em palavras simples, com um
  exemplo cada (os exemplos conferidos pela mesma regra do motor, `classify_speeds`, passo a passo), o que a classe quer dizer
  (`significadoDaClasse`), a Seleção só com a orientação curta e a apresentação sem códigos; desde a segunda rodada de
  24/10/2026, o histórico do Desfazer (um passo por ação, o arraste contínuo como um passo só, o limite de 80 passos e, desde
  25/10/2026, os textos do botão e do aviso com o nome Desfazer), o período com que a tendência abre (`janelaPadrao`: o anual; sem ele, o único ritmo; sem nenhum, a escolha), as
  visões (Tendência, Trajetória e Série temporal) e os ajustes de cada uma, o intervalo da Série temporal (a extensão inteira,
  o intervalo escolhido, a leitura da resposta, o CSV com uma coluna por competência e o método), o desenho dela (a cor única
  e o conjunto não comparável só com os pontos), a Trajetória (os períodos do meio no rastro e na dica, sem caminho sem a
  variação) e a Escolha dos territórios (desde 27/10/2026, no lugar do território de referência: a consulta inicial, a leitura
  sem perda e a normalização para o motor, as pendências com os textos do comando, a frase-resumo por modelo, o valor dos
  filtros pela natureza do indicador, o pedido com `consulta`, a migração do estado salvo de antes, a resposta com
  `referencia_do_item`, a dica, o CSV, as ligações do mapa e a apresentação); desde 25/10/2026, o mapa
  com todas as unidades em análise (`itensParaOMapa`), os filtros que esmaecem nele (`dentroDosFiltros`), a cor única vazada sem
  o valor do indicador, o aviso "Fora do gráfico" (`textoForaDoDesenho`) e a opacidade das bolhas, que não depende da seleção
  (`opacidadeDaBolha`); e a base ligada à referência (`basesPossiveis`, `parDaBase`, `paresDasBases`,
  `referenciasDeContexto`, `textoDoParDaBase`, `textoDosTerritoriosBase` e `dicaDaReferenciaDeContexto`: a referência mais
  próxima de cada município da base, fora da análise e pelo nome, o empate com todas as empatadas, sem referência, a
  referência de contexto com as bases ligadas, os textos e a dica e a escala do gráfico com as referências de contexto). `frontend/tests/painel.test.mjs` cobre o
  campo Período: os últimos 4 períodos de cada ritmo (anual, semestral, base mensal, anos), o ritmo indisponível com o motivo e
  o ritmo de uma janela; e, desde a regra sem janela longa (24/10/2026), o ritmo pelos intervalos e a janela que vem da
  conversa (os últimos 4 do ritmo, com o aviso; sem ritmo, o aviso da escolha; nada na rotatividade nem na análise espacial);
  desde 25/10/2026, a legenda de tamanho na proporção exata (nenhuma referência abaixo do mínimo visível).
  O modo escuro tem `frontend/tests/modoEscuro.test.mjs`: a loja do esquema
  (o escuro só na tela e fora da impressão, o aviso síncrono no começo da impressão), as paletas do gráfico e do mapa por
  esquema (o claro igual ao de antes; no escuro, os valores validados, as rampas do escuro ao claro, o zero abaixo dos braços, o
  contraste), a pintura de cada camada no escuro, as variáveis de `styles.css` contra as paletas e contra as classes do
  Tailwind, o contraste dos textos, avisos, links e botões nas superfícies escuras, o item selecionado (AJ-11: as variáveis
  nos dois blocos, o claro igual ao de antes, os contrastes do escuro e as regras que usam as variáveis) e a ausência de cor
  fixa nas folhas de estilo.
- **Navegador:** `backend/tests/ui_area_de_analise.py`, nas suítes `bloco1` (catálogo sintético) e `base-versionada`
  (`ADT_BLOCK1_REAL=1`). Confere: E0 sem números nem pedido, desde 24/10/2026 sem as abas, só com a identificação, a chamada e
  as duas entradas; a base sem seleção automática (nenhum pedido, a Seleção aberta e as abas das análises com a apresentação
  em "Entenda esta análise", recolhido desde a primeira visita e, depois, como a pessoa deixou); desde 05/11/2026, a Seleção
  unificada (desde 06/11/2026, o Ver por Estado como atalho de todos os estados, o Ver por que some com uma opção só, o Brasil
  inteiro pela raiz vendo por estado e, pelo Ver por, por município, com o total nacional); E1 com os estados escolhidos, a
  instrução e a ação na dica;
  desde 24/10/2026, a seleção cumulativa entre estados (abrir outro estado não muda nada nem pede ao motor), a busca no alto, o
  todo como referência (desde 06/11/2026, no lugar do Brasil como unidade: a trilha, a faixa e o Ver por sem o Brasil) e os
  estados escolhidos no pedido (`estados`); desde a segunda rodada de 24/10/2026, o nome da plataforma em E0; Desfazer (o "Voltar" até
  25/10/2026, desde então com a seta curva do desfazer, `lucide-undo`) e Limpar seleção no alto, lado a lado e fixos ao rolar (o
  Desfazer desligado, com "Nada para desfazer ainda", e, depois de cada passo, o `title` com o que ele desfaz: abrir uma aba,
  marcar e desmarcar, o × de um município e de um estado, abrir os municípios pela bolha, Limpar seleção, a régua, o território
  de referência, o período, a visão, Limpar filtros; cada Desfazer devolve o estado de antes, um passo por vez, com o aviso
  "Desfeito: …"); Limpar seleção sem apagar os dados (os botões de antes da Seleção, "Desfazer" e "Desfazer a limpeza", não
  existem mais: o único `analise-desfazer` é o do alto); a lista de um estado aberta no lugar, com o botão que só a fecha (até
  05/11/2026, "Voltar aos estados"); a Seleção em duas áreas, com o que está marcado à direita, estado a estado, e o × de
  cada município e de cada estado, desfeitos pelo Desfazer; as abas só com o nome (sem os apoios de antes); os ajustes dentro de cada
  análise (estados, Distribuição, Análise espacial e Tendência, com o mesmo indicador e a escala fora deles, na barra junto do
  desenho); a vista do desenho (o gráfico de início; desde 06/11/2026, o mapa ligado também vendo por estado; na Série
  temporal, desligado, com o motivo); abrir o Amazonas pela bolha e pela lista; a frase-resumo do motor, com a competência da resposta (e fora da tela
  quando o indicador à vista não é o do cálculo); marcar e desmarcar, marcar e desmarcar todos (sem seleção, nada da seleção
  anterior à vista); os quintis do mapa no pedido e a Quantidade (um pedido; a volta à densidade, da memória); a régua pelo
  teclado e pelo mouse; quartis; a análise espacial com a Escolha dos territórios (desde 27/10/2026: a janela que abre
  sozinha, com o título e o contexto; as duas abas, só a ativa à vista; a frase-resumo, com os trechos que abrem as abas e o
  incompleto destacado; a base sem as opções relativas; nenhum lado com filtro de distância; nada de ranking, OU ou NÃO; as
  pendências do comando no rodapé e no status da aba, com "Calcular" desligado; as contagens e as prévias iguais às do motor;
  o pedido com a consulta; o eixo X e as distâncias iguais às do motor, nunca até o próprio município; a dica com a referência
  mais próxima; os marcados com a lista do motor; a referência vazia, com quem ficou fora da base pelo nome e sem distância
  zero; o Desfazer; o convite ao mapa na base versionada; a recusa e a pendência no catálogo sintético); a tendência (o Anual, ou o único ritmo da base, e o Gráfico ao abrir; "Entenda esta
  análise" recolhido; o painel "Como ler" à direita e a divisória pelo teclado, com os limites; as visões Tendência, Trajetória,
  com os pontos dos períodos do meio, e Série temporal, com toda a série e o intervalo escolhido em "De" e "Até", no pedido
  `serie`, e o Método; entre a Tendência e a Trajetória, a troca não pede nada ao motor), com a nota das sem classificação e o
  motivo em palavras na dica, o campo Período (o anual desligado, com o motivo, no catálogo sintético; os últimos 4 períodos no
  pedido) e o quadro de setas (cada linha com a classe na coluna "Tendência", uma seta por velocidade do motor com o sinal dela e
  um ponto por observação; a ordem por classe; o filtro pela contagem; a escolha da linha e o ritmo de variação dela no painel
  (desde 05/11/2026: o título com o nome da linha, a explicação, os valores do motor e o intervalo efetivo de cada um); a
  dica no mouse e no foco); a rotatividade com a apresentação e o motivo, sem pedido; Condições (com o convite ao mapa),
  Ordenar e Comparar (com a orientação e os escolhidos em etiquetas, sem os cartões de valores; desde 25/10/2026, as bolhas
  marcadas para Comparar sem esmaecer as demais, todas com a opacidade inteira); desde 06/11/2026, o Juntar fora das Ferramentas
  e Agrupar territórios na Seleção (desde 07/11/2026, um dos modos; a busca e a lista do estado, o conjunto no lugar dos membros, a
  linha em "Na análise" com a ressalva) e a busca na tabela dos Detalhes; "Limpar filtros", desfeito pelo
  Desfazer; o CSV; os Detalhes; o modo leve com todos os municípios do Brasil (base versionada); e o celular (o painel dos
  ajustes na largura, a vista à vista, Desfazer e Limpar seleção dentro da largura e as duas áreas da Seleção uma sobre a
  outra). Cada bolha é conferida com a resposta do motor. O mapa em si (pontos, pintura, transição e lado a lado) tem
  roteiro próprio.
- **Navegador, mapa:** `backend/tests/ui_mapa.py`, na suíte `base-versionada`, confere o mapa contra as respostas do motor
  (detalhes em [MAPA_DA_PAGINA_UNICA.md](MAPA_DA_PAGINA_UNICA.md#testes)).
- **Tipografia:** `frontend/tests/tipografia.test.mjs` confere a Inter embutida (as duas regras `@font-face` com os arquivos do app,
  `font-display: swap`, a licença e nenhuma URL externa nas folhas nem na página), o piso e os inteiros da escala nas três folhas e
  nas classes do Tailwind, a marca, a conversa (os balões do agente sem o corte da antiga "última resposta", o campo de mensagem e os
  textos de apoio), a largura estimada dos rótulos com o tamanho da folha, a nova medida dos nomes do mapa quando a fonte chega e o
  contraste no claro dos textos pequenos (o turquesa e o cinza de texto a 4,5:1 ou mais, sem `text-teal` em texto). No navegador,
  `ui_pagina_unica.py` (suítes `bloco1` e `base-versionada`) confere a Inter carregada do próprio servidor, a marca ("da Força de
  Trabalho na Saúde" com 13,5 px ou mais e menor que o nome) e nenhuma letra à vista abaixo do piso (caixa alta e números de eixo à
  parte), na abertura (com a conversa) e com os estados no gráfico.
- **Navegador, planilha fictícia:** `backend/tests/ui_planilha_ficticia.py`, na suíte `bloco1` (desde 28/10/2026), baixa o
  modelo pela janela de envio, preenche-o com 16 comunas inventadas em 4 condados (com códigos, coordenadas e cinco
  competências), envia, dá os nomes no painel "Colunas" e percorre a Seleção, a Distribuição (Condições, CSV com a coluna
  "Condado" e o método com a nota das chaves), a Análise Espacial (a Escolha dos territórios com "Mesmo condado de cada comuna da
  base", o cálculo, a linha da base e "Entenda esta análise"), a Tendência ("Toda a planilha" no título) e a conversa (a
  orientação, "As demais", o condado reconhecido pelo nome e, desde 07/11/2026, "Mostre os condados", com as 4 bolhas dos
  condados e a trilha no todo; antes, nenhum nível acima das comunas). No fim, confere que nada do que
  esteve à vista, nem os atributos lidos por leitores de tela, traz município, UF, IBGE, Brasil, sede municipal ou as formas de
  concordância de antes.
- **Navegador, modo escuro:** `backend/tests/ui_modo_escuro.py`, na suíte `bloco1`, com o navegador no escuro
  (`color_scheme="dark"`): o aviso de privacidade, a página com o banner, as entradas dos dados, as abas e a apresentação, a
  conversa, a base sem seleção, os estados e o Amazonas com fundo escuro e textos a 4,5:1 ou mais (pelo estilo calculado); as bolhas na série única do escuro (`#1ba3b5`), com o anel na superfície escura; a
  dica, o painel de uma função, os Detalhes e o diálogo de Nova sessão; desde o AJ-11, a aba ativa e um botão pressionado escuros, com
  a borda verde-água, e o traço do painel da aba, com o claro de antes pelo `emulate_media`; o mapa (a superfície escura no canvas, as cores do
  escuro e a legenda dos quintis, ou, se o motor não entregar os pontos no catálogo sintético, só a área do mapa, com o
  registro na saída); a
  impressão de volta ao claro; e, desde 05/11/2026, o personagem (a imagem rasterizada do desenho original, com o cabelo escuro)
  no escuro e num navegador à parte com o escurecimento forçado do Chrome (`--enable-features=WebContentsForceDark`, o aparelho
  no claro), com o controle de que a página de fato escureceu. Tira capturas (`escuro-*.png`) para a conferência visual.
