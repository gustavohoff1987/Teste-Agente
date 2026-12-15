# Territorial Diagnostic Agent for the Health Workforce

**A multidimensional, equity-oriented approach to territorial health workforce analysis**

*Agente Diagnóstico Territorial da Força de Trabalho na Saúde*

[Web application (Portuguese)](https://diagnostico-territorial.github.io/) · [Methodological specification](IMPLEMENTATION_SPEC.md) · [Technical documentation](Docs/) · [Development history](README-development.md) · [License: GNU AGPL v3](LICENSE)

**Research software — evolving implementation.** This README describes the source snapshot based on [commit `6d0c6cbf`](https://github.com/gustavohoff1987/Teste-Agente/commit/6d0c6cbfdafe4f5b4729b371388edca07ad64c3a) of the `implantacao/cloud-run-pages` branch (19 November 2026). It does not designate a formally released version or claim complete scientific validation. The live application may evolve independently of this snapshot.

## 1. Overview

The Territorial Diagnostic Agent is research software designed to support the exploration of the distribution and temporal dynamics of health workers across geographical territories. It brings together deterministic analytical methods, interactive territorial visualisation and a governed conversational interface in a single environment.

The project addresses the limitations of relying on national averages or isolated workforce indicators to understand territorial disparities. It is intended to support researchers, health workforce planners and health system managers in identifying differences in workforce availability, changes over time and territorial patterns that warrant further investigation.

The software supports analysis and decision-making; it does not autonomously establish staffing needs, policy priorities or recommendations. The bundled Brazilian dataset concerns **medical doctors**, rather than the entire health workforce. Other professional categories may be explored using compatible user-supplied data.

## 2. Conceptual and methodological framework

The analytical approach is multidimensional: workforce availability, distribution, spatial relationships and temporal dynamics are examined as complementary dimensions, rather than reduced to a single composite measure of equity.

Equity orientation means making differences between territories visible, enabling contextual comparisons and identifying potential vulnerabilities. It does not imply that equal workforce density is necessarily equitable or that observed differences alone establish inequity. Assessments of need require additional demographic, epidemiological, socioeconomic and service-access information.

The implementation is guided by the methodological and semantic contracts in [Implementation Specification v1.2.4](IMPLEMENTATION_SPEC.md). This specification defines analytical capabilities, data requirements, governance, output representation, uncertainty and traceability. The present software uses these contracts as a reference; its physical architecture and interface have evolved independently. Documented departures from the specification, including those governing the signal detector and scenario simulator, are recorded in the [behaviour register](Docs/REGISTRO_DE_COMPORTAMENTO.md).

Key methodological principles are:

- explicit definition of the population, workforce category, territorial unit, reference period and comparison criteria;
- distinction between observed data, calculated results, methodological assumptions and hypothetical scenarios;
- conditional execution of methods according to data availability and semantic meaning;
- transparent treatment of missing or invalid information, non-comparable observations and possible double counting;
- separation of the authority to calculate results from the language model's role in interpreting and communicating them.

## 3. System architecture

```mermaid
flowchart TD
    A["Bundled Brazil data or user-supplied file"] --> B["Data inspection and semantic mapping"]
    B --> C["Deterministic analytical engine (Python)"]
    C --> D["Structured results, assumptions and limitations"]
    D --> E["Interactive web interface"]
    E --> F["Governed dialogue manager"]
    F -->|"Validated analytical request"| C
    F -.->|"Screened context and eligible aggregate results"| G["Optional Gemini language model"]
    G -.->|"Proposed interpretation or wording"| F
    D --> F
```

| Component | Role | Implementation |
| --- | --- | --- |
| Data and semantic layer | Inspects datasets, recognises or maps field meanings, checks prerequisites and records assumptions | `backend/` |
| Analytical engine | Performs deterministic calculations, including statistical, temporal and geodesic operations | Python, pandas, NumPy, pyproj |
| Application programming interface | Exposes analytical, inspection, dialogue and tool endpoints | FastAPI |
| Conversational layer | Interprets requests, manages context, validates actions and checks fidelity of responses | Governed local dialogue manager; optional Gemini integration |
| User interface | Territorial selection, comparison, visual exploration, history and analytical tools | React, TypeScript, Vite, Tailwind CSS and Recharts |
| Deployment | Separates the web interface from the analytical service | GitHub Pages, Google Cloud Run and Docker |

The language model is not the analytical engine. Numerical results, rankings, classifications and comparisons originate in deterministic routines, not in free-form model generation. The local dialogue manager and fidelity checks constrain conversational outputs to supported analytical results and documented explanations. Core analytical functions operate without a Gemini API key; open-ended language interpretation and assisted wording depend on optional provider availability.

See [governed dialogue](Docs/DIALOGO_GOVERNADO.md), [integrated conversational interface](Docs/INTERFACE_CONVERSACIONAL_INTEGRADA.md) and [semantic bridge](Docs/SEMANTIC_BRIDGE_ADAPTACOES.md).

## 4. Analytical capabilities

The current code includes the following capabilities. Availability depends on the source data, selected territories, valid fields and analytical prerequisites.

| Capability | Analytical purpose |
| --- | --- |
| Workforce availability and density | Counts and population-standardised rates, including workforce per 1,000 inhabitants where appropriate |
| Distribution | Quantile-based distribution, territorial ranking, relative positions and exploration of differences |
| Territorial comparison and aggregation | Comparisons across selected territories and periods; territorial groups with explicit aggregation and counting assumptions |
| Spatial analysis | Direct geodesic distances, nearest eligible reference territories and comparisons under combined criteria |
| Temporal analysis | Historical series, absolute and relative changes, trends and comparisons across available periods |
| Territorial selection and exploration | Hierarchical selection, criteria-based subsets, grouping, charts, maps and detailed tables |

Two complementary tools extend the exploratory framework:

### Territorial Signal Detector

The [Signal Detector](Docs/DETECTOR_DE_SINAIS.md) evaluates a catalogue of 12 signals. Examples include persistent low availability, unusual changes, decline and loss relative to a reference. Where applicable, calibration uses historical observations from territories with similar workforce size and comparable observation intervals; fixed criteria are identified separately. Each date is evaluated using information available before that date.

Alert levels describe the configured signal and its criterion, not clinical severity, unmet need or a policy priority. When the available historical evidence is insufficient, the tool reports that limitation. The highest eligible alert is used to summarise a territory; the signals are not added into a composite equity score.

### Territorial Scenario Simulator

The [Scenario Simulator](Docs/SIMULADOR_DE_CENARIOS.md) examines conditional changes in workforce availability under alternative assumptions. It distinguishes observed values, a baseline scenario and explicitly specified additions or reductions in workforce.

Candidate baseline methods are evaluated through historical backtesting using rolling origins. Where evidence supports it, the simulator reports an empirically assessed range; otherwise, it signals insufficient evidence or uses a simpler baseline. The tool also supports comparisons with references and conditional calculations to reach a hypothetical target.

**Scenarios are not forecasts or staffing recommendations.** Their interpretation is conditional on the selected method, assumptions, available history and intervention parameters.

The repository also contains turnover/cohort analysis routines and interface components. Their valid use requires appropriate longitudinal person-level identifiers and cohort definitions. The bundled aggregate Brazilian data do not support individual-level turnover estimation; turnover is therefore not presented as an established analytical finding of this dataset.

Further methodological detail is available in [Detector and Simulator V3](Docs/DETECTOR_E_SIMULADOR_V3.md) and [V2.2](Docs/DETECTOR_E_SIMULADOR_V2_2.md).

## 5. Data sources and processing

### Bundled Brazilian dataset

The reference dataset contains aggregated counts of medical doctors at 22 observation periods (January and June of each year from 2014 to 2024). The sources are maintained separately:

| Territorial level | Versioned file | Counting unit |
| --- | --- | --- |
| Brazil | [Dados_Brasil.xlsx](Dados_Brasil.xlsx) | National count |
| States and Federal District | [Dados_Estados_Brasil.csv](Dados_Estados_Brasil.csv) | Distinct doctors within each federative unit |
| Municipalities | [Dados_Municipios_Brasil.csv](Dados_Municipios_Brasil.csv) | Municipal workforce counts and territorial attributes |

The population denominator uses the Brazilian Ministry of Health's municipal population estimates series, documented as consulted through TabNet on 13 November 2026. Municipal geographic identifiers and geographic coordinates used for spatial analysis are sourced from the Brazilian Institute of Geography and Statistics (Instituto Brasileiro de Geografia e Estatística, IBGE). IBGE is the source of the municipal coordinates throughout the Brazilian reference dataset, not merely of the corrections. In addition, a documented coordinate-complement layer uses official municipal-seat coordinates from IBGE's 2022 Population Census — Localities of Brazil dataset to replace invalid coordinates in six municipalities. For these replacements, the same coordinates are assumed across the 22 observation periods.

Professionals may work in more than one municipality or state. Consequently, counts from different territorial units cannot be added and interpreted as distinct persons without an appropriate deduplication method. National and state counts are read from their own sources. Population-denominator assumptions and missing-data treatment are described in the [territorial scope documentation](Docs/ABRANGENCIA_TERRITORIAL.md) and [Brazil data validation record](Docs/DADOS_BRASIL_VALIDACAO.md).

The [data manifest](dados/brasil/manifesto.json) records the version, file sizes and SHA-256 hashes. The backend checks these before using the bundled sources and rejects a mismatching version rather than silently substituting other data.

### User-supplied datasets

Compatible CSV and spreadsheet data can be inspected and analysed using the same analytical environment. Available analyses are determined by the recognised or selected fields, observation periods, territorial granularity, counting semantics and other prerequisites. A user-supplied file is not assumed to have the same meanings as the Brazilian reference dataset.

The documented application policy processes uploaded files in memory without persistent application storage. The optional language-model integration does not receive source files, rows, individual records, identifiers, field names or credentials; its eligible inputs include screened conversational context and selected aggregate results. These safeguards do not constitute an independent privacy or security certification. Do not submit sensitive or identifiable data to the public prototype.

## 6. Validation and reproducibility

The repository includes automated tests, documented analytical checks and reproducible calibration procedures. These are complementary forms of technical evidence, not a substitute for independent external scientific validation.

| Evidence | Location |
| --- | --- |
| Backend analytical and API tests | [backend/tests/](backend/tests/) |
| Frontend tests and build checks | [frontend/tests/](frontend/tests/) |
| Browser journeys and integration checks | [run_ui_checks.py](backend/tests/run_ui_checks.py) |
| Automated CI and governance checks | [ci.yml](.github/workflows/ci.yml), [AGENTS.md](AGENTS.md) |
| Brazil dataset validation and integrity | [validation record](Docs/DADOS_BRASIL_VALIDACAO.md), [manifest](dados/brasil/manifesto.json) |
| Signal calibration and simulator backtesting | [calibrar_detector.py](scripts/calibrar_detector.py), [calibrar_simulador.py](scripts/calibrar_simulador.py) |
| Integration and deployment evidence | [deployment report](Docs/implantacao/RELATORIO_IMPLANTACAO.md) |

For a reproducible analysis, record the source commit or released software version, data version, territorial selection, period, indicator, analytical settings and applicable assumptions or limitations. Use the deterministic engine for numerical comparisons; the wording produced by an external language model may vary.

For an archived research release, the version-specific DOI should identify the exact snapshot underlying reported results. A concept DOI can additionally identify the evolving software project across releases.

## 7. Installation and deployment

Requirements: Python 3.11 or later and Node.js 20 or later, as documented for the implementation. From a local checkout of the intended source version:

**Terminal 1 — analytical service**

```bash
cd backend
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell (instead of the previous line):
# .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Terminal 2 — web interface**

```bash
cd frontend
npm ci
npm run dev
```

Open `http://localhost:5173`. The development interface forwards API requests to the local analytical service. The default local API documentation is at `http://localhost:8000/docs`, when enabled.

To inspect the versioned dataset's integrity, run from the repository root:

```bash
python backend/brazil_data.py diagnostico
```

Gemini is optional. To enable it locally, copy [backend/.env.example](backend/.env.example) to `backend/.env` and configure `GEMINI_API_KEY`. Do not commit credentials.

Deployment is documented in the [deployment report](Docs/implantacao/RELATORIO_IMPLANTACAO.md), the [Dockerfile](Dockerfile) and the [historical technical README](README-development.md#hospedagem-cloud-run-e-github-pages). Automated checks are described in the [development documentation](README-development.md#testes). Contributors should follow [AGENTS.md](AGENTS.md), including the CI verification policy. The public web application is a separately deployed instance and need not match a future archived release.

## 8. Scope and limitations

- **Data coverage:** the bundled source is restricted to aggregated medical workforce data at semiannual observation dates from 2014 to 2024. It does not represent all health occupations or a complete census of individual employment histories.
- **Counting and comparability:** overlapping territorial counts may include the same professional. Changes in coverage, registration, population denominators or territorial definitions can affect apparent trends.
- **Spatial interpretation:** direct geodesic distance is not road distance, travel time, service accessibility or a measure of transport barriers.
- **Equity and causality:** observed disparities, alerts and trends are descriptive. They do not identify causal effects or demonstrate that a specific workforce distribution is adequate or equitable.
- **Scenario uncertainty:** historical backtesting cannot eliminate uncertainty about future events. Ranges have limitations when data are sparse or the underlying process changes.
- **Governance and maturity:** complete conformance with the specification has not been established. Some semantic, longitudinal, document-generation, multi-dataset and large-scale processing capabilities remain partial or experimental.
- **Independent validation:** the documented technical tests and historical calibration should not be interpreted as independent replication, clinical validation or universal external validity.
- **External dependencies:** the availability and behaviour of the optional language model and hosted service may change.

## 9. Documentation

The technical and methodological documentation is predominantly in Brazilian Portuguese. It includes both current implementation descriptions and historical development records; dates, version precedence and the behaviour register should be consulted when interpreting them.

| Topic | Document |
| --- | --- |
| Methodological and semantic contracts | [IMPLEMENTATION_SPEC.md](IMPLEMENTATION_SPEC.md) |
| Territorial scope and model | [ABRANGENCIA_TERRITORIAL.md](Docs/ABRANGENCIA_TERRITORIAL.md), [MODELO_TERRITORIAL.md](Docs/MODELO_TERRITORIAL.md) |
| Data provenance and validation | [DADOS_BRASIL_VALIDACAO.md](Docs/DADOS_BRASIL_VALIDACAO.md) |
| Temporal and comparative criteria | [EVOLUCAO_TEMPORAL_E_TENDENCIA.md](Docs/EVOLUCAO_TEMPORAL_E_TENDENCIA.md), [BLOCO2_ETAPA2_CRITERIOS_INTEGRACAO.md](Docs/BLOCO2_ETAPA2_CRITERIOS_INTEGRACAO.md) |
| Spatial reference and proximity | [BLOCO2_ETAPA1_REFERENCIAS_PROXIMIDADE.md](Docs/BLOCO2_ETAPA1_REFERENCIAS_PROXIMIDADE.md) |
| Governed dialogue and conversational library | [DIALOGO_GOVERNADO.md](Docs/DIALOGO_GOVERNADO.md), [BIBLIOTECA_CONVERSACIONAL.md](Docs/BIBLIOTECA_CONVERSACIONAL.md) |
| Analytical interface and visualisation | [PAINEL_INTEGRADO_INTERFACE.md](Docs/PAINEL_INTEGRADO_INTERFACE.md), [MAPA_DA_PAGINA_UNICA.md](Docs/MAPA_DA_PAGINA_UNICA.md) |
| Detector and simulator | [DETECTOR_DE_SINAIS.md](Docs/DETECTOR_DE_SINAIS.md), [SIMULADOR_DE_CENARIOS.md](Docs/SIMULADOR_DE_CENARIOS.md), [methodological sheets](Docs/fichas/) |
| Implementation decisions | [REGISTRO_DE_COMPORTAMENTO.md](Docs/REGISTRO_DE_COMPORTAMENTO.md) |
| Full historical README | [README-development.md](README-development.md) |

The previous README is preserved in full in `README-development.md`. It documents incremental implementation, detailed operational settings, data corrections, historical decisions and deployment evidence. It should be read as a dated technical record, not as a standalone scientific description.

## 10. Citation

A formal software release and Zenodo DOI are planned. No DOI, release identifier, author list or ORCID is asserted here before confirmation of the publication metadata.

Until a release is deposited, identify the software by its title, repository URL, exact Git commit and access date. Once published, cite the version-specific DOI when reproducing analyses and include the concept DOI where appropriate to refer to the evolving project. A formal citation file can be added when the author and release metadata are confirmed.

## 11. License and contributions

The software is licensed under the [GNU Affero General Public License, version 3 (AGPL-3.0)](LICENSE). This copyleft license permits use, modification and redistribution, including commercial use, subject to its terms. When a modified version supports remote interaction over a computer network, Section 13 requires that users interacting with it be offered access to its Corresponding Source. Redistribution is subject to the applicable source-code and licensing requirements. The software is provided without warranty, as specified in the license.

The software license does not override separate rights, licenses or conditions applicable to third-party dependencies or datasets. For the authoritative terms, consult the [LICENSE file](LICENSE) and the [official GNU license text](https://www.gnu.org/licenses/agpl-3.0.html).

Contributions, bug reports and methodological discussions may be submitted through the [repository's issue tracker](https://github.com/gustavohoff1987/Teste-Agente/issues), subject to the applicable contribution and licensing arrangements. Proposed changes should preserve the distinction between analytical results and language-model outputs, document methodological effects and maintain regression tests and data integrity.

---

## Resumo em português

O Agente Diagnóstico Territorial da Força de Trabalho na Saúde é um software de pesquisa que integra métodos analíticos determinísticos, exploração visual interativa e uma camada conversacional governada para apoiar análises territoriais multidimensionais orientadas pela equidade. A base brasileira incorporada contém informações agregadas de médicos, com competências de janeiro e junho de 2014 a 2024. As coordenadas geográficas municipais e os identificadores territoriais têm como fonte o Instituto Brasileiro de Geografia e Estatística (IBGE), inclusive na camada complementar de correção de coordenadas inválidas. O motor analítico independe do modelo de linguagem. O Detector de Sinais e o Simulador de Cenários complementam as análises, sem produzir diagnósticos de necessidades de provimento nem previsões incondicionais. A implementação permanece em evolução, com limitações e decisões documentadas.

O código-fonte é disponibilizado sob a [licença GNU AGPL v3](LICENSE), observadas suas condições e os direitos específicos de dados e componentes de terceiros.

A apresentação científica em inglês foi priorizada para divulgação internacional. A documentação técnica e o [README histórico em português](README-development.md) permanecem disponíveis.

## Referências internas ao README histórico

Os atalhos abaixo preservam pontos de entrada usados na documentação técnica anterior. Os respectivos conteúdos permanecem no [README histórico](README-development.md).

<a name="executar-localmente"></a>
- [Executar localmente](README-development.md#executar-localmente)
<a name="duas-formas-de-carregar-dados"></a>
- [Duas formas de carregar dados](README-development.md#duas-formas-de-carregar-dados)
<a name="teste-de-navegação-conversacional"></a>
- [Teste de navegação conversacional](README-development.md#teste-de-navegação-conversacional)
<a name="origem-da-base-brasil-administração"></a>
- [Origem da base Brasil (administração)](README-development.md#origem-da-base-brasil-administração)
<a name="política-dos-dados-do-brasil"></a>
- [Política dos dados do Brasil](README-development.md#política-dos-dados-do-brasil)
<a name="origem-integridade-e-coordenadas--dez-pontos-bloco-2-etapa-2"></a>
- [Origem, integridade e coordenadas — dez pontos (Bloco 2, Etapa 2)](README-development.md#origem-integridade-e-coordenadas--dez-pontos-bloco-2-etapa-2)
<a name="conversação-com-gemini--iteração-2-contextual-opcional"></a>
- [Conversação com Gemini — iteração 2 contextual (opcional)](README-development.md#conversação-com-gemini--iteração-2-contextual-opcional)
<a name="chave-gemini-permanente-no-windows-configuração-única"></a>
- [Chave Gemini permanente no Windows (configuração única)](README-development.md#chave-gemini-permanente-no-windows-configuração-única)
<a name="fronteira-da-spec"></a>
- [Fronteira da SPEC](README-development.md#fronteira-da-spec)
<a name="hospedagem-cloud-run-e-github-pages"></a>
- [Hospedagem: Cloud Run e GitHub Pages](README-development.md#hospedagem-cloud-run-e-github-pages)
<a name="testes"></a>
- [Testes](README-development.md#testes)
<a name="ponte-semântica-e-habilitação-de-análises"></a>
- [Ponte semântica e habilitação de análises](README-development.md#ponte-semântica-e-habilitação-de-análises)
<a name="validação-local-e-resolução-de-registros-múltiplos"></a>
- [Validação local e resolução de registros múltiplos](README-development.md#validação-local-e-resolução-de-registros-múltiplos)
<a name="referência-geográfica-mais-próxima-bloco-2-etapa-1"></a>
- [Referência geográfica mais próxima (Bloco 2, Etapa 1)](README-development.md#referência-geográfica-mais-próxima-bloco-2-etapa-1)
<a name="critérios-combinados-réguas-e-rankings-bloco-2-etapa-2"></a>
- [Critérios combinados, réguas e rankings (Bloco 2, Etapa 2)](README-development.md#critérios-combinados-réguas-e-rankings-bloco-2-etapa-2)
<a name="evolução-temporal-e-tendência-cap-tmp-01-e-cap-ten-01"></a>
- [Evolução temporal e tendência (CAP-TMP-01 e CAP-TEN-01)](README-development.md#evolução-temporal-e-tendência-cap-tmp-01-e-cap-ten-01)
<a name="comparação-territorial-com-competência-dos-valores-cap-cmp-01-com-cap-tmp-01-e-cap-ten-01"></a>
- [Comparação territorial com competência dos valores (CAP-CMP-01 com CAP-TMP-01 e CAP-TEN-01)](README-development.md#comparação-territorial-com-competência-dos-valores-cap-cmp-01-com-cap-tmp-01-e-cap-ten-01)
<a name="mapas-e-exploração-visual-integrada-bloco-3"></a>
- [Mapas e exploração visual integrada (Bloco 3)](README-development.md#mapas-e-exploração-visual-integrada-bloco-3)
<a name="detector-de-sinais-territoriais-comandos-v22-e-v23"></a>
- [Detector de Sinais Territoriais (comandos V22 e V23)](README-development.md#detector-de-sinais-territoriais-comandos-v22-e-v23)
<a name="simulador-de-cenários-territoriais-comandos-v22-e-v23"></a>
- [Simulador de Cenários Territoriais (comandos V22 e V23)](README-development.md#simulador-de-cenários-territoriais-comandos-v22-e-v23)
<a name="escopo-e-limitações-do-protótipo"></a>
- [Escopo e limitações do protótipo](README-development.md#escopo-e-limitações-do-protótipo)
