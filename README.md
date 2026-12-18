# Territorial Diagnostic Agent for the Health Workforce

**A multidimensional, equity-oriented approach to territorial health workforce analysis**

*Agente Diagnóstico Territorial da Força de Trabalho na Saúde*

[Web application (Portuguese)](https://diagnostico-territorial.github.io/) · [Technical documentation (Portuguese)](README-development.md) · [License: GNU AGPL v3](LICENSE) · [DOI: 10.5281/zenodo.25398133](https://doi.org/10.5281/zenodo.25398133)

**Research software — version 1.0.0.** This README describes version 1.0.0 of the Territorial Diagnostic Agent, dated 18 December 2026 (see [CITATION.cff](CITATION.cff)). It does not claim complete scientific validation. The live application may evolve independently of this version.

## 1. Overview

The Territorial Diagnostic Agent is research software designed to support the exploration of the distribution and temporal dynamics of health workers across geographical territories. It brings together deterministic analytical methods, interactive territorial visualisation and a governed conversational interface in a single environment.

The project addresses the limitations of relying on national averages or isolated workforce indicators to understand territorial disparities. It is intended to support researchers, health workforce planners and health system managers in identifying differences in workforce availability, changes over time and territorial patterns that warrant further investigation.

The software supports analysis and decision-making; it does not autonomously establish staffing needs, policy priorities or recommendations. The bundled Brazilian dataset concerns **medical doctors**, rather than the entire health workforce. Other professional categories may be explored using compatible user-supplied data.

## 2. Conceptual and methodological framework

The analytical approach is multidimensional: workforce availability, distribution, spatial relationships and temporal dynamics are examined as complementary dimensions, rather than reduced to a single composite measure of equity.

Equity orientation means making differences between territories visible, enabling contextual comparisons and identifying potential vulnerabilities. It does not imply that equal workforce density is necessarily equitable or that observed differences alone establish inequity. Assessments of need require additional demographic, epidemiological, socioeconomic and service-access information.

The implementation is guided by methodological and semantic contracts that define analytical capabilities, data requirements, governance, output representation, uncertainty and traceability. The physical architecture and interface have evolved independently of these contracts. The signal detector and scenario simulator operate under specific, documented methodological provisions.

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

The Signal Detector evaluates a catalogue of 12 signals. Examples include persistent low availability, unusual changes, decline and loss relative to a reference. Where applicable, calibration uses historical observations from territories with similar workforce size and comparable observation intervals; fixed criteria are identified separately. Each date is evaluated using information available before that date.

Alert levels describe the configured signal and its criterion, not clinical severity, unmet need or a policy priority. When the available historical evidence is insufficient, the tool reports that limitation. The highest eligible alert is used to summarise a territory; the signals are not added into a composite equity score.

### Territorial Scenario Simulator

The Scenario Simulator examines conditional changes in workforce availability under alternative assumptions. It distinguishes observed values, a baseline scenario and explicitly specified additions or reductions in workforce.

Candidate baseline methods are evaluated through historical backtesting using rolling origins. Where evidence supports it, the simulator reports an empirically assessed range; otherwise, it signals insufficient evidence or uses a simpler baseline. The tool also supports comparisons with references and conditional calculations to reach a hypothetical target.

**Scenarios are not forecasts or staffing recommendations.** Their interpretation is conditional on the selected method, assumptions, available history and intervention parameters.

The repository also contains turnover/cohort analysis routines and interface components. Their valid use requires appropriate longitudinal person-level identifiers and cohort definitions. The bundled aggregate Brazilian data do not support individual-level turnover estimation; turnover is therefore not presented as an established analytical finding of this dataset.

## 5. Data sources and processing

### Bundled Brazilian dataset

The reference dataset contains aggregated counts of medical doctors at 22 observation periods (January and June of each year from 2014 to 2024). The counts of medical doctors come from the National Registry of Health Establishments (Cadastro Nacional de Estabelecimentos de Saúde, CNES) of the Brazilian Ministry of Health, extracted in April 2025. The sources are maintained separately:

| Territorial level | Versioned file | Counting unit |
| --- | --- | --- |
| Brazil | [Dados_Brasil.xlsx](Dados_Brasil.xlsx) | National count |
| States and Federal District | [Dados_Estados_Brasil.csv](Dados_Estados_Brasil.csv) | Distinct doctors within each federative unit |
| Municipalities | [Dados_Municipios_Brasil.csv](Dados_Municipios_Brasil.csv) | Municipal workforce counts and territorial attributes |

The Brazilian Institute of Geography and Statistics (Instituto Brasileiro de Geografia e Estatística, IBGE) is the source of municipal geographic coordinates, territorial identifiers and underlying population data. Municipal population estimates used as denominators are obtained from the Brazilian Ministry of Health's population estimates series, coordinated by RIPSA and based on IBGE data, accessed through TabNet on 13 November 2026.

Professionals may work in more than one municipality or state. Consequently, counts from different territorial units cannot be added and interpreted as distinct persons without an appropriate deduplication method. National and state counts are read from their own sources. Population-denominator assumptions and missing-data treatment are documented.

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
| Automated CI and governance checks | [ci.yml](.github/workflows/ci.yml) |
| Brazil dataset validation and integrity | [data manifest](dados/brasil/manifesto.json) |
| Signal calibration and simulator backtesting | [calibrar_detector.py](scripts/calibrar_detector.py), [calibrar_simulador.py](scripts/calibrar_simulador.py) |

The technical documentation is written in Portuguese: the development README ([README-development.md](README-development.md)), the thematic documents in [Docs/](Docs/) and the record of behaviour changes ([Docs/REGISTRO_DE_COMPORTAMENTO.md](Docs/REGISTRO_DE_COMPORTAMENTO.md)).

For a reproducible analysis, record the source commit or released software version, data version, territorial selection, period, indicator, analytical settings and applicable assumptions or limitations. Use the deterministic engine for numerical comparisons; the wording produced by an external language model may vary.

For an archived research release, the version-specific DOI should identify the exact snapshot underlying reported results. A concept DOI can additionally identify the evolving software project across releases.

## 7. Online access and cloud deployment

**Access the application:** [https://diagnostico-territorial.github.io/](https://diagnostico-territorial.github.io/)

The Territorial Diagnostic Agent is deployed as a web-based research tool. Users can access the application directly through a web browser, without installing software, configuring a local server or providing their own language-model API credentials. The public interface is currently available in Portuguese.

The production architecture separates the frontend, hosted on GitHub Pages, from the containerised analytical backend, hosted on Google Cloud Run. The backend exposes the analytical services through a FastAPI interface and executes the deterministic methods, including the Signal Detector and Scenario Simulator. The optional Gemini integration supports governed conversational interaction without replacing the analytical engine.

For scientific reproducibility and independent deployment, the repository provides the source code, versioned reference data, dependency definitions, automated tests and Docker-based deployment configuration. The public service may evolve independently of an archived research release; analyses intended for replication should identify the exact software and data versions.

## 8. Scope and limitations

- **Data coverage:** the bundled source is restricted to aggregated medical workforce data at semiannual observation dates from 2014 to 2024. It does not represent all health occupations or a complete census of individual employment histories.
- **Counting and comparability:** overlapping territorial counts may include the same professional. Changes in coverage, registration, population denominators or territorial definitions can affect apparent trends.
- **Spatial interpretation:** direct geodesic distance is not road distance, travel time, service accessibility or a measure of transport barriers.
- **Equity and causality:** observed disparities, alerts and trends are descriptive. They do not identify causal effects or demonstrate that a specific workforce distribution is adequate or equitable.
- **Scenario uncertainty:** historical backtesting cannot eliminate uncertainty about future events. Ranges have limitations when data are sparse or the underlying process changes.
- **Governance and maturity:** complete conformance with the specification has not been established. Some semantic, longitudinal, document-generation, multi-dataset and large-scale processing capabilities remain partial or experimental.
- **Independent validation:** the documented technical tests and historical calibration should not be interpreted as independent replication, clinical validation or universal external validity.
- **External dependencies:** the availability and behaviour of the optional language model and hosted service may change.

## 9. Citation

The citation metadata (title, author, ORCID, version, release date, license and repository) are provided in [CITATION.cff](CITATION.cff), in the Citation File Format. Version 1.0.0 is archived on Zenodo.

The version-specific DOI of version 1.0.0 is [10.5281/zenodo.25398133](https://doi.org/10.5281/zenodo.25398133). The concept DOI, [10.5281/zenodo.25398132](https://doi.org/10.5281/zenodo.25398132), identifies the software across versions and always resolves to the latest one. Cite the version-specific DOI when reproducing analyses and include the concept DOI where appropriate to refer to the evolving project.

Suggested citation: Hoff, G. (2026). *Agente Diagnóstico Territorial da Força de Trabalho na Saúde* (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25398133

## 10. License and contributions

Copyright (C) 2026 Gustavo Hoff

The source code and documentation are licensed under the [GNU Affero General Public License, version 3 (AGPL-3.0)](LICENSE). This copyleft license permits use, modification and redistribution, including commercial use, subject to its terms. When a modified version supports remote interaction over a computer network, Section 13 requires that users interacting with it be offered access to its Corresponding Source. Redistribution is subject to the applicable source-code and licensing requirements. The software is provided without warranty, as specified in the license.

The AGPL does not cover the data files from the Brazilian Ministry of Health and IBGE — the bundled Brazilian dataset ([Dados_Brasil.xlsx](Dados_Brasil.xlsx), [Dados_Estados_Brasil.csv](Dados_Estados_Brasil.csv) and [Dados_Municipios_Brasil.csv](Dados_Municipios_Brasil.csv)), the IBGE coordinate complement ([dados/brasil/complemento_coordenadas.json](dados/brasil/complemento_coordenadas.json)) and the IBGE municipal boundaries used to draw maps ([frontend/public/malha/](frontend/public/malha/)) — nor the bundled Inter typeface ([frontend/src/tipografia/](frontend/src/tipografia/) and [Docs/fichas/fontes/](Docs/fichas/fontes/)), distributed under the SIL Open Font License 1.1. These files remain subject to the terms of their original sources. The software license also does not override separate rights, licenses or conditions applicable to third-party dependencies. For the authoritative terms, consult the [LICENSE file](LICENSE) and the [official GNU license text](https://www.gnu.org/licenses/agpl-3.0.html).

Contributions, bug reports and methodological discussions may be submitted through the [repository's issue tracker](https://github.com/gustavohoff1987/Teste-Agente/issues), subject to the applicable contribution and licensing arrangements. Proposed changes should preserve the distinction between analytical results and language-model outputs, document methodological effects and maintain regression tests and data integrity.

---

## Resumo em português

O Agente Diagnóstico Territorial da Força de Trabalho na Saúde é um software de pesquisa que integra métodos analíticos determinísticos, exploração visual interativa e uma camada conversacional governada para apoiar análises territoriais multidimensionais orientadas pela equidade. A base brasileira incorporada contém informações agregadas de médicos, com competências de janeiro e junho de 2014 a 2024. O motor analítico independe do modelo de linguagem. O Detector de Sinais e o Simulador de Cenários complementam as análises, sem produzir diagnósticos de necessidades de provimento nem previsões incondicionais. A implementação permanece em evolução, com limitações e decisões documentadas.

O código-fonte é disponibilizado sob a [licença GNU AGPL v3](LICENSE), observadas suas condições e os direitos específicos de dados e componentes de terceiros.

A apresentação científica em inglês foi priorizada para divulgação internacional. A documentação técnica, em português, está no [README-development.md](README-development.md) e em [Docs/](Docs/). A versão 1.0.0 está arquivada no Zenodo, com o DOI [10.5281/zenodo.25398133](https://doi.org/10.5281/zenodo.25398133).
