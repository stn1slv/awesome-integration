# Workflow Engine, BPM, Business Rules Engine, RPA, Self-Service Integration: new candidates

Method and limits (all values seen 2026-12-28):
- GitHub stars are the rounded numbers on the public repo page. Release dates come from the public `releases.atom`, tags or commits pages. "Exists since" is the oldest commit I saw through a date-filtered commits page, so it is usually an upper bound ("created no later than"), not the exact creation date.
- gartner.com, forrester.com, servicenow.com and upstash.com do not resolve from this session (network policy). Everything about analyst reports and commercial product pages comes from **web search result text, not from opened pages**. Such facts are marked [search]. Open the page before merging.
- None of the recommended names occurs in README.md (whole file searched) or in the past proposals and removals in repo_history.md. Star history was not checked for artificial growth; the repo's own PR check does that.

## Which analogues are missing in Workflow Engine?

### Takeaway
Four strong additions even with a strict bar: Operaton, DBOS Transact, Hatchet, Apache DolphinScheduler. Trigger.dev, Workflow Core and Azure Durable Functions are valid second-tier options.

### Cited Findings

**1. Operaton. Confidence: high**
- 560 stars, Apache-2.0, native BPMN 2.0 engine on the JVM, evolved from the Camunda 7 community codebase, compatible REST API, schema and BPMN/DMN models, not archived — [repo](https://github.com/operaton/operaton)
- v2.2.3 on 2026-12-18, v2.3.0-M1 the same day — [releases feed](https://github.com/operaton/operaton/releases.atom)
- First stable 1.0.0 on 2025-11-07 (year inferred from the notes), API-compatible with Camunda 7.24 — [v1.0.0 notes](https://github.com/operaton/operaton/releases/tag/v1.0.0)
- Fork started in 2024, per the same v1.0.0 notes.
- Closest to: Camunda, Flowable, Activiti. Adds: a maintained open source path for Camunda 7 users; the listed Camunda entry describes the Zeebe-based engine only.
- Draft: `- [Operaton](https://github.com/operaton/operaton) - Community-maintained fork of Camunda 7 that provides an open-source BPMN 2.0 and DMN engine embeddable in Java applications.`

**2. DBOS Transact. Confidence: high**
- Python repo: 1.8k stars, MIT, "Database-Backed Durable Python Workflows" — [repo](https://github.com/dbos-inc/dbos-transact-py). TypeScript repo: 1.5k stars, MIT — [repo](https://github.com/dbos-inc/dbos-transact-ts)
- 3.9.0 on 2026-12-18 — [releases feed](https://github.com/dbos-inc/dbos-transact-py/releases.atom)
- Initial commit 2024-07-19 — [commits](https://github.com/dbos-inc/dbos-transact-py/commits/main?until=2024-07-31)
- Library, no separate server; workflow state, queues and schedules are kept in Postgres; has a Kafka consumer decorator — [README](https://github.com/dbos-inc/dbos-transact-py)
- Closest to: Temporal, Restate, Inngest. Adds: durable execution as an embedded library with only Postgres behind it.
- Draft: `- [DBOS Transact](https://github.com/dbos-inc/dbos-transact-py) - Lightweight durable execution library that checkpoints workflows, queues, and schedules in Postgres without a separate orchestration server.`

**3. Hatchet. Confidence: high**
- 8.5k stars, MIT, not archived — [repo](https://github.com/hatchet-dev/hatchet)
- Engine v0.126.7 on 2026-12-23, SDK releases on 2026-12-24 — [releases feed](https://github.com/hatchet-dev/hatchet/releases.atom)
- Exists since no later than 2024-01-15 — [commits](https://github.com/hatchet-dev/hatchet/commits/main?until=2024-01-31)
- Postgres as durability layer; SDKs for Python, TypeScript, Go, Ruby; DAGs, durable tasks, concurrency and rate limits — [README](https://github.com/hatchet-dev/hatchet)
- Closest to: Temporal, Inngest. Adds: task queue plus DAGs plus durable tasks in one self-hosted service.
- Draft: `- [Hatchet](https://github.com/hatchet-dev/hatchet) - Orchestration engine for background tasks and durable workflows built on Postgres, with DAGs, concurrency control, and SDKs for Python, TypeScript, Go, and Ruby.`

**4. Apache DolphinScheduler. Confidence: high on facts, medium on need**
- 14.6k stars, Apache-2.0, not archived — [repo](https://github.com/apache/dolphinscheduler)
- 3.4.2 and 3.4.3, feed entries dated 2026-09-10 — [releases feed](https://github.com/apache/dolphinscheduler/releases.atom)
- Exists since no later than 2019-04-28 — [commits](https://github.com/apache/dolphinscheduler/commits/dev?until=2019-04-30)
- Closest to: Apache Airflow, Azkaban. Adds: low-code workflow building ("create high performance workflow with low-code"), where Airflow, Dagster and Prefect are code-first.
- Draft: `- [Apache DolphinScheduler](https://github.com/apache/dolphinscheduler) - Distributed data orchestration platform for building, scheduling, and monitoring workflows with a low-code approach.`

**Second tier**
- **Trigger.dev** (medium-high): 17.0k stars, Apache-2.0, "build and deploy durable AI agents and workflows" — [repo](https://github.com/triggerdotdev/trigger.dev); v4.9.10 on 2026-12-18 — [feed](https://github.com/triggerdotdev/trigger.dev/releases.atom); commits from 2022-12-30 or earlier — [commits](https://github.com/triggerdotdev/trigger.dev/commits/main?until=2022-12-31). Closest to Inngest. Weak point: positioning moves toward AI agents. Draft: `- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) - Open-source platform for building and deploying durable background workflows in TypeScript.` (JavaScript/TypeScript SDK and self-hosting via Docker Compose or Helm confirmed in the README.)
- **Workflow Core** (medium): 5.9k stars, MIT, embeddable .NET engine for long-running stateful processes — [repo](https://github.com/danielgerlag/workflow-core); v3.23.0 on 2026-12-08, five releases since August 2026, v3.9.0 already in 2023 — [feed](https://github.com/danielgerlag/workflow-core/releases.atom). Closest to Elsa Core, so partly redundant. Draft: `- [Workflow Core](https://github.com/danielgerlag/workflow-core) - Lightweight, embeddable .NET workflow engine for long-running, stateful processes.`
- **Azure Durable Functions** (medium): 767 stars, MIT — [repo](https://github.com/Azure/azure-functions-durable-extension); v3.21.0 on 2026-12-16 — [feed](https://github.com/Azure/azure-functions-durable-extension/releases.atom); documented by Microsoft with the managed Durable Task Scheduler — [docs](https://learn.microsoft.com/azure/durable-task/scheduler/durable-task-scheduler). Creation date not verified. Closest to AWS Step Functions and Google Cloud Workflows; the category has no Azure entry (Azure Logic Apps is listed under iPaaS). Draft: `- [Azure Durable Functions](https://github.com/Azure/azure-functions-durable-extension) - Extension of Azure Functions for writing stateful, fault-tolerant orchestrations as code in a serverless environment.`

### Inferences
- If only two are taken: Operaton (maintained home for Camunda 7 users) and DBOS (a deployment model not listed yet).
- Hatchet, Trigger.dev and Inngest overlap. One or two of the new names is enough.

### Gaps
- Exact repository creation dates are not visible on public pages.

## Which analogues are missing in Business Process Management?

### Takeaway
Bizagi is the clearest gap. The category has no open source entry; Joget is the best fit, ProcessMaker the alternative. ServiceNow and Nintex are possible, but their pages must be opened first.

### Cited Findings

**1. Bizagi (commercial). Confidence: high on recognition, medium on link**
- Strong Performer in The Forrester Wave: Digital Process Automation Software, Q3 2025 (announced 2025-08-21) [search] — [Bizagi newsroom](https://www.bizagi.com/resources/newsroom/bizagi-named-a-strong-performer-in-2025-digital-process-automation-report-by-independent-research-firm)
- In the vendor list of the Gartner MQ for Business Orchestration and Automation Technologies (BOAT), published 2025-10-15 [search] — [Gartner abstract](https://www.gartner.com/en/documents/7072898). An unofficial copy puts it as Niche Player; 2026 position not confirmed.
- Modeler (BPMN 2.0), Studio and an automation runtime [search] — [Bizagi help](https://help.bizagi.com/platform/en/process_automation.htm)
- Closest to: Appian, Pega Platform.
- Draft: `- [Bizagi](https://www.bizagi.com/) - Low-code process automation platform that turns BPMN process models into running enterprise applications.`

**2. Joget (open source, commercial editions exist). Confidence: medium-high**
- 619 stars, Community Edition GPLv3, combines app development, process automation and workflow management, not archived — [repo](https://github.com/jogetworkflow/jw-community)
- 9.1.4 on 2026-12-17, 9.2-BETA2 on 2026-12-18 — [tags](https://github.com/jogetworkflow/jw-community/tags). Commits from December 2024 seen — [commits](https://github.com/jogetworkflow/jw-community/commits/9.1-RELEASE?until=2024-12-31)
- Closest to: Appian, as an open source counterpart.
- Draft: `- [Joget](https://github.com/jogetworkflow/jw-community) - Open-source no-code/low-code platform that combines application development, business process automation, and workflow management.`

**3. ProcessMaker (open source core, commercial). Confidence: medium**
- 539 stars, AGPL-3.0, "ProcessMaker BPM Core"; workflow automation, forms, routing rules, REST API; self-hosting steps in the README — [repo](https://github.com/ProcessMaker/processmaker)
- v2026.17.9 on 2026-12-23 — [feed](https://github.com/ProcessMaker/processmaker/releases.atom); exists since no later than 2018-12-21 — [commits](https://github.com/ProcessMaker/processmaker/commits/develop?until=2018-12-31)
- Weak point: the README mentions separate enterprise packages; it is not clear how complete the open core is.
- Draft: `- [ProcessMaker](https://github.com/ProcessMaker/processmaker) - Open-source workflow and BPM suite with process design, form building, routing rules, and a REST API.`

**4. ServiceNow (commercial). Confidence: medium**
- Reports a Leader position in the Gartner BOAT MQ 2026, second year in a row (report published 2026-09-14) [search] — [ServiceNow](https://www.servicenow.com/workflow/news/leader-gartner-boat-magic-quadrant.html)
- The process automation product is Flow Designer / Workflow Studio on the ServiceNow AI Platform [search] — [docs](https://www.servicenow.com/docs/r/application-development/flow-designer.html)
- Question of scope: it is an IT service platform first.
- Draft: `- [ServiceNow Workflow](https://www.servicenow.com/products/workflow.html) - Enterprise workflow platform for designing, automating, and orchestrating processes across departments and systems.`

**5. Nintex (commercial). Confidence: medium-low**
- In the vendor list of the 2025 Gartner BOAT MQ [search] — [Gartner abstract](https://www.gartner.com/en/documents/7072898)
- Claims Strong Performer in a Forrester Wave, Q3 2026, titled "Agentic Process Orchestration Platforms" [search] — [iTWire](https://itwire.com/guest-articles/company-news/customer-growth-and-platform-innovation-advance-nintex-vision-for-agentic-business-orchestration). Boomi and UiPath call the Q3 2026 report "Adaptive Process Orchestration Software" — [Boomi](https://boomi.com/blog/boomi-forrester-wave-apos-2026/). Unresolved.
- Draft: `- [Nintex](https://www.nintex.com/) - Process automation platform that combines workflows, forms, documents, and RPA for business teams.`

### Inferences
- Bizagi plus Joget gives the best balance: one recognised commercial product and the first open source entry.

### Gaps
- Full vendor list and positions of the 2026 BOAT MQ: gartner.com not reachable. Creatio, Newgen and SAP not assessed further (a 2025 press release title calls Newgen a Niche Player — [CIO Dive](https://www.ciodive.com/press-release/20251103-newgen-recognized-as-a-niche-player-in-2025-gartner-magic-quadranttm-for-1/)).

## Which analogues are missing in Business Rules Engine?

### Takeaway
The biggest gap of the five categories: the three popular embeddable engines (Microsoft RulesEngine, json-rules-engine, NRules) are missing, while the listed .NET engine NxBRE has had no commit since 2015.

### Cited Findings

**1. Microsoft RulesEngine. Confidence: high**
- 4.4k stars, MIT, ".NET Rules Engine with extensive Dynamic expression support"; rules as JSON workflows with lambda expressions, kept in any store — [repo](https://github.com/microsoft/RulesEngine)
- Commits on 2026-12-18 — [commits](https://github.com/microsoft/RulesEngine/commits/main); last release in the feed is v6.0.0 (2025-06-04), v3.5.0 was in 2022 — [feed](https://github.com/microsoft/RulesEngine/releases.atom)
- Closest to: NxBRE, ZEN Engine.
- Draft: `- [RulesEngine (Microsoft)](https://github.com/microsoft/RulesEngine) - .NET library that keeps business rules outside the application code as JSON workflows with lambda expressions.`

**2. NRules. Confidence: high**
- 1.7k stars, MIT, Rete-based engine with an internal C# DSL — [repo](https://github.com/NRules/NRules)
- v1.0.5 on 2026-12-07; v0.9.0 in 2019 — [feed](https://github.com/NRules/NRules/releases.atom); commits on 2026-12-25 — [commits](https://github.com/NRules/NRules/commits)
- Closest to: Drools, NxBRE. Adds: a maintained Rete inference engine for .NET.
- Draft: `- [NRules](https://github.com/NRules/NRules) - Open-source production rules engine for .NET based on the Rete algorithm, with rules written in an internal C# DSL.`

**3. json-rules-engine. Confidence: medium-high**
- 3.2k stars, ISC, "A rules engine expressed in JSON" — [repo](https://github.com/CacheControl/json-rules-engine)
- Last commits 2026-02-16, including the bump to 7.3.2 — [commits](https://github.com/CacheControl/json-rules-engine/commits). The GitHub release feed stops at v6.5.0 (2023-11-10) and goes back to 2020 — [feed](https://github.com/CacheControl/json-rules-engine/releases.atom)
- Inside the 12-month window, but slow. Adds: the JavaScript ecosystem, not covered by a dedicated entry.
- Draft: `- [json-rules-engine](https://github.com/CacheControl/json-rules-engine) - JavaScript rules engine that evaluates business rules expressed as human-readable JSON.`

**4. InRule (commercial). Confidence: medium-high**
- In the vendor list of the first Gartner MQ for Decision Intelligence Platforms, 2026-01-26; position not found [search] — [Gartner abstract](https://www.gartner.com/en/documents/7363830)
- Leader in The Forrester Wave: AI Decisioning Platforms, Q2 2023 [search] — [press release](https://silicon.co.uk/press-release/inrule-named-a-leader-in-ai-decisioning-by-independent-research-firm)
- SaaS, hybrid, self-hosted; in-process execution on JavaScript and .NET; Salesforce and Dynamics connectors [search] — [InRule](https://inrule.com/?p=22976)
- Closest to: Progress Corticon, IBM ODM.
- Draft: `- [InRule](https://inrule.com/) - Decision automation platform for authoring, testing, and running business rules without code, with connectors for Salesforce and Microsoft Dynamics 365.`

**5. Sapiens Decision (commercial). Confidence: medium**
- Visionary in the 2026 Gartner MQ for Decision Intelligence Platforms, one of 17 vendors [search] — [Sapiens](https://sapiens.com/newsroom/sapiens-named-a-visionary-in-2026-gartner-magic-quadrant-for-decision-intelligence-platforms/)
- No-code decision modelling, deployment and monitoring, same source. Product page link not verified.
- Draft (link to check): `- [Sapiens Decision](https://sapiens.com/) - No-code decision management platform for modeling, deploying, and monitoring business decision logic.`

**Reserve: RuleGo** (medium-low): 1.7k stars, Apache-2.0, "component orchestration rule engine framework for Go", English docs — [repo](https://github.com/rulego/rulego); v1.1.0 on 2026-12-21 — [feed](https://github.com/rulego/rulego/releases.atom); exists since no later than 2023-10-18 — [commits](https://github.com/rulego/rulego/commits/main?until=2023-10-31). Closer to event flow processing (Node-RED style) than to a classic BRMS.

### Inferences
- NRules and RulesEngine could replace NxBRE.

### Gaps
- Decisions (decisions.com): listed as Challenger in the same Gartner MQ according to search text — [vendor page](https://decisions.com/analyst-recognition). Not opened; possible reserve.

## Which analogues are missing in Robotic Process Automation?

### Takeaway
RPA Framework is the strongest candidate. SAP Build Process Automation and UI.Vision are good. AstronRPA is promising but young.

### Cited Findings

**1. RPA Framework (rpaframework). Confidence: high**
- 1.6k stars, Apache-2.0, libraries for RPA with Robot Framework and Python: browser, Windows desktop, SAP, Excel, PDF, email, Salesforce and others — [repo](https://github.com/robocorp/rpaframework)
- 34.1.1 on 2026-12-21 — [tags](https://github.com/robocorp/rpaframework/tags); initial commit 2020-03-30 — [commits](https://github.com/robocorp/rpaframework/commits/master?until=2020-03-31)
- The repo is still under `robocorp`, but a PyPI maintainer and recent commits refer to Sema4.ai — [PyPI](https://pypi.org/project/rpaframework/), [commits](https://github.com/robocorp/rpaframework/commits). Acquisition details not checked.
- Closest to: Robot Framework (listed), which has a wider testing focus.
- Draft: `- [RPA Framework](https://github.com/robocorp/rpaframework) - Collection of open-source Python and Robot Framework libraries for automating browsers, desktop applications, SAP, Excel, PDF, and email.`

**2. SAP Build Process Automation (commercial). Confidence: medium-high**
- SAP is a Challenger in the Gartner MQ for RPA 2025, 13 vendors evaluated [search] — [SAP](https://www.sap.com/resources/gartner-magic-quadrant-robotic-process-automation); also Challenger in 2024 [search] — [SAP News](https://news.sap.com/2024/09/sap-a-challenger-2024-gartner-magic-quadrant-for-rpa/)
- Workflow orchestration plus attended and unattended bots [search] — [product page, UK](https://www.sap.com/uk/products/technology-platform/process-automation.html)
- The 2026 RPA MQ came out on 2026-06-24 [search] — [Gartner abstract](https://www.gartner.com/en/documents/8049333); SAP's 2026 position not found.
- Draft: `- [SAP Build Process Automation](https://www.sap.com/products/technology-platform/process-automation.html) - Low-code solution that combines workflow orchestration with attended and unattended RPA bots for SAP and non-SAP processes.` (Global URL derived from regional ones; check it.)

**3. UI.Vision RPA. Confidence: medium-high**
- 2.1k stars, AGPL-3.0 licence file, browser and desktop automation with an MCP server — [repo](https://github.com/A9T9/RPA)
- V10.0.276 on 2026-09-21 — [feed](https://github.com/A9T9/RPA/releases.atom); exists since no later than 2018-10-30 — [commits](https://github.com/A9T9/RPA/commits/master?until=2021-12-31)
- Closest to: TagUI. Adds: a browser extension with visual (image and OCR) automation.
- Draft: `- [UI.Vision RPA](https://github.com/A9T9/RPA) - Open-source browser extension for web and desktop automation with macro recording, OCR, and image recognition.` (Recording, OCR and image recognition confirmed in the README; desktop automation needs the extra XModules component.)

**4. AstronRPA (iFLYTEK). Confidence: medium**
- 5.3k stars, Apache-2.0, "Agent-ready RPA suite", English README and docs — [repo](https://github.com/iflytek/astron-rpa)
- v1.1.9 on 2026-12-24 — [feed](https://github.com/iflytek/astron-rpa/releases.atom); exists since no later than 2025-10-13 — [commits](https://github.com/iflytek/astron-rpa/commits/main?until=2025-10-31)
- Caution: 5.3k stars but only 23 watchers after a bit more than a year. Real issues and users are visible — [issues](https://github.com/iflytek/astron-rpa/issues). Check star history first.
- Closest to: OpenRPA.
- Draft: `- [AstronRPA](https://github.com/iflytek/astron-rpa) - Open-source RPA suite from iFLYTEK with ready-made automation components for desktop and web applications.`

### Inferences
- TagUI's README says AI Singapore has discontinued maintenance and support, so a maintained open source replacement is useful — [TagUI](https://github.com/aisingapore/TagUI)

### Gaps
- Full 2026 RPA MQ vendor list not reachable.

## Which analogues are missing in Self-Service Integration?

### Takeaway
Well covered. Only ByteChef is a clear fit. Zoho Flow is a reasonable commercial option.

### Cited Findings

**1. ByteChef. Confidence: medium-high**
- 1.1k stars, Apache-2.0 core with an Enterprise licence for `ee` folders, self-host or embed, not archived — [repo](https://github.com/bytechefhq/bytechef)
- v0.40.0 on 2026-12-17 — [feed](https://github.com/bytechefhq/bytechef/releases.atom); exists since no later than 2020-03-02 — [commits](https://github.com/bytechefhq/bytechef/commits/master?until=2022-12-31)
- Drag-and-drop editor, 250+ connectors, code steps in JavaScript, Python, Ruby; embedded iPaaS is Enterprise only — [README](https://github.com/bytechefhq/bytechef)
- Closest to: Activepieces, n8n. Weak point: still 0.x; it overlaps with Activepieces.
- Draft: `- [ByteChef](https://github.com/bytechefhq/bytechef) - Open-source, self-hostable workflow automation platform with a drag-and-drop editor, 250+ connectors, and code steps in JavaScript, Python, and Ruby.`

**2. Zoho Flow (commercial). Confidence: medium**
- Integration platform for building and managing workflows across cloud and on-premises apps, with an On-Prem Agent [search] — [Zoho Flow](https://www.zoho.com/flow/). App counts differ between regional pages (750+ to 950+), so do not quote one.
- No analyst recognition found. It would rest on Zoho being widely known. Closest to: Zapier, Make.
- Draft: `- [Zoho Flow](https://www.zoho.com/flow/) - No-code integration platform for connecting Zoho and third-party applications through automated workflows.`

### Inferences
- If one is added, take ByteChef. Nothing here is urgent.

### Gaps
- Pabbly Connect, Albato, Latenode and Relay.app were not researched; none has recognition that I know of.

## Which popular names were checked and rejected, and which listed entries look stale?

### Takeaway
Most rejections are for maintenance or scope. Separately, five listed entries need the maintainer's attention.

### Cited Findings

**Rejected or held**
- Grule (Go rules engine): 2.5k stars, but last commit 2025-11-06, outside 12 months — [commits](https://github.com/hyperjumptech/grule-rule-engine/commits)
- Kogito: archived 2026-07-23, code merged into the Drools repo — [repo](https://github.com/apache/incubator-kie-kogito-runtimes)
- Easy Rules: removed from the list earlier (repo_history.md); not proposed again.
- MuleSoft RPA: end of sale 2026-02-17 [search] — [Salesforce document](https://www.salesforce.com/en-us/wp-content/uploads/sites/4/documents/legal/Agreements/Limited-Release-Features-Entitlements-New-Packaging.pdf?bc=OTH)
- IBM RPA: v19 support ended 2025-09-30, status of the current version unclear [search] — [IBM](https://www.ibm.com/support/pages/ibm-robotic-process-automation230x)
- taskt: last commit 2020-05-14 — [commits](https://github.com/saucepleez/taskt/commits)
- OculiX (SikuliX successor): 230 stars — [repo](https://github.com/oculix-org/Oculix)
- CIB seven: 156 stars — [repo](https://github.com/cibseven/cibseven). Fluxnova: 120 stars — [repo](https://github.com/finos/fluxnova-bpm-platform). Operaton covers this niche.
- Beehive: last commit 2021-12-13 — [commits](https://github.com/muesli/beehive/commits)
- Sim: 30.4k stars and active, but it is about AI agents ("Translate company workflows into background agents") — [repo](https://github.com/simstudioai/sim)
- Skyvern: 23.8k stars, AI browser automation, not classic RPA — [repo](https://github.com/Skyvern-AI/skyvern)
- Automa: 21.7k stars, personal browser automation, last commit 2026-02-11 — [repo](https://github.com/AutomaApp/automa), [commits](https://github.com/AutomaApp/automa/commits)
- Tracecat (4.0k) and Shuffle (2.5k): security automation, out of scope — [Tracecat](https://github.com/TracecatHQ/tracecat), [Shuffle](https://github.com/Shuffle/Shuffle)
- LiteFlow: 3.9k stars, v2.16.2 on 2026-09-21, but in-process component orchestration; language of the docs site not confirmed — [repo](https://github.com/dromara/liteflow), [tags](https://github.com/dromara/liteflow/tags)
- rule-engine (Python): 606 stars, an expression language, not a rules system — [repo](https://github.com/zeroSteiner/rule-engine)
- Flyte: 7.8k stars, active, focus on ML and agents — [repo](https://github.com/flyteorg/flyte)
- Luigi: 18.8k stars, batch pipelines; covered by Airflow, Dagster, Prefect — [repo](https://github.com/spotify/luigi)
- Netflix Maestro: 3.9k stars, commits 2026-12-22, but no published releases — [repo](https://github.com/Netflix/maestro), [feed](https://github.com/Netflix/maestro/releases.atom)
- Dagu: about 5.0k stars, GPL-3.0, v2.32.1 on 2026-12-27; good, but a small-team scheduler and overlaps with Kestra — [repo](https://github.com/dagucloud/dagu), [feed](https://github.com/dagucloud/dagu/releases.atom)
- SpiffWorkflow: 1.9k stars, LGPL-3.0, v3.2.0 on 2026-08-10; Python workflow library, a fair reserve — [repo](https://github.com/sartography/SpiffWorkflow), [feed](https://github.com/sartography/SpiffWorkflow/releases.atom)
- iWF (666 stars; only README and housekeeping commits seen since August 2026 — [commits](https://github.com/indeedeng/iwf/commits)), Resonate (713 — [repo](https://github.com/resonatehq/resonate)), Golem (1.5k, now "cloud for apps and AI agents" — [repo](https://github.com/golemcloud/golem)), Vercel Workflow SDK (2.6k, AI and app focus — [repo](https://github.com/vercel/workflow)): stronger names cover durable execution.
- Cloudflare Workflows: GA since 2025-04-07 [search] — [changelog](https://developers.cloudflare.com/changelog/2025-04-07-workflows-ga); valid AWS Step Functions analogue, held because it is tied to Cloudflare Workers.
- Rundeck: 6.4k stars, operations runbooks rather than integration — [repo](https://github.com/rundeck/rundeck)
- DecisionRules: no Gartner or Forrester recognition found [search] — [vendor blog](https://www.decisionrules.io/en/articles/top-10-business-rule-engines/)
- Dapr: 26.3k stars, Apache-2.0, a microservices runtime with workflow and pub/sub APIs, not in the README at all. Out of these categories, but worth passing to whoever covers integration frameworks — [repo](https://github.com/dapr/dapr)

**Listed entries that look stale**
- NxBRE: last commit 2015-04-29 — [commits](https://github.com/ddossot/NxBRE/commits)
- TagUI: README says AI Singapore discontinued maintenance; community support continues — [repo](https://github.com/aisingapore/TagUI)
- jBPM (`kiegroup/jbpm`): last commit on main 2025-12-17, just over 12 months — [commits](https://github.com/kiegroup/jbpm/commits)
- Automatisch: last commit 2026-01-15, leaves the 12-month window in January 2027 — [commits](https://github.com/automatisch/automatisch/commits)
- Azkaban: last commit 2023-08-29 — [commits](https://github.com/azkaban/azkaban/commits)


### Inferences
- NxBRE and Azkaban are the clearest removal cases, with NRules or RulesEngine and Apache DolphinScheduler as natural replacements.

### Gaps
- Removal decisions are for the maintainer; whether jBPM moved to another repository was not established.
