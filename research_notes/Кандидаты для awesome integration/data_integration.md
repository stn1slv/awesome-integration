# Candidates for Change Data Capture, Data Integration, Data Mapping Solution, Master Data Management

Checked on 2026-12-28. Star counts are the rounded values GitHub showed that day. "First seen" is the oldest tag I found, so a project may be older. None of the candidates below was found in README.md, and none appears in repo_history.md as rejected or removed.

How facts were checked: GitHub pages and cloud.google.com were opened directly. gartner.com, aws.amazon.com, semarchy.com, profisee.com, matillion.com, quest.com, precisely.com, hop.apache.org and learn.microsoft.com were blocked for page fetch. Facts from those sites come from search-result extracts of the named page (Microsoft: from the Microsoft Learn connector). They are marked "(search extract)". No candidate's star history was checked for artificial stars.

## Which analogues are missing: Change Data Capture

### Takeaway
Three strong additions: Flink CDC, Google Cloud Datastream and Canal. pgstream and SymmetricDS are reasonable second-tier additions.

### Cited Findings

**1. Flink CDC: recommend, confidence high**
- Open source, Apache-2.0, 6.5k stars, no archive notice — [GitHub](https://github.com/apache/flink-cdc)
- Latest release 3.7.0, 2026-10-10 — [tags](https://github.com/apache/flink-cdc/tags). First seen: 1.2.0, 2021-02-26 — [old tags](https://github.com/apache/flink-cdc/tags?after=release-2.3.0)
- Sources: MySQL, PostgreSQL, Oracle, SQL Server, MongoDB, OceanBase, TiDB, Db2, Vitess. Pipelines are defined in YAML, with schema evolution and full-database sync — [README](https://github.com/apache/flink-cdc/blob/master/README.md)
- Closest entry: Debezium. Adds: declarative end-to-end pipelines (source, transform, sink) without Kafka. Apache Flink itself is already listed in Stream Processing (README line 493); this is a separate repository and product.
- Draft: `- [Apache Flink CDC](https://github.com/apache/flink-cdc) - Streaming data integration tool built on Apache Flink that captures database changes and syncs whole databases through declarative YAML pipelines with schema evolution.`

**2. Google Cloud Datastream: recommend, confidence high**
- Commercial, serverless CDC and replication service. Sources include MySQL, PostgreSQL, AlloyDB, Oracle, SQL Server; destinations include BigQuery, Cloud SQL, Cloud Storage, Spanner. No deprecation notice — [product page](https://cloud.google.com/datastream)
- Active: 2026 release notes list Spanner as a source and preview support for Salesforce Marketing Cloud, ServiceNow, Dataverse and Workday — [release notes](https://docs.cloud.google.com/datastream/docs/release-notes) (search extract)
- Google is among the vendors in the Gartner Magic Quadrant for Data Integration Tools, 2026-11-02 — [Gartner abstract](https://www.gartner.com/en/documents/8583473) (search extract). This is vendor-level recognition.
- Closest entry: AWS Database Migration Service. Adds: the Google Cloud counterpart.
- Draft: `- [Google Cloud Datastream](https://cloud.google.com/datastream) - Serverless change data capture and replication service that streams changes from operational databases into BigQuery, Cloud Storage, and other Google Cloud destinations.`

**3. Canal: recommend, confidence medium**
- Open source, Apache-2.0, 29.7k stars, no archive notice. The README is mainly Chinese — [GitHub](https://github.com/alibaba/canal)
- Last release 1.1.8, 2025-01-16, so older than 12 months — [tags](https://github.com/alibaba/canal/tags). It passes on commits: latest 2026-12-10, several in December 2026 — [commits](https://github.com/alibaba/canal/commits/master)
- English documentation exists but is partial: [Introduction](https://github.com/alibaba/canal/wiki/Introduction) is in English, and the [wiki](https://github.com/alibaba/canal/wiki/Home) lists an English Developer Guide and Docker QuickStart (those two not opened)
- Closest entry: Maxwell's daemon. Adds: a client/server model with ZooKeeper-based high availability. It has far more stars than any entry now in the category.
- Draft: `- [Canal](https://github.com/alibaba/canal) - MySQL binlog subscription and consumption platform from Alibaba that acts as a replica and delivers row changes to clients, databases, and Kafka.`

**4. pgstream: optional, confidence medium**
- Open source, Apache-2.0, 1.2k stars — [GitHub](https://github.com/xataio/pgstream). Latest v1.7.0, 2026-12-11 — [tags](https://github.com/xataio/pgstream/tags). First tag v0.1.0, 2024-07-11 — [old tags](https://github.com/xataio/pgstream/tags?after=v0.5.0)
- Replicates DDL as well as data; targets PostgreSQL, Kafka, Elasticsearch/OpenSearch and webhooks; column anonymisation — [README](https://github.com/xataio/pgstream/blob/main/README.md)
- Closest entries: Sequin, PeerDB. Adds: schema-change (DDL) replication and anonymisation. Weak point: the category already has two Postgres-first tools.
- Draft: `- [pgstream](https://github.com/xataio/pgstream) - PostgreSQL CDC tool and library that replicates both data and schema changes to PostgreSQL, Kafka, search engines, and webhooks.`

**5. SymmetricDS: optional, confidence medium**
- Open source, AGPL-3.0, 882 stars; bi-directional database replication and file synchronisation — [GitHub](https://github.com/JumpMind/symmetric-ds). Latest 3.18.5, 2026-12-07 — [tags](https://github.com/JumpMind/symmetric-ds/tags). First seen: 3.9.11, 2018-08-13 — [old tags](https://github.com/JumpMind/symmetric-ds/tags?after=3.10.0)
- Builds after 3.18.3 are published to the vendor's Maven repository, not Maven Central; a paid Pro edition adds the web UI and clustering — [README](https://github.com/JumpMind/symmetric-ds/blob/release/3.18/README.md)
- Closest entry: Oracle GoldenGate (its bi-directional replication use). Adds: open source multi-site, two-way replication over unreliable networks.
- Draft: `- [SymmetricDS](https://github.com/JumpMind/symmetric-ds) - Database-agnostic replication software for bi-directional, multi-site synchronization with conflict resolution over intermittent networks.`

### Inferences
- If only two are added, choose Flink CDC and Datastream.

### Gaps
- Star authenticity not checked. SymmetricDS log-based versus trigger-based capture not verified, so do not call it log-based.

## Which analogues are missing: Data Integration

### Takeaway
The clearest gaps are the hyperscaler services (AWS Glue, Azure Data Factory) and Apache Hop, the Kettle fork. Matillion and CData Sync are analyst-backed. ingestr is optional because of its licence.

### Cited Findings

The 2026 Gartner Magic Quadrant for Data Integration Tools (2026-11-02) names 19 vendors: Ab Initio, AWS, Boomi, CData Software, Denodo, Fivetran, Google, IBM, K2view, Matillion, Microsoft, Oracle, Precisely, Qlik, Safe Software, Salesforce, SAP, SnapLogic, Workato — [Gartner abstract](https://www.gartner.com/en/documents/8583473) (search extract)

**1. Apache Hop: recommend, confidence high**
- Open source, Apache-2.0, 1.6k stars — [GitHub](https://github.com/apache/hop). Latest tag 2.20.0-rc1, 2026-10-27 — [tags](https://github.com/apache/hop/tags); release 2.20 is announced on the [Hop blog](https://hop.apache.org/blog/) (search extract; exact GA date not verified)
- Started in 2019 as a fork of Kettle, top-level Apache project since January 2022 — [TechTarget](https://www.techtarget.com/searchdatamanagement/news/252512339/Apache-Hop-data-orchestration-hits-open-source-milestone), [Hop blog](https://hop.apache.org/blog/2022/01/hop-graduation/) (search extracts)
- Closest entry: Pentaho Data Integration. Adds: Apache-governed successor line with an importer for Kettle jobs — [New Stack / Hop docs](https://thenewstack.io/apache-hop-harnesses-metadata-to-create-visual-data-pipelines/) (search extract; which of the two sources states the importer was not confirmed)
- Draft: `- [Apache Hop](https://github.com/apache/hop) - Visual, metadata-driven data orchestration platform that began as a fork of Kettle, for designing and running data pipelines and workflows.`

**2. Azure Data Factory: recommend, confidence high**
- Commercial managed ETL/ELT and data integration service; can run SSIS packages — [Microsoft Learn](https://learn.microsoft.com/azure/data-factory/introduction), [REST overview](https://learn.microsoft.com/rest/api/datafactory/)
- Microsoft calls Data Factory in Microsoft Fabric "the next generation" and advises newcomers to start there; I saw no retirement date — [Microsoft Learn](https://learn.microsoft.com/azure/data-factory/introduction)
- Vendor is in the 2026 Gartner list above. Closest entry: Microsoft SSIS. Adds: Microsoft's cloud service; only the on-premises tool is listed today.
- Draft: `- [Azure Data Factory](https://azure.microsoft.com/products/data-factory) - Managed cloud service for building ETL, ELT, and hybrid data integration pipelines, with support for running SSIS packages.`

**3. AWS Glue: recommend, confidence high**
- Commercial serverless data integration: ETL/ELT, batch and streaming, Data Catalog, Spark and Python — [AWS](https://aws.amazon.com/glue/), [docs](https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html) (search extracts). Vendor is in the 2026 Gartner list.
- Only "AWS Glue Schema Registry" is listed now (README line 465, Schema Registry). Closest entries: IBM DataStage, Informatica PowerCenter. Adds: AWS-native serverless ETL.
- Draft: `- [AWS Glue](https://aws.amazon.com/glue/) - Serverless data integration service for discovering, transforming, and loading data with batch and streaming ETL jobs and a central data catalog.`

**4. Matillion: recommend, confidence medium-high**
- Commercial. Named a Visionary in the 2026 Gartner Magic Quadrant for Data Integration Tools (Challenger in 2025) — [Matillion](https://www.matillion.com/research-reports/gartner-magic-quadrant-report-2025) (search extract)
- The Data Productivity Cloud is now called Maia Foundation; 150+ connectors, orchestration, for Snowflake, Databricks, BigQuery, Redshift — [Matillion products](https://www.matillion.com/products) (search extract)
- Closest entries: Fivetran, Hevo. Adds: visual transformation that runs in the cloud warehouse. Branding is changing, so link to the home page.
- Draft: `- [Matillion](https://www.matillion.com/) - Cloud data integration platform for building and orchestrating ELT pipelines on Snowflake, Databricks, BigQuery, and Redshift.`

**5. CData Sync: recommend, confidence medium-high**
- Commercial. ETL, ELT, reverse ETL and CDC; on-premises or cloud — [CData Sync](https://www.cdata.com/sync/) (search extract)
- CData is a Challenger in the 2026 Gartner Magic Quadrant for Data Integration Tools — [CData press release](https://www.cdata.com/company/press/cdata-challenger-2026-gartner-magic-quadrant-data-integration-tools/) (search extract)
- CData Arc is already listed twice (ESB and MFT); Sync is a different product. Closest entries: Fivetran, Stitch. Adds: self-hosted replication plus reverse ETL.
- Draft: `- [CData Sync](https://www.cdata.com/sync/) - Data replication platform that runs ETL, ELT, reverse ETL, and CDC pipelines on-premises or in the cloud.`

**6. ingestr: optional, confidence medium**
- 4.1k stars — [GitHub](https://github.com/bruin-data/ingestr). Latest v1.1.104, 2026-12-21 — [tags](https://github.com/bruin-data/ingestr/tags). First seen: v0.0.8, 2024-02-25 — [old tags](https://github.com/bruin-data/ingestr/tags?after=v0.2.0)
- Source-available under Functional Source License 1.1 (each version becomes Apache-2.0 after two years), not open source — [README](https://github.com/bruin-data/ingestr/blob/main/README.md)
- Closest entry: Sling, so partly redundant. Adds: one-command copy with append, merge and delete+insert loading, and CDC for several databases.
- Draft: `- [ingestr](https://github.com/bruin-data/ingestr) - Source-available command-line tool that copies data between databases and SaaS sources with a single command, including incremental loading.`

### Inferences
- Reverse ETL tools do not fit the category text, which describes loading "into data warehouses or other data storage systems". CData Sync covers reverse ETL without a scope change.
- Reserve: FME by Safe Software. The vendor is in the 2026 list, and was a Niche Player in 2025 ([Safe](https://www.safe.com/press-releases/safe-software-recognized-as-a-niche-player-in-the-2025-gartner-magic-quadrant-for-data-integration-tools/), search extract). Its spatial-data focus fills a real niche; I did not check the product page in depth.

### Gaps
- Exact GA date of Hop 2.20 and the 2026 quadrant positions of AWS and Microsoft: not verified.

## Which analogues are missing: Data Mapping Solution

### Takeaway
jq is the clear addition. MapStruct is a reasonable second if the maintainer accepts code-level object mapping. I found no visual or commercial mapper worth proposing.

### Cited Findings

**1. jq: recommend, confidence high**
- Open source, MIT, 36.6k stars — [GitHub](https://github.com/jqlang/jq). Latest 1.8.2, 2026-06-20; tags back to 2018 on the first page — [tags](https://github.com/jqlang/jq/tags)
- Closest entries: JSLT and JSONata. The list already describes JSLT as "inspired by jq" (README line 294), but jq itself is missing. Adds: the reference JSON transformation language, usable from the command line and scripts.
- Draft: `- [jq](https://github.com/jqlang/jq) - Lightweight command-line JSON processor with its own language for filtering, mapping, and transforming structured data.`

**2. MapStruct: optional, confidence medium**
- Open source, Apache-2.0, 7.7k stars; annotation processor that generates type-safe bean mappers — [GitHub](https://github.com/mapstruct/mapstruct). Latest 1.7.0, 2026-12-25 — [tags](https://github.com/mapstruct/mapstruct/tags). First tag 2013-06-02 — [old tags](https://github.com/mapstruct/mapstruct/tags?after=1.0.0.Beta1)
- Closest entry: JOLT (Java mapping library), but not a direct analogue: it maps Java objects, not documents. Adds: compile-time mapping between DTOs and canonical models in Java services.
- Draft: `- [MapStruct](https://github.com/mapstruct/mapstruct) - Java annotation processor that generates type-safe mappers between object models at compile time.`

### Inferences
- Accepting MapStruct opens the door to .NET object mappers. Mapperly (Apache-2.0, 4.2k stars) would be the best of them; its last stable release is 4.3.1, 2025-12-09, with 5.0 previews up to 2026-12-17 — [GitHub](https://github.com/riok/mapperly), [tags](https://github.com/riok/mapperly/tags), [older tags](https://github.com/riok/mapperly/tags?after=v5.0.0-next.0). I would not add it now.

### Gaps
- Commercial graphical mappers comparable to Altova MapForce (Liquid Data Mapper, Stylus Studio): one search returned nothing usable; not evaluated.

## Which analogues are missing: Master Data Management

### Takeaway
This category has the largest gap. Two 2026 Gartner Leaders, Semarchy and Profisee, are missing, and there is no source-available or open source entry. Recommend Semarchy, Profisee, Ataccama, Pimcore and Zingg; CluedIn, Tamr and AtroCore are optional.

### Cited Findings

The Gartner Magic Quadrant for MDM Solutions returned on 2026-04-06. Vendors named in the abstract: Ataccama, Boomi, CluedIn, Gaine Technology, IBM, PiLog Group, Pimcore, Precisely, Profisee, Prospecta Software, Reltio, Salesforce (Informatica), SAP, Semarchy, Stibo Systems, Syncari, Syndigo, Tamr, TIBCO, Viamedici — [Gartner abstract](https://www.gartner.com/en/documents/7683461) (search extract). Quadrant positions below are vendor statements.

**1. Semarchy xDM: recommend, confidence high**
- Commercial. Leader in the 2026 Gartner MQ — [Semarchy press release](https://semarchy.com/press-releases/semarchy-named-a-leader-in-the-2026-gartner-magic-quadrant-for-master-data-management/) (search extract)
- Supports registry, consolidation, coexistence and centralized styles across domains — [xDM](https://www.semarchy.com/xdm/) (search extract). Also a Snowflake Native App — [Semarchy](https://semarchy.com/press-releases/semarchy-xdm-now-available-as-snowflake-native-app/) (search extract)
- Closest entries: Stibo MDM, TIBCO EBX.
- Draft: `- [Semarchy xDM](https://www.semarchy.com/xdm/) - Multi-domain MDM platform supporting registry, consolidation, coexistence, and centralized styles, with data quality and governance.`

**2. Profisee: recommend, confidence high**
- Commercial. Leader in the 2026 Gartner MQ — [Profisee press release](https://profisee.com/press-release/profisee-named-a-leader-in-the-2026-gartner-magic-quadrant-for-master-data-management-solutions/) (search extract)
- Native Microsoft Fabric integration, works with Purview and Azure Data Factory. Profisee also states that Microsoft retired Master Data Services without a native replacement — [Profisee on Azure](https://profisee.com/solutions/microsoft-enterprise/azure/) (search extract)
- Closest entry: Reltio. Adds: MDM for the Microsoft stack.
- Draft: `- [Profisee](https://profisee.com/profisee-master-data-management-platform/) - Multi-domain MDM platform with native Microsoft Fabric integration and no-code tools for data stewards.`

**3. Ataccama ONE: recommend, confidence medium-high**
- Commercial. Included in the 2026 MDM MQ (abstract above); position not verified. Leader in the 2026 Augmented Data Quality MQ — [IT Brief](https://itbrief.com.au/story/ataccama-named-leader-in-2026-gartner-data-quality-mq) (search extract)
- MDM 17.2 added headless MDM through a REST API and an MCP server, 2026-10-28 — [Ataccama](https://www.ataccama.com/news/ataccama-launches-headless-mdm-to-bring-trusted-golden-records-and-data-stewardship-work-into-agentic-workflows) (search extract)
- Closest entry: Informatica Multidomain MDM. Adds: MDM built on a data quality engine.
- Draft: `- [Ataccama ONE](https://www.ataccama.com/platform) - Data management platform that combines multi-domain MDM with data quality, stewardship, and API access to golden records.`

**4. Pimcore: recommend, confidence medium**
- 3.9k stars, licensed under the Pimcore Open Core License; described as a platform for PIM, MDM, CDP and DAM — [GitHub](https://github.com/pimcore/pimcore). Latest v2026.4.0, 2026-12-15 — [tags](https://github.com/pimcore/pimcore/tags). Included in the 2026 MDM MQ (abstract above).
- Not open source: free production use only up to EUR 5 million group revenue — [licence](https://github.com/pimcore/pimcore/blob/2026.x/LICENSE.md)
- Closest entry: Stibo MDM. Adds: self-hosted, source-available MDM with PIM. Product data is its main focus.
- First release date not verified.
- Draft: `- [Pimcore](https://github.com/pimcore/pimcore) - Source-available data management platform that combines MDM, product information management, and digital asset management.`

**5. Zingg: recommend, confidence medium**
- Open source, AGPL-3.0, 1.3k stars; "entity resolution, identity resolution, master data management and deduplication" — [GitHub](https://github.com/zinggAI/zingg). v0.7.0, 2026-08-10; tags to 2026-12-17; oldest tag seen 2026-02-12 — [tags](https://github.com/zinggAI/zingg/tags). An older 0.3.0 release exists without a year — [releases](https://github.com/zinggAI/zingg/releases?page=2). So it is older than six months.
- Closest entry: Reltio (matching part). Adds: an open source matching engine that runs on Spark. It does not provide a full MDM hub.
- Draft: `- [Zingg](https://github.com/zinggAI/zingg) - Open-source, ML-based entity resolution tool that matches and deduplicates customer, supplier, and other master records at scale on Spark.`

**6. Optional**
- CluedIn, commercial, confidence medium: Visionary in the 2026 MDM MQ — [CluedIn](https://www.cluedin.com/resources/articles/master-data-management-is-becoming-something-bigger) (search extract). Draft: `- [CluedIn](https://www.cluedin.com/) - Cloud MDM platform for integrating, cleaning, and governing master data across domains.` (product description not checked in detail)
- Tamr, commercial, confidence medium: named in the 2026 MDM MQ abstract; position not verified. Draft: `- [Tamr](https://www.tamr.com/) - AI-native MDM platform for entity resolution and golden record management.` ("AI-native" is Tamr's own term)
- AtroCore, GPL-3.0, confidence low-medium: 254 stars, just over the limit; describes itself as an MDM system — [GitHub](https://github.com/atrocore/atrocore). Tags to 2026-12-24 — [tags](https://github.com/atrocore/atrocore/tags); first seen 2021-06-25 — [old tags](https://github.com/atrocore/atrocore/tags?after=1.3.0). Native ERP and e-commerce connectors are paid modules — [README](https://github.com/atrocore/atrocore/blob/master/README.md). It is the only fully open source MDM hub I found. Draft: `- [AtroCore](https://github.com/atrocore/atrocore) - Open-source data platform for master data and product data management with a configurable data model, REST API, and import and export feeds.`

### Inferences
- Adding all eight would double the category. Suggested order: Semarchy, Profisee, Ataccama, Pimcore, Zingg.

### Gaps
- Forrester Wave: MDM Solutions, Q2 2025 covers 12 vendors ([Forrester](https://www.forrester.com/blogs/live-the-forrester-wave-master-data-management-solutions-q2-2025), search extract); I could not get the vendor list.

## Which popular names were checked and rejected

### Takeaway
Most rejections are for licence, scope, missing English documentation or overlap.

### Cited Findings
- **Supabase ETL** (CDC): Apache-2.0, 2.4k stars, commits to 2026-12-23 — [GitHub](https://github.com/supabase/etl), [commits](https://github.com/supabase/etl/commits/main). No versioned release yet — [README](https://github.com/supabase/etl/blob/main/README.md). Reconsider after the first release.
- **wal-listener** (CDC): 472 stars, v2.11.0 on 2026-04-22 — [GitHub](https://github.com/ihippik/wal-listener), [tags](https://github.com/ihippik/wal-listener/tags). Passes the limits, but overlaps with Sequin and pgstream.
- **TiCDC / TiFlow** (CDC): 467 stars, TiDB only, new architecture moved to another repository — [GitHub](https://github.com/pingcap/tiflow)
- **Quest SharePlex** (CDC): active, 12.3 notes revised 2026-05-18 — [Quest](https://support-public.cfm.quest.com/82654_SharePlex_12.3_ReleaseNotes.pdf) (search extract). No analyst recognition found.
- **Precisely Connect** (CDC): vendor is in both 2026 Gartner reports; covers Db2 for z/OS and IMS — [Microsoft](https://learn.microsoft.com/azure/architecture/example-scenario/mainframe/mainframe-replication-precisely-connect) (search extract). Overlaps with IBM Data Replication; possible reserve for mainframe CDC.
- **DataX** (Data Integration): 17.4k stars, commits on 2026-12-28 — [GitHub](https://github.com/alibaba/DataX), [commits](https://github.com/alibaba/DataX/commits/master). README is mainly Chinese and I found no English documentation; SeaTunnel covers the job.
- **OLake** (Data Integration): Apache-2.0, 2.8k stars, v1.3.2 on 2026-12-24, renamed to olake-go — [GitHub](https://github.com/datazip-inc/olake-go), [tags](https://github.com/datazip-inc/olake/tags). Loads only to Apache Iceberg and Parquet, so closer to lakehouse analytics.
- **CloudQuery** (Data Integration): 6.6k stars, active, but now positioned as a cloud asset inventory, with part of the code closed — [README](https://github.com/cloudquery/cloudquery/blob/main/README.md)
- **Embulk** (Data Integration): 1.8k stars; newest commits (September 2026) are mostly dependency and CI updates — [GitHub](https://github.com/embulk/embulk), [commits](https://github.com/embulk/embulk/commits/master). Weak momentum.
- **TapData** (Data Integration): 663 stars, Apache-2.0, commits to 2026-12-15 — [GitHub](https://github.com/tapdata/tapdata), [commits](https://github.com/tapdata/tapdata/commits/main). Overlaps with SeaTunnel and InLong; no clear gap.
- **Google Cloud Data Fusion** (Data Integration): supported — [version policy](https://docs.cloud.google.com/data-fusion/docs/version-support-policy) (search extract). Left out to avoid listing every cloud service; Datastream is the better Google entry.
- **SnapLogic, Boomi, Workato**: listed or better placed under iPaaS. **Kestra** and **Redpanda Connect**: already listed in other categories.
- **AutoMapper** (Mapping): 10.2k stars, but versions 16.2.0 and later read a licence key — [GitHub](https://github.com/AutoMapper/AutoMapper). Licence terms not verified.
- **Mapster** (Mapping): 5.2k stars, MIT — [GitHub](https://github.com/MapsterMapper/Mapster). In-process .NET object copying, out of scope.
- **yq** (16.5k, v4.55.1 on 2026-12-13) and **dasel** (8.2k, v3.12.1 on 2026-12-11) (Mapping): active, but mainly config and file query tools; jq covers the class — [yq](https://github.com/mikefarah/yq), [yq tags](https://github.com/mikefarah/yq/tags), [dasel](https://github.com/TomWright/dasel), [dasel tags](https://github.com/TomWright/dasel/tags)
- **JMESPath** (Mapping): 2.5k stars — [GitHub](https://github.com/jmespath/jmespath.py). A query language more than a mapping tool; release date not verified.
- **Saxon-HE** (Mapping): 179 stars, below the limit — [GitHub](https://github.com/Saxonica/Saxon-HE). Could qualify as an essential XSLT niche tool, but its last release date is not verified.
- **Splink** (MDM): MIT, 2.7k stars, v5.0.0 on 2026-09-28 — [GitHub](https://github.com/moj-analytical-services/splink), [tags](https://github.com/moj-analytical-services/splink/tags). Good library, but its README does not mention MDM; Zingg fits the category better.
- **Syndigo** (MDM): in the MDM MQ abstract, but its own 2026 claim is Leader for PIM — [Syndigo](https://syndigo.com/reports/gartner-magic-quadrant-mdm/) (search extract)
- **artie-labs/transfer** (CDC), **Multiwoven** and **rudder-server** (reverse ETL): the repository URLs I tried returned 404. Not evaluated; the correct URLs may differ.

### Inferences
- Denodo and K2view (Gartner 2026) look closer to data virtualisation and data products than to the listed ETL tools; I did not research them.

### Gaps
- Not evaluated: Ab Initio, SAP data integration products, Hightouch, Streamkap, BladePipe, Skyvia, Keboola.

## Side finding: problems with listed entries

### Takeaway
One listed entry in my categories fails the maintenance rule.

### Cited Findings
- **AtlasMap**: newest commit on main is 2025-06-16, more than 12 months ago — [commits](https://github.com/atlasmap/atlasmap/commits/main). The README already calls Kaoto its successor. Candidate for removal.
- **Maxwell's daemon** is healthy: v1.48.0 on 2026-11-29 — [tags](https://github.com/zendesk/maxwell/tags)

### Inferences
- Oracle, SAS and Teradata, which have MDM entries in the list, are not among the vendors in the 2026 Gartner MDM abstract. That alone does not prove the products are discontinued.

### Gaps
- Teradata MDM: one search found neither an end-of-life notice nor proof of active development.
