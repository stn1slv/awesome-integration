# Открытые проекты закрывают главные пробелы awesome-integration

**Главные пробелы, которые можно закрыть открытыми проектами с GitHub: Business Rules Engine, Integration Frameworks, Stream Processing и подгруппа MQ clients в API Testing.** Начать стоит с 15 записей из первой таблицы: среди них jq, Locust, SFTPGo, Watermill, FastStream и Operaton. Часть 1 рекомендует 50 открытых проектов, часть 2 рекомендует 23 коммерческих продукта и сервиса. Ещё 23 кандидата требуют вашего решения, в том числе все проекты с лицензиями source-available. Коммерческие продукты нужны прежде всего в Master Data Management и B2B Integration. Message Broker, API Management, Schema Registry и Self-Service Integration уже покрыты хорошо. По ходу работы нашлись проблемы в уже включённых записях: NxBRE не обновлялся с 2015 года, Azkaban с 2023 года, а Envoy AI Gateway и Apache Artemis сменили имя.

## Как читать отчёт

- **Часть 1** содержит только проекты на GitHub с лицензией, одобренной OSI (Open Source Initiative). Если отдельные части кода имеют другую лицензию, это указано.
- **Source-available** означает, что код открыт для чтения, но лицензия ограничивает использование. Это не open source. Такие проекты собраны в части 3.
- **Дата** относится к последнему релизу. Слово «коммит» означает, что релизы не выходят или год релиза не виден.
- **«(поиск)»** означает, что факт взят из краткого описания в поисковой выдаче, а сама страница не открывалась.
- **«Уверенность»** является экспертной оценкой: насколько надёжны факты и насколько кандидат подходит списку.
- **Строки для README** даны без числа звёзд, его добавляет автоматика репозитория. Для API Testing сохранён отступ в три пробела.
- Данные GitHub получены 28 декабря 2026 года, числа звёзд округлены. Ни одного кандидата нет в README.md, а также среди отклонённых и удалённых записей.

## Часть 1. Открытые проекты на GitHub

### Начните с этих 15 записей

Порядок учитывает размер пробела, надёжность фактов и отсутствие дублирования. Готовые строки находятся ниже, в указанной категории.

| № | Кандидат | Категория | Почему в первую очередь |
|---|---|---|---|
| 1 | [jq](https://github.com/jqlang/jq) | Data Mapping Solution | Список описывает JSLT как «inspired by jq», но самого jq в нём нет |
| 2 | [Locust](https://github.com/locustio/locust) | API Testing | Самое заметное отсутствующее имя среди инструментов нагрузочного тестирования |
| 3 | [SFTPGo](https://github.com/drakkan/sftpgo) | Managed File Transfer | Все 11 продуктов категории сейчас коммерческие |
| 4 | [Watermill](https://github.com/ThreeDotsLabs/watermill) | Integration Frameworks | Первый фреймворк для Go |
| 5 | [FastStream](https://github.com/ag2ai/faststream) | Integration Frameworks | Первый фреймворк для Python |
| 6 | [RulesEngine (Microsoft)](https://github.com/microsoft/RulesEngine) | Business Rules Engine | Активная библиотека для .NET, тогда как включённый NxBRE не обновлялся с 2015 года |
| 7 | [Operaton](https://github.com/operaton/operaton) | Workflow Engine | Поддерживаемый путь для пользователей Camunda 7 |
| 8 | [Buf CLI](https://github.com/bufbuild/buf) | API Design | В категории нет инструментов для Protobuf и gRPC |
| 9 | [AsyncAPI Generator](https://github.com/asyncapi/generator) | API Design | Аналог OpenAPI Generator для событийных API |
| 10 | [Apache Flink CDC](https://github.com/apache/flink-cdc) | Change Data Capture | Полный конвейер от базы до приёмника без Kafka |
| 11 | [YARP](https://github.com/dotnet/yarp) | API Gateway | Набор инструментов команды .NET, сейчас для .NET есть только Ocelot |
| 12 | [Kafbat UI](https://github.com/kafbat/kafka-ui) | API Testing | В подгруппе MQ clients нет современного веб-интерфейса для Kafka |
| 13 | [PGMQ](https://github.com/pgmq/pgmq) | Message Broker | Очередь внутри PostgreSQL, такого в списке нет |
| 14 | [DBOS Transact](https://github.com/dbos-inc/dbos-transact-py) | Workflow Engine | Надёжное выполнение процессов в виде библиотеки, нужен только Postgres |
| 15 | [ToolHive](https://github.com/stacklok/toolhive) | AI Gateway | Запуск MCP-серверов и единая точка доступа к ним в одном продукте |

Следующие по приоритету: Rebus, Hookdeck Outpost, NRules, Apache Hop, RPA Framework, MQTTX, AKHQ, Quix Streams, Zato и NanoMQ.

### 1. AI Gateway

**Покрытие хорошее, но не хватает платформы для запуска MCP-серверов.** MCP (Model Context Protocol) связывает ИИ-агентов с инструментами.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [ToolHive](https://github.com/stacklok/toolhive) | Docker MCP Gateway, Obot | Запускает MCP-серверы и объединяет их в один виртуальный сервер с общими правилами доступа | 2.4k, Apache-2.0 | [v0.82.0, 2026-12-23](https://github.com/stacklok/toolhive/releases) | Высокая |
| [Plano](https://github.com/katanemo/plano) | agentgateway | Прокси для агентных приложений, а не только для объединения поставщиков моделей | 7.2k, Apache-2.0 | [коммит 2026-12-13](https://github.com/katanemo/plano/commits/main) | Высокая |

```markdown
- [ToolHive](https://github.com/stacklok/toolhive) - A platform for running and managing MCP servers that aggregates their tools into virtual MCP servers with single sign-on, access policies, and auditing.
- [Plano](https://github.com/katanemo/plano) - An AI-native proxy server and data plane for agentic applications that handles model routing and request filtering outside application code.
```

Также: Cloudflare AI Gateway (часть 2), New API и OpenRouter (часть 3), Archestra (второй уровень).

### 2. API Design

**OpenAPI покрыт хорошо, но инструментов для Protobuf и GraphQL нет, а AsyncAPI поддерживает только Spectral.** Если нужны только две записи, выбирайте Buf CLI и AsyncAPI Generator.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Buf CLI](https://github.com/bufbuild/buf) | Spectral, oasdiff, OpenAPI Generator | Проверка схем, поиск несовместимых изменений и генерация кода для Protobuf | 11.6k, Apache-2.0 | [v1.76.0, 2026-12-03](https://github.com/bufbuild/buf/releases) | Высокая |
| [AsyncAPI Generator](https://github.com/asyncapi/generator) | OpenAPI Generator | Документация и код для событийных API | 1.1k, Apache-2.0 | [3.5.6, 2026-12-15](https://github.com/asyncapi/generator/releases.atom) | Высокая |
| [GraphQL Inspector](https://github.com/graphql-hive/graphql-inspector) | oasdiff, OpenAPI Diff | Сравнение схем GraphQL | 1.8k, MIT | [2026-12-15](https://github.com/graphql-hive/graphql-inspector/releases) | Средняя или высокая |
| [GraphQL Code Generator](https://github.com/dotansimha/graphql-code-generator) | OpenAPI Generator, Kiota | Типизированный код из схем GraphQL | 11.3k, MIT | [2026-12-15](https://github.com/dotansimha/graphql-code-generator/releases) | Средняя или высокая |

```markdown
- [Buf CLI](https://github.com/bufbuild/buf) - Lint Protobuf schemas, detect breaking changes, and generate code for gRPC APIs with a single command-line tool.
- [AsyncAPI Generator](https://github.com/asyncapi/generator) - Generate documentation, code, and other artifacts for event-driven APIs from AsyncAPI documents using templates.
- [GraphQL Inspector](https://github.com/graphql-hive/graphql-inspector) - Compare GraphQL schemas, detect breaking changes, and validate operations against a schema.
- [GraphQL Code Generator](https://github.com/dotansimha/graphql-code-generator) - Generate typed code from GraphQL schemas and operations with a plugin-based command-line tool.
```

Также: NSwag (второй уровень).

### 3. API Documentation

**Инструменты для OpenAPI покрыты хорошо.** Не хватает интерактивного просмотра GraphQL: в списке есть только генератор статических страниц SpectaQL.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [GraphiQL](https://github.com/graphql/graphiql) | Swagger UI | Аналог Swagger UI для GraphQL | 17.0k, MIT | [6.1.2, 2026-12-22](https://github.com/graphql/graphiql/releases.atom) | Средняя или высокая |

GraphiQL можно также поместить в API clients. Рекомендую API Documentation, рядом со Swagger UI.

```markdown
- [GraphiQL](https://github.com/graphql/graphiql) - An in-browser IDE for exploring GraphQL schemas and running queries interactively.
```

Также: Mintlify (часть 2), EventCatalog (часть 3), Docusaurus OpenAPI Docs (второй уровень).

### 4. API Gateway

**Основные шлюзы уже есть.** Не хватает решений для .NET, NGINX и федерации GraphQL, которая объединяет схемы нескольких сервисов в один граф.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [YARP](https://github.com/dotnet/yarp) | Ocelot | Набор инструментов команды .NET для создания шлюзов | 9.7k, MIT | [коммит 2026-12-16](https://github.com/dotnet/yarp/commits/main) | Высокая |
| [NGINX Gateway Fabric](https://github.com/nginx/nginx-gateway-fabric) | Envoy Gateway, kgateway | Реализация Kubernetes Gateway API на базе NGINX | 1.2k, Apache-2.0 | [коммит 2026-12-23](https://github.com/nginx/nginx-gateway-fabric/commits/main) | Высокая |
| [WunderGraph Cosmo](https://github.com/wundergraph/cosmo) | Tyk API Gateway | Платформа, созданная специально для федерации GraphQL | 1.3k, Apache-2.0 | [коммит 2026-12-27](https://github.com/wundergraph/cosmo/commits/main) | Средняя или высокая |
| [Easegress](https://github.com/easegress-io/easegress) | Apinto, Apache APISIX | Обработка HTTP и MQTT в настраиваемых конвейерах | 5.9k, Apache-2.0 | [коммит 2026-12-27](https://github.com/easegress-io/easegress/commits/main) | Средняя или высокая |

```markdown
- [YARP](https://github.com/dotnet/yarp) - A .NET toolkit from Microsoft for building customizable, high-performance reverse proxies and gateways.
- [NGINX Gateway Fabric](https://github.com/nginx/nginx-gateway-fabric) - A Kubernetes Gateway API implementation that uses NGINX as the data plane.
- [WunderGraph Cosmo](https://github.com/wundergraph/cosmo) - An open-source GraphQL federation platform with a router, schema registry, and studio for composing many services into one graph.
- [Easegress](https://github.com/easegress-io/easegress) - A cloud-native traffic orchestration system and CNCF project that routes and processes HTTP and MQTT traffic through configurable pipelines.
```

Также: Zilla и Emissary-ingress (часть 3).

### 5. API Management

**Категория уже покрыта хорошо.** Среди открытых проектов заметен один кандидат.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Fusio](https://github.com/apioo/fusio) | Gravitee.io, WSO2 API Manager | Лёгкая платформа для собственной инфраструктуры | 2.1k, Apache-2.0 | [коммит 2026-12-26](https://github.com/apioo/fusio/commits/master) | Средняя или высокая |

```markdown
- [Fusio](https://github.com/apioo/fusio) - A self-hosted, open-source API management platform for building, publishing, and managing APIs.
```

Также: SAP API Management (часть 2), API Umbrella и APIPark (второй уровень).

### 6. API Testing

**Самая слабая подгруппа: MQ clients.** Подгруппа Contract testing покрыта хорошо, добавлять туда нечего.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Altair GraphQL Client](https://github.com/altair-graphql/altair) | Insomnia | Первый клиент, созданный специально для GraphQL | 5.4k, MIT | [v8.5.15, 2026-12-15](https://github.com/altair-graphql/altair/releases) | Средняя или высокая |
| [AKHQ](https://github.com/tchiotludo/akhq) | Offset Explorer | Управление топиками, группами потребителей, Schema Registry и Kafka Connect | 3.9k, Apache-2.0 | [0.29.2, 2026-12-01](https://github.com/tchiotludo/akhq/releases.atom) | Высокая |
| [Kafbat UI](https://github.com/kafbat/kafka-ui) | Offset Explorer | Открытый веб-интерфейс вместо закрытой настольной программы | 2.9k, Apache-2.0 | [1.5.1, 2026-11-20](https://github.com/kafbat/kafka-ui/releases.atom) | Высокая |
| [MQTTX](https://github.com/emqx/MQTTX) | MQTT Explorer | Командная строка, веб-версия и нагрузочные проверки | 5.1k, Apache-2.0 | [v1.14.1, 2026-12-23](https://github.com/emqx/MQTTX/releases) | Высокая |
| [mountebank](https://github.com/bbyars/mountebank) | WireMock, Hoverfly | Имитация сервисов не только по HTTP, но и по TCP и SMTP | 2.1k, MIT | [v2.10.0, 2026-11-16](https://github.com/bbyars/mountebank/releases.atom) | Средняя или высокая |
| [Citrus](https://github.com/citrusframework/citrus) | Karate | Тесты интеграций через Kafka, JMS, SOAP и HTTP | 489, Apache-2.0 | [v5.2.1, 2026-11-28](https://github.com/citrusframework/citrus/tags) | Высокая по теме, средняя по известности |
| [Locust](https://github.com/locustio/locust) | Grafana k6, Gatling | Нагрузочные сценарии на обычном Python | 28.4k, MIT | [2.48.0, 2026-12-02](https://github.com/locustio/locust/releases.atom) | Высокая |

Kafbat UI, вероятно, продолжает [остановленный проект Provectus](https://github.com/provectus/kafka-ui/commits/master.atom), но прямого подтверждения не найдено. Поэтому в строке этого нет. Проект mountebank переходит в [организацию на GitHub](https://github.com/mountebank-testing/mountebank), проверьте основную ссылку перед добавлением.

API clients:

```markdown
   - [Altair GraphQL Client](https://github.com/altair-graphql/altair) - A feature-rich, cross-platform client for exploring and testing GraphQL APIs.
```

MQ clients:

```markdown
   - [AKHQ](https://github.com/tchiotludo/akhq) - A web GUI for Apache Kafka to browse topics and data and manage consumer groups, Schema Registry, and Kafka Connect.
   - [Kafbat UI](https://github.com/kafbat/kafka-ui) - An open-source web UI for managing and monitoring Apache Kafka clusters.
   - [MQTTX](https://github.com/emqx/MQTTX) - An MQTT 5.0 client toolbox with desktop, command-line, and web versions, including scripting and benchmarking.
```

Mocking tools:

```markdown
   - [mountebank](https://github.com/bbyars/mountebank) - A service virtualization tool that provides test doubles over the wire for HTTP, HTTPS, TCP, SMTP, and other protocols.
```

Testing tools and frameworks:

```markdown
   - [Citrus](https://github.com/citrusframework/citrus) - A framework for automated integration tests of message-based applications over HTTP, SOAP, Kafka, JMS, and other transports.
   - [Locust](https://github.com/locustio/locust) - A scalable load testing tool that defines user behaviour in plain Python code.
```

Также: Webhook.site и Redpanda Console (часть 3), ReadyAPI (часть 2), EvoMaster, Tavern и Kafdrop (второй уровень).

### 7. B2B Integration

**Категория маленькая: три открытых проекта на Java.** Открытых проектов для EDI, которые проходят по числу звёзд и активности, мало. Основной пробел здесь коммерческий.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [omniparser](https://github.com/jf-tech/omniparser) | Smooks | Потоковый разбор EDI на Go | 1.1k, MIT | [коммит 2026-12-27](https://github.com/jf-tech/omniparser/commits.atom) | Средняя или высокая |

Последний релиз omniparser вышел [2024-07-03](https://github.com/jf-tech/omniparser/releases.atom). Между февралём 2025 и ноябрём 2026 года коммитов не было.

```markdown
- [omniparser](https://github.com/jf-tech/omniparser) - Go library for streaming parsing and transformation of EDI (X12 and EDIFACT), CSV, XML, JSON, and other formats using declarative schemas.
```

Также: IBM Sterling B2B Integrator, SEEBURGER BIS и Axway B2B Integration (часть 2), StAEDI (часть 3), Mustang и stupidedi (второй уровень).

### 8. Business Process Management

**Открытых записей нет, все пять продуктов коммерческие.** Joget станет первой.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Joget](https://github.com/jogetworkflow/jw-community) | Appian BPM Suite | Открытый аналог low-code платформ | 619, GPLv3 (Community Edition) | [9.1.4, 2026-12-17](https://github.com/jogetworkflow/jw-community/tags) | Средняя или высокая |

У Joget есть и коммерческие редакции.

```markdown
- [Joget](https://github.com/jogetworkflow/jw-community) - Open-source no-code/low-code platform that combines application development, business process automation, and workflow management.
```

Также: Bizagi и Nintex (часть 2), ServiceNow (часть 3), ProcessMaker (второй уровень).

### 9. Business Rules Engine

**Крупный пробел: нет трёх популярных встраиваемых движков.** NRules или RulesEngine могут заменить устаревший NxBRE.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [RulesEngine (Microsoft)](https://github.com/microsoft/RulesEngine) | NxBRE, ZEN Engine | Правила в JSON для приложений .NET | 4.4k, MIT | [коммит 2026-12-18](https://github.com/microsoft/RulesEngine/commits/main) | Высокая |
| [NRules](https://github.com/NRules/NRules) | Drools, NxBRE | Активный движок для .NET на алгоритме Rete, который эффективно сопоставляет правила с фактами | 1.7k, MIT | [v1.0.5, 2026-12-07](https://github.com/NRules/NRules/releases.atom) | Высокая |
| [json-rules-engine](https://github.com/CacheControl/json-rules-engine) | ZEN Engine | Движок правил для JavaScript | 3.2k, ISC | [коммит 2026-02-16, версия 7.3.2](https://github.com/CacheControl/json-rules-engine/commits) | Средняя или высокая |

Последний релиз RulesEngine в ленте: [v6.0.0, 2025-06-04](https://github.com/microsoft/RulesEngine/releases.atom), поэтому активность подтверждают коммиты. Проект json-rules-engine развивается медленно.

```markdown
- [RulesEngine (Microsoft)](https://github.com/microsoft/RulesEngine) - .NET library that keeps business rules outside the application code as JSON workflows with lambda expressions.
- [NRules](https://github.com/NRules/NRules) - Open-source production rules engine for .NET based on the Rete algorithm, with rules written in an internal C# DSL.
- [json-rules-engine](https://github.com/CacheControl/json-rules-engine) - JavaScript rules engine that evaluates business rules expressed as human-readable JSON.
```

Также: InRule и Sapiens Decision (часть 2), RuleGo (второй уровень).

### 10. Change Data Capture

**Покрытие хорошее, но нет Flink CDC.** Сам Apache Flink есть в Stream Processing, однако Flink CDC развивается в отдельном репозитории.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Apache Flink CDC](https://github.com/apache/flink-cdc) | Debezium | Конвейер от источника до приёмника в YAML, без Kafka | 6.5k, Apache-2.0 | [3.7.0, 2026-10-10](https://github.com/apache/flink-cdc/tags) | Высокая |

```markdown
- [Apache Flink CDC](https://github.com/apache/flink-cdc) - Streaming data integration tool built on Apache Flink that captures database changes and syncs whole databases through declarative YAML pipelines with schema evolution.
```

Также: Google Cloud Datastream (часть 2), Canal (часть 3), pgstream и SymmetricDS (второй уровень).

### 11. Data Integration

**Открытые инструменты покрыты хорошо, но нет Apache Hop.**

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Apache Hop](https://github.com/apache/hop) | Pentaho Data Integration | Развитие ветки Kettle под управлением Apache | 1.6k, Apache-2.0 | [2.20.0-rc1, 2026-10-27](https://github.com/apache/hop/tags) | Высокая |

Версия 2.20 [объявлена в блоге проекта (поиск)](https://hop.apache.org/blog/), точная дата не проверена.

```markdown
- [Apache Hop](https://github.com/apache/hop) - Visual, metadata-driven data orchestration platform that began as a fork of Kettle, for designing and running data pipelines and workflows.
```

Также: Azure Data Factory, AWS Glue, Matillion и CData Sync (часть 2), ingestr (часть 3).

### 12. Data Mapping Solution

**Явный пробел один: jq.** Новых визуальных инструментов, достойных включения, не найдено.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [jq](https://github.com/jqlang/jq) | JSLT, JSONata | Язык преобразования JSON для командной строки и скриптов | 36.6k, MIT | [1.8.2, 2026-06-20](https://github.com/jqlang/jq/tags) | Высокая |

```markdown
- [jq](https://github.com/jqlang/jq) - Lightweight command-line JSON processor with its own language for filtering, mapping, and transforming structured data.
```

Также: MapStruct (часть 3).

### 13. Enterprise Service Bus

**Не хватает прямого аналога NServiceBus с лицензией MIT и решения на Python.**

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Rebus](https://github.com/rebus-org/Rebus) | NServiceBus | Простая сервисная шина для .NET с лицензией MIT | 2.7k, MIT | [8.11.0, 2026-11-26](https://github.com/rebus-org/Rebus/tags) | Высокая |
| [Zato](https://github.com/zatosource/zato) | WSO2 Integrator: MI, UltraESB | Единственная найденная активная открытая ESB на Python | 1.0k, AGPL-3.0 | [коммит 2026-12-27](https://github.com/zatosource/zato/commits.atom) | Высокая |

Rebus подходит и для Integration Frameworks. Рекомендую Enterprise Service Bus, потому что там находится NServiceBus. Дополнение Rebus Pro коммерческое. У Zato нет релизов на GitHub, текущая версия не проверена.

```markdown
- [Rebus](https://github.com/rebus-org/Rebus) - Simple and lean open-source service bus for .NET that handles asynchronous messaging between services through pluggable transports.
- [Zato](https://github.com/zatosource/zato) - Open-source, Python-based ESB and integration platform for connecting and orchestrating APIs, business systems, and cloud services.
```

Также: Open Integration Engine (второй уровень).

### 14. Integration Frameworks

**Крупный пробел: есть Java, .NET и язык Ballerina, но нет Go и Python.** Если нужны только две записи, выбирайте Watermill и FastStream.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Watermill](https://github.com/ThreeDotsLabs/watermill) | MassTransit, Spring Cloud Stream | Событийные приложения на Go | 10.0k, MIT | [v1.5.3, 2026-08-25](https://github.com/ThreeDotsLabs/watermill/releases.atom) | Высокая |
| [FastStream](https://github.com/ag2ai/faststream) | Spring Cloud Stream | Событийные сервисы на Python с документацией AsyncAPI | 5.4k, Apache-2.0 | [v0.7.9, 2026-11-21](https://github.com/ag2ai/faststream/releases.atom) | Высокая |
| [CAP](https://github.com/dotnetcore/CAP) | MassTransit, Wolverine | Шаблон outbox (сообщение сохраняется в одной транзакции с данными) и панель мониторинга | 7.1k, MIT | [10.1.1, 2026-12-20](https://github.com/dotnetcore/CAP/releases.atom) | Высокая |
| [Brighter](https://github.com/BrighterCommand/Brighter) | Wolverine | Обработка команд в .NET с поддержкой многих брокеров | 2.5k, MIT | [10.8.2, 2026-11-23](https://github.com/BrighterCommand/Brighter/releases.atom) | Высокая |

FastStream ещё не достиг версии 1.0. Смена лицензии MassTransit (см. раздел о проблемах) усиливает доводы за CAP, Brighter и Rebus.

```markdown
- [Watermill](https://github.com/ThreeDotsLabs/watermill) - Go library for building event-driven applications, with a common Pub/Sub interface over Kafka, RabbitMQ, NATS, and other brokers.
- [FastStream](https://github.com/ag2ai/faststream) - Asynchronous Python framework for event-driven services on Kafka, RabbitMQ, NATS, Redis, and MQTT, with automatic AsyncAPI documentation.
- [CAP](https://github.com/dotnetcore/CAP) - .NET library combining an event bus with the outbox pattern for reliable messaging and distributed transactions across microservices.
- [Brighter](https://github.com/BrighterCommand/Brighter) - Command dispatcher and processor framework for .NET with outbox support and transports for RabbitMQ, Kafka, AWS SQS/SNS, and Azure Service Bus.
```

Также: Dapr (часть 3), SlimMessageBus и SmallRye Reactive Messaging (второй уровень).

### 15. Integration Platform as a Service

**Открытых кандидатов первого уровня нет.** Самый близкий вариант, Cenit, находится на втором уровне. Коммерческие пробелы описаны в части 2, Nango в части 3.

### 16. Managed File Transfer

**Все 11 продуктов коммерческие, поэтому SFTPGo закрывает ясный пробел.**

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [SFTPGo](https://github.com/drakkan/sftpgo) | Titan MFT Server, JSCAPE MFT Server | Первый открытый вариант, хранение на диске, в S3, Google Cloud Storage и Azure Blob | 13.0k, AGPL-3.0 с дополнительными условиями | [v2.8.0, 2026-12-08](https://github.com/drakkan/sftpgo/releases.atom) | Высокая |

Не вся поставка открыта: тема веб-интерфейса закрытая, есть отдельная редакция Enterprise ([README](https://raw.githubusercontent.com/drakkan/sftpgo/main/README.md)). Проект не называет себя managed file transfer, поэтому строка описывает его как сервер передачи файлов.

```markdown
- [SFTPGo](https://github.com/drakkan/sftpgo) - Event-driven file transfer server supporting SFTP, FTP/S, HTTP/S, and WebDAV with local, S3, Google Cloud Storage, and Azure Blob backends.
```

Также: AWS Transfer Family и MetaDefender Managed File Transfer (часть 2).

### 17. Master Data Management

**Открытых записей нет.** Zingg закрывает только сопоставление и объединение дублей, но не заменяет полный центр мастер-данных.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Zingg](https://github.com/zinggAI/zingg) | Reltio (часть сопоставления) | Открытый поиск дублей на Spark | 1.3k, AGPL-3.0 | [v0.7.0, 2026-08-10](https://github.com/zinggAI/zingg/tags) | Средняя |

```markdown
- [Zingg](https://github.com/zinggAI/zingg) - Open-source, ML-based entity resolution tool that matches and deduplicates customer, supplier, and other master records at scale on Spark.
```

Также: Semarchy xDM, Profisee и Ataccama ONE (часть 2), Pimcore (часть 3), AtroCore (второй уровень).

### 18. Message Broker

**Категория уже покрыта хорошо.** Самый ясный пробел: очередь внутри PostgreSQL.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [PGMQ](https://github.com/pgmq/pgmq) | RMQ, ElasticMQ | Очередь в PostgreSQL без отдельного брокера | 5.5k, PostgreSQL License | [v1.13.2, 2026-11-18](https://github.com/pgmq/pgmq/releases.atom) | Высокая |
| [NanoMQ](https://github.com/nanomq/nanomq) | Eclipse Mosquitto, EMQX | Брокер для периферийных устройств с мостами в MQTT | 2.7k, MIT | [0.25.7, 2026-10-21](https://github.com/nanomq/nanomq/releases.atom) | Высокая |
| [Eclipse Zenoh](https://github.com/eclipse-zenoh/zenoh) | NATS, ZeroMQ | Один протокол для подписки и запросов данных | 3.4k, EPL-2.0 или Apache-2.0 | [1.10.2, 2026-10-28](https://github.com/eclipse-zenoh/zenoh/releases.atom) | Средняя или высокая |

Заметки к выпуску 0.25.7 называют его [«first beta»](https://github.com/nanomq/nanomq/releases). Мосты NanoMQ к DDS и ZeroMQ известны из [материала EMQ, создателя продукта (поиск)](https://www.emqx.com/en/blog/mosquitto-vs-nanomq-2023-mqtt-broker-comparison). Zenoh является протоколом и маршрутизатором, а не классическим брокером.

```markdown
- [PGMQ](https://github.com/pgmq/pgmq) - Lightweight message queue that runs as a PostgreSQL extension, offering an SQS-like API without a separate broker.
- [NanoMQ](https://github.com/nanomq/nanomq) - Ultra-lightweight, multi-threaded MQTT broker for edge and vehicle deployments, with bridging to protocols such as DDS and ZeroMQ.
- [Eclipse Zenoh](https://github.com/eclipse-zenoh/zenoh) - Pub/sub and query protocol that unifies data in motion and data at rest from constrained devices to the cloud.
```

Также: Solace Event Broker (часть 3), Tansu, Aeron и Apache BifroMQ (второй уровень).

### 19. Messaging as a Service

**Открытых кандидатов нет: категория описывает управляемые облачные сервисы.** Пробелы AWS и Azure описаны в части 2.

### 20. Robotic Process Automation

**Открытым инструментам нужно обновление, потому что AI Singapore прекратила поддержку TagUI** ([README TagUI](https://github.com/aisingapore/TagUI)).

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [RPA Framework](https://github.com/robocorp/rpaframework) | Robot Framework | Библиотеки именно для RPA: браузер, Windows, SAP, Excel | 1.6k, Apache-2.0 | [34.1.1, 2026-12-21](https://github.com/robocorp/rpaframework/tags) | Высокая |
| [UI.Vision RPA](https://github.com/A9T9/RPA) | TagUI | Расширение браузера с распознаванием изображений | 2.1k, AGPL-3.0 | [V10.0.276, 2026-09-21](https://github.com/A9T9/RPA/releases.atom) | Средняя или высокая |

Для автоматизации рабочего стола UI.Vision нужен дополнительный компонент XModules.

```markdown
- [RPA Framework](https://github.com/robocorp/rpaframework) - Collection of open-source Python and Robot Framework libraries for automating browsers, desktop applications, SAP, Excel, PDF, and email.
- [UI.Vision RPA](https://github.com/A9T9/RPA) - Open-source browser extension for web and desktop automation with macro recording, OCR, and image recognition.
```

Также: SAP Build Process Automation (часть 2), AstronRPA (часть 3).

### 21. Schema Registry

**Категория уже покрыта хорошо: рынок небольшой, открытых кандидатов нет.** Коммерческий Buf Schema Registry находится в части 3.

### 22. Self-Service Integration

**Категория уже покрыта хорошо, срочных добавлений нет.**

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [ByteChef](https://github.com/bytechefhq/bytechef) | Activepieces, n8n | Шаги с кодом на JavaScript, Python и Ruby | 1.1k, ядро Apache-2.0 | [v0.40.0, 2026-12-17](https://github.com/bytechefhq/bytechef/releases.atom) | Средняя или высокая |

Не под Apache-2.0: папки `ee` имеют лицензию Enterprise, туда входит встраиваемая iPaaS. Версия ниже 1.0, есть пересечение с Activepieces.

```markdown
- [ByteChef](https://github.com/bytechefhq/bytechef) - Open-source, self-hostable workflow automation platform with a drag-and-drop editor, 250+ connectors, and code steps in JavaScript, Python, and Ruby.
```

Также: Zoho Flow (часть 2).

### 23. Stream Processing

**Крупный пробел: найдено несколько активных прямых аналогов.**

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Hazelcast](https://github.com/hazelcast/hazelcast) | Apache Flink | Обработка потоков и данные в памяти в одном кластере | 6.6k, по умолчанию Apache-2.0 | [v5.7.0, 2026-05-13](https://github.com/hazelcast/hazelcast/releases.atom) | Высокая |
| [Quix Streams](https://github.com/quixio/quix-streams) | Bytewax, Kafka Streams | Обработка данных Kafka на Python при поддержке компании | 1.6k, Apache-2.0 | [v3.28.2, 2026-12-09](https://github.com/quixio/quix-streams/releases.atom) | Высокая |
| [Feldera](https://github.com/feldera/feldera) | RisingWave | Инкрементальные вычисления SQL для потоков и пакетов данных | 2.2k, MIT | [v0.401.0, 2026-12-26](https://github.com/feldera/feldera/releases.atom) | Средняя или высокая |
| [Timeplus Proton](https://github.com/timeplus-io/proton) | ksqlDB, Arroyo | Потоковый SQL в одном исполняемом файле, без JVM | 2.3k, Apache-2.0 | [v3.0.33, 2026-11-10](https://github.com/timeplus-io/proton/releases.atom) | Средняя или высокая |

Часть файлов Hazelcast имеет лицензию Hazelcast Community License. У Feldera [код Enterprise не входит в MIT](https://github.com/feldera/feldera/blob/main/LICENSE). Поэтому в строках нет слов «open-source».

```markdown
- [Hazelcast](https://github.com/hazelcast/hazelcast) - Real-time data platform that combines a stateful stream processing engine with a distributed in-memory data store.
- [Quix Streams](https://github.com/quixio/quix-streams) - Python library for stateful stream processing on Kafka with a DataFrame-style API.
- [Feldera](https://github.com/feldera/feldera) - Incremental computation engine that continuously evaluates SQL pipelines over streaming and batch data.
- [Timeplus Proton](https://github.com/timeplus-io/proton) - Streaming SQL engine in a single C++ binary for processing Kafka and other event streams without a JVM.
```

Также: Materialize, Google Cloud Dataflow, Amazon Managed Service for Apache Flink и Pathway (часть 3), Apache Storm и LF Edge eKuiper (второй уровень).

### 24. Webhook Infrastructure

**В категории всего три записи, и одно открытое дополнение подходит полностью.**

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Hookdeck Outpost](https://github.com/hookdeck/outpost) | Svix | Отправка событий не только в webhooks, но и в очереди и шины | 1.1k, Apache-2.0 | [v1.11.1, 2026-11-24](https://github.com/hookdeck/outpost/tags) | Высокая |

Hookdeck уже есть в списке, но это другой продукт: он принимает события, а Outpost их отправляет.

```markdown
- [Hookdeck Outpost](https://github.com/hookdeck/outpost) - Open-source infrastructure for sending outbound webhooks and delivering events to destinations such as Kafka, RabbitMQ, Amazon SQS, and Google Cloud Pub/Sub.
```

Также: Hook0 и Webhook.site (часть 3), webhook (второй уровень).

### 25. Workflow Engine

**Категория большая, но четыре дополнения имеют ясное отличие.** Durable execution в таблице означает, что после сбоя процесс продолжается с сохранённого шага.

| Кандидат | Ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Operaton](https://github.com/operaton/operaton) | Camunda, Flowable, Activiti | Открытое продолжение Camunda 7, тогда как запись Camunda описывает только Zeebe | 560, Apache-2.0 | [v2.2.3, 2026-12-18](https://github.com/operaton/operaton/releases.atom) | Высокая |
| [DBOS Transact](https://github.com/dbos-inc/dbos-transact-py) | Temporal, Restate, Inngest | Durable execution в виде библиотеки, нужен только Postgres | 1.8k, MIT | [3.9.0, 2026-12-18](https://github.com/dbos-inc/dbos-transact-py/releases.atom) | Высокая |
| [Hatchet](https://github.com/hatchet-dev/hatchet) | Temporal, Inngest | Очередь задач, графы и durable execution в одном сервисе | 8.5k, MIT | [v0.126.7, 2026-12-23](https://github.com/hatchet-dev/hatchet/releases.atom) | Высокая |
| [Apache DolphinScheduler](https://github.com/apache/dolphinscheduler) | Apache Airflow, Azkaban | Low-code планировщик и возможная замена Azkaban | 14.6k, Apache-2.0 | [3.4.3, 2026-09-10](https://github.com/apache/dolphinscheduler/releases.atom) | Высокая по фактам, средняя по необходимости |

Если нужны только две записи, выбирайте Operaton и DBOS Transact.

```markdown
- [Operaton](https://github.com/operaton/operaton) - Community-maintained fork of Camunda 7 that provides an open-source BPMN 2.0 and DMN engine embeddable in Java applications.
- [DBOS Transact](https://github.com/dbos-inc/dbos-transact-py) - Lightweight durable execution library that checkpoints workflows, queues, and schedules in Postgres without a separate orchestration server.
- [Hatchet](https://github.com/hatchet-dev/hatchet) - Orchestration engine for background tasks and durable workflows built on Postgres, with DAGs, concurrency control, and SDKs for Python, TypeScript, Go, and Ruby.
- [Apache DolphinScheduler](https://github.com/apache/dolphinscheduler) - Distributed data orchestration platform for building, scheduling, and monitoring workflows with a low-code approach.
```

Также: Trigger.dev, Workflow Core и Azure Durable Functions (второй уровень).

### Второй уровень: открытые проекты, которые не срочны

Эти проекты в целом подходят, но частично повторяют список или имеют открытый вопрос. Уверенность средняя, если не указано иное. Первыми стоит рассмотреть Trigger.dev, Tansu и LF Edge eKuiper.

| Кандидат | Категория, ближайшая запись | Звёзды, лицензия | Последний релиз или коммит | Что учесть |
|---|---|---|---|---|
| [Archestra](https://github.com/archestra-ai/archestra) | AI Gateway, Obot | 4.5k, ядро AGPL-3.0, часть кода Enterprise | [v1.5.9, 2026-12-24](https://github.com/archestra-ai/archestra/releases) | Добавляет защитные правила, в остальном повторяет Obot |
| [NSwag](https://github.com/RicoSuter/NSwag) | API Design, Kiota | 7.4k, MIT | [v14.8.0, 2026-11-11](https://github.com/RicoSuter/NSwag/releases.atom) | Добавляет цепочку инструментов .NET, но привязан к одной экосистеме |
| [Docusaurus OpenAPI Docs](https://github.com/PaloAltoNetworks/docusaurus-openapi-docs) | API Documentation, Zudoku | 1.1k, MIT | [v5.3.0, 2026-12-11](https://github.com/PaloAltoNetworks/docusaurus-openapi-docs/releases.atom) | Работает только внутри сайтов Docusaurus |
| [API Umbrella](https://github.com/NatLabRockies/api-umbrella) | API Management, WSO2 API Manager | 2.2k, MIT | [коммит 2026-11-25](https://github.com/NatLabRockies/api-umbrella/commits/main) | Последние коммиты сделал один человек. Текст строки сверить с README |
| [APIPark](https://github.com/APIParkLab/APIPark) | API Management, ближайшая запись не определена | 1.8k, Apache-2.0 | [коммит 2026-10-27](https://github.com/APIParkLab/APIPark/commits/main) | Только исправления сборки, возраст не проверен. Текст строки сверить с README. Уверенность средняя или низкая |
| [Kafdrop](https://github.com/obsidiandynamics/kafdrop) | API Testing (MQ clients), Offset Explorer | 6.2k, Apache-2.0 | [4.3.1, 2026-10-29](https://github.com/obsidiandynamics/kafdrop/releases.atom) | Умеет меньше, чем AKHQ |
| [EvoMaster](https://github.com/WebFuzzing/EvoMaster) | API Testing (Testing tools and frameworks), RESTler | 819, LGPL-3.0 | [6.3.0, 2026-12-06](https://github.com/WebFuzzing/EvoMaster/releases.atom) | Добавляет анализ кода JVM, но RESTler и Schemathesis уже есть |
| [Tavern](https://github.com/taverntesting/tavern) | API Testing (Testing tools and frameworks), Pyresttest | 1.2k, MIT | [4.1.0, 2026-12-27](https://pypi.org/project/tavern/) | Добавляет MQTT и gRPC, в остальном задача та же |
| [Mustang](https://github.com/ZUGFeRD/mustangproject) | B2B Integration, прямого аналога нет | 533, Apache-2.0 | [2.27.0, 2026-12-10](https://github.com/ZUGFeRD/mustangproject/releases.atom) | Электронные счета, но без передачи документов |
| [stupidedi](https://github.com/kputnam/stupidedi) | B2B Integration, Smooks | 296, BSD-3-Clause | [v1.5.2, 2026-07-13](https://github.com/kputnam/stupidedi/tags) | Только X12 и Ruby, README частично устарел |
| [ProcessMaker](https://github.com/ProcessMaker/processmaker) | Business Process Management, Appian BPM Suite | 539, AGPL-3.0 | [v2026.17.9, 2026-12-23](https://github.com/ProcessMaker/processmaker/releases.atom) | Неясно, насколько полна открытая часть |
| [RuleGo](https://github.com/rulego/rulego) | Business Rules Engine, Node-RED | 1.7k, Apache-2.0 | [v1.1.0, 2026-12-21](https://github.com/rulego/rulego/releases.atom) | Ближе к обработке событий. Строка не подготовлена. Уверенность средняя или низкая |
| [pgstream](https://github.com/xataio/pgstream) | Change Data Capture, Sequin и PeerDB | 1.2k, Apache-2.0 | [v1.7.0, 2026-12-11](https://github.com/xataio/pgstream/tags) | Добавляет репликацию изменений схемы, но для Postgres уже есть два инструмента |
| [SymmetricDS](https://github.com/JumpMind/symmetric-ds) | Change Data Capture, Oracle GoldenGate | 882, AGPL-3.0 | [3.18.5, 2026-12-07](https://github.com/JumpMind/symmetric-ds/tags) | Добавляет двустороннюю репликацию. Способ захвата изменений не проверен |
| [Open Integration Engine](https://github.com/OpenIntegrationEngine/engine) | Enterprise Service Bus, Frank!Framework | 258, MPL-2.0 | [v4.7.0, 2026-10-16](https://github.com/OpenIntegrationEngine/engine/tags) | Медицинская ниша (HL7, FHIR), едва выше порога звёзд |
| [SlimMessageBus](https://github.com/zarusz/SlimMessageBus) | Integration Frameworks, MassTransit | 659, Apache-2.0 | [3.7.0, предварительный, 2026-11-24](https://github.com/zarusz/SlimMessageBus/releases.atom) | Ещё одна библиотека .NET даёт мало нового |
| [SmallRye Reactive Messaging](https://github.com/smallrye/smallrye-reactive-messaging) | Integration Frameworks, Spring Cloud Stream | 283, Apache-2.0 | [5.0.0, 2026-11-13](https://github.com/smallrye/smallrye-reactive-messaging/releases.atom) | Добавляет MicroProfile, едва выше порога звёзд |
| [Cenit](https://github.com/cenit-io/cenit) | Integration Platform as a Service, Celigo Integration Platform | 509, MIT | [коммит 2026-12-04](https://github.com/cenit-io/cenit/commits.atom) | Открытая iPaaS с поддержкой EDI, но между двумя последними тегами прошло шесть лет |
| [AtroCore](https://github.com/atrocore/atrocore) | Master Data Management, прямого аналога нет | 254, GPL-3.0 | [теги до 2026-12-24](https://github.com/atrocore/atrocore/tags) | Единственный найденный полностью открытый центр MDM. Едва выше порога звёзд, коннекторы ERP платные. Уверенность средняя или низкая |
| [Tansu](https://github.com/tansu-io/tansu) | Message Broker, AutoMQ | 2.0k, Apache-2.0 | [v0.9.2, 2026-12-18](https://github.com/tansu-io/tansu/releases.atom) | Добавляет выбор хранилища, но версия ниже 1.0 и в основном один автор |
| [Aeron](https://github.com/aeron-io/aeron) | Message Broker, ZeroMQ | 9.0k, Apache-2.0 | [1.54.4, 2026-12-09](https://github.com/aeron-io/aeron/releases.atom) | Низкоуровневый транспорт, связь с интеграцией слабее |
| [Apache BifroMQ](https://github.com/apache/bifromq) | Message Broker, VerneMQ | 821, Apache-2.0 | [4.0.1-incubating, 2026-11-28](https://github.com/apache/bifromq/releases.atom) | Добавляет изоляцию арендаторов, но брокеров MQTT уже много |
| [Apache Storm](https://github.com/apache/storm) | Stream Processing, Apache Flink | 6.7k, Apache-2.0 | [3.2.0, 2026-11-11](https://github.com/apache/storm/releases.atom) | Нужен в основном для полноты |
| [LF Edge eKuiper](https://github.com/lf-edge/ekuiper) | Stream Processing, прямого аналога нет | 1.8k, Apache-2.0 | [v2.4.5, 2026-11-25](https://github.com/lf-edge/ekuiper/releases.atom) | Единственный движок для периферийных устройств, узкая ниша |
| [webhook](https://github.com/adnanh/webhook) | Webhook Infrastructure, Convoy | 12.3k, MIT | [2.8.3, 2026-02-12](https://github.com/adnanh/webhook/releases) | Только принимает запросы и запускает локальные команды. Уверенность средняя или высокая |
| [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) | Workflow Engine, Inngest | 17.0k, Apache-2.0 | [v4.9.10, 2026-12-18](https://github.com/triggerdotdev/trigger.dev/releases.atom) | Пересекается с Inngest и Hatchet, смещается к ИИ-агентам. Уверенность средняя или высокая |
| [Workflow Core](https://github.com/danielgerlag/workflow-core) | Workflow Engine, Elsa Core | 5.9k, MIT | [v3.23.0, 2026-12-08](https://github.com/danielgerlag/workflow-core/releases.atom) | Частично повторяет Elsa Core |
| [Azure Durable Functions](https://github.com/Azure/azure-functions-durable-extension) | Workflow Engine, AWS Step Functions | 767, MIT | [v3.21.0, 2026-12-16](https://github.com/Azure/azure-functions-durable-extension/releases.atom) | Первая запись Azure в категории. Дата создания не проверена |

```markdown
- [Archestra](https://github.com/archestra-ai/archestra) - An enterprise AI platform that combines an MCP registry, gateway, and orchestrator with guardrails for agent access to tools.
- [NSwag](https://github.com/RicoSuter/NSwag) - An OpenAPI toolchain for .NET, ASP.NET Core, and TypeScript that generates specifications and API clients.
- [Docusaurus OpenAPI Docs](https://github.com/PaloAltoNetworks/docusaurus-openapi-docs) - A plugin that generates interactive API reference pages from OpenAPI definitions inside Docusaurus sites.
- [API Umbrella](https://github.com/NatLabRockies/api-umbrella) - An open-source API management platform that puts a common gateway and management layer in front of web service APIs.
- [APIPark](https://github.com/APIParkLab/APIPark) - An open-source AI gateway and API developer portal for managing LLM and REST APIs in one place.
   - [Kafdrop](https://github.com/obsidiandynamics/kafdrop) - A lightweight web UI for viewing Apache Kafka topics and browsing consumer groups.
   - [EvoMaster](https://github.com/WebFuzzing/EvoMaster) - A fuzzing tool that automatically generates executable test cases for REST, GraphQL, and RPC APIs.
   - [Tavern](https://github.com/taverntesting/tavern) - A pytest plugin and command-line tool for testing REST, MQTT, and gRPC APIs with YAML-based syntax.
- [Mustang](https://github.com/ZUGFeRD/mustangproject) - Java library, validator, and command-line tool for creating and reading Factur-X, ZUGFeRD, and XRechnung electronic invoices.
- [stupidedi](https://github.com/kputnam/stupidedi) - Ruby library for parsing, generating, and validating ASC X12 EDI documents.
- [ProcessMaker](https://github.com/ProcessMaker/processmaker) - Open-source workflow and BPM suite with process design, form building, routing rules, and a REST API.
- [pgstream](https://github.com/xataio/pgstream) - PostgreSQL CDC tool and library that replicates both data and schema changes to PostgreSQL, Kafka, search engines, and webhooks.
- [SymmetricDS](https://github.com/JumpMind/symmetric-ds) - Database-agnostic replication software for bi-directional, multi-site synchronization with conflict resolution over intermittent networks.
- [Open Integration Engine](https://github.com/OpenIntegrationEngine/engine) - Community-driven, open-source fork of Mirth Connect for routing and transforming healthcare messages such as HL7, FHIR, and DICOM.
- [SlimMessageBus](https://github.com/zarusz/SlimMessageBus) - Lightweight .NET message bus supporting pub/sub and request-response over brokers such as Kafka, RabbitMQ, and Azure Event Hubs.
- [SmallRye Reactive Messaging](https://github.com/smallrye/smallrye-reactive-messaging) - Implementation of MicroProfile Reactive Messaging that connects CDI-based Java applications to Kafka, AMQP 1.0, MQTT, and Apache Camel.
- [Cenit](https://github.com/cenit-io/cenit) - Open-source iPaaS for connecting APIs, orchestrating data flows, and transforming formats such as JSON, XML, EDIFACT, and X12.
- [AtroCore](https://github.com/atrocore/atrocore) - Open-source data platform for master data and product data management with a configurable data model, REST API, and import and export feeds.
- [Tansu](https://github.com/tansu-io/tansu) - Stateless, Kafka-compatible broker written in Rust with pluggable storage on S3, PostgreSQL, or SQLite.
- [Aeron](https://github.com/aeron-io/aeron) - Broker-less transport for reliable, low-latency messaging over UDP unicast, UDP multicast, and shared memory.
- [Apache BifroMQ](https://github.com/apache/bifromq) - Distributed MQTT broker with native multi-tenancy, designed for large-scale shared IoT messaging platforms.
- [Apache Storm](https://github.com/apache/storm) - Distributed real-time computation system that processes unbounded streams through topologies of spouts and bolts.
- [LF Edge eKuiper](https://github.com/lf-edge/ekuiper) - Lightweight stream processing engine that runs SQL rules on resource-constrained IoT edge devices.
- [webhook](https://github.com/adnanh/webhook) - A lightweight server that receives incoming webhooks and runs configured shell commands when rules match.
- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) - Open-source platform for building and deploying durable background workflows in TypeScript.
- [Workflow Core](https://github.com/danielgerlag/workflow-core) - Lightweight, embeddable .NET workflow engine for long-running, stateful processes.
- [Azure Durable Functions](https://github.com/Azure/azure-functions-durable-extension) - Extension of Azure Functions for writing stateful, fault-tolerant orchestrations as code in a serverless environment.
```

## Часть 2. Коммерческие продукты и сервисы

**Начать стоит с Amazon EventBridge, AWS Glue, Azure Data Factory, Semarchy xDM и IBM Sterling B2B Integrator.** Факты этой части слабее: почти все взяты из поиска. Перед добавлением откройте страницу продукта и проверьте ссылку, описание и признание аналитиков. Места в отчётах аналитиков в основном известны из заявлений самих компаний.

Все записи таблицы коммерческие. Источники в столбце «Подтверждение» взяты из поиска, если не указано иное. Номера версий и даты релизов для большинства продуктов не проверены.

| Категория | Кандидат | Ближайшая запись | Что добавляет | Подтверждение и вопросы | Уверенность |
|---|---|---|---|---|---|
| AI Gateway | [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) | Kong AI Gateway | Полностью управляемый шлюз | [Журнал изменений до 2026-11-03](https://developers.cloudflare.com/ai-gateway/changelog/). Признание Gartner известно только [из блога конкурента](https://www.truefoundry.com/blog/9-takeaways-from-gartner-r-2026-hype-cycle-tm-for-ai-governance-technologies) | Средняя или высокая |
| API Documentation | [Mintlify](https://mintlify.com/) | ReadMe, Bump.sh | Документация с проверкой запросов из OpenAPI и AsyncAPI | Признание аналитиков не найдено. Довод: известность, [более 20 000 клиентов по заявлению компании](https://www.mintlify.com/use-cases/api-reference) | Высокая |
| API Management | [SAP API Management](https://www.sap.com/products/technology-platform/integration-suite/api-management.html) | IBM API Connect | Управление API в экосистеме SAP | SAP есть в [отчёте Gartner от 2026-09-28](https://www.gartner.com/en/documents/8428713). SAP Integration Suite уже есть в iPaaS, но Boomi также представлен двумя записями | Высокая по теме, средняя по ссылке |
| B2B Integration | [IBM Sterling B2B Integrator](https://www.ibm.com/products/b2b-integrator) | OpenAS2 и Smooks | Полный шлюз для обмена EDI с партнёрами | [Лидер IDC B2B Middleware 2024](https://www.ibm.com/fr-fr/new/announcements/ibm-recognized-as-a-leader-in-idc-marketscape-worldwide-b2b-middleware-vendor-assessment-2024). [Исправление 6.2.2.0_1, 2026-02-19](https://www.ibm.com/support/pages/node/6194265), источник приблизительный | Высокая |
| B2B Integration | [SEEBURGER BIS](https://www.seeburger.com/platform) | CData Arc | EDI, MFT, API и связь с ERP на одной платформе | [Нишевый игрок Gartner iPaaS 2026](https://www.seeburger.com/resources/press-release/2026-03-20-gartner-magic-quadrant). Подходит трём категориям, рекомендую одну запись здесь | Высокая |
| Business Process Management | [Bizagi](https://www.bizagi.com/) | Appian BPM Suite, Pega Platform | Моделирование в BPMN и выполнение процессов | [Strong Performer у Forrester, Q3 2025](https://www.bizagi.com/resources/newsroom/bizagi-named-a-strong-performer-in-2025-digital-process-automation-report-by-independent-research-firm) | Высокая по признанию, средняя по ссылке |
| Business Rules Engine | [InRule](https://inrule.com/) | Progress Corticon, IBM ODM | Правила без кода, коннекторы Salesforce и Dynamics | Есть в [отчёте Gartner от 2026-01-26](https://www.gartner.com/en/documents/7363830), место не найдено | Средняя или высокая |
| Change Data Capture | [Google Cloud Datastream](https://cloud.google.com/datastream) | AWS Database Migration Service | Аналогичный сервис Google Cloud | [Страница продукта](https://cloud.google.com/datastream) открывалась. [Заметки о выпусках 2026 года](https://docs.cloud.google.com/datastream/docs/release-notes) | Высокая |
| Data Integration | [AWS Glue](https://aws.amazon.com/glue/) | IBM DataStage, Informatica PowerCenter | Бессерверный ETL в AWS. Сейчас в списке есть только реестр схем Glue | AWS есть в [отчёте Gartner от 2026-11-02](https://www.gartner.com/en/documents/8583473) | Высокая |
| Data Integration | [Azure Data Factory](https://azure.microsoft.com/products/data-factory) | Microsoft SSIS | Облачный сервис Microsoft с запуском пакетов SSIS | Microsoft [советует новичкам начинать с Data Factory в Fabric](https://learn.microsoft.com/azure/data-factory/introduction). Даты закрытия не найдено | Высокая |
| Data Integration | [CData Sync](https://www.cdata.com/sync/) | Fivetran, Stitch | Репликация у себя и reverse ETL, то есть выгрузка из хранилища в приложения | [Challenger у Gartner 2026](https://www.cdata.com/company/press/cdata-challenger-2026-gartner-magic-quadrant-data-integration-tools/) | Средняя или высокая |
| Data Integration | [Matillion](https://www.matillion.com/) | Fivetran, Hevo | Визуальные преобразования в облачном хранилище | [Visionary у Gartner 2026](https://www.matillion.com/research-reports/gartner-magic-quadrant-report-2025). Названия продуктов меняются, поэтому ссылка ведёт на главную страницу | Средняя или высокая |
| Integration Platform as a Service | [Frends](https://frends.com/) | Boomi Enterprise Platform, Azure Logic Apps | Моделирование в BPMN на платформе .NET | [Нишевый игрок Gartner 2026](https://frends.com/press/gartner-frends-recognized-again-in-magic-quadrant-for-ipaas-for-execution-and-vision). Версия не проверена | Высокая по признанию, средняя по ссылке |
| Integration Platform as a Service | [Google Cloud Application Integration](https://cloud.google.com/application-integration) | Azure Logic Apps | Аналогичный сервис Google Cloud | Ссылка не проверена. [Google есть у Gartner 2026](https://www.gartner.com/en/documents/7591233), но не подтверждено, что оценивался именно этот продукт | Высокая по теме, средняя по ссылке |
| Managed File Transfer | [AWS Transfer Family](https://aws.amazon.com/aws-transfer-family/) | IBM webMethods MFT | Управляемый сервис облачного провайдера | [Документация обновлена 2026-10-14](https://docs.aws.amazon.com/transfer/latest/userguide/doc-history.html) | Высокая |
| Master Data Management | [Semarchy xDM](https://www.semarchy.com/xdm/) | Stibo MDM, TIBCO EBX | Четыре стиля MDM: от реестра до централизованного | [Лидер Gartner 2026](https://semarchy.com/press-releases/semarchy-named-a-leader-in-the-2026-gartner-magic-quadrant-for-master-data-management/) | Высокая |
| Master Data Management | [Profisee](https://profisee.com/profisee-master-data-management-platform/) | Reltio | MDM для экосистемы Microsoft | [Лидер Gartner 2026](https://profisee.com/press-release/profisee-named-a-leader-in-the-2026-gartner-magic-quadrant-for-master-data-management-solutions/) | Высокая |
| Master Data Management | [Ataccama ONE](https://www.ataccama.com/platform) | Informatica Multidomain MDM | MDM на основе движка качества данных | Есть в [отчёте Gartner от 2026-04-06](https://www.gartner.com/en/documents/7683461), место не проверено. [MDM 17.2, 2026-10-28](https://www.ataccama.com/news/ataccama-launches-headless-mdm-to-bring-trusted-golden-records-and-data-stewardship-work-into-agentic-workflows) | Средняя или высокая |
| Messaging as a Service | [Amazon EventBridge](https://aws.amazon.com/eventbridge/) | Amazon SNS | Маршрутизация событий по содержимому между AWS, SaaS и своими приложениями | [Обновление шин, сентябрь 2026](https://aws.amazon.com/about-aws/whats-new/2026/09/eventbridge-relaunches-custom-event-buses/). Проходит по известности | Высокая |
| Messaging as a Service | [Amazon Kinesis Data Streams](https://aws.amazon.com/kinesis/data-streams/) | Azure Event Hubs | Поток событий AWS, не основанный на Kafka | [Новая функция, август 2026](https://aws.amazon.com/about-aws/whats-new/2026/08/kinesis/data-delivery-s3-tables). Проходит по известности | Высокая |
| Messaging as a Service | [Azure Event Grid](https://azure.microsoft.com/en-us/products/event-grid/) | Amazon SNS, Google Cloud Pub/Sub | Первый управляемый сервис с MQTT в категории | [Документация Microsoft](https://learn.microsoft.com/azure/event-grid/overview). QoS 2 [не поддерживается](https://learn.microsoft.com/azure/event-grid/mqtt-overview) | Высокая |
| Messaging as a Service | [Aiven for Apache Kafka](https://aiven.io/kafka) | Confluent Cloud | Независимый поставщик Kafka в разных облаках | [Кластеры Inkless](https://aiven.io/blog/announcing-inkless-clusters-cloud-kafka-done-right). Признание Forrester или IDC не найдено | Средняя или высокая |
| Robotic Process Automation | [SAP Build Process Automation](https://www.sap.com/products/technology-platform/process-automation.html) | UiPath, Tungsten RPA | Процессы и роботы для SAP и других систем | [Challenger у Gartner 2025](https://www.sap.com/resources/gartner-magic-quadrant-robotic-process-automation), место 2026 года не найдено. Общая ссылка построена по региональным и не проверена | Средняя или высокая |

Строки идут в том же порядке, что и в таблице:

```markdown
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) - A managed gateway for AI traffic with dynamic routing, fallbacks, spend limits, and unified billing across model providers.
- [Mintlify](https://mintlify.com/) - Hosted documentation platform that builds API references with an interactive playground from OpenAPI and AsyncAPI definitions.
- [SAP API Management](https://www.sap.com/products/technology-platform/integration-suite/api-management.html) - API lifecycle management within SAP Integration Suite, with a developer hub, policy enforcement, and analytics.
- [IBM Sterling B2B Integrator](https://www.ibm.com/products/b2b-integrator) - Enterprise B2B gateway for exchanging EDI and other business documents with trading partners over protocols including AS2 and AS4.
- [SEEBURGER BIS](https://www.seeburger.com/platform) - Business integration suite that combines EDI and B2B integration, managed file transfer, API, and ERP connectivity in one platform.
- [Bizagi](https://www.bizagi.com/) - Low-code process automation platform that turns BPMN process models into running enterprise applications.
- [InRule](https://inrule.com/) - Decision automation platform for authoring, testing, and running business rules without code, with connectors for Salesforce and Microsoft Dynamics 365.
- [Google Cloud Datastream](https://cloud.google.com/datastream) - Serverless change data capture and replication service that streams changes from operational databases into BigQuery, Cloud Storage, and other Google Cloud destinations.
- [AWS Glue](https://aws.amazon.com/glue/) - Serverless data integration service for discovering, transforming, and loading data with batch and streaming ETL jobs and a central data catalog.
- [Azure Data Factory](https://azure.microsoft.com/products/data-factory) - Managed cloud service for building ETL, ELT, and hybrid data integration pipelines, with support for running SSIS packages.
- [CData Sync](https://www.cdata.com/sync/) - Data replication platform that runs ETL, ELT, reverse ETL, and CDC pipelines on-premises or in the cloud.
- [Matillion](https://www.matillion.com/) - Cloud data integration platform for building and orchestrating ELT pipelines on Snowflake, Databricks, BigQuery, and Redshift.
- [Frends](https://frends.com/) - .NET-based iPaaS for hybrid integration, API management, and process automation, with visual modelling in BPMN 2.0.
- [Google Cloud Application Integration](https://cloud.google.com/application-integration) - Google Cloud's iPaaS for connecting applications and data through a visual designer, triggers, and managed connectors.
- [AWS Transfer Family](https://aws.amazon.com/aws-transfer-family/) - Fully managed service for transferring files over SFTP, FTPS, FTP, and AS2 directly into and out of Amazon S3 and Amazon EFS.
- [Semarchy xDM](https://www.semarchy.com/xdm/) - Multi-domain MDM platform supporting registry, consolidation, coexistence, and centralized styles, with data quality and governance.
- [Profisee](https://profisee.com/profisee-master-data-management-platform/) - Multi-domain MDM platform with native Microsoft Fabric integration and no-code tools for data stewards.
- [Ataccama ONE](https://www.ataccama.com/platform) - Data management platform that combines multi-domain MDM with data quality, stewardship, and API access to golden records.
- [Amazon EventBridge](https://aws.amazon.com/eventbridge/) - Serverless event bus that routes events between AWS services, SaaS applications, and custom applications using rules.
- [Amazon Kinesis Data Streams](https://aws.amazon.com/kinesis/data-streams/) - Serverless streaming data service that ingests and stores high-volume event streams for real-time consumers.
- [Azure Event Grid](https://azure.microsoft.com/en-us/products/event-grid/) - Fully managed publish-subscribe service that distributes events over HTTP and MQTT with push and pull delivery.
- [Aiven for Apache Kafka](https://aiven.io/kafka) - Managed Apache Kafka service available across major clouds, with diskless topics and integrated open-source data tooling.
- [SAP Build Process Automation](https://www.sap.com/products/technology-platform/process-automation.html) - Low-code solution that combines workflow orchestration with attended and unattended RPA bots for SAP and non-SAP processes.
```

В B2B Integration сейчас нет коммерческих записей. Они рекомендованы, потому что описание категории не ограничивает её открытым кодом. Среди коммерческих продуктов API Management, Enterprise Service Bus, Managed File Transfer и iPaaS покрыты хорошо, проверка ESB не была полной. В категориях, которых нет в таблице, коммерческих рекомендаций первого уровня нет.

### Второй уровень: коммерческие продукты

Источники взяты из поиска. Уверенность средняя, у Axway выше, у ReadyAPI и Nintex ниже.

| Кандидат | Категория, ближайшая запись | Подтверждение | Что учесть |
|---|---|---|---|
| [Axway B2B Integration](https://www.axway.com/en/datasheet/axway-b2bi) | B2B Integration, CData Arc | [Лидер IDC 2024](https://www.axway.com/en/company/media/2024/press-release-idc-marketscape-names-axway-leader-idc-marketscape-worldwide) | Ссылка ведёт на описание в формате data sheet. После замены на страницу продукта запись можно рекомендовать |
| [ReadyAPI](https://smartbear.com/product/ready-api/) | API Testing (Testing tools and frameworks), SoapUI | [Новая функция, май 2026](https://www.helpnetsecurity.com/2026/05/18/smartbear-readyapi/) | Признание Gartner относится к SmartBear, а не к продукту |
| [Nintex](https://www.nintex.com/) | Business Process Management, Appian BPM Suite | [Есть у Gartner в 2025 году](https://www.gartner.com/en/documents/7072898) | Источники по-разному называют отчёт Forrester 2026 года |
| [Sapiens Decision](https://sapiens.com/) | Business Rules Engine, Progress Corticon | [Visionary у Gartner 2026](https://sapiens.com/newsroom/sapiens-named-a-visionary-in-2026-gartner-magic-quadrant-for-decision-intelligence-platforms/) | Ссылка на страницу продукта не проверена |
| MetaDefender Managed File Transfer | Managed File Transfer, GoAnywhere MFT | [Лидер IDC 2026-2027](https://www.opswat.com/blog/opswat-named-a-leader-in-inaugural-idc-marketscape-worldwide-managed-file-transfer-software-2026-2027-vendor-assessment) | Нет ссылки на страницу продукта, поэтому строка не подготовлена |
| [CluedIn](https://www.cluedin.com/) | Master Data Management, Reltio | [Visionary у Gartner 2026](https://www.cluedin.com/resources/articles/master-data-management-is-becoming-something-bigger) | Описание продукта подробно не проверялось |
| [Tamr](https://www.tamr.com/) | Master Data Management, Reltio | [Есть у Gartner в 2026 году](https://www.gartner.com/en/documents/7683461) | Место в отчёте не проверено |
| [StreamNative Cloud](https://streamnative.io/) | Messaging as a Service, Confluent Cloud | [Contender у Forrester, Q4 2025](https://streamnative.io/press-releases/streamnative-recognized-as-a-contender-in-streaming-data-platforms-q4-2025-analyst-evaluation) | Единственный управляемый Apache Pulsar, но признание слабее |
| [Zoho Flow](https://www.zoho.com/flow/) | Self-Service Integration, Zapier | [Страница продукта](https://www.zoho.com/flow/) | Признание аналитиков не найдено |

```markdown
- [Axway B2B Integration](https://www.axway.com/en/datasheet/axway-b2bi) - EDI and API-based B2B integration platform for partner onboarding, document mapping, and exchange over AS2, AS4, and OFTP.
   - [ReadyAPI](https://smartbear.com/product/ready-api/) - A commercial API testing platform from SmartBear for automated functional and performance testing.
- [Nintex](https://www.nintex.com/) - Process automation platform that combines workflows, forms, documents, and RPA for business teams.
- [Sapiens Decision](https://sapiens.com/) - No-code decision management platform for modeling, deploying, and monitoring business decision logic.
- [CluedIn](https://www.cluedin.com/) - Cloud MDM platform for integrating, cleaning, and governing master data across domains.
- [Tamr](https://www.tamr.com/) - AI-native MDM platform for entity resolution and golden record management.
- [StreamNative Cloud](https://streamnative.io/) - Managed Apache Pulsar and Kafka-compatible streaming service.
- [Zoho Flow](https://www.zoho.com/flow/) - No-code integration platform for connecting Zoho and third-party applications through automated workflows.
```

## Часть 3. Кандидаты, которые требуют вашего решения

### Лицензия source-available или смешанная

CONTRIBUTING.md не говорит, принимаются ли такие проекты. **Одно общее правило решит вопрос для восьми кандидатов.** Предлагаю принимать их, если описание прямо содержит слово «source-available». Первыми подойдут Materialize, EventCatalog и Zilla.

| Кандидат | Категория, ближайшая запись | Что добавляет | Звёзды, лицензия | Последний релиз или коммит | Уверенность |
|---|---|---|---|---|---|
| [Materialize](https://github.com/MaterializeInc/materialize) | Stream Processing, RisingWave | Самый известный прямой аналог RisingWave | 6.4k, BSL 1.1, через четыре года Apache-2.0 | [коммит 2026-12-28](https://github.com/MaterializeInc/materialize/commits/main.atom) | Высокая |
| [EventCatalog](https://github.com/event-catalog/eventcatalog) | API Documentation, Bump.sh | Каталог всей событийной архитектуры | 3.0k, BSL 1.1 с версии 5, более ранние версии MIT | [5.25.1, 2026-12-23](https://github.com/event-catalog/eventcatalog/releases.atom) | Высокая по теме, средняя в целом |
| [Zilla](https://github.com/aklivity/zilla) | API Gateway, Tyk и Gravitee | Доступ к Kafka через HTTP, gRPC и MQTT | 1.7k, Aklivity Community License, часть Apache-2.0 | [коммит 2026-12-25](https://github.com/aklivity/zilla/commits/develop) | Средняя или высокая |
| [Hook0](https://github.com/hook0/hook0) | Webhook Infrastructure, Svix и Convoy | Сервер webhooks для размещения у себя | 1.5k, SSPL v1 | [коммит 2026-12-27](https://github.com/hook0/hook0/commits/master) | Высокая |
| [Pimcore](https://github.com/pimcore/pimcore) | Master Data Management, Stibo MDM | MDM вместе с управлением данными о товарах | 3.9k, Pimcore Open Core License | [v2026.4.0, 2026-12-15](https://github.com/pimcore/pimcore/tags) | Средняя |
| [ingestr](https://github.com/bruin-data/ingestr) | Data Integration, Sling | Копирование данных одной командой | 4.1k, FSL 1.1, через два года Apache-2.0 | [v1.1.104, 2026-12-21](https://github.com/bruin-data/ingestr/tags) | Средняя |
| [Nango](https://github.com/NangoHQ/nango) | Integration Platform as a Service, прямого аналога нет | Интеграции кодом для своих продуктов | 13.6k, Elastic License 2.0 | [v0.72.10, 2026-12-14](https://github.com/NangoHQ/nango/releases) | Средняя или низкая |
| [Redpanda Console](https://github.com/redpanda-data/console) | API Testing (MQ clients), Offset Explorer | Веб-интерфейс для Kafka и Redpanda | 4.4k, лицензия не выяснена | [3.15.0, ноябрь 2026](https://github.com/redpanda-data/console/releases.atom) | Средняя |

- **EventCatalog:** бесплатное промышленное использование для организаций ограничено выручкой и финансированием [ниже 10 млн долларов](https://github.com/event-catalog/eventcatalog/blob/main/LICENSE).
- **Pimcore:** бесплатное промышленное использование разрешено при выручке группы [до 5 млн евро](https://github.com/pimcore/pimcore/blob/2026.x/LICENSE.md).
- **Nango:** описание iPaaS говорит о визуальном интерфейсе, а Nango ориентирован на код. Возраст проекта не проверен.
- **Redpanda Console:** в папке лицензий есть [файл с заголовком BSL](https://github.com/redpanda-data/console/tree/master/licenses). Сначала нужно выяснить лицензию, поэтому в строке её нет.

```markdown
- [Materialize](https://github.com/MaterializeInc/materialize) - Source-available streaming database that keeps SQL views incrementally up to date over live operational data.
- [EventCatalog](https://github.com/event-catalog/eventcatalog) - A source-available catalog for documenting domains, services, messages, and schemas in event-driven architectures, with AsyncAPI and OpenAPI generators.
- [Zilla](https://github.com/aklivity/zilla) - A source-available, multi-protocol gateway that exposes Kafka to clients over HTTP, SSE, WebSocket, gRPC, and MQTT.
- [Hook0](https://github.com/hook0/hook0) - A source-available, self-hostable webhook server that lets products offer webhooks to their own users.
- [Pimcore](https://github.com/pimcore/pimcore) - Source-available data management platform that combines MDM, product information management, and digital asset management.
- [ingestr](https://github.com/bruin-data/ingestr) - Source-available command-line tool that copies data between databases and SaaS sources with a single command, including incremental loading.
- [Nango](https://github.com/NangoHQ/nango) - Source-available, code-first platform for building product integrations, with managed authentication, data syncs, and webhooks for hundreds of APIs.
   - [Redpanda Console](https://github.com/redpanda-data/console) - A web UI for managing Kafka and Redpanda workloads.
```

### Необычное соотношение звёзд и предварительные выпуски

| Кандидат | Категория, ближайшая запись | Факты | Вопрос и рекомендация |
|---|---|---|---|
| [Pathway](https://github.com/pathwaycom/pathway) | Stream Processing | 61.8k звёзд, но 1.7k форков и 114 наблюдателей. BSL 1.1. [v0.35.0, 2026-12-17](https://github.com/pathwaycom/pathway/releases.atom) | Проверить историю звёзд. Обвинений в накрутке не найдено: это вопрос, а не вывод. Лицензия тоже source-available. Строка не подготовлена |
| [AstronRPA](https://github.com/iflytek/astron-rpa) | Robotic Process Automation, OpenRPA | 5.3k звёзд, но 23 наблюдателя. Apache-2.0. [v1.1.9, 2026-12-24](https://github.com/iflytek/astron-rpa/releases.atom). Уверенность средняя | Проверить историю звёзд. [Обращения реальных пользователей](https://github.com/iflytek/astron-rpa/issues) есть |
| [New API](https://github.com/QuantumNous/new-api) | AI Gateway, LiteLLM | 54.3k, AGPL-3.0. [v1.0.0-rc.53, 17 декабря, год не показан](https://github.com/QuantumNous/new-api/releases). [Уязвимости 2026 года (поиск)](https://osv.dev/vulnerability/CVE-2026-41432). Уверенность средняя или низкая | Последний выпуск предварительный, много функций связано с продажей квот |

Рекомендую отложить всех трёх до проверки.

```markdown
- [AstronRPA](https://github.com/iflytek/astron-rpa) - Open-source RPA suite from iFLYTEK with ready-made automation components for desktop and web applications.
- [New API](https://github.com/QuantumNous/new-api) - A self-hosted AI gateway that exposes OpenAI-, Claude-, and Gemini-compatible APIs with model routing, access control, and usage and cost accounting.
```

### Границы категории или место записи

| Кандидат | Категория, ближайшая запись | Факты | Вопрос и рекомендация |
|---|---|---|---|
| [MapStruct](https://github.com/mapstruct/mapstruct) | Data Mapping Solution, JOLT | 7.7k, Apache-2.0. [1.7.0, 2026-12-25](https://github.com/mapstruct/mapstruct/tags). Уверенность средняя | Преобразует объекты Java, а не документы. Принять, если категория допускает такие библиотеки |
| [Dapr](https://github.com/dapr/dapr) | Integration Frameworks | 26.3k, Apache-2.0. [v1.19.3, декабрь 2026](https://github.com/dapr/dapr/releases) | Среда для распределённых приложений, шире категории. Довод за: API для обмена сообщениями и привязок. Строка не подготовлена |
| [Emissary-ingress](https://github.com/emissary-ingress/emissary) | API Gateway, Ambassador Edge Stack | 4.5k, Apache-2.0. [Коммит 2026-12-23](https://github.com/emissary-ingress/emissary/commits/main). Уверенность средняя | Заменить ли им Ambassador Edge Stack. Риск: мало сопровождающих |
| [Webhook.site](https://github.com/fredsted/webhook.site) | API Testing или Webhook Infrastructure | 6.8k, MIT для версии на своей инфраструктуре. [Коммит 2026-12-25](https://github.com/fredsted/webhook.site/commits/master). Уверенность средняя | Это инструмент проверки, поэтому рекомендую API Testing. Возраст не проверен |
| [OpenRouter](https://openrouter.ai/) | AI Gateway, LiteLLM и Portkey AI Gateway | Коммерческий. [Stripe объявила о покупке 2026-08-19 (поиск)](https://stripe.com/newsroom/news/stripe-agrees-to-acquire-openrouter), точная дата закрытия не подтверждена. Уверенность средняя или высокая | Частично это площадка для продажи моделей. Рекомендую подождать |
| [ServiceNow Workflow](https://www.servicenow.com/products/workflow.html) | Business Process Management, ближайшая запись не определена | Коммерческий. [Лидер Gartner 2026 по заявлению компании (поиск)](https://www.servicenow.com/workflow/news/leader-gartner-boat-magic-quadrant.html). Уверенность средняя | В первую очередь это платформа ИТ-услуг |
| Solace Event Broker | Message Broker, IBM MQ | Коммерческий. [Лидер IDC 2024 (поиск)](https://www.aap.com.au/aapreleases/cision20240403ae76962). Уверенность средняя | Нужна ли отдельная запись для локальной версии, если облачная уже есть. Строка не подготовлена |

```markdown
- [MapStruct](https://github.com/mapstruct/mapstruct) - Java annotation processor that generates type-safe mappers between object models at compile time.
- [Emissary-ingress](https://github.com/emissary-ingress/emissary) - An open-source, Kubernetes-native API gateway built on Envoy Proxy, formerly known as Ambassador API Gateway.
   - [Webhook.site](https://github.com/fredsted/webhook.site) - A tool for inspecting and testing incoming webhooks and HTTP requests, available hosted or self-hosted.
- [OpenRouter](https://openrouter.ai/) - A hosted LLM gateway that gives access to more than 400 models from many providers through one API with routing and consolidated billing.
- [ServiceNow Workflow](https://www.servicenow.com/products/workflow.html) - Enterprise workflow platform for designing, automating, and orchestrating processes across departments and systems.
```

### Английская документация и порог звёзд

| Кандидат | Категория, ближайшая запись | Факты | Вопрос и рекомендация |
|---|---|---|---|
| [Canal](https://github.com/alibaba/canal) | Change Data Capture, Maxwell's daemon | 29.7k, Apache-2.0. [Коммит 2026-12-10](https://github.com/alibaba/canal/commits/master), последний релиз [2025-01-16](https://github.com/alibaba/canal/tags). Уверенность средняя | README в основном на китайском, английская [документация частичная](https://github.com/alibaba/canal/wiki/Introduction). Рекомендую принять, если этого достаточно |
| [StAEDI](https://github.com/xlate/staedi) | B2B Integration, Smooks | 157, Apache-2.0. [v1.28.1, 2026-12-23](https://github.com/xlate/staedi/releases.atom). Уверенность средняя | Ниже порога в 250 звёзд. Рекомендую исключение для нишевого инструмента: из найденных библиотек EDI она выпускается чаще всего |

```markdown
- [Canal](https://github.com/alibaba/canal) - MySQL binlog subscription and consumption platform from Alibaba that acts as a replica and delivers row changes to clients, databases, and Kafka.
- [StAEDI](https://github.com/xlate/staedi) - Streaming Java library for reading, writing, and validating X12, EDIFACT, and TRADACOMS documents.
```

### Коммерческие сервисы под вопросом

| Кандидат | Категория, ближайшая запись | Факты | Вопрос и рекомендация |
|---|---|---|---|
| [Google Cloud Dataflow](https://cloud.google.com/dataflow) | Stream Processing, Apache Beam | [Google лидер Forrester, Q4 2025 (поиск)](https://cloud.google.com/resources/content/forrester-wave-streaming-analytics-report). [Обновление, ноябрь 2026 (поиск)](https://docs.cloud.google.com/dataflow/docs/release-notes). Уверенность высокая | В категории сейчас нет коммерческих сервисов. Если они допустимы, добавить |
| [Amazon Managed Service for Apache Flink](https://aws.amazon.com/managed-service-apache-flink/) | Stream Processing, Apache Flink | [Flink 2.3 с 2026-07-20 (поиск)](https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-managed-service-flink-2-3/). Уверенность высокая | Тот же вопрос |
| [Buf Schema Registry](https://buf.build/product/bsr) | Schema Registry, Confluent Schema Registry | Признание аналитиков не найдено. [Совместимость с Confluent требует плана Enterprise (поиск)](https://buf.build/docs/bsr/csr). Уверенность средняя | Достаточно ли известности открытого Buf CLI. Рекомендую сначала добавить CLI |

```markdown
- [Google Cloud Dataflow](https://cloud.google.com/dataflow) - Fully managed service for running Apache Beam streaming and batch pipelines with automatic scaling.
- [Amazon Managed Service for Apache Flink](https://aws.amazon.com/managed-service-apache-flink/) - Fully managed AWS service for building and running Apache Flink applications without operating clusters.
- [Buf Schema Registry](https://buf.build/product/bsr) - Hosted registry for Protobuf modules with breaking-change checks and a Confluent-compatible API for Kafka clients.
```

## Основные отказы

| Причина | Проекты |
|---|---|
| Архив или закрытие | [TensorZero](https://github.com/tensorzero/tensorzero), [MetaMCP](https://github.com/metatool-ai/metamcp), [Optic](https://github.com/opticdev/optic), [Kogito](https://github.com/apache/incubator-kie-kogito-runtimes), [Mule Community Edition](https://github.com/mulesoft/mule) |
| Нет активности 12 месяцев | [One API](https://github.com/songquanpeng/one-api/commits/main), [Helicone AI Gateway](https://github.com/Helicone/ai-gateway/commits/main), [Provectus Kafka UI](https://github.com/provectus/kafka-ui/commits/master.atom), [Grule](https://github.com/hyperjumptech/grule-rule-engine/commits), [Pravega](https://github.com/pravega/pravega/commits/master.atom), [EDI.Net](https://github.com/indice-co/EDI.Net/commits.atom) |
| Мало звёзд | [CIB seven](https://github.com/cibseven/cibseven) (156), [Holodeck B2B](https://github.com/holodeck-b2b/Holodeck-B2B) (93), [Apache Synapse](https://github.com/apache/synapse) (86), [AsyncAPI Studio](https://github.com/asyncapi/studio) (214), [Saxon-HE](https://github.com/Saxonica/Saxon-HE) (179) |
| Проект ещё не готов | [RobustMQ](https://github.com/robustmq/robustmq): так сказано в README. [Supabase ETL](https://github.com/supabase/etl/blob/main/README.md): нет выпусков с номером версии |
| Не найдена документация на английском | [DataX](https://github.com/alibaba/DataX): 17.4k звёзд, эту задачу решает SeaTunnel |
| Повторяет запись списка или кандидата | [Swagger Codegen](https://github.com/swagger-api/swagger-codegen), [CATS](https://github.com/Endava/cats), [Smocker](https://github.com/smocker-dev/smocker), [LLM Gateway](https://github.com/theopenco/llmgateway), [NNG](https://github.com/nanomsg/nng), [Moquette](https://github.com/moquette-io/moquette), [Luigi](https://github.com/spotify/luigi), [Dagu](https://github.com/dagucloud/dagu) |
| Вне границ списка | [Sim](https://github.com/simstudioai/sim), [Skyvern](https://github.com/Skyvern-AI/skyvern), [Tracecat](https://github.com/TracecatHQ/tracecat), [Shuffle](https://github.com/Shuffle/Shuffle), [Rundeck](https://github.com/rundeck/rundeck), [Apache Fluss](https://github.com/apache/fluss), [Axon Framework](https://github.com/AxonFramework/AxonFramework) |
| Коммерческие продукты без найденного признания Forrester, IDC или Gartner | [Apidog](https://www.g2.com/products/apidog), [Conduktor](https://conduktor.io/llms.txt), [DecisionRules](https://www.decisionrules.io/en/articles/top-10-business-rule-engines/) (все по данным поиска) |

**EDI.Net стоит проверить повторно.** Последний коммит сделан 2025-12-01, то есть проект нарушает правило 12 месяцев примерно на четыре недели. Отказы «повторяет запись» и «вне границ» являются редакционным суждением, а не оценкой качества проектов.

## Проблемы в уже включённых записях

Полная проверка включённых записей не проводилась. Ниже только то, что найдено попутно.

### Требуют действия

| Запись | Что найдено | Предлагаемое действие |
|---|---|---|
| NxBRE | Последний коммит [2015-04-29](https://github.com/ddossot/NxBRE/commits) | Удалить. Замена: NRules или RulesEngine |
| Azkaban | Последний коммит [2023-08-29](https://github.com/azkaban/azkaban/commits) | Удалить. Замена: Apache DolphinScheduler |
| AtlasMap | Последний коммит [2025-06-16](https://github.com/atlasmap/atlasmap/commits/main), README уже называет Kaoto преемником | Удалить |
| TagUI | AI Singapore [прекратила поддержку](https://github.com/aisingapore/TagUI), сообщество продолжает помогать | Решить, оставлять ли запись |
| jBPM | Последний коммит [2025-12-17](https://github.com/kiegroup/jbpm/commits), чуть больше 12 месяцев назад | Проверить, не переехал ли проект |
| Automatisch | Последний коммит [2026-01-15](https://github.com/automatisch/automatisch/commits) | Проверить снова после середины января 2027 года |
| Envoy AI Gateway | Теперь называется Agent Router, репозиторий переехал в `theagentrouter/agent-router`, [старая ссылка перенаправляет](https://github.com/envoyproxy/ai-gateway) | Обновить имя и ссылку |
| Apache ActiveMQ Artemis | Стал отдельным проектом [Apache Artemis (поиск)](https://news.apache.org/foundation/entry/the-apache-software-foundation-announces-new-top-level-projects-3) | Указать имя `Apache Artemis` и ссылку [apache/artemis](https://github.com/apache/artemis) |
| Ambassador Edge Stack | Ambassador Labs [вошла в Gravitee (поиск)](https://www.gravitee.io/blog/ambassador-labs-gravitee-what-our-acquisition-means-for-you). Есть [политика окончания поддержки (поиск)](https://documentation.gravitee.io/edge-stack/end-of-life-policy), дата не найдена | Проверить ссылку вручную, рассмотреть Emissary-ingress |
| MassTransit | Версия 9 коммерческая, поддержка версии 8 [заканчивается после 2026 года (поиск)](https://masstransit.io/introduction/v9-announcement). При этом [README на GitHub](https://github.com/MassTransit/MassTransit) указывает Apache-2.0 | Добавить пояснение о лицензии |

В истории репозитория запись Artemis уже имела верное имя: его ввёл коммит `febe601` от 2026-01-12. Коммит `a3c100c` от 2026-08-05 вернул старое имя и описал это как обновление переименованных проектов. Судя по объявлению Apache, замена была сделана в обратную сторону.

### Достаточно знать

- **Portkey** куплен Palo Alto Networks, сделка [закрыта 2026-05-29 (поиск)](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents). Репозиторий не в архиве.
- **Fern:** в январе 2026 года [Postman объявила о покупке этой компании (поиск)](https://blog.postman.com/postman-acquires-fern/). Описание остаётся верным.
- **Confluent** куплен IBM, сделка [закрыта 2026-03-17 (поиск)](https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents). Это касается записей Confluent и ksqlDB. Коммиты в ksqlDB [продолжаются](https://github.com/confluentinc/ksql/commits/master.atom).
- **Solace** переименовала PubSub+ в [Solace Platform (поиск)](https://solace.com/blog/introducing-solace-platform/). Точное новое имя облачного сервиса не проверено.
- **Bytewax** [поддерживает сообщество](https://github.com/bytewax/bytewax) после закрытия компании в 2025 году. Проект активен, запись можно оставить.
- **MDM-записи Oracle, SAS и Teradata:** этих компаний нет в кратком описании [отчёта Gartner 2026 (поиск)](https://www.gartner.com/en/documents/7683461). Это не доказывает, что продукты закрыты.

## Ограничения исследования

- **Коммерческие факты слабее фактов об открытых проектах.** Они часто взяты только из поиска. Большинство страниц производителей были недоступны.
- **Места в отчётах аналитиков в основном известны из заявлений самих компаний.** Полные отчёты Gartner, Forrester и IDC не читались. Признание компании не всегда означает признание конкретного продукта.
- **История звёзд не проверялась ни у одного проекта.** Искусственный рост исключить нельзя. Автоматическая проверка pull request в вашем репозитории смотрит этот показатель.
- **Даты создания часто являются только границами.** GitHub не показывает дату создания, поэтому использованы старые теги и коммиты. Возраст не подтверждён у Webhook.site, APIPark, Nango и ряда коммерческих продуктов.
- **Лицензии взяты со страниц репозиториев.** Юридическая проверка смешанных лицензий не проводилась.
- **История предложений проверена по названиям.** Состав продуктов в закрытом PR #10 от 2022 года с категорией eiPaaS не проверялся.

**Не оценивались**, хотя могут подойти:

- API и шлюзы: Unkey, ngrok, HAProxy, Istio, GitBook, Tricentis Tosca, Katalon, Testcontainers.
- Данные: Ab Initio, продукты SAP для интеграции данных, Hightouch, Skyvia, Keboola, Denodo, K2view.
- B2B и ESB: TrueCommerce, SPS Commerce, Stedi, Orderful, Fiorano, Neuron ESB, InterSystems.
- Сообщения: Tencent CKafka, Synadia Cloud, HiveMQ Cloud, EMQX Cloud, Ably, Redis Streams.
- Процессы: Creatio, Newgen, Decisions, Pabbly Connect, Albato, Latenode.

## Следующие шаги

CONTRIBUTING.md требует **отдельный pull request для каждого предложения**. Рекомендую такой порядок:

1. Исправить имена Envoy AI Gateway и Apache Artemis. Новые кандидаты для этого не нужны.
2. Открывать pull requests для открытых проектов по порядку из первой таблицы.
3. Принять общее правило для лицензий source-available и решить, допустимы ли коммерческие сервисы в Stream Processing.
4. Перед каждым коммерческим предложением открыть страницу продукта и подтвердить факты из части 2.
5. Рассмотреть удаление NxBRE и Azkaban вместе с их заменами, но отдельными pull requests.

Категории списка отсортированы по алфавиту в [PR #118](https://github.com/stn1slv/awesome-integration/pull/118). Записи внутри категорий тоже в основном идут по алфавиту, поэтому новые строки стоит вставлять с учётом этого порядка.
