# Message Broker, Messaging as a Service, Schema Registry, Stream Processing: candidates (checked 2026-12-28)

Reading guide. All star counts were read on github.com on 2026-12-28 and are approximate. "First tag" is the oldest tag or release that was seen; it proves a minimum age, it is not the repository creation date (creation dates: not verified). "Search only" means the vendor page was blocked by the network policy here, so the fact comes from a search result extract, not from opening the page. Drafts omit the (⭐N) suffix, which the repository adds automatically. None of the candidates below is in README.md, and none appears in repo_history.md as rejected or removed.

## Message Broker: what is missing?

### Takeaway
The category is well covered. Four additions are worth it: PGMQ, NanoMQ, Eclipse Zenoh and Tansu. Aeron, Apache BifroMQ and Solace Event Broker are optional.

### Cited Findings

**1. PGMQ: recommend, confidence high.** Closest to RMQ (Redis-backed queue) and ElasticMQ (SQS-like).
- Open source, PostgreSQL License, 5.5k stars, no archive notice; "A lightweight message queue. Like AWS SQS and RSMQ but on Postgres." — [GitHub](https://github.com/pgmq/pgmq)
- Latest release v1.13.2, 2026-11-18; frequent releases in 2026 — [release feed](https://github.com/pgmq/pgmq/releases.atom)
- Tag v0.16.0 is dated 2023-08-24 — [tags](https://github.com/pgmq/pgmq/tags?after=v0.26.0)
- Originally built by Tembo; now under its own `pgmq` organisation — [Tembo post, search only](https://temboio.substack.com/p/introducing-pgmq-simple-message-queues)
- Adds: a queue inside PostgreSQL. No listed broker does this (Oracle AQ is the only in-database one).
- Draft: `- [PGMQ](https://github.com/pgmq/pgmq) - Lightweight message queue that runs as a PostgreSQL extension, offering an SQS-like API without a separate broker.`

**2. NanoMQ: recommend, confidence high.** Closest to Eclipse Mosquitto and EMQX.
- Open source, MIT, 2.7k stars, no archive notice; "ultra-lightweight and blazing-fast Messaging Bus/MQTT Broker for Edge & SDV" — [GitHub](https://github.com/nanomq/nanomq)
- Latest release 0.25.7, 2026-10-21 — [release feed](https://github.com/nanomq/nanomq/releases.atom); its notes call it a "first beta" — [releases](https://github.com/nanomq/nanomq/releases)
- First tag 0.0.1, 2020-09-02 — [tags](https://github.com/nanomq/nanomq/tags?after=0.3.0)
- Created by EMQ, the company behind EMQX; multi-threaded; converts DDS, NNG and ZeroMQ to MQTT — [EMQ comparison, vendor source, search only](https://www.emqx.com/en/blog/mosquitto-vs-nanomq-2023-mqtt-broker-comparison)
- Adds: edge gateway that bridges several protocols to MQTT.
- Draft: `- [NanoMQ](https://github.com/nanomq/nanomq) - Ultra-lightweight, multi-threaded MQTT broker for edge and vehicle deployments, with bridging to protocols such as DDS and ZeroMQ.`

**3. Eclipse Zenoh: recommend, confidence medium-high.** Closest to NATS and ZeroMQ.
- Open source, EPL-2.0 or Apache-2.0, 3.4k stars, no archive notice; pub/sub combined with geo-distributed storage and queries — [GitHub](https://github.com/eclipse-zenoh/zenoh)
- Latest release 1.10.2, 2026-10-28 — [release feed](https://github.com/eclipse-zenoh/zenoh/releases.atom)
- Oldest tag seen 0.4.2-M1, 2020-06-19 — [tags](https://github.com/eclipse-zenoh/zenoh/tags?after=0.5.0-beta.5)
- Adds: one protocol for pub/sub and queries from device to cloud. Weak point: it is a protocol and router, not a classic broker (ZeroMQ and Centrifugo in the list are not either).
- Draft: `- [Eclipse Zenoh](https://github.com/eclipse-zenoh/zenoh) - Pub/sub and query protocol that unifies data in motion and data at rest from constrained devices to the cloud.`

**4. Tansu: recommend, confidence medium.** Closest to AutoMQ and Redpanda.
- 2.0k stars, no archive notice; "Apache Kafka compatible broker with S3, PostgreSQL, SQLite, Apache Iceberg and Delta Lake" — [GitHub](https://github.com/tansu-io/tansu)
- Licence is Apache-2.0 today — [LICENSE](https://github.com/tansu-io/tansu/blob/main/LICENSE). Older README text found in search says AGPL.
- Latest release v0.9.2, 2026-12-18 — [release feed](https://github.com/tansu-io/tansu/releases.atom)
- Tag v0.1.0 is dated 2024-12-11 — [tags](https://github.com/tansu-io/tansu/tags?after=v0.3.1)
- Presented at QCon London 2026; described as built solo by Peter Morgan for about two years — [InfoQ, March 2026, search only](https://infoq.com/news/2026/03/tansu-stateless-kafka-compatible)
- Adds: choice of storage (PostgreSQL, SQLite, S3) and direct writing to open table formats. Risks: pre-1.0 and largely one author.
- Draft: `- [Tansu](https://github.com/tansu-io/tansu) - Stateless, Kafka-compatible broker written in Rust with pluggable storage on S3, PostgreSQL, or SQLite.`

**Optional**
- **Aeron, confidence medium.** Closest to ZeroMQ (broker-less transport library). Apache-2.0, 9.0k stars, "reliable UDP unicast, UDP multicast, and IPC message transport" — [GitHub](https://github.com/aeron-io/aeron). Release 1.54.4, 2026-12-09 — [feed](https://github.com/aeron-io/aeron/releases.atom). Tag 0.1 dated 2015-07-09 — [tags](https://github.com/aeron-io/aeron/tags?after=0.1.1). It is a low-level transport, so relevance to integration is weaker. Draft: `- [Aeron](https://github.com/aeron-io/aeron) - Broker-less transport for reliable, low-latency messaging over UDP unicast, UDP multicast, and shared memory.`
- **Apache BifroMQ (Incubating), confidence medium.** Closest to VerneMQ and EMQX. Apache-2.0, 821 stars, native multi-tenancy — [GitHub](https://github.com/apache/bifromq). Release 4.0.1-incubating, 2026-11-28; v3.3.2 dated 2024-09-26 — [feed](https://github.com/apache/bifromq/releases.atom). Adds multi-tenancy and Apache governance, but the list already has five or more MQTT brokers. Draft: `- [Apache BifroMQ](https://github.com/apache/bifromq) - Distributed MQTT broker with native multi-tenancy, designed for large-scale shared IoT messaging platforms.`
- **Solace Event Broker (commercial), confidence medium.** Closest to IBM MQ and TIBCO EMS. Only Solace's cloud service is listed. Leader in the 2024 IDC MarketScape for Worldwide Event Brokering Software — [release via AAP, search only](https://www.aap.com.au/aapreleases/cision20240403ae76962). Consider only if the self-managed and cloud versions should be separate, as for IBM MQ and IBM MQ on Cloud.

### Inferences
- PGMQ fills the clearest gap. The others improve coverage of the edge and of object-storage-based Kafka.

### Gaps
- Exact repository creation dates and star histories were not checked (no access to the API).

## Messaging as a Service: what is missing?

### Takeaway
The large gaps are three hyperscaler services: Amazon Kinesis Data Streams, Amazon EventBridge and Azure Event Grid. Aiven for Apache Kafka and StreamNative Cloud are good second-tier additions.

### Cited Findings
All five are commercial, closed services. Their product pages were blocked here, so all facts in this section are search only.

**1. Amazon Kinesis Data Streams: recommend, confidence high.** Closest to Azure Event Hubs and Oracle Cloud Streaming.
- New features in 2026: streaming tables (28 August) — [AWS](https://aws.amazon.com/about-aws/whats-new/2026/08/kinesis/data-delivery-s3-tables); scale-down with warm throughput (July) — [AWS](https://aws.amazon.com/about-aws/whats-new/2026/07/kinesis/on-demand-scale-down)
- The list mentions Kinesis only inside other descriptions (Maxwell's daemon, AWS Glue Schema Registry).
- Adds: AWS's native, non-Kafka event stream.
- Draft: `- [Amazon Kinesis Data Streams](https://aws.amazon.com/kinesis/data-streams/) - Serverless streaming data service that ingests and stores high-volume event streams for real-time consumers.` (URL not opened)

**2. Amazon EventBridge: recommend, confidence high.** Closest to Amazon SNS.
- Relaunched its custom event buses in September 2026 with organisation-wide sharing — [AWS](https://aws.amazon.com/about-aws/whats-new/2026/09/eventbridge-relaunches-custom-event-buses/), [InfoQ](https://infoq.com/news/2026/10/aws-enhanced-eventbridge-buses)
- Adds: an event bus with content-based routing between AWS, SaaS and custom applications; the most integration-specific service that is missing.
- Draft: `- [Amazon EventBridge](https://aws.amazon.com/eventbridge/) - Serverless event bus that routes events between AWS services, SaaS applications, and custom applications using rules.` (URL not opened)

**3. Azure Event Grid: recommend, confidence high.** Closest to Amazon SNS and Google Cloud Pub/Sub.
- Fully managed publish-subscribe service that supports MQTT and HTTP, with push and pull delivery — [Microsoft Learn](https://learn.microsoft.com/azure/event-grid/overview)
- MQTT v3.1.1 and v5 broker; QoS 2 is not supported — [Microsoft Learn](https://learn.microsoft.com/azure/event-grid/mqtt-overview)
- Adds: completes the Azure set (Event Hubs and Service Bus are listed); first managed MQTT service in the section.
- Draft: `- [Azure Event Grid](https://azure.microsoft.com/en-us/products/event-grid/) - Fully managed publish-subscribe service that distributes events over HTTP and MQTT with push and pull delivery.`

**4. Aiven for Apache Kafka: recommend, confidence medium-high.** Closest to Confluent Cloud.
- Actively developed: Inkless clusters combine classic and diskless topics — [Aiven](https://aiven.io/blog/announcing-inkless-clusters-cloud-kafka-done-right). The free tier ends on 2027-01-16 — [Aiven changelog](https://aiven.io/changelog/5b50dab2-1c42-4181-a1b0-2d7635d0dc41) (one of several changelog pages returned; exact page not confirmed)
- Analyst recognition: no Forrester or IDC placement found. Gartner Peer Insights lists it (4.5, 36 reviews), which is user reviews, not analyst recognition — [Gartner Peer Insights](https://www.gartner.com/reviews/product/aiven-for-apache-kafka)
- It therefore has to pass as "widely known". Aiven's Karapace is already in the list.
- Adds: multi-cloud managed Kafka from an independent vendor; the earlier independent one, CloudKarafka, was removed in January 2025 because of end of life (git commit 8eff253).
- Draft: `- [Aiven for Apache Kafka](https://aiven.io/kafka) - Managed Apache Kafka service available across major clouds, with diskless topics and integrated open-source data tooling.` (URL not opened)

**5. StreamNative Cloud: recommend, confidence medium.** Closest to Confluent Cloud, but for Apache Pulsar.
- Contender in The Forrester Wave: Streaming Data Platforms, Q4 2025 (15 vendors evaluated) — [StreamNative](https://streamnative.io/press-releases/streamnative-recognized-as-a-contender-in-streaming-data-platforms-q4-2025-analyst-evaluation)
- Adds: the only managed Apache Pulsar service in the section; also Kafka-compatible.
- Draft: `- [StreamNative Cloud](https://streamnative.io/) - Managed Apache Pulsar and Kafka-compatible streaming service built by the original creators of Pulsar.` ("original creators" is not verified; drop it if in doubt)

**Optional**
- **Redpanda Cloud, medium.** Serverless, Dedicated and BYOC — [Redpanda docs](https://docs.redpanda.com/redpanda-cloud/get-started/cloud-overview/). No Forrester or IDC placement found; Redpanda itself is already listed under Message Broker.
- **WarpStream, medium.** Kafka-compatible, object storage only, BYOC; bought by Confluent on 2024-09-09 — [Business Wire](https://www.businesswire.com/news/home/20240909282386/en/Confluent-Acquires-WarpStream-to-Advance-Next-Gen-BYOC-Data-Streaming). IBM completed the purchase of Confluent on 2026-03-17 — [IBM](https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents). No 2026 roadmap statement found; AutoMQ already covers the idea.
- **SAP Integration Suite, advanced event mesh, medium-low.** Based on Solace PubSub+ — [SAP Learning](https://learning.sap.com/courses/sap-integration-suite-overview/discovering-event-mesh-solutions_a21569a0-7ad2-42ab-8f50-c1e157fcf144). Both Solace and SAP Integration Suite are already listed.

### Inferences
- The three hyperscaler services pass the "widely known" test without analyst evidence.

### Gaps
- Exact product URLs for AWS and Aiven were not opened; run the link check before merging.
- Launch years were not verified on a primary page, but each service clearly predates 2026-06-28.
- The full vendor list of the Forrester Q4 2025 report was not obtained. Confirmed only through vendor or press statements: Confluent, Google and Ververica (Leaders), Hazelcast (Strong Performer), StreamNative (Contender).

## Schema Registry: what is missing?

### Takeaway
One defensible addition: Buf Schema Registry. Nothing else passes the criteria today.

### Cited Findings

**1. Buf Schema Registry: recommend, confidence medium.** Closest to Confluent Schema Registry.
- Commercial hosted product. It implements the Confluent Schema Registry API, Protobuf first; that integration needs the Enterprise plan — [Buf docs, search only](https://buf.build/docs/bsr/csr)
- The open source client `buf` (Apache-2.0, 11.6k stars) describes the BSR as "a Protobuf-aware registry" — [GitHub](https://github.com/bufbuild/buf). Release v1.76.0, December 2026 — [feed](https://github.com/bufbuild/buf/releases.atom)
- Buf sold its Bufstream broker to CoreWeave and now focuses on the BSR and Protobuf tooling — [Buf blog, search only](https://buf.build/blog/coreweave-acquires-bufstream)
- No Forrester, IDC or Gartner analyst recognition found. The case rests on the wide use of `buf`.
- Adds: Protobuf modules, dependency management and generated SDKs, for gRPC as well as Kafka.
- Draft: `- [Buf Schema Registry](https://buf.build/product/bsr) - Hosted registry for Protobuf modules with breaking-change checks and a Confluent-compatible API for Kafka clients.`
- Do not link the entry to bufbuild/buf: that repository is the CLI, not the registry.

### Inferences
- The section is short because the market is small, not because of an oversight.

### Gaps
- Google Cloud's schema registry for Managed Kafka: only a 2025 public preview was found, no general availability note — [release notes, search only](https://docs.cloud.google.com/managed-service-for-apache-kafka/docs/release-notes). Recheck in 2027.

## Stream Processing: what is missing?

### Takeaway
This category has the most real gaps. Best additions: Materialize, Hazelcast, Quix Streams, Feldera, Timeplus Proton and Apache Storm. The managed services Google Cloud Dataflow and Amazon Managed Service for Apache Flink also fit, if commercial entries are wanted here (there are none now).

### Cited Findings

**1. Materialize: recommend, confidence high.** Closest to RisingWave.
- 6.4k stars, no archive notice. Source-available, not open source: BSL 1.1, becoming Apache 2.0 after four years — [GitHub](https://github.com/MaterializeInc/materialize)
- Commits on 2026-12-28 — [commit feed](https://github.com/MaterializeInc/materialize/commits/main.atom); first tags February 2020 — [tags](https://github.com/MaterializeInc/materialize/tags?after=v0.1.1)
- Adds: the best-known direct alternative to RisingWave.
- Draft: `- [Materialize](https://github.com/MaterializeInc/materialize) - Source-available streaming database that keeps SQL views incrementally up to date over live operational data.`

**2. Hazelcast: recommend, confidence high.** Closest to Apache Flink.
- 6.6k stars, no archive notice; stream processing (Jet engine) combined with a fast data store; Apache 2.0 by default, some files under the Hazelcast Community License — [GitHub](https://github.com/hazelcast/hazelcast)
- Release v5.7.0, 2026-05-13 — [feed](https://github.com/hazelcast/hazelcast/releases.atom); commits on 2026-12-24 — [commit feed](https://github.com/hazelcast/hazelcast/commits/master.atom)
- Strong Performer in The Forrester Wave: Streaming Data Platforms, Q4 2025 — [press release, search only](https://ai-techpark.com/hazelcast-named-a-strong-performer-in-streaming-data-platforms/)
- Adds: stream processing and in-memory state in one cluster.
- Draft: `- [Hazelcast](https://github.com/hazelcast/hazelcast) - Real-time data platform that combines a stateful stream processing engine with a distributed in-memory data store.`

**3. Quix Streams: recommend, confidence high.** Closest to Bytewax and Kafka Streams.
- Open source, Apache-2.0, 1.6k stars, no archive notice; "Python Streaming DataFrames for Kafka" — [GitHub](https://github.com/quixio/quix-streams)
- Release v3.28.2, 2026-12-09 — [feed](https://github.com/quixio/quix-streams/releases.atom); tag v0.4.10 dated 2023-02-07 — [tags](https://github.com/quixio/quix-streams/tags?after=v0.5.5)
- Adds: Kafka-native Python processing with company backing. Bytewax lost its company in 2025 (see the last section).
- Draft: `- [Quix Streams](https://github.com/quixio/quix-streams) - Python library for stateful stream processing on Kafka with a DataFrame-style API.`

**4. Feldera: recommend, confidence medium-high.** Closest to RisingWave.
- Open source, 2.2k stars, no archive notice; "Incremental Computation Engine" — [GitHub](https://github.com/feldera/feldera). MIT, except Enterprise-only code — [LICENSE](https://github.com/feldera/feldera/blob/main/LICENSE)
- Release v0.401.0, 2026-12-26 — [feed](https://github.com/feldera/feldera/releases.atom); tag v0.1.3 dated 2023-09-11 — [tags](https://github.com/feldera/feldera/tags?after=v0.5.0)
- Adds: incremental evaluation of SQL over both streaming and batch data.
- Draft: `- [Feldera](https://github.com/feldera/feldera) - Incremental computation engine that continuously evaluates SQL pipelines over streaming and batch data.`

**5. Timeplus Proton: recommend, confidence medium-high.** Closest to ksqlDB and Arroyo.
- Open source, 2.3k stars, no archive notice; "unified streaming SQL engine in a single C++ binary" — [GitHub](https://github.com/timeplus-io/proton); Apache-2.0 — [LICENSE](https://github.com/timeplus-io/proton/blob/develop/LICENSE)
- Release v3.0.33, 2026-11-10 — [feed](https://github.com/timeplus-io/proton/releases.atom); tag v1.3.11 dated 2023-09-18 — [tags](https://github.com/timeplus-io/proton/tags?after=v1.3.20)
- Adds: streaming SQL without a JVM or a cluster.
- Draft: `- [Timeplus Proton](https://github.com/timeplus-io/proton) - Streaming SQL engine in a single C++ binary for processing Kafka and other event streams without a JVM.`

**6. Apache Storm: recommend, confidence medium.** Closest to Apache Flink.
- Open source, Apache-2.0, 6.7k stars, no archive notice — [GitHub](https://github.com/apache/storm)
- Alive again: 3.1.0 on 2026-09-12 and 3.2.0 on 2026-11-11 — [feed](https://github.com/apache/storm/releases.atom)
- Adds: mostly completeness; Flink and Spark are the usual choice for new work.
- Draft: `- [Apache Storm](https://github.com/apache/storm) - Distributed real-time computation system that processes unbounded streams through topologies of spouts and bolts.`

**Managed services (commercial)**
- **Google Cloud Dataflow, confidence high.** Managed runner for Apache Beam, which is listed. Supports Beam SDK 2.78.0 since November 2026 — [release notes, search only](https://docs.cloud.google.com/dataflow/docs/release-notes). Google is a Leader in The Forrester Wave: Streaming Data Platforms, Q4 2025 — [Google, search only](https://cloud.google.com/resources/content/forrester-wave-streaming-analytics-report). Draft: `- [Google Cloud Dataflow](https://cloud.google.com/dataflow) - Fully managed service for running Apache Beam streaming and batch pipelines with automatic scaling.` (URL not opened)
- **Amazon Managed Service for Apache Flink, confidence high.** Flink 2.3 supported since 2026-07-20 — [AWS, search only](https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-managed-service-flink-2-3/). Draft: `- [Amazon Managed Service for Apache Flink](https://aws.amazon.com/managed-service-apache-flink/) - Fully managed AWS service for building and running Apache Flink applications without operating clusters.` (URL not opened)

**Reserves that pass the criteria**
- **LF Edge eKuiper**: Apache-2.0, 1.8k stars, IoT edge — [GitHub](https://github.com/lf-edge/ekuiper); v2.4.5, 2026-11-25 — [feed](https://github.com/lf-edge/ekuiper/releases.atom); tag 0.0.2 dated 2019-10-23 — [tags](https://github.com/lf-edge/ekuiper/tags?after=0.0.3). The strongest reserve; it would be the only edge engine. Draft: `- [LF Edge eKuiper](https://github.com/lf-edge/ekuiper) - Lightweight stream processing engine that runs SQL rules on resource-constrained IoT edge devices.`
- **Goka**: BSD-3-Clause, 2.6k stars, Go library for Kafka — [GitHub](https://github.com/lovoo/goka); commits on 2026-12-11 — [feed](https://github.com/lovoo/goka/commits/master.atom)
- **Faust (community fork)**: BSD, 1.9k stars — [GitHub](https://github.com/faust-streaming/faust); v0.15.6, 2026-12-20 — [feed](https://github.com/faust-streaming/faust/releases.atom)
- **Siddhi**: Apache-2.0, 1.6k stars — [GitHub](https://github.com/siddhi-io/siddhi); release commit v5.1.35, 2026-10-08 — [feed](https://github.com/siddhi-io/siddhi/commits/master.atom)
- **Ververica Platform** (commercial Flink): Leader in the Forrester Wave, Q4 2025 — [IT Brief, search only](https://itbrief.com.au/story/forrester-names-ververica-a-leader-in-streaming-data)

### Inferences
- Six entries plus two managed services would nearly double the section. If fewer are wanted: Materialize, Hazelcast, Quix Streams and Feldera first.

### Gaps
- Oldest release dates for Hazelcast and Storm were not read beyond the feed (Hazelcast v5.2.5 is dated 2024-02-26); both are far older than six months.

## Which names were checked and rejected?

### Takeaway
Most rejections are for low stars, end of support, preview status or wrong category. One popular project, Pathway, needs a star check by the maintainer.

### Cited Findings
- **Pathway** (stream processing): active (v0.35.0, 2026-12-17 — [feed](https://github.com/pathwaycom/pathway/releases.atom)), BSL 1.1, 61.8k stars but only 1.7k forks and 114 watchers — [GitHub](https://github.com/pathwaycom/pathway). Held back because that ratio is unusual. No source accusing it of artificial stars was found, so this is a question, not a finding.
- **RobustMQ**: 1.9k stars, but the README says "not yet production-ready" — [GitHub](https://github.com/robustmq/robustmq)
- **RMQTT**: qualifies (1.1k stars — [GitHub](https://github.com/rmqtt/rmqtt); 0.24.0, 2026-09-19 — [feed](https://github.com/rmqtt/rmqtt/releases.atom)), but adds little to the MQTT brokers already listed.
- **Moquette**: qualifies (2.5k stars — [GitHub](https://github.com/moquette-io/moquette), active in December 2026 — [feed](https://github.com/moquette-io/moquette/commits/main.atom)); same reason.
- **NNG**: qualifies (4.7k stars, MIT — [GitHub](https://github.com/nanomsg/nng); 2.1.0, 2026-10-28 — [feed](https://github.com/nanomsg/nng/releases.atom)); too close to ZeroMQ.
- **Apache Fluss**: healthy (2.3k stars — [GitHub](https://github.com/apache/fluss); 1.0.0, September 2026 — [tags](https://github.com/apache/fluss/tags); top-level project since July 2026 — [Apache Incubator, search only](https://incubator.apache.org/projects/fluss.html)), but it is streaming storage for analytics, not application messaging.
- **KafScale**: 59 stars — [GitHub](https://github.com/KafScale/platform)
- **Aiven Inkless**: 98 stars, "not supposed to be a long-term fork" — [GitHub](https://github.com/aiven/inkless)
- **Bufstream**: sold to CoreWeave; future as a public product unclear — [Buf blog, search only](https://buf.build/blog/coreweave-acquires-bufstream)
- **Memphis.dev**: "no longer supported officially" — [GitHub](https://github.com/superstreamlabs/memphis)
- **Pravega**: last commit 2025-03-02 — [feed](https://github.com/pravega/pravega/commits/master.atom)
- **Fluvio**: 5.3k stars — [GitHub](https://github.com/fluvio-community/fluvio); now community-run, no commits between May and 2026-12-21 — [feed](https://github.com/fluvio-community/fluvio/commits/master.atom). Recheck later.
- **Apache Samza**: one commit in the last 12 months, a website footer change — [feed](https://github.com/apache/samza/commits/master.atom)
- **AxonOps Schema Registry**: 17 stars — [GitHub](https://github.com/axonops/axonops-schema-registry)
- **Raystack Stencil**: 239 stars — [GitHub](https://github.com/raystack/stencil); one commit in 2026 — [feed](https://github.com/raystack/stencil/commits/main.atom)
- **Snowplow Iglu**: 220 stars, now an umbrella repository — [GitHub](https://github.com/snowplow/iglu)
- **xRegistry**: 118 stars; a specification, not a registry product — [GitHub](https://github.com/xregistry/spec). Could suit the specifications section later.
- **EventCatalog**: 3.0k stars, active, BSL 1.1 from version 5 — [GitHub](https://github.com/event-catalog/eventcatalog). It is an architecture catalogue, not a schema registry; worth considering for a documentation category.
- **Azure Stream Analytics**: an analyst roadmap describes it as in maintenance, with migration guidance towards Microsoft Fabric — [Directions on Microsoft, search only](https://www.directionsonmicrosoft.com/roadmaps/ref/stream-analytics-roadmap/). No Microsoft retirement notice for the whole service found.
- **Cloudflare Queues**: active, on the Free plan since February 2026 — [Cloudflare, search only](https://developers.cloudflare.com/changelog/post/2026-02-04-queues-free-plan/); mainly tied to the Workers platform.
- **Spring Cloud Stream** and **MassTransit**: already listed under Integration Frameworks (README.md).

### Inferences
- RMQTT, Moquette and NNG are rejected on overlap only, so the maintainer may decide differently.

### Gaps
- Not checked: Tencent CKafka and TDMQ, Synadia Cloud, HiveMQ Cloud, EMQX Cloud, Instaclustr, Ably, DigitalOcean and Heroku Kafka, DeltaStream, Redis and Valkey Streams, BullMQ and Celery.

## Side findings about entries already in the list

### Takeaway
Apache Artemis was renamed for real, so the current README name is out of date. SuperMQ's removal was correct.

### Cited Findings
- **Apache Artemis**: became its own Apache top-level project; announced 2025-12-03 — [ASF, search only](https://news.apache.org/foundation/entry/the-apache-software-foundation-announces-new-top-level-projects-3), [project notice, search only](https://artemis.apache.org/news/artemis-tlp). The old URL github.com/apache/activemq-artemis now shows the `apache/artemis` repository (1.1k stars) — [GitHub](https://github.com/apache/artemis).
- README history: commit febe601 (2026-01-12) used the new name; commit a3c100c (2026-08-05) changed it back to "Apache ActiveMQ Artemis". This looks like an accidental reversal. Suggested fix: name `Apache Artemis`, link `https://github.com/apache/artemis`.
- **SuperMQ**: archived 2026-04-15; its README says the content was merged into Magistrala — [GitHub](https://github.com/absmach/supermq). Magistrala is listed, so nothing to do.
- **Bytewax** (listed): community-maintained since the company closed down in 2025 — [GitHub](https://github.com/bytewax/bytewax); still active, commits on 2026-11-13 — [feed](https://github.com/bytewax/bytewax/commits/main.atom). Keep.
- **ksqlDB** (listed): commits on 2026-12-26 — [feed](https://github.com/confluentinc/ksql/commits/master.atom). Keep.
- **Solace PubSub+ Cloud** (listed): Solace renamed PubSub+ to Solace Platform in May 2025 — [Solace, search only](https://solace.com/blog/introducing-solace-platform/). The entry name may need an update; the exact new name of the cloud service was not verified.

### Inferences
- The Artemis correction is independent of the new candidates and can be made separately.

### Gaps
- Why commit a3c100c reversed the Artemis name is unknown.
