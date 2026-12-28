# API Design, API Documentation, API Testing: candidate projects

Research date: 2026-12-28. Star counts are the rounded values shown on public GitHub pages that day. Every name under "recommended" was searched in the whole README.md and in repo_history.md: none is listed, and none was proposed, rejected or removed earlier.

How to read the dates: GitHub release pages show day and month without the year (Vegeta's "31 Oct" is 2025, not 2026). "Last release" dates below therefore come from Atom feeds with full timestamps, asset timestamps, or dated tag pages. "First seen" is the oldest dated evidence found, normally the commit behind an early release tag. It is not the repository creation date, which public pages do not show.

## Which candidates are recommended for API Design?

### Takeaway
The section covers OpenAPI well but has nothing for Protobuf/gRPC, GraphQL or AsyncAPI. Buf CLI and AsyncAPI Generator are the clear additions. GraphQL Inspector, GraphQL Code Generator and NSwag are good second picks.

### Cited Findings

**1. Buf CLI - confidence: high**
- Open source, Apache-2.0, 11.6k stars, no archive or deprecation notice — [GitHub](https://github.com/bufbuild/buf)
- Last release v1.76.0, 2026-12-03 — [Releases](https://github.com/bufbuild/buf/releases)
- First seen: v0.1.0 points to a commit of 2019-10-18 — [Commit feed](https://github.com/bufbuild/buf/commits/v0.1.0.atom)
- `buf lint` (40+ rules), `buf breaking` (source, JSON and wire incompatibilities) and `buf generate` — [GitHub](https://github.com/bufbuild/buf)
- Closest listed entries: Spectral, oasdiff and OpenAPI Generator, but for Protobuf/gRPC.
- Draft: `- [Buf CLI](https://github.com/bufbuild/buf) - Lint Protobuf schemas, detect breaking changes, and generate code for gRPC APIs with a single command-line tool.`

**2. AsyncAPI Generator - confidence: high**
- Open source, Apache-2.0, 1.1k stars. The repository has no archive notice; the README says some separate templates are archived and marks "baked-in templates" as experimental — [GitHub](https://github.com/asyncapi/generator)
- Last release @asyncapi/generator@3.5.6, 2026-12-15 — [Release feed](https://github.com/asyncapi/generator/releases.atom)
- First seen: 0.6.1 points to a commit of 2019-02-08 — [Commit feed](https://github.com/asyncapi/generator/commits/0.6.1.atom)
- Generates Markdown docs, HTML docs, Node.js code and more from AsyncAPI documents — [GitHub](https://github.com/asyncapi/generator)
- Closest listed entry: OpenAPI Generator, but for event-driven APIs.
- Draft: `- [AsyncAPI Generator](https://github.com/asyncapi/generator) - Generate documentation, code, and other artifacts for event-driven APIs from AsyncAPI documents using templates.`

**3. GraphQL Inspector - confidence: medium-high**
- Open source, MIT, 1.8k stars, no archive notice — [GitHub](https://github.com/graphql-hive/graphql-inspector)
- Last release 2026-12-15 — [Releases](https://github.com/graphql-hive/graphql-inspector/releases)
- First seen: v0.6.0-alpha.2 points to a commit of 2018-11-23 — [Commit feed](https://github.com/graphql-hive/graphql-inspector/commits/v0.6.0-alpha.2.atom)
- Validates schemas and operations, finds breaking changes and similar types, reports schema coverage — [GitHub](https://github.com/graphql-hive/graphql-inspector)
- Closest listed entries: oasdiff and OpenAPI Diff, but for GraphQL.
- Draft: `- [GraphQL Inspector](https://github.com/graphql-hive/graphql-inspector) - Compare GraphQL schemas, detect breaking changes, and validate operations against a schema.`

**4. GraphQL Code Generator - confidence: medium-high**
- Open source, MIT, 11.3k stars, no archive notice — [GitHub](https://github.com/dotansimha/graphql-code-generator)
- Last release 2026-12-15 — [Releases](https://github.com/dotansimha/graphql-code-generator/releases)
- First seen: licence copyright year 2016 — [LICENSE](https://github.com/dotansimha/graphql-code-generator/blob/master/LICENSE)
- Generates code from a GraphQL schema and operations, with custom plugins — [GitHub](https://github.com/dotansimha/graphql-code-generator)
- Closest listed entries: OpenAPI Generator and Kiota, but for GraphQL.
- Draft: `- [GraphQL Code Generator](https://github.com/dotansimha/graphql-code-generator) - Generate typed code from GraphQL schemas and operations with a plugin-based command-line tool.`

**5. NSwag - confidence: medium**
- Open source, MIT, 7.4k stars, no archive notice — [GitHub](https://github.com/RicoSuter/NSwag)
- Last release v14.8.0, 2026-11-11; v14.5.0 is dated 2025-08-02, which proves age over 6 months — [Release feed](https://github.com/RicoSuter/NSwag/releases.atom)
- Swagger/OpenAPI toolchain for .NET, ASP.NET Core and TypeScript — [GitHub](https://github.com/RicoSuter/NSwag)
- Closest listed entry: Kiota. NSwag adds the .NET toolchain side, but it is tied to one ecosystem.
- Draft: `- [NSwag](https://github.com/RicoSuter/NSwag) - An OpenAPI toolchain for .NET, ASP.NET Core, and TypeScript that generates specifications and API clients.`

### Inferences
- The three gaps (Protobuf, GraphQL, AsyncAPI) are the strongest argument, because the README already treats these as first-class formats (AsyncAPI, GraphQL and TypeSpec are under API Specification; gRPC UI, grpcurl, ghz and SpectaQL are listed as tools).
- If only two are added, take Buf CLI and AsyncAPI Generator.
- Smithy fits "API Specification" next to TypeSpec better than API Design. That section is outside this assignment, but it is a strong lead: 2.4k stars, Apache-2.0 — [GitHub](https://github.com/smithy-lang/smithy); last release CLI v1.75.1, 2026-11-25 — [Releases](https://github.com/smithy-lang/smithy/releases)

### Gaps
- First release dates of NSwag and GraphQL Code Generator: not verified (only the bounds above).

## Which candidates are recommended for API Documentation?

### Takeaway
Mintlify (commercial) and EventCatalog (event-driven architectures) are the two real gaps. GraphiQL and Docusaurus OpenAPI Docs are reasonable optional additions. EventCatalog is no longer open source at its core since version 5, so the entry must not call it open source.

### Cited Findings

**1. Mintlify - confidence: high (well known), commercial**
- $45M Series B led by Andreessen Horowitz and Salesforce Ventures, April 2026 (search summary of the vendor post, page not opened) — [Mintlify](https://mintlify.com/blog/series-b)
- Vendor says 20,000+ customers, with stories for Anthropic, Coinbase, HubSpot and AT&T (search summary) — [Mintlify](https://www.mintlify.com/use-cases/api-reference)
- Generates pages with an interactive playground from OpenAPI 3.x and AsyncAPI 3.0 (search summary) — [Mintlify docs](https://mintlify.com/docs/api-playground/overview)
- TechCrunch covered the company in September 2024, which proves age — [TechCrunch](https://techcrunch.com/2024/09/05/mintlify-is-building-a-next-gen-platform-for-writing-software-docs)
- Forrester, IDC or Gartner recognition: none found. The case rests on "widely known".
- Closest listed entries: ReadMe and Bump.sh.
- Draft: `- [Mintlify](https://mintlify.com/) - Hosted documentation platform that builds API references with an interactive playground from OpenAPI and AsyncAPI definitions.`

**2. EventCatalog - confidence: high on fit, medium overall because of the licence**
- 3.0k stars, no archive notice. Version 5.0.0 and later: Business Source License 1.1. Up to 4.x and the SDK, CLI and connectors: MIT — [GitHub](https://github.com/event-catalog/eventcatalog)
- Free production use is limited to groups such as individuals, public open source projects and organisations whose revenue and total funding are each below USD 10 million; other production use needs a commercial licence. Each series becomes MIT after four years — [LICENSE](https://github.com/event-catalog/eventcatalog/blob/main/LICENSE)
- Last release @eventcatalog/core@5.25.1, 2026-12-23 — [Release feed](https://github.com/event-catalog/eventcatalog/releases.atom)
- First seen: the vendor blog has a December 2024 update — [EventCatalog blog](https://eventcatalog.dev/blog/eventcatalog-december-2024)
- Documents domains, services, messages, schemas and flows; generators for AsyncAPI, OpenAPI, Kafka, Confluent and AWS EventBridge — [GitHub](https://github.com/event-catalog/eventcatalog/tree/main)
- Closest listed entry: Bump.sh. No listed entry documents an event-driven landscape as a whole.
- Draft: `- [EventCatalog](https://github.com/event-catalog/eventcatalog) - A source-available catalog for documenting domains, services, messages, and schemas in event-driven architectures, with AsyncAPI and OpenAPI generators.`

**3. GraphiQL - confidence: medium-high**
- Open source, MIT, 17.0k stars, no archive notice — [GitHub](https://github.com/graphql/graphiql)
- Last release graphiql@6.1.2, 2026-12-22 — [Release feed](https://github.com/graphql/graphiql/releases.atom)
- First seen: v0.1.0, 2015-08-24 — [Commit feed](https://github.com/graphql/graphiql/commits/v0.1.0.atom)
- Closest listed entry: Swagger UI, for GraphQL. It could also go under API clients. SpectaQL covers only static GraphQL docs.
- Draft: `- [GraphiQL](https://github.com/graphql/graphiql) - An in-browser IDE for exploring GraphQL schemas and running queries interactively.`

**4. Docusaurus OpenAPI Docs - confidence: medium**
- Open source, MIT, 1.1k stars, by Palo Alto Networks, no archive notice — [GitHub](https://github.com/PaloAltoNetworks/docusaurus-openapi-docs)
- Last release v5.3.0, 2026-12-11; v5.1.0 is dated 2026-06-24 — [Release feed](https://github.com/PaloAltoNetworks/docusaurus-openapi-docs/releases.atom)
- Closest listed entries: Zudoku and Redoc. It adds API reference generation inside an existing Docusaurus site.
- Draft: `- [Docusaurus OpenAPI Docs](https://github.com/PaloAltoNetworks/docusaurus-openapi-docs) - A plugin that generates interactive API reference pages from OpenAPI definitions inside Docusaurus sites.`

### Inferences
- protoc-gen-doc would fill the Protobuf documentation gap, but it is weak on maintenance: 2.8k stars, MIT — [GitHub](https://github.com/pseudomuto/protoc-gen-doc); last release v1.5.1 on 2022-02-18 — [Release feed](https://github.com/pseudomuto/protoc-gen-doc/releases.atom); commits in July 2026 after a gap since February 2025 — [Commit feed](https://github.com/pseudomuto/protoc-gen-doc/commits/master.atom). It passes the written rule (commits in 12 months). Suggest watching it, not adding it now.

### Gaps
- Mintlify facts come from search result summaries. The vendor pages were not opened.
- EventCatalog first release date: not verified.

## Which candidates are recommended for API Testing?

### Takeaway
The weakest subsection is "MQ clients": it has no modern Kafka web UI and only one MQTT client. Best additions: Kafbat UI, AKHQ and MQTTX there, Locust and Citrus under testing frameworks, mountebank under mocking, and Altair under API clients. No contract testing addition is recommended.

### Cited Findings

#### MQ clients

**1. Kafbat UI - confidence: high**
- Open source, Apache-2.0, 2.9k stars, no archive notice — [GitHub](https://github.com/kafbat/kafka-ui)
- Last release 1.5.1, 2026-11-20 — [Release feed](https://github.com/kafbat/kafka-ui/releases.atom)
- First seen: v1.0.0 points to a commit of 2024-03-20 — [Commit feed](https://github.com/kafbat/kafka-ui/commits/v1.0.0.atom)
- The older provectus/kafka-ui has more stars (12.3k) — [GitHub](https://github.com/provectus/kafka-ui) — but its last commit is of 2024-04-08 — [Commit feed](https://github.com/provectus/kafka-ui/commits/master.atom)
- Kafbat 1.0.0 release notes link to provectus pull requests — [Releases](https://github.com/kafbat/kafka-ui/releases)
- Closest listed entry: Offset Explorer (closed-source desktop GUI).
- Draft: `- [Kafbat UI](https://github.com/kafbat/kafka-ui) - An open-source web UI for managing and monitoring Apache Kafka clusters, continuing the original Provectus Kafka UI.`

**2. AKHQ - confidence: high**
- Open source, Apache-2.0, 3.9k stars, no archive notice. Manages topics, topic data, consumer groups, schema registry and Kafka Connect — [GitHub](https://github.com/tchiotludo/akhq)
- Last release 0.29.2, 2026-12-01 — [Release feed](https://github.com/tchiotludo/akhq/releases.atom)
- First seen: 0.1.0 points to a commit of 2018-11-11 — [Commit feed](https://github.com/tchiotludo/akhq/commits/0.1.0.atom)
- Draft: `- [AKHQ](https://github.com/tchiotludo/akhq) - A web GUI for Apache Kafka to browse topics and data and manage consumer groups, Schema Registry, and Kafka Connect.`

**3. MQTTX - confidence: high**
- Open source, Apache-2.0, 5.1k stars, no archive notice. Desktop, CLI and web clients, MQTT 5.0, scripting, benchmarking — [GitHub](https://github.com/emqx/MQTTX)
- Last release v1.14.1, 2026-12-23 — [Releases](https://github.com/emqx/MQTTX/releases)
- First seen: v1.0.0 points to a commit of 2019-11-11 — [Commit feed](https://github.com/emqx/MQTTX/commits/v1.0.0.atom)
- Closest listed entry: MQTT Explorer, which is described as a topic visualisation tool. MQTTX adds CLI and web versions and benchmarking.
- Draft: `- [MQTTX](https://github.com/emqx/MQTTX) - An MQTT 5.0 client toolbox with desktop, command-line, and web versions, including scripting and benchmarking.`

**Reserve: Kafdrop - medium**
- Apache-2.0, 6.2k stars — [GitHub](https://github.com/obsidiandynamics/kafdrop); last release 4.3.1, 2026-10-29, and 4.2.0 is dated 2025-07-31 — [Release feed](https://github.com/obsidiandynamics/kafdrop/releases.atom)
- It views topics and consumer groups, so it does less than AKHQ. Recent commits seen are dependency bumps — [Commit feed](https://github.com/obsidiandynamics/kafdrop/commits/master.atom)
- Draft: `- [Kafdrop](https://github.com/obsidiandynamics/kafdrop) - A lightweight web UI for viewing Apache Kafka topics and browsing consumer groups.`

**Reserve: Redpanda Console - medium**
- 4.4k stars, UI for Kafka and Redpanda workloads — [GitHub](https://github.com/redpanda-data/console); last release 3.15.0, 2026-11 — [Release feed](https://github.com/redpanda-data/console/releases.atom); v1.0.0 commit 2020-06-24 — [Commit feed](https://github.com/redpanda-data/console/commits/v1.0.0.atom)
- The licences folder holds a `bsl_header.txt`, so do not call it open source without checking — [Licences](https://github.com/redpanda-data/console/tree/master/licenses)
- Draft: `- [Redpanda Console](https://github.com/redpanda-data/console) - A developer-friendly web UI for managing Kafka and Redpanda workloads.`

#### Testing tools and frameworks

**4. Locust - confidence: high**
- Open source, MIT, 28.4k stars, no archive notice. Load tests in plain Python — [GitHub](https://github.com/locustio/locust)
- Last release 2.48.0, 2026-12-02 — [Release feed](https://github.com/locustio/locust/releases.atom)
- Closest listed entries: Grafana k6 and Gatling. It is the most visible missing name in this group; no listed load testing entry is described as scripted in Python.
- Draft: `- [Locust](https://github.com/locustio/locust) - A scalable load testing tool that defines user behaviour in plain Python code.`

**5. Citrus - confidence: high on relevance, medium on popularity**
- Open source, Apache-2.0, 489 stars, no archive notice. "Framework for automated integration tests with focus on message-based applications"; covers HTTP REST, Kafka, JMS, FTP, TCP/IP and SOAP, and integrates with Apache Camel, Spring and Quarkus — [GitHub](https://github.com/citrusframework/citrus)
- Copyright line starts in 2006 — [GitHub](https://github.com/citrusframework/citrus)
- Last release v5.2.1, tagged 2026-11-28 — [Tags](https://github.com/citrusframework/citrus/tags)
- Closest listed entry: Karate. None of the framework descriptions in this subsection mentions messaging flows, so this is the best thematic match for an integration list.
- Draft: `- [Citrus](https://github.com/citrusframework/citrus) - A framework for automated integration tests of message-based applications over HTTP, SOAP, Kafka, JMS, and other transports.`

**6. EvoMaster - confidence: medium**
- Open source, LGPL-3.0, 819 stars, no archive notice. Generates tests for REST, GraphQL and RPC APIs; black-box for any language, white-box for JVM; names Meituan and Volkswagen as users — [GitHub](https://github.com/WebFuzzing/EvoMaster)
- Last release 6.3.0, 2026-12-06 — [Release feed](https://github.com/WebFuzzing/EvoMaster/releases.atom)
- First seen: v0.0.2, 2017-05-31 — [Commit feed](https://github.com/WebFuzzing/EvoMaster/commits/v0.0.2.atom)
- Closest listed entries: RESTler and Schemathesis. It adds white-box fuzzing and executable JUnit, Python or Jest tests as output.
- Draft: `- [EvoMaster](https://github.com/WebFuzzing/EvoMaster) - A fuzzing tool that automatically generates executable test cases for REST, GraphQL, and RPC APIs.`

**Reserve: Tavern - medium**
- MIT, 1.2k stars — [GitHub](https://github.com/taverntesting/tavern); 4.1.0 released 2026-12-27, first release 0.1.0 on 2017-11-08, tests REST, MQTT and gRPC — [PyPI](https://pypi.org/project/tavern/)
- It does the same job as the listed Pyresttest and also covers MQTT and gRPC.
- Draft: `- [Tavern](https://github.com/taverntesting/tavern) - A pytest plugin and command-line tool for testing REST, MQTT, and gRPC APIs with YAML-based syntax.`

**Reserve: ReadyAPI (SmartBear, commercial) - medium-low**
- SmartBear, the vendor, says it was named a Challenger in the first Gartner Magic Quadrant for AI-Augmented Software Testing Tools (2025) — [SmartBear](https://smartbear.com/blog/smartbear-named-a-challenger-in-the-first-ever-gartner-magic-quadrant-for-ai-augmented-software-testing-tools/)
- The search result for a Gartner abstract also lists SmartBear in the October 2026 Magic Quadrant for Agentic Software Quality Assurance Platforms; its position there was not found — [Gartner](https://www.gartner.com/en/documents/8471245)
- Active: AI test generation announced in May 2026 — [Help Net Security](https://www.helpnetsecurity.com/2026/05/18/smartbear-readyapi/)
- These facts come from search results. The pages were not opened. Recognition is for the vendor, not for ReadyAPI by name.
- Draft: `- [ReadyAPI](https://smartbear.com/product/ready-api/) - A commercial API testing platform from SmartBear for automated functional and performance testing.`

#### Mocking tools

**7. mountebank - confidence: medium-high**
- Open source, MIT, 2.1k stars, no archive notice. Supports http, https, tcp and smtp and lists ldap, grpc, websockets and others, some as community extensions — [GitHub](https://github.com/bbyars/mountebank)
- Last release v2.10.0, 2026-11-16; v2.8.0 is dated 2022-10-16 — [Release feed](https://github.com/bbyars/mountebank/releases.atom)
- README says the project is moving to a GitHub organisation and that pull requests may wait for CI/CD — [GitHub](https://github.com/bbyars/mountebank). Merges were visible up to 2026-12-08 — [Commit feed](https://github.com/bbyars/mountebank/commits/master.atom)
- The same project page also loads as mountebank-testing/mountebank — [GitHub](https://github.com/mountebank-testing/mountebank). Check the canonical link before adding.
- Closest listed entries: WireMock and Hoverfly. It adds non-HTTP protocols (TCP, SMTP), which is useful for legacy integration.
- Draft: `- [mountebank](https://github.com/bbyars/mountebank) - A service virtualization tool that provides test doubles over the wire for HTTP, HTTPS, TCP, SMTP, and other protocols.`

#### API clients

**8. Altair GraphQL Client - confidence: medium-high**
- Open source, MIT, 5.4k stars, no archive notice — [GitHub](https://github.com/altair-graphql/altair)
- Last release v8.5.15, 2026-12-15 — [Releases](https://github.com/altair-graphql/altair/releases)
- First seen: v1.2.1 points to a commit of 2017-05-29 — [Commit feed](https://github.com/altair-graphql/altair/commits/v1.2.1.atom)
- Closest listed entry: Insomnia. The section has 18 clients but none dedicated to GraphQL.
- Draft: `- [Altair GraphQL Client](https://github.com/altair-graphql/altair) - A feature-rich, cross-platform client for exploring and testing GraphQL APIs.`

### Inferences
- Kafbat UI "continuing" Provectus Kafka UI is inferred from the shared pull request links and the stopped Provectus commits. No page stated it outright; soften the draft wording if that matters.
- If strictness is needed, the order is: Kafbat UI, MQTTX, Locust, Citrus, AKHQ, mountebank, Altair, EvoMaster.
- Contract testing: Pact, Specmatic, Spring Cloud Contract, plus Dredd under API Design, cover the field. Nothing worth adding was found.

### Gaps
- First release date of Locust: not verified. PyPI shows versions from September 2024, which proves age over 6 months — [PyPI](https://pypi.org/project/locust/)
- Star history was not checked for any project, so artificial growth cannot be excluded. No candidate looked suspicious from age and commit counts alone.

## Which popular names were checked and rejected, and why?

### Takeaway
Most rejections are for stopped maintenance, being tied to one programming language, or doing the same job as a listed entry.

### Cited Findings

**Not maintained, archived, retired or shut down**
- Optic: archived 2026-01-12 — [GitHub](https://github.com/opticdev/optic)
- AutoRest: deprecated, retirement date 2026-07-01, successor TypeSpec — [GitHub](https://github.com/Azure/autorest)
- openapi-typescript (8.5k stars): "maintenance mode", no future updates — [GitHub](https://github.com/openapi-ts/openapi-typescript)
- Stainless: acquired by Anthropic in May 2026 — [TechCrunch](https://techcrunch.com/2026/05/18/anthropic-has-acquired-the-dev-tools-startup-used-by-openai-google-and-cloudflare/); platform reported to close on 2026-09-01 — [The Register](https://www.theregister.com/ai-ml/2026/05/20/anthropics-stainless-steal-tightens-grip-on-ai-dev-tooling/5243053) (both from search summaries)
- Evans (4.5k stars — [GitHub](https://github.com/ktr0731/evans)): last commit 2023-12-02 — [Commit feed](https://github.com/ktr0731/evans/commits/master.atom)
- Step CI (1.9k stars — [GitHub](https://github.com/stepci/stepci)): last commit 2024-08-03 — [Commit feed](https://github.com/stepci/stepci/commits/main.atom)
- Widdershins (1.6k stars — [GitHub](https://github.com/Mermade/widdershins)): last commit 2022-08-26 — [Commit feed](https://github.com/Mermade/widdershins/commits/main.atom)
- provectus/kafka-ui: last commit 2024-04-08 — [Commit feed](https://github.com/provectus/kafka-ui/commits/master.atom). Use Kafbat UI.

**Too small**
- gripmock (bavix): 78 stars — [GitHub](https://github.com/bavix/gripmock)
- AsyncAPI Studio: 214 stars — [GitHub](https://github.com/asyncapi/studio)
- AsyncAPI React: 249 stars, one short of the limit — [GitHub](https://github.com/asyncapi/asyncapi-react)
- Speakeasy openapi-generation: 40 stars, AGPL-3.0 — [GitHub](https://github.com/speakeasy-api/openapi-generation)

**Same job as a listed or recommended entry**
- Swagger Codegen: active (v3.0.86, 2026-11-23 — [Release feed](https://github.com/swagger-api/swagger-codegen/releases.atom)), 17.8k stars — [GitHub](https://github.com/swagger-api/swagger-codegen). Same class as the listed OpenAPI Generator.
- openapi-changes: active (v0.6.0, 2026-12-21 — [Release feed](https://github.com/pb33f/openapi-changes/releases.atom)), 366 stars — [GitHub](https://github.com/pb33f/openapi-changes). Two OpenAPI diff tools are already listed.
- AsyncAPI CLI: active (v6.3.1, 2026-11-16 — [Release feed](https://github.com/asyncapi/cli/releases.atom)), only 278 stars — [GitHub](https://github.com/asyncapi/cli). AsyncAPI Generator is the stronger entry.
- Modelina: 449 stars — [GitHub](https://github.com/asyncapi/modelina). Typed models only, and the 10 newest releases are all 6.0.0-next pre-releases — [Release feed](https://github.com/asyncapi/modelina/releases.atom)
- Speakeasy CLI: active (v1.814.8, 2026-12-22 — [Release feed](https://github.com/speakeasy-api/speakeasy/releases.atom)), 463 stars — [GitHub](https://github.com/speakeasy-api/speakeasy); Elastic License 2.0 — [LICENSE](https://github.com/speakeasy-api/speakeasy/blob/main/LICENSE). Close to the listed Fern. Best "watch" item, since Stainless is gone.
- CATS (Endava): active (16.0.1, 2026-12-19 — [Release feed](https://github.com/Endava/cats/releases.atom)), 1.4k stars — [GitHub](https://github.com/Endava/cats). RESTler and Schemathesis already cover OpenAPI fuzzing. A valid alternative to EvoMaster if simplicity matters more.
- Smocker: 1.3k stars — [GitHub](https://github.com/smocker-dev/smocker); 2026 releases are previews — [Release feed](https://github.com/smocker-dev/smocker/releases.atom). Nothing beyond WireMock or MockServer.
- Vegeta: 25.3k stars — [GitHub](https://github.com/tsenart/vegeta); last release 2025-10-31 — [Releases](https://github.com/tsenart/vegeta/releases) — and commits on 2026-11-18 — [Commit feed](https://github.com/tsenart/vegeta/commits/master.atom). Eligible, but a plain HTTP load generator.
- Fortio (3.7k stars — [GitHub](https://github.com/fortio/fortio)) and oha (10.8k — [GitHub](https://github.com/hatoo/oha)): same reason as Vegeta.
- Restish (1.4k stars — [GitHub](https://github.com/rest-sh/restish)) and httpYac (903 — [GitHub](https://github.com/AnWeber/httpyac)): five command-line HTTP clients are already listed.
- Newman (7.3k stars): its README now points to the Postman CLI — [GitHub](https://github.com/postmanlabs/newman)
- Portman (688 stars): converts OpenAPI to Postman collections and runs them through Newman — [GitHub](https://github.com/apideck-libraries/portman)
- Zerocode (about 1.0k stars): REST and Kafka tests in JSON or YAML — [GitHub](https://github.com/authorjapps/zerocode). Citrus is the stronger choice.
- kafkactl (1.1k stars — [GitHub](https://github.com/deviceinsight/kafkactl)): kcat already covers the command line.
- Magidoc (289 stars — [GitHub](https://github.com/magidoc-org/magidoc)): SpectaQL already covers static GraphQL docs.

**Tied to one language or general developer tooling**
- Orval (6.7k stars, TypeScript — [GitHub](https://github.com/orval-labs/orval)), oapi-codegen (8.7k, Go — [GitHub](https://github.com/oapi-codegen/oapi-codegen)), Hey API openapi-ts (5.7k, TypeScript — [GitHub](https://github.com/hey-api/openapi-ts)). Orval and oapi-codegen are healthy, so they are options if the list accepts single-language generators. Hey API has no release after 2026-06-22 — [Release feed](https://github.com/hey-api/openapi-ts/releases.atom)
- REST Client for VS Code (6.1k stars — [GitHub](https://github.com/Huachao/vscode-restclient)): editor extension; the newest commits are dependency bumps — [Commit feed](https://github.com/Huachao/vscode-restclient/commits/master.atom)
- Dev Proxy (861 stars — [GitHub](https://github.com/dotnet/dev-proxy)): simulates API failures for app developers.
- GraphQL Voyager (8.2k stars — [GitHub](https://github.com/graphql-kit/graphql-voyager)): schema visualiser only.

**Commercial, not enough recognition found**
- Apidog: no Forrester, IDC or Gartner mention in search, mainly user reviews — [G2](https://www.g2.com/products/apidog)
- Conduktor: no analyst recognition found in one search — [Vendor text](https://conduktor.io/llms.txt)
- Kreya: active (1.20.3, 2026-07-07 — [Release notes](https://kreya.app/docs/release-notes/)), but no recognition found; gRPC UI, grpcurl and Wombat already cover gRPC.
- Parasoft SOAtest/Virtualize: Parasoft was a Leader in the Forrester Wave: Continuous Automation Testing Platforms, Q4 2022 — [PR Newswire](https://prnewswire.com/news-releases/parasoft-named-a-leader-in-continuous-automation-testing-platforms-301703266.html). This meets the recognition rule, but no current SOAtest release was confirmed. Valid reserve for commercial service virtualisation.
- PactFlow: SmartBear documents it under PactFlow, API Hub and Swagger Contract Testing paths — [SmartBear docs](https://support.smartbear.com/swagger/contract-testing/docs/en/release-notes.html). The name is unstable, and Pact is already listed.

### Inferences
- "Same job" and "tied to one language" are editorial judgements for this list, not faults of the projects.

### Gaps
- openapi.tools, asyncapi.com and gartner.com were blocked by the session's network policy. The two tool directories could not be used for a completeness check, so a smaller niche tool may be missing.
- Not evaluated on primary pages: Tricentis Tosca, Katalon, GitBook, Theneo, Document360, Beeceptor, Traffic Parrot, WireMock Cloud, Testcontainers. They are open leads, not rejections.
- plumber (2.2k stars — [GitHub](https://github.com/streamdal/plumber)): last commit date not verified, so it was not assessed.

## Is there anything in the listed entries worth knowing?

### Takeaway
One ownership change affects a listed entry. No README edit is strictly required.

### Cited Findings
- Postman acquired Fern, announced in January 2026; the vendor says product, brand and roadmap stay the same (search summary) — [Postman blog](https://blog.postman.com/postman-acquires-fern/)

### Inferences
- The current Fern description stays accurate.

### Gaps
- The health of the listed entries was not audited. It was not part of this assignment.
