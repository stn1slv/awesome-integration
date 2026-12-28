# Candidates: Enterprise Service Bus, Integration Frameworks, iPaaS, Managed File Transfer, B2B Integration

All values seen on 2026-12-28. How facts were checked:
- GitHub facts (stars, licence, tags, releases, commit dates) come from the public github.com pages and Atom feeds.
- Commercial facts come from **search-engine summaries** of vendor or analyst pages. The first two vendor hosts tried (boomi.com, www.opswat.com) were blocked by the network policy, so no vendor page was opened. **Every commercial link needs a click before a pull request.**
- Analyst placements are mostly vendor announcements. The Gartner, IDC and Forrester reports themselves are paywalled and were not read.
- "Oldest tag seen" proves the 6-month age rule. It is not the repository creation date, which GitHub pages do not show (not verified for any candidate).
- Star history was not checked for artificial growth.
- No recommended candidate appears in README.md (whole file searched) or under its own name in repo_history.md, with one near match: PR #10 (2022, closed) proposed an "eiPaaS" category; its product list was not checked.

## Which analogues are missing: Integration Frameworks

### Takeaway
This is the strongest gap. The listed frameworks are for Java and .NET, plus the Ballerina language. Watermill (Go) and FastStream (Python) add languages; CAP and Brighter are direct MIT-licensed peers of MassTransit and Wolverine.

### Cited Findings
**1. Watermill** (high confidence). Closest to MassTransit and Spring Cloud Stream.
- 10.0k stars, MIT, not archived; Pub/Subs include Kafka, RabbitMQ, NATS; middlewares and CQRS support — [repo](https://github.com/ThreeDotsLabs/watermill)
- Last release v1.5.3, 2026-08-25 — [releases feed](https://github.com/ThreeDotsLabs/watermill/releases.atom)
- Tag v0.1.0 dated 2018-11-12 — [tags](https://github.com/ThreeDotsLabs/watermill/tags?after=v0.2.0)
- Adds: the first Go messaging framework in this category.
- Draft: `- [Watermill](https://github.com/ThreeDotsLabs/watermill) - Go library for building event-driven applications, with a common Pub/Sub interface over Kafka, RabbitMQ, NATS, and other brokers.`

**2. FastStream** (high). Closest to Spring Cloud Stream.
- 5.4k stars, Apache-2.0, not archived; Kafka, RabbitMQ, NATS, Redis, MQTT; generates AsyncAPI documentation — [repo](https://github.com/ag2ai/faststream)
- Last release v0.7.9, 2026-11-21 — [releases feed](https://github.com/ag2ai/faststream/releases.atom)
- Oldest tag 0.1.0, 2023-09-18 — [tags](https://github.com/ag2ai/faststream/tags?after=0.1.3)
- Caveat: still pre-1.0. Adds: the first Python entry in this category.
- Draft: `- [FastStream](https://github.com/ag2ai/faststream) - Asynchronous Python framework for event-driven services on Kafka, RabbitMQ, NATS, Redis, and MQTT, with automatic AsyncAPI documentation.`

**3. CAP** (high). Closest to MassTransit and Wolverine.
- 7.1k stars, MIT, not archived; event bus plus Outbox pattern, delayed messages, monitoring dashboard — [repo](https://github.com/dotnetcore/CAP)
- Last release 10.1.1, 2026-12-20 — [releases feed](https://github.com/dotnetcore/CAP/releases.atom)
- Tag v1.0.0, 2017-07-19 — [tags](https://github.com/dotnetcore/CAP/tags?after=v2.0.0)
- Adds: outbox-first design with a dashboard.
- Draft: `- [CAP](https://github.com/dotnetcore/CAP) - .NET library combining an event bus with the outbox pattern for reliable messaging and distributed transactions across microservices.`

**4. Brighter** (high). Closest to Wolverine.
- 2.5k stars, MIT, not archived — [repo](https://github.com/BrighterCommand/Brighter)
- Command dispatcher and processor; transports: RabbitMQ, AWS SQS/SNS, Azure Service Bus, Kafka, Redis Streams, PostgreSQL, MSSQL; outbox — [README](https://raw.githubusercontent.com/BrighterCommand/Brighter/master/README.md)
- Last release 10.8.2, 2026-11-23 — [releases feed](https://github.com/BrighterCommand/Brighter/releases.atom); tag 10.4.0, 2026-04-20, is the oldest one dated — [tags](https://github.com/BrighterCommand/Brighter/tags?after=v8.0.0)
- Draft: `- [Brighter](https://github.com/BrighterCommand/Brighter) - Command dispatcher and processor framework for .NET with outbox support and transports for RabbitMQ, Kafka, AWS SQS/SNS, and Azure Service Bus.`

**5. SlimMessageBus** (medium: a fifth .NET entry adds little).
- 659 stars, Apache-2.0, not archived; pub/sub and request-response over Kafka, RabbitMQ, Azure Event Hubs — [repo](https://github.com/zarusz/SlimMessageBus)
- Last stable release 3.6.0 and pre-release 3.7.0 (2026-11-24) — [releases](https://github.com/zarusz/SlimMessageBus/releases), [feed](https://github.com/zarusz/SlimMessageBus/releases.atom); tag 0.9.11, 2017-05-08 — [tags](https://github.com/zarusz/SlimMessageBus/tags?after=1.0.0)
- Draft: `- [SlimMessageBus](https://github.com/zarusz/SlimMessageBus) - Lightweight .NET message bus supporting pub/sub and request-response over brokers such as Kafka, RabbitMQ, and Azure Event Hubs.`

**6. SmallRye Reactive Messaging** (medium: just above the star limit). Closest to Spring Cloud Stream.
- 283 stars, Apache-2.0, not archived; implements MicroProfile Reactive Messaging; Kafka, MQTT, AMQP 1.0, Apache Camel — [repo](https://github.com/smallrye/smallrye-reactive-messaging)
- Release 5.0.0, 2026-11-13; 5.0.0-beta3 dated 2026-06-08 — [releases feed](https://github.com/smallrye/smallrye-reactive-messaging/releases.atom)
- Draft: `- [SmallRye Reactive Messaging](https://github.com/smallrye/smallrye-reactive-messaging) - Implementation of MicroProfile Reactive Messaging that connects CDI-based Java applications to Kafka, AMQP 1.0, MQTT, and Apache Camel.`

**Context for the existing MassTransit entry**
- v9 is a commercial product; v8 stays Apache-2.0 and official v8 maintenance ends after 2026 — [v9 announcement](https://masstransit.io/introduction/v9-announcement) (search summary). The GitHub README still says Apache 2.0 and does not mention this — [repo](https://github.com/MassTransit/MassTransit)

### Inferences
- The MassTransit licence change strengthens the case for CAP, Brighter and Rebus. The existing MassTransit description may deserve a licence note.
- If only two are added, choose Watermill and FastStream for language coverage.

### Gaps
- Creation dates and star history: not verified.

## Which analogues are missing: Enterprise Service Bus

### Takeaway
Two strong additions: Rebus, the direct peer of NServiceBus, and Zato, the only actively maintained open source Python ESB found.

### Cited Findings
**1. Rebus** (high). Closest to NServiceBus.
- 2.7k stars, MIT, not archived; "simple and lean service bus implementation for .NET" — [repo](https://github.com/rebus-org/Rebus)
- Free core; optional commercial add-on Rebus Pro — [README](https://raw.githubusercontent.com/rebus-org/Rebus/master/README.md)
- Last tag 8.11.0, 2026-11-26 — [tags](https://github.com/rebus-org/Rebus/tags); 2.0.0-a7 dated 2016-09-06 — [old tags](https://github.com/rebus-org/Rebus/tags?after=2.0.0)
- Adds: an MIT-licensed alternative to NServiceBus.
- Placement: ESB next to NServiceBus, or Integration Frameworks next to MassTransit.
- Draft: `- [Rebus](https://github.com/rebus-org/Rebus) - Simple and lean open-source service bus for .NET that handles asynchronous messaging between services through pluggable transports.`

**2. Zato** (high). Closest to WSO2 Integrator: MI and UltraESB.
- 1.0k stars, AGPL-3.0, not archived; "ESB, SOA, REST, APIs and Cloud Integrations in Python"; topics include esb and ipaas — [repo](https://github.com/zatosource/zato)
- Latest commit 2026-12-27 — [commits feed](https://github.com/zatosource/zato/commits.atom)
- Newest release line support/4.1, updated 2026-12-11; support/2.0 last updated 2018-01-20 — [branches](https://github.com/zatosource/zato/branches/all)
- No GitHub tags or releases — [tags](https://github.com/zatosource/zato/tags). Exact current version: not verified.
- Adds: Python as the integration language; no other Python ESB is listed.
- Draft: `- [Zato](https://github.com/zatosource/zato) - Open-source, Python-based ESB and integration platform for connecting and orchestrating APIs, business systems, and cloud services.`

**3. Open Integration Engine** (medium: healthcare niche, 258 stars). Closest to Frank!Framework.
- 258 stars, MPL-2.0, not archived; open source fork of the now closed-source Mirth Connect — [repo](https://github.com/OpenIntegrationEngine/engine)
- HL7, FHIR, DICOM; transformation between HL7, JSON and XML — [README](https://raw.githubusercontent.com/OpenIntegrationEngine/engine/main/README.md)
- Tag v4.7.0, 2026-10-16; first own tag v4.5.2-tp.1, 2025-06-11 — [tags](https://github.com/OpenIntegrationEngine/engine/tags)
- Adds: healthcare messaging, absent from these categories.
- Draft: `- [Open Integration Engine](https://github.com/OpenIntegrationEngine/engine) - Community-driven, open-source fork of Mirth Connect for routing and transforming healthcare messages such as HL7, FHIR, and DICOM.`

### Inferences
- Commercial ESBs look well covered; no strong commercial addition was identified (not an exhaustive check).

### Gaps
- Fiorano, Neuron ESB and InterSystems were not researched.

## Which analogues are missing: Integration Platform as a Service

### Takeaway
The 2026 Gartner Magic Quadrant shows three clear omissions: Frends, SEEBURGER and Google. Cenit is a fair open source addition. Nango is adjacent, not a direct analogue.

### Cited Findings
**Market frame**
- Gartner published the Magic Quadrant for iPaaS on 2026-03-16 with 18 vendors: AWS, Boomi, Celigo, Frends, Google, Huawei Cloud, IBM, Jitterbit, Microsoft, Oracle, Salesforce (Informatica), Salesforce (MuleSoft), SAP, SEEBURGER, SnapLogic, Tray.ai, Workato, Zapier — [Gartner abstract](https://www.gartner.com/en/documents/7591233) (search summary)
- Compared with README.md, the vendors with no iPaaS-type entry are AWS, Frends, Google, Huawei Cloud and SEEBURGER (Zapier is under Self-Service Integration).

**1. Frends** (high on recognition, medium on link). Commercial. Closest to Boomi and Azure Logic Apps.
- Niche Player in the 2026 Magic Quadrant, fourth year in a row — [Frends press page](https://frends.com/press/gartner-frends-recognized-again-in-magic-quadrant-for-ipaas-for-execution-and-vision) (vendor claim, search summary); presence confirmed by the Gartner abstract above
- .NET-based, BPMN 2.0 visual design, hybrid and on-premises — [Frends](https://frends.com/answers/best-ipaas-platforms-2026-compared) (search summary)
- Adds: BPMN modelling on a .NET base. First release date and current version: not verified (one third-party page cites 6.3.0, June 2026).
- Draft: `- [Frends](https://frends.com/) - .NET-based iPaaS for hybrid integration, API management, and process automation, with visual modelling in BPMN 2.0.`

**2. Google Cloud Application Integration** (high on relevance, medium on link). Commercial. Closest to Azure Logic Apps.
- Google is in the 2026 Magic Quadrant (Gartner abstract above); its placement, and that this is the product evaluated, are not verified
- Release notes active, latest dated entries found August 2026 — [release notes](https://docs.cloud.google.com/application-integration/docs/release-notes) (search summary)
- Adds: the Google counterpart to Logic Apps. Google Cloud Workflows is already listed under Workflow Engine but is a different product. First release date: not verified.
- Draft: `- [Google Cloud Application Integration](https://cloud.google.com/application-integration) - Google Cloud's iPaaS for connecting applications and data through a visual designer, triggers, and managed connectors.` (URL written from memory, not verified; the docs URL above was seen in search)

**3. SEEBURGER BIS**: see B2B Integration. Recommended once, under B2B, not three times.

**4. Cenit** (medium). Open source. Closest to Camel K by licence, Celigo by job.
- 509 stars, MIT, not archived — [repo](https://github.com/cenit-io/cenit)
- "Open-source integration-platform-as-a-service"; web UI, flows, connectors; JSON, XML, EDIFACT, X12, UBL — [README](https://raw.githubusercontent.com/cenit-io/cenit/develop/README.md)
- Latest commit 2026-12-04 — [commits feed](https://github.com/cenit-io/cenit/commits.atom)
- Tag v1.0.4, 2025-11-01, after v1.0.3 in 2019; v1.0.0 dated 2019-09-15 — [tags](https://github.com/cenit-io/cenit/tags)
- Caveat: six-year gap between tags; community size uncertain. Adds: a self-hosted open source iPaaS with EDI support.
- Draft: `- [Cenit](https://github.com/cenit-io/cenit) - Open-source iPaaS for connecting APIs, orchestrating data flows, and transforming formats such as JSON, XML, EDIFACT, and X12.`

**5. Nango** (low to medium: scope and licence questions).
- 13.6k stars, Elastic License 2.0 (source-available, not OSI open source), not archived — [repo](https://github.com/NangoHQ/nango)
- Code-first; free self-hosting has a limited feature set; now positioned for AI agent integrations — [README](https://raw.githubusercontent.com/NangoHQ/nango/master/README.md)
- Release v0.72.10, 2026-12-14 — [releases](https://github.com/NangoHQ/nango/releases). Age: not verified.
- Draft: `- [Nango](https://github.com/NangoHQ/nango) - Source-available, code-first platform for building product integrations, with managed authentication, data syncs, and webhooks for hundreds of APIs.`

### Inferences
- The category text says "typically provide a visual interface". Nango has a TypeScript-first model, so the maintainer should decide on scope before adding it.

### Gaps
- AWS and Huawei Cloud: which product Gartner evaluated is not verified, so no entry is proposed.

## Which analogues are missing: Managed File Transfer

### Takeaway
SFTPGo is the clear gap: all 11 listed products are commercial. AWS Transfer Family is the main missing cloud service. OPSWAT is the one product here with confirmed 2026 IDC recognition that is new to the list.

### Cited Findings
**1. SFTPGo** (high). Closest to Titan MFT Server and JSCAPE.
- About 13.0k stars, AGPL-3.0 with additional terms, not archived; SFTP, HTTP/S, FTP/S, WebDAV; S3, Google Cloud Storage, Azure Blob backends; "event-driven file transfer solution" — [repo](https://github.com/drakkan/sftpgo)
- Community edition is maintained; the web UI theme is proprietary; a commercial Enterprise edition exists — [README](https://raw.githubusercontent.com/drakkan/sftpgo/main/README.md)
- Release v2.8.0, 2026-12-08; oldest dated entry v2.6.4, 2024-11-28 — [releases feed](https://github.com/drakkan/sftpgo/releases.atom). First listed release is 0.9.1, year not shown — [last releases page](https://github.com/drakkan/sftpgo/releases?page=6)
- Caveat: the README does not call it "managed file transfer".
- Draft: `- [SFTPGo](https://github.com/drakkan/sftpgo) - Event-driven file transfer server supporting SFTP, FTP/S, HTTP/S, and WebDAV with local, S3, Google Cloud Storage, and Azure Blob backends.`

**2. AWS Transfer Family** (high). Commercial, widely known. Closest to IBM webMethods MFT.
- SFTP, AS2, FTPS, FTP into S3 or EFS; managed post-upload workflows — [user guide](https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.md), [FAQ](https://aws.amazon.com/aws-transfer-family/faqs/) (search summaries)
- Documentation updated 2026-10-14; IPv6 support added 2026-09-29 — [document history](https://docs.aws.amazon.com/transfer/latest/userguide/doc-history.html) (search summary)
- Launch date: not verified. Adds: the only serverless cloud-provider service in the category.
- Draft: `- [AWS Transfer Family](https://aws.amazon.com/aws-transfer-family/) - Fully managed service for transferring files over SFTP, FTPS, FTP, and AS2 directly into and out of Amazon S3 and Amazon EFS.`

**3. OPSWAT MetaDefender Managed File Transfer** (medium). Commercial. Closest to GoAnywhere MFT.
- Leader in IDC MarketScape: Worldwide Managed File Transfer Software 2026-2027 (Doc US55075126, December 2026) — [OPSWAT](https://www.opswat.com/blog/opswat-named-a-leader-in-inaugural-idc-marketscape-worldwide-managed-file-transfer-software-2026-2027-vendor-assessment) (vendor announcement, search summary)
- Product link, first release and version: not verified.
- Draft: `- [MetaDefender Managed File Transfer](PRODUCT_URL_NOT_VERIFIED) - Security-focused MFT solution from OPSWAT for policy-controlled file exchange between IT and OT networks.` (the IT/OT wording is from background knowledge; confirm on the product page)

### Inferences
- The commercial side is well covered. SFTPGo and AWS Transfer Family are enough if the maintainer wants few additions.

### Gaps
- Other vendors in the IDC 2026-2027 report were not found, except SEEBURGER (see B2B).

## Which analogues are missing: B2B Integration

### Takeaway
All three entries are open source Java projects, so commercial B2B gateways are the biggest hole: IBM Sterling B2B Integrator, SEEBURGER BIS and Axway B2B Integration all have analyst recognition. Open source EDI is a small-project world; of the EDI and e-invoicing projects checked, only omniparser, Mustang and stupidedi clear 250 stars and the 12-month activity rule and fit the category (GOBL also passes the numbers but is held on scope).

### Cited Findings
**1. IBM Sterling B2B Integrator** (high). Commercial. Same job as OpenAS2 plus Smooks, as a full gateway.
- IBM named a Leader in IDC MarketScape: Worldwide B2B Middleware 2024 — [IBM](https://www.ibm.com/fr-fr/new/announcements/ibm-recognized-as-a-leader-in-idc-marketscape-worldwide-b2b-middleware-vendor-assessment-2024); the Sterling B2B Integration Suite was the main solution evaluated (search summary)
- AS1 to AS4 support — [product page](https://www.ibm.com/products/b2b-integrator); 6.2.2.0 released 2025-12-18, interim fix 6.2.2.0_1 on 2026-02-19 — [IBM Support](https://www.ibm.com/support/pages/node/6194265) (search summaries; the support page attribution is approximate, recheck)
- First release: not verified.
- Draft: `- [IBM Sterling B2B Integrator](https://www.ibm.com/products/b2b-integrator) - Enterprise B2B gateway for exchanging EDI and other business documents with trading partners over protocols including AS2 and AS4.`

**2. SEEBURGER BIS** (high). Commercial. Also closest to CData Arc.
- In the 2026 Gartner Magic Quadrant for iPaaS as a Niche Player — [SEEBURGER, 2026-03-20](https://www.seeburger.com/resources/press-release/2026-03-20-gartner-magic-quadrant); presence confirmed by [Gartner abstract](https://www.gartner.com/en/documents/7591233)
- Leader in two 2026-2027 IDC MarketScape assessments for managed file transfer, release dated 2026-12-10 — [SEEBURGER analyst reports](https://www.seeburger.com/resources/analyst-reports) (headline only, search summary)
- B2B/EDI, MFT, API and ERP integration on one platform; certified Peppol Access Point provider — [Peppol page](https://www.seeburger.com/secure-e-billing-with-peppol) (vendor claims, search summary)
- First release and current version: not verified.
- Draft: `- [SEEBURGER BIS](https://www.seeburger.com/platform) - Business integration suite that combines EDI and B2B integration, managed file transfer, API, and ERP connectivity in one platform.`

**3. Axway B2B Integration** (medium to high). Commercial.
- Leader in IDC MarketScape: Worldwide B2B Middleware 2024, December 2024 — [Axway press release](https://www.axway.com/en/company/media/2024/press-release-idc-marketscape-names-axway-leader-idc-marketscape-worldwide)
- X12, EDIFACT, TRADACOMS, ODETTE; AS2, AS4, OFTP — [data sheet](https://www.axway.com/en/datasheet/axway-b2bi) (search summaries)
- Canonical product link, first release and version: not verified. Axway is already listed for MFT with a different product.
- Draft: `- [Axway B2B Integration](https://www.axway.com/en/datasheet/axway-b2bi) - EDI and API-based B2B integration platform for partner onboarding, document mapping, and exchange over AS2, AS4, and OFTP.` (replace the data sheet link with the product page)

**4. omniparser** (medium to high). Open source, Go. Closest to Smooks.
- 1.1k stars, MIT, not archived; streaming transform of CSV, JSON, XML, EDI (X12, EDIFACT), text; hosted playground is offline — [repo](https://github.com/jf-tech/omniparser)
- Commits 2026-12-27 and 2026-11-27, but none between 2025-02 and 2026-11 — [commits feed](https://github.com/jf-tech/omniparser/commits.atom)
- Last release v1.0.5, 2024-07-03; v0.0.6, 2020-12-13 — [releases feed](https://github.com/jf-tech/omniparser/releases.atom)
- Draft: `- [omniparser](https://github.com/jf-tech/omniparser) - Go library for streaming parsing and transformation of EDI (X12 and EDIFACT), CSV, XML, JSON, and other formats using declarative schemas.`

**5. Mustang** (medium: e-invoicing, no transport). Open source, Java.
- 533 stars, Apache-2.0, not archived; library, validator and tool for Factur-X/ZUGFeRD and UN/CEFACT CII, XRechnung — [repo](https://github.com/ZUGFeRD/mustangproject)
- Release 2.27.0, 2026-12-10; 2.21.0, 2025-12-18 — [releases feed](https://github.com/ZUGFeRD/mustangproject/releases.atom)
- Adds: structured e-invoicing, which the category description covers ("orders, invoices").
- Draft: `- [Mustang](https://github.com/ZUGFeRD/mustangproject) - Java library, validator, and command-line tool for creating and reading Factur-X, ZUGFeRD, and XRechnung electronic invoices.`

**6. stupidedi** (medium). Open source, Ruby.
- 296 stars, BSD-3-Clause, not archived; parses, generates and validates X12 — [repo](https://github.com/kputnam/stupidedi)
- Tag v1.5.2, 2026-07-13; 1.3.21, 2023-09-13 — [tags](https://github.com/kputnam/stupidedi/tags); last commit 2026-07-16 — [commits feed](https://github.com/kputnam/stupidedi/commits.atom)
- Caveat: parts of the README are dated (old Ruby benchmarks).
- Draft: `- [stupidedi](https://github.com/kputnam/stupidedi) - Ruby library for parsing, generating, and validating ASC X12 EDI documents.`

**7. StAEDI** (medium: needs the niche exception). Open source, Java. Closest to Smooks.
- 157 stars, Apache-2.0, not archived; streaming reader, writer and schema validation for X12, EDIFACT, TRADACOMS — [repo](https://github.com/xlate/staedi)
- Release v1.28.1, 2026-12-23, with ten releases since June 2026 — [releases feed](https://github.com/xlate/staedi/releases.atom); v0.0.1 dated 2017-06-15 — [tags](https://github.com/xlate/staedi/tags?after=v1.1.0)
- Justification: the most actively released pure EDI library found. The list already accepts OpenAS2 (245) and phase4 (248) below 250, but 157 is clearly lower.
- Draft: `- [StAEDI](https://github.com/xlate/staedi) - Streaming Java library for reading, writing, and validating X12, EDIFACT, and TRADACOMS documents.`

### Inferences
- Best small set: IBM Sterling B2B Integrator, SEEBURGER BIS, Axway B2B Integration, omniparser. StAEDI is technically stronger for EDI than its star count suggests.

### Gaps
- OpenText, TrueCommerce, SPS Commerce, Stedi, Orderful and EdiFabric were not verified as current products.

## Which popular names were checked and rejected or held

### Takeaway
Most rejections are for low stars, archived status or lack of analyst recognition.

### Cited Findings
**Integration frameworks and ESB**
- Mule Community Edition: archived 2026-09-18 — [repo](https://github.com/mulesoft/mule)
- Apache Synapse: 86 stars — [repo](https://github.com/apache/synapse). Its WSO2 relative is already listed.
- Apache Pekko Connectors: 84 stars — [repo](https://github.com/apache/pekko-connectors)
- Alpakka: 1.3k stars but Business Source License 1.1 — [repo](https://github.com/akka/alpakka). Held, not strictly ineligible; last release not checked.
- OpenTransit (MassTransit v8 fork): 155 stars — [topic page](https://github.com/topics/servicebus?o=desc&s=stars). Watch.
- redb-route (Camel-style for .NET): 47 stars — [topic page](https://github.com/topics/enterprise-integration-patterns?o=desc&s=stars)
- JustSaying: 57 stars — [repo](https://github.com/justeattakeaway/JustSaying). Ecotone: 56 — [repo](https://github.com/ecotoneframework/ecotone-dev)
- Dapr: 26.3k stars, Apache-2.0, active (v1.19.3, December 2026) — [repo](https://github.com/dapr/dapr), [releases](https://github.com/dapr/dapr/releases). Held: a distributed application runtime, broader than this category. It could be considered for its pub/sub and bindings APIs.
- Axon Framework (3.6k) — [repo](https://github.com/AxonFramework/AxonFramework), Eventuate Tram (1.2k) — [repo](https://github.com/eventuate-tram/eventuate-tram-core), go-micro (23.1k) — [repo](https://github.com/micro/go-micro): out of scope, they target application architecture or service development.
- BridgeLink: 237 stars, same niche as Open Integration Engine — [topic page](https://github.com/topics/x12?o=desc&s=stars)
- Apache EventMesh and Redpanda Connect: already listed elsewhere in README.md.

**iPaaS**
- n8n, Activepieces, Pipedream, Zapier, Make, Power Automate: already listed under Self-Service Integration.
- ByteChef: 1.1k stars; embedded iPaaS is an Enterprise Edition feature — [repo](https://github.com/bytechefhq/bytechef). Fits Self-Service Integration better.
- Digibee: no Gartner 2026 entry and no Forrester mention found (search, not proof of absence).
- Prismatic, Paragon, Merge: only G2 recognition found, which is not Gartner, Forrester or IDC. Merge says it does not offer an embedded iPaaS — [Merge blog](https://www.merge.dev/blog/best-embedded-ipaas) (search summary)

**Managed file transfer**
- Kiteworks, Files.com, Stonebranch, Coviant Diplomat: no Gartner, Forrester or IDC report found (Gartner Peer Insights and G2 are user reviews). Kiteworks is the one to recheck when the IDC 2026-2027 vendor list is available.
- Open source: the GitHub topic has no other project above 14 stars — [topic page](https://github.com/topics/managed-file-transfer?o=desc&s=stars)

**B2B**
- EDI.Net: 492 stars, MIT — [repo](https://github.com/indice-co/EDI.Net), but last commit 2025-12-01 — [commits feed](https://github.com/indice-co/EDI.Net/commits.atom). Misses the 12-month rule by about four weeks. Best "watch" item: add if activity resumes.
- php-edifact/edifact: 289 stars — [topic page](https://github.com/topics/edi?o=desc&s=stars), last release 1.3.0, 2025-11-04 — [releases feed](https://github.com/php-edifact/edifact/releases.atom). Outside 12 months.
- Bots: GitHub repository archived 2026-01-01, moved to GitLab, 151 stars — [repo](https://github.com/bots-edi/bots)
- Oxalis: 150 stars, development frozen — [repo](https://github.com/OxalisCommunity/oxalis); Oxalis-NG: 56 stars — [repo](https://github.com/OxalisCommunity/Oxalis-NG)
- phoss SMP: 221 stars, version 8.8.1 on 2026-12-17 — [repo](https://github.com/phax/phoss-smp). Same author as phase4 and a very narrow Peppol role. Held.
- Holodeck B2B: 93 stars, active (8.1.1, 2026) — [repo](https://github.com/holodeck-b2b/Holodeck-B2B). phase4 already covers AS4.
- django-pyas2: 83 stars; phase2: 125 stars — [topic page](https://github.com/topics/as2?o=desc&s=stars)
- GOBL: 327 stars, Apache-2.0 — [repo](https://github.com/invopop/gobl). Eligible on stars, but more a document model than a B2B exchange tool. Held.
- Domibus (European Commission AS4 access point): no confirmed 2026 release found; roadmap pages conflict — [roadmap](https://ec.europa.eu/digital-building-blocks/sites/x/GV7kN). Held, worth a manual check because it is a reference implementation.
- Cleo Integration Cloud: Representative Vendor in Gartner Market Overview for Supply Chain Orchestration Platforms, July 2026 — [Cleo blog](https://www.cleo.com/blog/cleo-included-gartner-supply-chain-orchestration-platforms) (vendor claim, search summary). Recognition is in an adjacent market. Held, reasonable fifth commercial option.
- Adeptia: Major Player in IDC B2B Middleware 2024 — [Adeptia](https://www.adeptia.com/news/2024-vendor-assessment) (vendor claim). Eligible but weaker than the Leaders.
- OpenText Trading Grid: Leader in IDC MarketScape Multi-Enterprise Supply Chain Commerce Network, December 2025 — [OpenText](https://www.opentext.com/about/press-releases/opentext-named-a-leader-in-idc-marketscape-for-multi-enterprise-supply-chain-commerce-network) (search summary). A network service more than a tool. Held.
- SignalEDI: proposed twice in 2026 (PR #110, #111) and closed; not reconsidered.

### Inferences
- None of the recommended candidates was previously removed or rejected under its own name.

### Gaps
- Exact stars above 1,000 are rounded by GitHub.
