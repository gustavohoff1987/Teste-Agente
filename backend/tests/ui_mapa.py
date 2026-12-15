"""Mapa da página única (23/10/2026), com a base versionada (somente leitura): a segunda vista do gráfico.

Confere, contra as respostas de /api/painel e de /api/painel/mapa: com os estados como unidade ("Só os estados", na Seleção de
Territórios, porque a base abre sem seleção), o mapa com uma bolha por estado no ponto de desenho que o servidor calcula, a média
das coordenadas das sedes dos municípios dele, com as sedes ao fundo e os quintis do motor (06/11/2026, item 3.2 do comando:
divergência aprovada de RQ-REP-07 só para a bolha no centro, sem ladrilhos); os municípios do Brasil no mapa (desde o comando
V22, pela caixa do Brasil na Seleção, no lugar do Ver por Município da faixa); os pontos do motor (sede municipal, IBGE) e o
fundo com as demais unidades; sem a pergunta "Como pintar o mapa?"
(retirada em 23/10/2026): sem cor própria da análise, os 5 grupos iguais (quintis) que o motor devolve junto com a análise
(`grupos_mapa`), com a mesma contagem por cor e a legenda; o enquadramento inicial com contexto em volta dos pontos; os quintis do
gráfico (Grupos) também no mapa; a régua que esmaece sem esconder, a seleção e a dica iguais às do gráfico, o zoom livre com o
mapinha do canto, o mapinha na dica do gráfico, o convite depois das Condições, as ligações ilustrativas da análise espacial (até
a referência mais próxima de cada município da base, na Escolha dos territórios, desde 27/10/2026), o clique no ponto que
marca com a Comparar aberta (sem ela, desde 06/11/2026, tocar num município abre o lugar dele na trilha), Roraima com todos os
municípios no mapa, também BOA VISTA, sem referência no recorte e fora do gráfico, com o aviso pelo nome, e as legendas de
tamanho na proporção exata (25/10/2026), cada município da base ligado à referência mais próxima dele no gráfico e no mapa
(25/10/2026), só BOA VISTA na base pelo toque na bolha dela (desde 06/11/2026, a base é a seleção em uso; antes, a escolha direta
da base, só os marcados), o lado a lado em telas largas (sem legenda repetida), o Histórico que reabre a análise no mapa sem recalcular e o celular. Nenhuma
cor, classe ou contagem é criada na tela: tudo vem do motor. Servidor serve_ui_offline.py; nunca chama o provedor de IA.
"""
import json
import os
import re
from collections import Counter
from pathlib import Path

from playwright.sync_api import expect, sync_playwright
from ui_support import URL, linha_do_estado, offline

OUTPUT = Path(__file__).resolve().parents[2] / ".local" / "ui-validation"
AM = "13"  # prefixo IBGE do Amazonas
GANCHO = """() => { const m = window.__adtMapa; if (!m) return null;
  return { pintura: m.pintura, escala: m.escala, dominio: m.dominio, contexto: m.contexto, esmaecidos: m.esmaecidos,
           brasil: m.brasil, largura: m.largura, altura: m.altura, vista: m.vista, desenhos: m.desenhos, pontos: m.pontos }; }"""
# A legenda de tamanho do gráfico numa só leitura (15/12/2026): a largura de cada gráfico, a largura em que ele está desenhado (o
# viewBox, que montarGrafico faz com max(280, largura)) e o valor e o raio de todas as marcas, na mesma avaliação do navegador.
LEGENDA_DO_GRAFICO = """area => ({
  larguras: [...area.querySelectorAll('[data-testid="analise-grafico"]')].map(g => {
    const caixa = g.querySelector(':scope > svg')?.viewBox?.baseVal;
    return [g.clientWidth, caixa ? caixa.width : null]; }),
  marcas: [...area.querySelectorAll('[data-testid="analise-legenda-tamanho-item"]')].map(e => [+e.dataset.valor, +e.dataset.raio]) })"""


def options_of(request):
    return json.loads(request.post_data.split('name="options"\r\n\r\n', 1)[1].split("\r\n--", 1)[0])


def referencias_do_item(item):
    """Os territórios de referência de um item na resposta (o primeiro e os empatados)."""
    ref = item.get("referencia_do_item")
    if not ref:
        return []
    return [ref["id"]] + [e["id"] for e in ref.get("empate") or [] if e["id"] != ref["id"]]


def main():
    assert os.getenv("ADT_BLOCK1_REAL") == "1", "o roteiro do mapa usa a base versionada (suíte base-versionada)"
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel=os.getenv("ADT_BROWSER_CHANNEL", "chrome"))
        context = browser.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True)
        offline(context)
        page = context.new_page()
        failures, llm_calls, painel_calls, mapa_calls, pedidos = [], [], [], [], []
        page.on("pageerror", lambda error: failures.append(str(error)))
        page.on("request", lambda request: llm_calls.append(request.url) if "/api/llm/interpret" in request.url else None)
        page.on("request", lambda request: painel_calls.append(request.url) if request.url.endswith("/api/painel") else None)
        page.on("request", lambda request: pedidos.append(request)
                if request.url.endswith("/api/painel") and request.method == "POST" else None)
        page.on("request", lambda request: mapa_calls.append(request) if request.url.endswith("/api/painel/mapa") else None)
        respostas_mapa = []
        page.on("response", lambda resposta: respostas_mapa.append(resposta)
                if resposta.url.endswith("/api/painel/mapa") and resposta.request.method == "POST" else None)
        page.goto(URL)

        def resposta_do_mapa(com_grupos):
            """A última resposta de /api/painel/mapa com (ou sem) os pontos de desenho dos estados. Desde o comando V22, o mapa da
            seleção fica no painel direito da Seleção e pede os pontos ali; o mapa da análise usa a mesma memória, sem novo pedido."""
            for _ in range(360):
                for resposta in reversed(respostas_mapa):
                    if bool(options_of(resposta.request).get("grupos")) == com_grupos:
                        return resposta
                page.wait_for_timeout(500)
            raise AssertionError("nenhuma resposta de /api/painel/mapa " + ("com" if com_grupos else "sem") + " os grupos")
        page.get_by_role("button", name="Li e concordo", exact=True).click()
        area = page.get_by_test_id("area-de-analise")
        mapa = area.get_by_test_id("mapa-analise")
        territorios = area.get_by_test_id("analise-territorios")

        def shot(name):
            page.wait_for_timeout(700)
            page.screenshot(path=str(OUTPUT / ("mapa-" + name + "-real.png")), full_page=True)

        def respond(action, timeout=180000):
            """A resposta de /api/painel e as opções do pedido feito pela ação. Só vale um pedido feito depois do início da ação: a
            resposta de um pedido anterior ainda em curso (o "Limpar" das Condições pede ao motor sem que o roteiro espere) pode
            chegar depois e não é a desta ação."""
            antes = len(pedidos)
            with page.expect_response(lambda r: r.url.endswith("/api/painel") and r.request.method == "POST"
                                      and any(r.request is pedido for pedido in pedidos[antes:]), timeout=timeout) as event:
                action()
            return event.value, options_of(event.value.request)

        def ok(action, timeout=180000):
            response, sent = respond(action, timeout)
            assert response.status == 200, response.text()[:2000]
            return response.json(), sent

        def aperta(locator):
            """Botões pelo teclado (também os aria-disabled, que mostram o motivo), como nos outros roteiros."""
            locator.scroll_into_view_if_needed()
            locator.focus()
            locator.press("Enter")

        def marca(locator):
            locator.scroll_into_view_if_needed()
            locator.focus()
            locator.press("Space")

        def abre(funcao):
            botao = area.get_by_test_id("analise-funcao-" + funcao)
            if botao.get_attribute("aria-expanded") != "true":
                aperta(botao)
            painel = area.get_by_test_id("analise-painel")
            expect(painel).to_have_attribute("data-painel", funcao)
            return painel

        def fecha():
            if area.get_by_test_id("analise-painel").count():
                aperta(area.get_by_test_id("analise-painel-fechar"))
                expect(area.get_by_test_id("analise-painel")).to_have_count(0)

        def gancho():
            return page.evaluate(GANCHO)

        def desenhado(pontos, pintura=None, timeout=60000):
            """Espera o mapa à vista com `pontos` pontos do resultado (e a pintura pedida) e devolve o gancho de teste."""
            expect(mapa).to_be_visible(timeout=timeout)
            expect(mapa).to_have_attribute("data-pontos", str(pontos), timeout=timeout)
            if pintura:
                expect(mapa).to_have_attribute("data-pintura", pintura, timeout=timeout)
            page.wait_for_function("([n, pintura]) => { const m = window.__adtMapa; return !!m && m.largura > 0 && "
                                   "m.pontos.length === n && (!pintura || m.pintura === pintura); }", arg=[pontos, pintura], timeout=timeout)
            return gancho()

        def com_ponto(body, dados):
            """Itens que o mapa desenha: as unidades com coordenada válida (estados e conjuntos não têm ponto), também, desde
            25/10/2026, as que o gráfico deixa de fora por falta do valor que as posiciona (o indicador ou a distância)."""
            return [item for item in body["itens"] if item["tipo"] == "municipio" and item["id"] in dados]

        def estavel():
            """O gancho depois de o desenho assentar. Fechar um painel devolve a largura ao desenho (com a janela larga, o painel
            ocupa uma coluna ao lado): o canvas cresce e o mapa se reenquadra logo depois. Vale quando duas leituras seguidas
            têm o mesmo tamanho, a mesma vista e o mesmo número de desenhos."""
            anterior = None
            for _ in range(40):
                atual = gancho()
                chave = atual and json.dumps([atual["largura"], atual["altura"], atual["vista"], atual["desenhos"]], sort_keys=True)
                if chave and chave == anterior:
                    return atual
                anterior = chave
                page.wait_for_timeout(250)
            raise AssertionError("o desenho do mapa não assentou")

        def legenda_do_grafico():
            """Valor e raio de todas as marcas da legenda de tamanho do gráfico, lidos de uma só vez depois de a largura
            estabilizar (15/12/2026). De volta do mapa, o gráfico desenha primeiro na largura inicial (900 px, raio máximo 26) e
            redesenha na largura medida (raio máximo 34): as marcas de mesmo valor são atualizadas no lugar, e as outras saem da
            tela. O evaluate_all acha as marcas e só depois as lê, em duas idas ao navegador, e pegou os dois desenhos
            ([[200000, 22.18], [50000, 11.09], [20000, 5.36]]: as duas primeiras do raio máximo 34; a terceira, do 26, já fora da
            tela). Vale quando cada gráfico está desenhado na largura que tem e duas leituras seguidas são iguais."""
            anterior = None
            for _ in range(40):
                atual = area.evaluate(LEGENDA_DO_GRAFICO)
                na_largura = bool(atual["larguras"]) and all(desenho == max(280, medida) for medida, desenho in atual["larguras"])
                if na_largura and atual == anterior:
                    return atual["marcas"]
                anterior = atual
                page.wait_for_timeout(250)
            raise AssertionError("a largura do gráfico não estabilizou: " + json.dumps(anterior))

        def alcancaveis(pontos):
            """Ids dos pontos em que o clique cai no próprio canvas (sem legenda, controle, pergunta ou conversa por cima)."""
            return set(mapa.get_by_test_id("mapa-canvas").evaluate(
                "(c, pontos) => { const caixa = c.getBoundingClientRect(); return pontos.filter(p => "
                "document.elementFromPoint(caixa.left + p.x, caixa.top + p.y) === c).map(p => p.id); }", pontos))

        def ponto_isolado(pontos, evitar=(), livres=None):
            """O ponto à vista mais longe dos vizinhos (o clique e o mouse acertam só ele), entre os `livres` quando dados."""
            candidatos = [p for p in pontos if p["naTela"] and not p["esmaecido"] and p["id"] not in evitar
                          and (livres is None or p["id"] in livres)]
            assert candidatos, "há pontos à vista no mapa"

            def folga(p):
                return min(((p["x"] - q["x"]) ** 2 + (p["y"] - q["y"]) ** 2) ** 0.5 - q["r"] - p["r"]
                           for q in pontos if q["id"] != p["id"] and q["naTela"])
            return max(candidatos, key=folga)

        def confere_quintis(body, ids, estado):
            """A cor de cada ponto é o grupo do mapa que o motor devolveu (grupo_mapa): a mesma contagem por cor, e a legenda
            com as contagens do motor."""
            por_grupo = Counter(item["grupo_mapa"]["indice"] for item in body["itens"] if item["id"] in ids and item.get("grupo_mapa"))
            por_cor = Counter(ponto["cor"] for ponto in estado["pontos"] if not ponto["vazada"])
            assert por_grupo and sorted(por_cor.values()) == sorted(por_grupo.values()), (por_cor, por_grupo)
            legenda = mapa.get_by_test_id("mapa-legenda")
            expect(legenda).to_have_attribute("data-tipo", "quintis")
            expect(legenda.get_by_test_id("mapa-legenda-quintis")).to_contain_text("5 grupos iguais (quintis)")
            quintis = legenda.get_by_test_id("mapa-quintil")
            expect(quintis).to_have_count(5)
            contagens = body["grupos_mapa"]["contagens"]
            valores = list(contagens.values()) if isinstance(contagens, dict) else contagens
            for indice, valor in enumerate(valores, start=1):
                expect(legenda.locator('[data-testid="mapa-quintil"][data-chave="' + str(indice) + '"]')).to_have_attribute(
                    "data-contagem", str(valor))
            expect(mapa.get_by_test_id("mapa-pergunta")).to_have_count(0)

        def no_canvas(ponto):
            canvas = mapa.get_by_test_id("mapa-canvas")
            canvas.evaluate("e => e.scrollIntoView({block: 'center', behavior: 'instant'})")
            caixa = canvas.bounding_box()
            return caixa["x"] + ponto["x"], caixa["y"] + ponto["y"]

        # A caixa da conversa, se estiver aberta, fica minimizada enquanto o roteiro usa o mapa.
        chat = page.get_by_test_id("painel-chat")
        if chat.count() and chat.get_by_test_id("painel-chat-minimizar").count() and chat.get_attribute("data-minimizada") != "true":
            chat.get_by_test_id("painel-chat-minimizar").click()

        # 1. Estados (E1): a base abre sem seleção; os estados vêm da Seleção de Territórios ("Só os estados", na linha do Brasil,
        # desde o comando V22: todos os estados como unidade). Com os estados, o mapa existe desde 06/11/2026 (item 3.2 do comando; divergência aprovada de RQ-REP-07
        # só para isto): cada estado é uma bolha no ponto de desenho que o servidor calcula (a média das coordenadas das sedes dos
        # municípios dele, só para desenhar), com as sedes ao fundo; sem cor própria da análise, os 5 grupos iguais (quintis) que o
        # motor devolve junto com a análise. Nenhum ladrilho, nenhuma posição calculada na tela.
        area.get_by_test_id("analise-fonte-brasil").click()
        expect(area.get_by_test_id("analise-aba-territorios")).to_have_attribute("aria-selected", "true", timeout=120000)
        expect(area).to_have_attribute("data-aba", "territorios")
        expect(area.get_by_test_id("analise-aba-territorios-resumo")).to_have_text("Nenhum território selecionado")
        page.wait_for_timeout(500)
        assert not painel_calls and not mapa_calls, "sem territórios escolhidos, nada é pedido ao motor"
        so_estados = territorios.get_by_test_id("analise-raiz-so-estados")
        estados, sent = ok(lambda: aperta(so_estados))
        assert sent.get("nivel") == "estados" and sent.get("grupos_mapa") == {"tipo": "quintis"}, sent
        itens_estado = {item["id"] for item in estados["itens"] if item["tipo"] == "estado"}
        assert len(itens_estado) == 27 and all(item["tipo"] == "estado" for item in estados["itens"]), len(estados["itens"])
        aperta(territorios.get_by_test_id("analise-confirmar-selecao"))
        expect(area).to_have_attribute("data-aba", "distribuicao")
        expect(area).to_have_attribute("data-estado", "E1")
        expect(area).to_have_attribute("data-desenho", "grafico")
        botao_mapa = area.get_by_test_id("analise-desenho-mapa")
        expect(botao_mapa).not_to_have_attribute("aria-disabled", "true")
        expect(area.get_by_test_id("analise-desenho-motivo")).to_have_count(0)
        aperta(botao_mapa)
        resposta_mapa = resposta_do_mapa(True)  # pedida na Seleção, com os estados no mapa da seleção
        assert resposta_mapa.status == 200, resposta_mapa.text()[:2000]
        dados_estados = resposta_mapa.json()
        assert options_of(resposta_mapa.request) == {"competencia": estados["competencia"], "categoria": estados["categoria"],
                                                     "grupos": True}, options_of(resposta_mapa.request)
        centros = {grupo["id"]: grupo for grupo in dados_estados["grupos"]}
        assert set(centros) == itens_estado, sorted(centros)
        assert dados_estados["metodo_grupos"] == "CENTRO-DE-DESENHO-1", dados_estados.get("metodo_grupos")
        assert sum(grupo["unidades"] for grupo in centros.values()) == len(dados_estados["pontos"]), "cada sede em um estado"
        expect(area).to_have_attribute("data-desenho", "mapa")
        estado = desenhado(27, "quintis")
        assert {ponto["id"] for ponto in estado["pontos"]} == itens_estado
        assert estado["contexto"] == len(dados_estados["pontos"]), estado["contexto"]  # as sedes, ao fundo
        expect(mapa.get_by_test_id("mapa-nota")).to_contain_text("média das coordenadas das sedes")
        confere_quintis(estados, itens_estado, estado)
        expect(area.get_by_test_id("analise-escala")).to_have_count(0)
        shot("00-estados")

        # 2. Todos os municípios do Brasil, ainda no mapa (desde o comando V22, decisão 3, sem o Ver por Município da faixa; muda
        # de propósito este passo): na Seleção, "Só os estados" de novo tira os estados, e a caixa do Brasil marca os municípios;
        # "Confirmar seleção" volta ao mapa: os pontos do motor (sede municipal), o fundo e, sem cor própria da análise, os 5 grupos
        # iguais (quintis) que o motor devolveu com a análise, sem pergunta. Os pontos dos municípios vêm num pedido sem os grupos.
        expect(area.get_by_test_id("analise-faixa").locator('[data-testid^="analise-ver-por"]')).to_have_count(0)
        aperta(area.get_by_test_id("analise-aba-territorios"))
        with page.expect_response(lambda r: r.url.endswith("/api/painel/mapa") and r.request.method == "POST", timeout=180000) as evento:
            aperta(so_estados)
            expect(so_estados).to_have_attribute("aria-pressed", "false")
            brasil, sent = ok(lambda: marca(territorios.get_by_test_id("analise-raiz-caixa")))
        aperta(territorios.get_by_test_id("analise-confirmar-selecao"))
        assert sent["base"] == {"municipios": {"todos": True, "estados": [], "ids": []}}, sent
        assert sent.get("grupos_mapa") == {"tipo": "quintis"} and "grupos" not in sent, sent
        resposta_mapa = evento.value
        assert resposta_mapa.status == 200, resposta_mapa.text()[:2000]
        dados_mapa = resposta_mapa.json()
        assert options_of(resposta_mapa.request) == {"competencia": brasil["competencia"], "categoria": brasil["categoria"]}, \
            options_of(resposta_mapa.request)
        assert "grupos" not in dados_mapa, "sem o pedido, nenhum ponto de desenho dos estados"
        assert dados_mapa["competencia"] == brasil["competencia"] and dados_mapa["referencial"] == "SIRGAS2000", dados_mapa["referencial"]
        pontos_motor = {ponto["id"]: (ponto["lat"], ponto["lon"]) for ponto in dados_mapa["pontos"]}
        assert pontos_motor == {ponto["id"]: (ponto["lat"], ponto["lon"]) for ponto in dados_estados["pontos"]}, "as mesmas sedes"
        assert len(pontos_motor) > 5000, len(pontos_motor)
        assert all(-34 <= lat <= 6 and -74 <= lon <= -28 for lat, lon in pontos_motor.values()), "coordenadas dentro do Brasil"
        sem_coordenada = {item["id"] for item in dados_mapa["sem_coordenada"]}
        municipios_brasil = {item["id"] for item in brasil["itens"] if item["tipo"] == "municipio"}
        assert municipios_brasil <= set(pontos_motor) | sem_coordenada, "cada município tem ponto ou motivo"
        expect(area).to_have_attribute("data-desenho", "mapa")
        expect(area.get_by_test_id("analise-vista-mapa")).to_be_visible()
        expect(area.get_by_test_id("analise-desenho-mapa")).to_have_attribute("aria-pressed", "true")
        desenhaveis = com_ponto(brasil, pontos_motor)
        ids_brasil = {item["id"] for item in desenhaveis}
        estado = desenhado(len(desenhaveis), "quintis")
        assert estado["contexto"] == len(set(pontos_motor) - ids_brasil), estado["contexto"]
        expect(mapa).to_have_attribute("data-escala", "nenhuma")
        expect(mapa.get_by_test_id("mapa-nota")).to_contain_text("sede do município")
        confere_quintis(brasil, ids_brasil, estado)
        # O mapa não tem escala própria: a escala é só do gráfico.
        expect(area.get_by_test_id("analise-escala")).to_have_count(0)
        shot("01-brasil-quintis")

        # 3. Amazonas pela Seleção de Territórios (desmarcar o Brasil inteiro, na raiz da árvore, desde 05/11/2026, e marcar o
        # Amazonas, na Região Norte aberta pela seta, desde o comando V22; abrir a lista de um estado só mostra a lista, desde
        # 24/10/2026): o mapa abre afastado, com contexto em volta do
        # estado e o restante do Brasil ao fundo; os mesmos pontos (sem novo pedido ao endpoint do mapa) e os quintis do motor para
        # os municípios do estado.
        pedidos_mapa = len(mapa_calls)
        aperta(area.get_by_test_id("analise-aba-territorios"))
        expect(territorios.get_by_test_id("analise-raiz-caixa")).to_be_checked()
        marca(territorios.get_by_test_id("analise-raiz-caixa"))
        expect(area.get_by_test_id("analise-aba-territorios-resumo")).to_have_text("Nenhum território selecionado")
        linha_am = linha_do_estado(territorios, AM)
        am, sent = ok(lambda: marca(linha_am.get_by_test_id("analise-grupo-todos")))
        assert sent["base"] == {"municipios": {"todos": False, "estados": [AM], "ids": []}}, sent
        assert sent.get("grupos_mapa") == {"tipo": "quintis"}, sent
        aperta(territorios.get_by_test_id("analise-confirmar-selecao"))
        expect(area).to_have_attribute("data-desenho", "mapa")
        desenhaveis_am = com_ponto(am, pontos_motor)
        estado = desenhado(len(desenhaveis_am), "quintis")
        assert estado["contexto"] == len(set(pontos_motor) - {item["id"] for item in desenhaveis_am}), estado["contexto"]
        assert len(mapa_calls) == pedidos_mapa, "os pontos da mesma competência vêm da memória"
        ids_am = {item["id"] for item in desenhaveis_am}
        assert {ponto["id"] for ponto in estado["pontos"]} == ids_am
        confere_quintis(am, ids_am, estado)
        # Enquadramento inicial com contexto: os pontos do estado ocupam só a parte central do mapa (com o enquadramento justo,
        # iriam de uma borda à outra), e a margem em volta mostra o restante do Brasil ao fundo; o zoom continua livre (passo 8).
        estado = estavel()
        xs, ys = [ponto["x"] for ponto in estado["pontos"]], [ponto["y"] for ponto in estado["pontos"]]
        assert max(xs) - min(xs) <= 0.8 * estado["largura"] and max(ys) - min(ys) <= 0.8 * estado["altura"], \
            (min(xs), max(xs), min(ys), max(ys), estado["largura"], estado["altura"])
        assert abs(estado["vista"]["zoom"] - 1) < 0.01, estado["vista"]
        shot("02-am-contexto")

        # 4. Os quintis do gráfico (Grupos, na Análise de Distribuição): o mapa pinta como o gráfico, com a mesma contagem por cor
        # que o motor devolveu por grupo; voltando a "Sem grupos", os quintis do mapa voltam (da memória da tela).
        aperta(area.get_by_test_id("analise-familia-distribuicao"))
        quintis, sent = ok(lambda: area.get_by_test_id("analise-ajustes").get_by_test_id("analise-agrupar").select_option("quintis"))
        assert sent["grupos"] == {"tipo": "quintis"} and "grupos_mapa" not in sent, sent
        estado = desenhado(len(desenhaveis_am), "camada")
        expect(mapa.get_by_test_id("mapa-legenda")).to_have_attribute("data-tipo", "camada")
        por_grupo = Counter(item["grupo"]["indice"] for item in quintis["itens"] if item["id"] in ids_am and item.get("grupo"))
        por_cor = Counter(ponto["cor"] for ponto in estado["pontos"] if not ponto["vazada"])
        assert sorted(por_cor.values()) == sorted(por_grupo.values()), (por_cor, por_grupo)
        # O mesmo cálculo (CAP-DIS-02) nos dois: os quintis do gráfico e os do mapa separam os municípios do mesmo jeito.
        assert {item["id"]: item["grupo"]["indice"] for item in quintis["itens"] if item.get("grupo")} == \
            {item["id"]: item["grupo_mapa"]["indice"] for item in am["itens"] if item.get("grupo_mapa")}
        assert area.get_by_test_id("analise-legenda-cor").count() <= 1, "a legenda das cores não se repete"
        shot("03-am-quintis")
        area.get_by_test_id("analise-ajustes").get_by_test_id("analise-agrupar").select_option("nenhum")
        estado = desenhado(len(desenhaveis_am), "quintis")

        # 6. Régua no mapa: esmaece o que fica fora do corte, sem esconder (decisão de 23/10); nada é recalculado.
        calls = len(painel_calls)
        regua = abre("regua").get_by_test_id("analise-regua")
        cursor = regua.get_by_test_id("analise-regua-min")
        cursor.focus()
        for _ in range(3):
            cursor.press("PageUp")
        minimo = float(cursor.get_attribute("aria-valuenow"))
        maximo = float(regua.get_by_test_id("analise-regua-max").get_attribute("aria-valuenow"))
        fora = [item for item in desenhaveis_am if item["densidade"] is None or not minimo <= item["densidade"] <= maximo]
        assert fora, "o corte deixa municípios de fora"
        expect(mapa).to_have_attribute("data-esmaecidos", str(len(fora)), timeout=10000)
        expect(mapa).to_have_attribute("data-pontos", str(len(desenhaveis_am)))
        estado = gancho()
        assert {ponto["id"] for ponto in estado["pontos"] if ponto["esmaecido"]} == {item["id"] for item in fora}
        assert len(painel_calls) == calls, "a régua só esmaece: nada é recalculado"
        aperta(regua.get_by_test_id("analise-regua-limpar"))
        expect(mapa).to_have_attribute("data-esmaecidos", "0", timeout=10000)
        fecha()

        # 7. Clique no ponto: com a Comparar aberta (a escolha de itens em curso), marca, como na bolha; desde 06/11/2026, sem
        # ela, tocar num município abre o lugar dele na trilha. O mouse mostra a mesma dica do gráfico. O painel acabou de abrir
        # (com a janela larga, ele ocupa uma coluna ao lado): o ponto é escolhido com o desenho já assentado e entre os que o clique
        # alcança.
        abre("comparar")
        mapa.get_by_test_id("mapa-canvas").evaluate("e => e.scrollIntoView({block: 'center', behavior: 'instant'})")
        estado = estavel()
        alvo = ponto_isolado(estado["pontos"], livres=alcancaveis(estado["pontos"]))
        x, y = no_canvas(alvo)
        page.mouse.click(x, y)
        page.wait_for_function("id => (window.__adtMapa?.pontos || []).some(p => p.id === id && p.selecionado)", arg=alvo["id"], timeout=10000)
        rotulo = next(item["rotulo"] for item in am["itens"] if item["id"] == alvo["id"])
        page.mouse.move(x, y + 1)
        dica = mapa.get_by_test_id("mapa-dica")
        expect(dica).to_be_visible(timeout=5000)
        expect(dica).to_contain_text(rotulo)
        page.mouse.move(2, 2)
        fecha()

        # 8. Zoom: o mapinha do canto aparece; "Ver tudo" volta ao enquadramento inicial.
        aperta(mapa.get_by_test_id("mapa-ampliar"))
        aperta(mapa.get_by_test_id("mapa-ampliar"))
        page.wait_for_function("() => (window.__adtMapa?.vista?.zoom || 1) > 1.5", timeout=10000)
        expect(mapa.get_by_test_id("minimapa").first).to_be_visible()
        aperta(mapa.get_by_test_id("mapa-ver-tudo"))
        page.wait_for_function("() => Math.abs((window.__adtMapa?.vista?.zoom || 0) - 1) < 0.01", timeout=10000)
        shot("04-am-selecao")

        # 9. De volta ao gráfico: a mesma seleção; a dica da bolha mostra o mapinha ("onde fica?").
        aperta(area.get_by_test_id("analise-desenho-grafico"))
        expect(area).to_have_attribute("data-desenho", "grafico")
        bolha = area.locator('[data-testid="analise-bolha"][data-id="' + alvo["id"] + '"]')
        expect(bolha).to_have_attribute("data-selecionado", "true", timeout=10000)
        area.get_by_test_id("analise-grafico").evaluate("e => e.scrollIntoView({block: 'start', behavior: 'instant'})")
        maior = max((item for item in desenhaveis_am if item["densidade"] is not None), key=lambda item: item["populacao"] or 0)
        area.locator('[data-testid="analise-bolha"][data-id="' + maior["id"] + '"]').hover()
        dica_grafico = area.get_by_test_id("analise-dica")
        expect(dica_grafico).to_contain_text(maior["rotulo"])
        expect(dica_grafico.get_by_test_id("minimapa")).to_be_visible()
        page.mouse.move(2, 2)
        marca(area.locator('[data-testid="analise-linha"][data-id="' + alvo["id"] + '"] input[type=checkbox]'))
        expect(bolha).not_to_have_attribute("data-selecionado", "true")

        # 10. Condições no gráfico: o convite leva ao mapa, pintado como o gráfico (quem atende, quem não atende, sem dado).
        densidades = sorted(item["densidade"] for item in desenhaveis_am if item["densidade"] is not None)
        limiar = round(densidades[len(densidades) // 2], 2)
        condicoes = abre("condicoes").get_by_test_id("analise-condicoes")
        condicoes.get_by_test_id("analise-condicao-atributo").select_option("densidade")
        condicoes.get_by_test_id("analise-condicao-operador").select_option("<")
        condicoes.get_by_test_id("analise-condicao-valor").fill(str(limiar).replace(".", ","))
        filtrado, _ = ok(lambda: aperta(condicoes.get_by_test_id("analise-condicoes-aplicar")))
        fecha()
        convite = area.get_by_test_id("analise-convite-mapa")
        expect(convite).to_have_text("Ver onde ficam no mapa")
        aperta(convite)
        expect(area).to_have_attribute("data-desenho", "mapa")
        estado = desenhado(len(desenhaveis_am), "camada")
        por_situacao = Counter(item["condicoes"]["situacao"] for item in filtrado["itens"] if item["id"] in ids_am and item.get("condicoes"))
        por_cor = Counter(ponto["cor"] for ponto in estado["pontos"] if not ponto["vazada"])
        assert sorted(por_cor.values()) == sorted(n for situacao, n in por_situacao.items() if situacao != "NAO_AVALIAVEL"), (por_cor, por_situacao)
        shot("05-am-condicoes")
        aperta(abre("condicoes").get_by_test_id("analise-condicoes").get_by_test_id("analise-condicoes-limpar"))
        fecha()
        estado = desenhado(len(desenhaveis_am), "quintis")

        # 11. Análise espacial no mapa com a Escolha dos territórios (27/10/2026, no lugar do Território de referência): a base
        # parte da seleção prévia (os municípios do Amazonas), e a referência, do mesmo estado de cada município da base, com
        # população acima da mediana do estado; a distância vai até a referência mais próxima, nunca o próprio município. A mira
        # marca as referências, e as ligações ilustrativas dos marcados (até 30) vão até a referência mais próxima de cada um.
        aperta(area.get_by_test_id("analise-familia-espacial"))
        janela = area.get_by_test_id("analise-painel").get_by_test_id("analise-referencia")
        expect(janela).to_be_visible()
        expect(janela.get_by_test_id("territorios-frase-base")).to_have_text("Municípios da seleção prévia")
        populacoes = sorted(int(round(item["populacao"])) for item in am["itens"] if item.get("populacao") is not None)
        limiar = populacoes[len(populacoes) // 2]
        elegiveis = {item["id"] for item in am["itens"] if item.get("populacao") is not None and item["populacao"] > limiar}
        aperta(janela.get_by_test_id("territorios-aba-referencia"))
        janela.get_by_test_id("territorios-referencia-partir-menu").select_option("mesma_uf_da_base")
        aperta(janela.get_by_test_id("territorios-referencia-mais-populacao"))
        linha = janela.get_by_test_id("territorios-referencia-filtro").first
        linha.get_by_test_id("territorios-referencia-filtro-operador").select_option(">")
        linha.get_by_test_id("territorios-referencia-filtro-valor").fill(f"{limiar:,}".replace(",", "."))
        expect(janela.get_by_test_id("territorios-frase-referencia")).to_have_text(
            "o mais próximo de cada um, entre os municípios do mesmo estado com população acima de " + f"{limiar:,}".replace(",", "."))
        espacial, sent = ok(lambda: aperta(janela.get_by_test_id("territorios-calcular")))
        assert sent["consulta"]["referencia"] == {"partir_de": {"tipo": "mesma_uf_da_base", "regioes": [], "ufs": []},
                                                  "filtros": [{"indicador": "populacao", "operador": ">", "valor": limiar}],
                                                  "escolha": {"modo": "todos", "municipios": []}}, sent
        assert sent["consulta"]["base"]["partir_de"]["tipo"] == "selecao_previa", sent
        fecha()
        expect(area).to_have_attribute("data-desenho", "mapa")
        com_distancia = [item for item in com_ponto(espacial, pontos_motor) if item.get("distancia_km") is not None]
        assert com_distancia, "a análise espacial devolve distâncias"
        for item in com_distancia:
            referencia_do_item = item.get("referencia_do_item") or {}
            assert referencia_do_item.get("id") in elegiveis and referencia_do_item["id"] != item["id"], item
        dois = [item["id"] for item in com_distancia if not item.get("referencia")][:2]
        for chave in dois:
            marca(area.locator('[data-testid="analise-linha"][data-id="' + chave + '"] input[type=checkbox]'))
        ligacoes = mapa.get_by_test_id("mapa-ligacoes")
        expect(ligacoes).to_contain_text("ligação ilustrativa, não é trajeto")
        expect(ligacoes).to_contain_text("à referência mais próxima dele")
        expect(mapa.get_by_test_id("mapa-simbolos")).to_contain_text("mira: referência mais próxima")
        shot("06-am-espacial")

        # 11b. Nenhum município escolhido some do mapa (25/10/2026). Em Roraima, com a referência no mesmo estado de cada
        # município e densidade acima da taxa do Brasil, só BOA VISTA passa, e ela nunca é a sua própria referência: fica sem
        # referência no recorte e sem distância. No gráfico, sai, com o aviso pelo nome (`analise-fora-do-grafico`); no mapa,
        # continua no lugar dela, com a cor do quintil do motor, junto dos outros 14. A revisão das coordenadas da mesma data: os 15
        # municípios têm ponto.
        rr, boa_vista = "14", "code:140010"
        aperta(area.get_by_test_id("analise-limpar-selecao"))
        aperta(area.get_by_test_id("analise-aba-territorios"))
        linha_rr = linha_do_estado(territorios, rr)
        ok(lambda: marca(linha_rr.get_by_test_id("analise-grupo-todos")))
        ids_rr = {item_id for item_id in pontos_motor if item_id.startswith("code:" + rr)}
        assert len(ids_rr) == 15, sorted(ids_rr)
        aperta(territorios.get_by_test_id("analise-confirmar-selecao"))
        expect(area).to_have_attribute("data-familia", "espacial")
        aperta(area.get_by_test_id("analise-referencia-escolher"))
        janela = area.get_by_test_id("analise-painel").get_by_test_id("analise-referencia")
        aperta(janela.get_by_test_id("territorios-aba-referencia"))
        linha = janela.get_by_test_id("territorios-referencia-filtro").first
        linha.get_by_test_id("territorios-referencia-filtro-indicador").select_option("densidade")
        linha.get_by_test_id("territorios-referencia-filtro-valor").fill("2,36")
        expect(janela.get_by_test_id("territorios-frase-referencia")).to_have_text(
            "o mais próximo de cada um, entre os municípios do mesmo estado com densidade acima de 2,36")
        roraima, sent = ok(lambda: aperta(janela.get_by_test_id("territorios-calcular")))
        assert sent["consulta"]["referencia"]["filtros"] == [{"indicador": "densidade", "operador": ">", "valor": 2.36}], sent
        fecha()
        assert {item["id"] for item in roraima["itens"]} == ids_rr, "os 15 municípios de Roraima na análise"
        sem_distancia = {item["id"] for item in roraima["itens"] if item.get("distancia_km") is None}
        assert sem_distancia == {boa_vista}, sem_distancia
        [item_bv] = [item for item in roraima["itens"] if item["id"] == boa_vista]
        assert any(motivo.startswith("Sem referência no recorte: nenhum outro município da referência no mesmo estado (Roraima)")
                   for motivo in item_bv["motivos"]), item_bv["motivos"]
        aperta(area.get_by_test_id("analise-desenho-grafico"))
        expect(area).to_have_attribute("data-desenho", "grafico")
        page.wait_for_function("ids => JSON.stringify([...document.querySelectorAll('[data-testid=analise-bolha][data-visivel=true]')]"
                               ".map(e => e.dataset.id).sort()) === JSON.stringify(ids)", arg=sorted(ids_rr - {boa_vista}), timeout=30000)
        fora_do_grafico = area.get_by_test_id("analise-fora-do-grafico")
        expect(fora_do_grafico).to_contain_text("sem distância até a referência: BOA VISTA (RR).")
        expect(fora_do_grafico).to_contain_text("Não avaliáveis")
        expect(fora_do_grafico).to_contain_text("no mapa, o município aparece no lugar dele")
        # A legenda de tamanho na proporção exata (25/10/2026): a área de cada referência proporcional à população dela, sem
        # nenhuma abaixo do mínimo visível (desenhada maior do que a área dela). Lida com a largura do gráfico estável, de uma só
        # vez (15/12/2026).
        marcas = legenda_do_grafico()
        assert len(marcas) >= 2 and all(raio >= 4 - 0.005 for _, raio in marcas), marcas
        assert all(abs((r1 / r2) ** 2 - v1 / v2) < 0.02 * (v1 / v2) for v1, r1 in marcas for v2, r2 in marcas), marcas
        aperta(area.get_by_test_id("analise-desenho-mapa"))
        estado = desenhado(15, "quintis")
        assert {ponto["id"] for ponto in estado["pontos"]} == ids_rr
        [ponto_bv] = [ponto for ponto in estado["pontos"] if ponto["id"] == boa_vista]
        assert not ponto_bv["vazada"] and not ponto_bv["esmaecido"], ponto_bv
        confere_quintis(roraima, ids_rr, estado)
        expect(area.get_by_test_id("analise-fora-do-grafico")).to_have_count(0)  # só o mapa à vista: todos estão nele
        # A do mapa não depende da largura (raio máximo fixo de 16 px, mínimo de 2,5 px, e o máximo da população vem do motor):
        # desenhado o mapa, ela não muda, e a leitura das marcas não pega dois desenhos.
        marcas = mapa.get_by_test_id("mapa-legenda-tamanho-item").evaluate_all("els => els.map(e => [+e.dataset.valor, +e.dataset.raio])")
        assert len(marcas) >= 2 and all(raio >= 2.5 - 0.005 for _, raio in marcas), marcas
        assert all(abs((r1 / r2) ** 2 - v1 / v2) < 0.02 * (v1 / v2) for v1, r1 in marcas for v2, r2 in marcas), marcas
        shot("06b-roraima-espacial")

        # 11c. Base e referência no gráfico e no mapa (25/10/2026; com a Escolha dos territórios, 27/10/2026): com a referência
        # em todo o país e densidade acima de 2, cada município da base fica ligado à referência mais próxima dele; a de BOA VISTA
        # fica fora de Roraima. No gráfico, cada referência entra como contexto, com a mira, no início do eixo (0 km) e com os
        # valores do motor, e uma linha tracejada liga cada município à sua referência; no mapa, a referência fica dentro do quadro
        # e com o nome. Só BOA VISTA na base: desde 06/11/2026 (item 4.1 do comando, uma seleção só), pelo toque na bolha dela, que
        # abre o lugar dela na trilha, e a Análise Espacial acompanha, com a mesma referência (até essa data, pela escolha direta
        # "Só os que eu marcar", na aba Base da janela); um passo do Desfazer.
        aperta(area.get_by_test_id("analise-referencia-escolher"))
        janela = area.get_by_test_id("analise-painel").get_by_test_id("analise-referencia")
        aperta(janela.get_by_test_id("territorios-aba-referencia"))
        janela.get_by_test_id("territorios-referencia-partir-menu").select_option("pais")
        janela.get_by_test_id("territorios-referencia-filtro").first.get_by_test_id("territorios-referencia-filtro-valor").fill("2")
        expect(janela.get_by_test_id("territorios-frase-referencia")).to_have_text(
            "o mais próximo de cada um, entre os municípios de todo o país com densidade acima de 2")
        brasil, sent = ok(lambda: aperta(janela.get_by_test_id("territorios-calcular")))
        assert sent["consulta"]["referencia"]["partir_de"]["tipo"] == "pais", sent
        assert sent["consulta"]["referencia"]["filtros"] == [{"indicador": "densidade", "operador": ">", "valor": 2}], sent
        refs = {item["id"]: referencias_do_item(item) for item in brasil["itens"] if item.get("referencia_do_item")}
        assert set(refs) == ids_rr, sorted(ids_rr - set(refs))  # em todo o país, os 15 têm referência
        ref_bv = {item["id"]: item for item in brasil["itens"]}[boa_vista]["referencia_do_item"]
        assert ref_bv["id"] not in ids_rr, ref_bv
        [membro] = [item for item in brasil["referencia"]["membros"] if item["id"] == ref_bv["id"]]
        assert membro["densidade"] > 2 and membro["populacao"] > 0, membro  # os valores da referência vêm do motor
        par = area.get_by_test_id("analise-par-base")
        expect(par).to_contain_text("Base: 15 · cada um ligado à sua referência mais próxima por linha tracejada: ")
        expect(par).to_contain_text("BOA VISTA (RR) → " + ref_bv["rotulo"] + ", ")
        fecha()
        aperta(area.get_by_test_id("analise-desenho-grafico"))
        expect(area).to_have_attribute("data-desenho", "grafico")
        esperadas = sorted([base, ref] for base, lista in refs.items() for ref in lista)
        ligacoes = area.get_by_test_id("analise-ligacao-base")
        expect(ligacoes).to_have_count(len(esperadas))
        assert sorted(ligacoes.evaluate_all("els => els.map(e => [e.dataset.base, e.dataset.referencia])")) == esperadas
        de_contexto = {ref for lista in refs.values() for ref in lista}
        contextos = area.get_by_test_id("analise-referencia-da-base")
        expect(contextos).to_have_count(len(de_contexto))
        assert set(contextos.evaluate_all("els => els.map(e => e.dataset.id)")) == de_contexto
        contexto = area.locator('[data-testid="analise-referencia-da-base"][data-id="' + ref_bv["id"] + '"]')
        assert boa_vista in contexto.get_attribute("data-bases").split(), contexto.get_attribute("data-bases")
        assert float(contexto.get_attribute("data-valor")) == membro["densidade"]
        assert float(contexto.get_attribute("data-populacao")) == membro["populacao"]
        caixa_ref = contexto.locator("circle").first.bounding_box()
        centros = area.locator('[data-testid="analise-bolha"][data-visivel="true"] circle.analise-marca').evaluate_all(
            "els => els.map(e => { const b = e.getBoundingClientRect(); return b.left + b.width / 2; })")
        # Os 15 têm distância agora (BOA VISTA também); a referência dela fica à esquerda de todos, no 0 km.
        assert len(centros) == 15 and caixa_ref["x"] + caixa_ref["width"] / 2 < min(centros), (caixa_ref, centros)
        expect(area.locator('[data-testid="analise-bolha"][data-base="true"]')).to_have_count(15)
        simbolos = area.get_by_test_id("analise-simbolos")
        expect(simbolos).to_contain_text("referência fora da base, no início do eixo (0 km)")
        expect(simbolos).to_contain_text("de cada território da base até a sua referência mais próxima")
        # O toque (Enter) na bolha de uma base foca a base (comando V22, seção 7; muda de propósito: até então, abria o lugar dela):
        # a referência e a distância dela, sem novo pedido ao motor; "Limpar o foco" volta aos 15.
        expect(area.get_by_test_id("analise-painel")).to_have_count(0)
        bolha_bv = area.locator('[data-testid="analise-bolha"][data-id="' + boa_vista + '"]')
        calls = len(painel_calls)
        aperta(bolha_bv)
        foco = area.get_by_test_id("analise-foco-espacial")
        expect(foco).to_contain_text("BOA VISTA")
        expect(foco).to_contain_text(ref_bv["rotulo"])
        page.wait_for_timeout(400)
        assert len(painel_calls) == calls, "o foco não recalcula"
        aperta(foco.get_by_test_id("analise-foco-limpar"))
        expect(foco).to_have_count(0)
        # Só BOA VISTA na base, pela Seleção (desde o comando V22): desmarcar os municípios de Roraima e marcar BOA VISTA; a
        # consulta continua a mesma, com a base na seleção.
        aperta(area.get_by_test_id("analise-aba-territorios"))
        if linha_rr.get_attribute("data-aberto") != "true":
            aperta(linha_rr.get_by_test_id("analise-grupo-ver"))
        lista_rr = linha_rr.get_by_test_id("analise-grupo-unidades")
        aperta(lista_rr.get_by_test_id("analise-desmarcar-todos"))
        expect(area.get_by_test_id("analise-aba-territorios-resumo")).to_have_text("Nenhum território selecionado")
        so_bv, sent = ok(lambda: marca(lista_rr.locator('[data-testid="analise-unidade"][data-id="' + boa_vista + '"] input')))
        aperta(territorios.get_by_test_id("analise-confirmar-selecao"))
        expect(area).to_have_attribute("data-familia", "espacial")
        assert sent["base"] == {"municipios": {"todos": False, "estados": [], "ids": [boa_vista]}}, sent
        assert sent["consulta"]["base"] == {"partir_de": {"tipo": "selecao_previa", "regioes": [], "ufs": []}, "filtros": [],
                                            "escolha": {"modo": "todos", "municipios": []}}, sent
        assert sent["consulta"]["referencia"]["filtros"] == [{"indicador": "densidade", "operador": ">", "valor": 2}], sent
        assert [item["id"] for item in so_bv["itens"]] == [boa_vista], so_bv["itens"]
        expect(par).to_contain_text("Base: BOA VISTA (RR) · referência mais próxima: " + ref_bv["rotulo"] + ", a ")
        expect(area.get_by_test_id("analise-referencia-resumo")).to_contain_text("Municípios da seleção prévia → referência: ")
        expect(ligacoes).to_have_count(len(refs[boa_vista]))
        base_marcada = area.locator('[data-testid="analise-bolha"][data-base="true"]')
        expect(base_marcada).to_have_count(1)
        expect(base_marcada).to_have_attribute("data-id", boa_vista)
        expect(contexto).to_have_attribute("data-bases", boa_vista)
        aperta(area.get_by_test_id("analise-desenho-mapa"))
        desenhado(1)  # um município só: sem quintis do mapa (exigem duas unidades com valor)
        nome_ref = ref_bv["rotulo"] + " · referência"
        page.wait_for_function("([id, nome]) => (window.__adtMapa.referencias || []).some(r => r.id === id && r.naTela && r.nome === nome)",
                               arg=[ref_bv["id"], nome_ref], timeout=30000)
        expect(mapa.get_by_test_id("mapa-ligacoes")).to_contain_text("um território da base ou um município marcado")
        shot("06c-base-e-referencia")
        # O Desfazer volta um passo por vez: primeiro a vista (trocar para o mapa é um passo), depois a marcação de BOA VISTA e a
        # desmarcação de Roraima, sem recalcular (a resposta dos 15 vem da memória).
        calls = len(painel_calls)
        aperta(area.get_by_test_id("analise-desfazer"))
        expect(area).to_have_attribute("data-desenho", "grafico")
        # Depois da vista, os passos do Desfazer são "abrir a Análise Espacial" (o Confirmar seleção), marcar BOA VISTA e
        # desmarcar Roraima.
        expect(area.get_by_test_id("analise-desfazer")).to_have_attribute("title", "Desfazer: abrir a Análise Espacial")
        resumo_aba = area.get_by_test_id("analise-aba-territorios-resumo")
        for _ in range(5):
            if resumo_aba.inner_text() == "Roraima (15 municípios)":
                break
            aperta(area.get_by_test_id("analise-desfazer"))
            page.wait_for_timeout(400)
        expect(resumo_aba).to_have_text("Roraima (15 municípios)")
        if area.get_attribute("data-aba") == "territorios":
            aperta(territorios.get_by_test_id("analise-confirmar-selecao"))
        expect(area.locator('[data-testid="analise-bolha"][data-base="true"]')).to_have_count(15)
        aperta(area.get_by_test_id("analise-desenho-mapa"))
        desenhado(15, "quintis")
        assert len(painel_calls) == calls, "o Desfazer volta ao resultado de antes sem recalcular"

        # 12. Lado a lado (janela de 1.600 px ou mais): gráfico e mapa juntos, sem legenda repetida; ao estreitar, volta ao mapa.
        page.set_viewport_size({"width": 1700, "height": 1000})
        lado = area.get_by_test_id("analise-desenho-lado")
        expect(lado).to_be_visible()
        aperta(lado)
        expect(area).to_have_attribute("data-desenho", "lado")
        expect(area.get_by_test_id("analise-vista-grafico")).to_be_visible()
        expect(area.get_by_test_id("analise-vista-mapa")).to_be_visible()
        assert area.get_by_test_id("analise-legenda-cor").count() <= 1, "a legenda das cores não se repete no lado a lado"
        shot("07-lado-a-lado")
        page.set_viewport_size({"width": 1440, "height": 900})
        expect(area).to_have_attribute("data-desenho", "mapa")
        expect(area.get_by_test_id("analise-desenho-lado")).to_have_count(0)

        # 13. Nova análise recomeça sem territórios (nada à vista, nem o mapa); o Histórico reabre a análise espacial no mapa, sem
        # recalcular.
        navegacao = page.get_by_test_id("main-navigation")
        navegacao.get_by_test_id("nav-new-analysis").click()
        expect(area).to_have_attribute("data-estado", "E1", timeout=60000)
        expect(area).to_have_attribute("data-aba", "territorios")
        expect(area.get_by_test_id("analise-aba-territorios-resumo")).to_have_text("Nenhum território selecionado")
        expect(area).to_have_attribute("data-desenho", "grafico")
        expect(mapa).to_have_count(0)
        historico = page.get_by_test_id("nav-history")
        historico.click()
        itens = page.get_by_test_id("analysis-history-menu").get_by_test_id("historico-item")
        calls = len(painel_calls)
        itens.filter(has_text="distância até").first.click()
        expect(area).to_have_attribute("data-desenho", "mapa", timeout=30000)
        expect(mapa).to_be_visible()
        page.wait_for_timeout(1000)
        assert len(painel_calls) == calls, "reabrir do Histórico não recalcula"

        # 14. Celular (390 px): o mapa cabe na tela, sem rolagem horizontal; a escolha da vista continua à vista.
        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_timeout(500)
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 2")
        expect(area.get_by_test_id("analise-desenho")).to_be_visible()
        caixa = mapa.get_by_test_id("mapa-canvas").bounding_box()
        assert caixa and caixa["width"] <= 390, caixa
        page.screenshot(path=str(OUTPUT / "mapa-08-celular-real.png"), full_page=False)

        assert not llm_calls, llm_calls
        assert not failures, failures
        browser.close()
    print("MAPA PASS: estados no mapa (27 bolhas nos pontos de desenho do motor), os municípios do Brasil, pontos do motor e fundo, quintis do motor sem pergunta, enquadramento com "
          "contexto, quintis do gráfico, régua que esmaece, seleção e dica, zoom e mapinha, mapinha na dica do gráfico, convite das "
          "Condições, ligações da análise espacial, Roraima inteira no mapa (BOA VISTA sem referência no recorte, fora do gráfico com o "
          "aviso), legendas de tamanho na proporção exata, a base ligada às referências no gráfico e no mapa e a escolha direta, lado a lado, "
          "Histórico e "
          "celular (base versionada).")


if __name__ == "__main__":
    main()
