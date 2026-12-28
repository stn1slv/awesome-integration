# Candidates: AI Gateway, API Gateway, API Management, Webhook Infrastructure

All values were read on 2026-12-28. Star counts are the rounded figures GitHub shows.
How to read the evidence:
- "Page read" = the GitHub page was opened. "Search only" = the fact comes from a search result summary; the page itself was not opened (sap.com, gartner.com, hookdeck.com, ammune.ai and gateway-api.sigs.k8s.io were tried and are not reachable from this session).
- Repository creation dates are not shown on GitHub pages. Instead, "commits exist from" gives a dated commit that proves the project is older than the 6-month limit. It is not the creation date.
- Some release pages show day and month without a year. Where that matters, the last commit date (with year) is used.
- None of the names below is in README.md today (grep of the whole file), and none is in the rejected or removed lists of repo_history.md.

## 1. Which analogues are missing, by category?

### Takeaway
AI Gateway, API Gateway and Webhook Infrastructure each have solid missing analogues. API Management is well covered: only SAP API Management is a clear commercial gap, plus Fusio as an open source one.

### Cited Findings

#### AI Gateway

**A1. ToolHive** (open source) - confidence: high
- Apache-2.0, 2.4k stars, not archived; "enterprise-grade platform for running and managing MCP servers"; virtual MCP server that combines tools, OIDC/OAuth sign-on, access policy, audit - [GitHub, page read](https://github.com/stacklok/toolhive)
- Latest release v0.82.0, 2026-12-23 - [Releases](https://github.com/stacklok/toolhive/releases)
- Commits exist from 2025-06-30 or earlier - [Commits](https://github.com/stacklok/toolhive/commits/main?until=2025-06-30)
- Closest entry: Docker MCP Gateway, Obot. Adds: one tool that both runs MCP servers and aggregates them into a virtual server with central policy.
- Draft: `- [ToolHive](https://github.com/stacklok/toolhive) - A platform for running and managing MCP servers that aggregates their tools into virtual MCP servers with single sign-on, access policies, and auditing.`

**A2. Plano** (open source) - confidence: high
- Apache-2.0, 7.2k stars, not archived; "AI-native proxy server and data plane for agentic apps" - [GitHub, page read](https://github.com/katanemo/plano)
- Last commit 2026-12-13 - [Commits](https://github.com/katanemo/plano/commits/main); latest release 0.4.40, 30 Nov (year not shown) - [Releases](https://github.com/katanemo/plano/releases)
- Commits exist from 2025-06-21 or earlier; an older commit title refers to "Arch-Router" - [Commits](https://github.com/katanemo/plano/commits/main?until=2025-06-30)
- Closest entry: agentgateway. Adds: a data plane aimed at agentic applications rather than only at provider unification.
- Draft: `- [Plano](https://github.com/katanemo/plano) - An AI-native proxy server and data plane for agentic applications that handles model routing and request filtering outside application code.`

**A3. Cloudflare AI Gateway** (commercial) - confidence: medium-high
- Active product: unified billing across Workers AI and third-party providers (August 2026), dynamic routing with fallbacks and quotas, spend limits (June 2026), changelog entries up to 2026-11-03 - [Changelog, search only](https://developers.cloudflare.com/ai-gateway/changelog/), [unified billing](https://developers.cloudflare.com/changelog/post/2026-08-07-workers-ai-unified-billing/), [spend limits](https://developers.cloudflare.com/changelog/post/2026-06-05-spend-limits/)
- Dynamic Routes launched in August 2025, so older than 6 months - [Cloudflare blog, search only](https://blog.cloudflare.com/ai-gateway-aug-2025-refresh)
- Analyst recognition: a competitor's blog says Gartner's 2026 Hype Cycle material lists it alongside Cloudflare, Kong and Portkey in the AI gateways category - [TrueFoundry blog, search only, second-hand](https://www.truefoundry.com/blog/9-takeaways-from-gartner-r-2026-hype-cycle-tm-for-ai-governance-technologies). Not confirmed at Gartner.
- Closest entry: Kong AI Gateway. Adds: a fully managed gateway at the edge; every other entry except Kong is self-hosted open source.
- Draft: `- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) - A managed gateway for AI traffic with dynamic routing, fallbacks, spend limits, and unified billing across model providers.`

**A4. OpenRouter** (commercial) - confidence: medium-high
- USD 113M Series B in May 2026; company says 8M+ developers and 400+ models - [OpenRouter, search only](https://openrouter.ai/blog/series-b), [TechCrunch, search only](https://techcrunch.com/2026/05/26/openrouter-more-than-doubles-valuation-to-1-3b-in-a-year)
- Acquisition: Stripe announced an agreement on 2026-08-19 - [Stripe, search only](https://stripe.com/newsroom/news/stripe-agrees-to-acquire-openrouter). Press reports treat it as completed on 2026-11-10, but the exact close is not confirmed - [TNW, search only](https://thenextweb.com/news/stripe-openrouter-acquisition-confirmed)
- Closest entry: LiteLLM, Portkey (hosted form). Adds: hosted access and billing for many models without own provider contracts.
- Risk: it is partly a model marketplace, not a gateway an integration team operates.
- Draft: `- [OpenRouter](https://openrouter.ai/) - A hosted LLM gateway that gives access to more than 400 models from many providers through one API with routing and consolidated billing.`

**A5. Archestra** (open source core) - confidence: medium
- AGPL-3.0 with a separate enterprise licence file, 4.5k stars, not archived; "Enterprise AI Platform with guardrails, MCP registry, gateway & orchestrator"; links a post titled "archestra-joins-cncf-linux-foundation" - [GitHub, page read](https://github.com/archestra-ai/archestra)
- Stable v1.5.9 on 2026-12-24 - [Releases](https://github.com/archestra-ai/archestra/releases). Commits exist from 2025-12-31 or earlier - [Commits](https://github.com/archestra-ai/archestra/commits/main?until=2025-12-31)
- Closest entry: Obot (same bundle), so it adds limited new ground beyond guardrails.
- Draft: `- [Archestra](https://github.com/archestra-ai/archestra) - An enterprise AI platform that combines an MCP registry, gateway, and orchestrator with guardrails for agent access to tools.`

**A6. New API** (open source) - confidence: medium-low, maintainer decision
- AGPL-3.0, 54.3k stars, not archived; OpenAI-, Claude- and Gemini-compatible APIs, model routing, access control, usage and cost accounting; English README - [GitHub, page read](https://github.com/QuantumNous/new-api)
- Latest release v1.0.0-rc.53, 17 Dec - [Releases](https://github.com/QuantumNous/new-api/releases); last commits 2026-12-28 - [Commits](https://github.com/QuantumNous/new-api/commits/main); commits exist from December 2023 or earlier - [Commits](https://github.com/QuantumNous/new-api/commits/main?until=2023-12-31)
- Several 2026 CVEs, including a Stripe webhook signature bypass (fixed in 0.12.10) - [OSV, search only](https://osv.dev/vulnerability/CVE-2026-41432) and SQL injection up to 0.12.1 - [NVD, search only](https://nvd.nist.gov/vuln/detail/CVE-2026-9305)
- Closest entry: LiteLLM. The largest missing project by stars, but the "Latest" release is a release candidate and much of the feature set is quota sale and top-up. Star history was not checked.
- Draft: `- [New API](https://github.com/QuantumNous/new-api) - A self-hosted AI gateway that exposes OpenAI-, Claude-, and Gemini-compatible APIs with model routing, access control, and usage and cost accounting.`

#### API Gateway

**G1. YARP** (open source, Microsoft .NET) - confidence: high
- MIT, 9.7k stars, not archived; "toolkit for developing high-performance HTTP reverse proxy applications" - [GitHub, page read](https://github.com/dotnet/yarp)
- Last commits 2026-12-16 - [Commits](https://github.com/dotnet/yarp/commits/main); latest release 2.3.0, 27 Feb, year not shown, so the 12-month rule is met through commits - [Releases](https://github.com/dotnet/yarp/releases)
- Commits exist from December 2020 or earlier - [Commits](https://github.com/dotnet/yarp/commits/main?until=2020-12-31)
- Closest entry: Ocelot, Spring Cloud Gateway. Adds: the .NET team's own toolkit; the list has only Ocelot for .NET.
- Draft: `- [YARP](https://github.com/dotnet/yarp) - A .NET toolkit from Microsoft for building customizable, high-performance reverse proxies and gateways.`

**G2. NGINX Gateway Fabric** (open source) - confidence: high
- Apache-2.0, 1.2k stars, status "Active"; Gateway API implementation with NGINX as the data plane; v2.9.2 - [GitHub, page read](https://github.com/nginx/nginx-gateway-fabric)
- v2.9.2 on 9 Dec (year not shown) - [Releases](https://github.com/nginx/nginx-gateway-fabric/releases); last commits 2026-12-23 - [Commits](https://github.com/nginx/nginx-gateway-fabric/commits/main); commits exist from December 2023 or earlier - [Commits](https://github.com/nginx/nginx-gateway-fabric/commits/main?until=2023-12-31)
- Closest entry: Envoy Gateway, kgateway. Adds: the only NGINX-branded gateway in the list.
- Draft: `- [NGINX Gateway Fabric](https://github.com/nginx/nginx-gateway-fabric) - A Kubernetes Gateway API implementation that uses NGINX as the data plane.`

**G3. WunderGraph Cosmo** (open source) - confidence: medium-high
- Apache-2.0, 1.3k stars, not archived; "open-source solution to building, maintaining, and collaborating on GraphQL Federation at Scale"; router, control plane, studio, CLI - [GitHub, page read](https://github.com/wundergraph/cosmo)
- Last commits 2026-12-27 - [Commits](https://github.com/wundergraph/cosmo/commits/main); commits exist from 2023-12-31 or earlier - [Commits](https://github.com/wundergraph/cosmo/commits/main?until=2023-12-31)
- Closest entry: Tyk (GraphQL support). Adds: GraphQL federation, which no listed gateway is dedicated to.
- Draft: `- [WunderGraph Cosmo](https://github.com/wundergraph/cosmo) - An open-source GraphQL federation platform with a router, schema registry, and studio for composing many services into one graph.`

**G4. Easegress** (open source) - confidence: medium-high
- Apache-2.0, 5.9k stars, not archived; "A Cloud Native traffic orchestration system. (CNCF Project)" - [GitHub, page read](https://github.com/easegress-io/easegress)
- Last commits 2026-12-27, including the MQTT proxy - [Commits](https://github.com/easegress-io/easegress/commits/main); commits exist from December 2021 or earlier - [Commits](https://github.com/easegress-io/easegress/commits/main?until=2021-12-31). Latest release version not verified.
- Closest entry: Apinto, Apache APISIX.
- Draft: `- [Easegress](https://github.com/easegress-io/easegress) - A cloud-native traffic orchestration system and CNCF project that routes and processes HTTP and MQTT traffic through configurable pipelines.`

**G5. Zilla** (source-available) - confidence: medium-high
- 1.7k stars, not archived; Aklivity Community License with some Apache-2.0 parts (restricts competing hosted services); "streaming-native, multi-protocol gateway for AI, APIs, and real-time data"; Kafka, HTTP, SSE, WebSocket, gRPC, MQTT, MCP; some integrations need Zilla Plus - [GitHub, page read](https://github.com/aklivity/zilla)
- 2.8.5 on 16 Dec (year not shown) - [Releases](https://github.com/aklivity/zilla/releases); last commit 2026-12-25 - [Commits](https://github.com/aklivity/zilla/commits/develop); commits exist from December 2022 or earlier - [Commits](https://github.com/aklivity/zilla/commits/develop?until=2022-12-31)
- Closest entry: Tyk, Gravitee. Adds: exposes Kafka and MQTT as APIs, very close to the integration focus of the list.
- Draft: `- [Zilla](https://github.com/aklivity/zilla) - A streaming-native, multi-protocol gateway that exposes Kafka to clients over HTTP, SSE, WebSocket, gRPC, and MQTT.`

**G6. Emissary-ingress** (open source) - confidence: medium
- Apache-2.0, 4.5k stars, not archived; "formerly known as Ambassador API Gateway"; the README says the original parent company "has stepped back from direct involvement" - [GitHub, page read](https://github.com/emissary-ingress/emissary)
- v4.2.0 on 10 Nov (year not shown) - [Releases](https://github.com/emissary-ingress/emissary/releases); last commits 2026-12-23, the top five all by one maintainer - [Commits](https://github.com/emissary-ingress/emissary/commits/main); commits exist from 2018 or earlier - [Commits](https://github.com/emissary-ingress/emissary/commits/main?until=2018-12-31)
- Closest entry: Ambassador Edge Stack (its commercial sibling). Could replace that entry rather than sit next to it. Risk: small maintainer base.
- Draft: `- [Emissary-ingress](https://github.com/emissary-ingress/emissary) - An open-source, Kubernetes-native API gateway built on Envoy Proxy, formerly known as Ambassador API Gateway.`

#### API Management

**M1. SAP API Management** (commercial) - confidence: high on relevance, medium on the link (page not opened)
- Vendor list of Gartner's Magic Quadrant for API Management (28 September 2026, 17 vendors) includes SAP; quadrant position not found - [Gartner abstract, search only](https://www.gartner.com/en/documents/8428713)
- Product page positions it for API lifecycle management and as a control plane for agents, models, tools and APIs - [SAP, search only](https://www.sap.com/products/technology-platform/integration-suite/api-management.html)
- A copy of an earlier Gartner report says SAP relies on OEM agreements for its gateway (Google Apigee) - [Scribd copy, search only, not a primary source](https://www.scribd.com/document/1097379468/Magic-Quadrant-for-API-Management-2025)
- Closest entry: IBM API Connect. It is a capability of SAP Integration Suite, which is already listed under iPaaS. Boomi is listed in the same way (platform plus separate API Management entry), so this is consistent.
- Draft: `- [SAP API Management](https://www.sap.com/products/technology-platform/integration-suite/api-management.html) - API lifecycle management within SAP Integration Suite, with a developer hub, policy enforcement, and analytics.`

**M2. Fusio** (open source) - confidence: medium-high
- Apache-2.0, 2.1k stars, not archived; "Self-Hosted API Management for Builders" - [GitHub, page read](https://github.com/apioo/fusio)
- v7.3.1 on 26 Dec (year not shown) - [Releases](https://github.com/apioo/fusio/releases); last commits 2026-12-26 - [Commits](https://github.com/apioo/fusio/commits/master); commits exist from 2016 or earlier - [Commits](https://github.com/apioo/fusio/commits/master?until=2016-12-31)
- Closest entry: Gravitee.io, WSO2 API Manager. Adds: a light self-hosted option; only two current entries link to open source repositories.
- Draft: `- [Fusio](https://github.com/apioo/fusio) - A self-hosted, open-source API management platform for building, publishing, and managing APIs.`

**M3. API Umbrella** (open source) - confidence: medium
- MIT, 2.2k stars, not archived; "open source API management platform for exposing web service APIs" - [GitHub, page read](https://github.com/NatLabRockies/api-umbrella)
- Last commits 2026-11-25, with a bump to v1.10.2 - [Commits](https://github.com/NatLabRockies/api-umbrella/commits/main); commits exist from 2015 or earlier - [Commits](https://github.com/NatLabRockies/api-umbrella/commits/main?until=2015-12-31)
- Closest entry: WSO2 API Manager. Risk: the latest commits shown were all by one maintainer.
- Draft: `- [API Umbrella](https://github.com/NatLabRockies/api-umbrella) - An open-source API management platform that puts a common gateway and management layer in front of web service APIs.`

**M4. APIPark** (open source) - confidence: medium-low
- Apache-2.0, 1.8k stars, not archived; AI and API gateway with a developer portal - [GitHub, page read](https://github.com/APIParkLab/APIPark). Last commits 2026-10-27, build fixes only - [Commits](https://github.com/APIParkLab/APIPark/commits/main). Age not verified.
- Draft: `- [APIPark](https://github.com/APIParkLab/APIPark) - An open-source AI gateway and API developer portal for managing LLM and REST APIs in one place.`

#### Webhook Infrastructure

**W1. Hookdeck Outpost** (open source) - confidence: high
- Apache-2.0, 1.1k stars, not archived; "Open Source Outbound Webhooks and Event Destinations Infrastructure"; delivers to webhooks, EventBridge, SQS, Kinesis, S3, GCP Pub/Sub, Azure Service Bus, RabbitMQ, Kafka, Cloudflare Queues - [GitHub, page read](https://github.com/hookdeck/outpost)
- Server v1.11.1 on 2026-11-24 - [Tags](https://github.com/hookdeck/outpost/tags); last commits 2026-12-14 - [Commits](https://github.com/hookdeck/outpost/commits/main); commits exist from June 2025 or earlier - [Commits](https://github.com/hookdeck/outpost/commits/main?until=2025-06-30)
- Closest entry: Svix. Same vendor as the listed Hookdeck, but a separate product for the other direction (sending, not receiving).
- Draft: `- [Hookdeck Outpost](https://github.com/hookdeck/outpost) - Open-source infrastructure for sending outbound webhooks and delivering events to destinations such as Kafka, RabbitMQ, Amazon SQS, and Google Cloud Pub/Sub.`

**W2. Hook0** (source-available) - confidence: high
- 1.5k stars, SSPL v1 (not an OSI-approved licence, so do not write "open-source" in the entry); webhook server for products that offer webhooks to their users - [GitHub, page read](https://github.com/hook0/hook0)
- Last commits 2026-12-27 - [Commits](https://github.com/hook0/hook0/commits/master); commits exist from December 2023 or earlier - [Commits](https://github.com/hook0/hook0/commits/master?until=2023-12-31)
- Closest entry: Svix, Convoy.
- Draft: `- [Hook0](https://github.com/hook0/hook0) - A self-hostable webhook server that lets products offer webhooks to their own users.`

**W3. webhook (adnanh)** (open source) - confidence: medium-high
- MIT, 12.3k stars, not archived; "lightweight incoming webhook server to run shell commands" - [GitHub, page read](https://github.com/adnanh/webhook)
- 2.8.3 on 12 Feb 2026 - [Releases](https://github.com/adnanh/webhook/releases); last commit 2026-09-04 - [Commits](https://github.com/adnanh/webhook/commits/master); commits exist from 2016 or earlier - [Commits](https://github.com/adnanh/webhook/commits/master?until=2016-12-31)
- Closest entry: Convoy (receiving side only). Not a full analogue: it has no delivery platform, it triggers local commands. By far the most starred webhook project checked.
- Draft: `- [webhook](https://github.com/adnanh/webhook) - A lightweight server that receives incoming webhooks and runs configured shell commands when rules match.`

**W4. Webhook.site** (open source core, paid cloud) - confidence: medium
- MIT for the self-hosted version, 6.8k stars, not archived; shows incoming webhook requests at once; cloud version has more features - [GitHub, page read](https://github.com/fredsted/webhook.site)
- Last commit 2026-12-25 - [Commits](https://github.com/fredsted/webhook.site/commits/master). Age not verified.
- It is a testing tool, so API Testing may be a better home than Webhook Infrastructure.
- Draft: `- [Webhook.site](https://github.com/fredsted/webhook.site) - A tool for inspecting and testing incoming webhooks and HTTP requests, available hosted or self-hosted.`

### Inferences
- Best six overall: ToolHive, Plano, YARP, NGINX Gateway Fabric, Hookdeck Outpost, SAP API Management. Next: Hook0, Cosmo, Zilla, Easegress, Cloudflare AI Gateway, Fusio.
- Relative fit and "adds" statements are judgements from the project pages, not measured claims.
- The draft wording for Plano (model routing, filter chains), Cosmo (schema registry), Easegress (HTTP, MQTT, pipelines) and webhook (trigger rules) was checked against each README on a second read. The API Umbrella wording (gateway and management layer) and the APIPark wording (LLM and REST APIs) go slightly beyond the text read and should be checked before a pull request.

### Gaps
- Exact creation dates: GitHub pages do not show them.
- Star history (artificial stars) was not checked for any project. The repository's own spam guard check can do this at pull request time.
- Gartner and Forrester vendor lists are paywalled or unreachable.

## 2. Which names were checked and rejected or kept in reserve?

### Takeaway
Two well-known AI gateways (TensorZero, MetaMCP) were archived in 2026 and must not be added. Several others are stale or below the star limit.

### Cited Findings
Rejected:
- TensorZero: 11.7k stars, archived by the owner on 2026-06-12 - [GitHub](https://github.com/tensorzero/tensorzero)
- MetaMCP: 2.8k stars, archived 2026-11-12 - [GitHub](https://github.com/metatool-ai/metamcp)
- One API: 37.6k stars, but the last commit on main is 2025-02-21 - [Commits](https://github.com/songquanpeng/one-api/commits/main)
- Helicone AI Gateway: 655 stars, last commit 2025-11-21 (a licence change to GPL-3.0), older than 12 months - [Commits](https://github.com/Helicone/ai-gateway/commits/main)
- Apiman: 883 stars, last stable release 3.1.3.Final in November 2023; commit list did not load - [Releases](https://github.com/apiman/apiman/releases)
- Kuadrant operator: 100 stars - [GitHub](https://github.com/Kuadrant/kuadrant-operator)
- Hive Gateway: 124 stars - [GitHub](https://github.com/graphql-hive/gateway)
- gosmee: 70 stars, for local development only - [GitHub](https://github.com/chmouel/gosmee)
- smee.io: 489 stars, README says development only, not production - [GitHub](https://github.com/probot/smee.io)
- webhook-tester: 561 stars, testing tool, smaller than Webhook.site - [GitHub](https://github.com/tarampampam/webhook-tester)

In reserve (meet the basic limits as far as checked, but weaker or duplicate):
- Contour: Apache-2.0, 4.0k stars, last commits 2026-12-21; describes itself as an ingress controller, not an API gateway - [GitHub](https://github.com/projectcontour/contour), [Commits](https://github.com/projectcontour/contour/commits/main)
- LLM Gateway (theopenco): AGPL-3.0 core, 1.8k stars, last commits 2026-12-27; same job as LiteLLM and Bifrost - [GitHub](https://github.com/theopenco/llmgateway), [Commits](https://github.com/theopenco/llmgateway/commits/main)
- MCP Gateway & Registry (agentic-community): Apache-2.0, 1.1k stars; same job as IBM ContextForge; last commit date not verified - [GitHub](https://github.com/agentic-community/mcp-gateway-registry)
- Unla: MIT, 2.3k stars, last commits 2026-10-20; converts APIs to MCP; README warns about compatibility - [GitHub](https://github.com/AmoyLab/Unla), [Commits](https://github.com/AmoyLab/Unla/commits/main)
- Microsoft MCP Gateway: MIT, 949 stars; only 73 commits; last commit date not verified - [GitHub](https://github.com/microsoft/mcp-gateway)
- Lunar: 511 stars; README says free for non-production use although the licence is MIT - [GitHub](https://github.com/TheLunarCompany/lunar)
- Apollo Router: Elastic License 2.0, 988 stars, active; Cosmo covers the same need under Apache-2.0 - [GitHub](https://github.com/apollographql/router)
- WebhookX: Apache-2.0 with licensed features, 302 stars, release 1.2.0 on 2026-08-18; just above the star limit - [GitHub](https://github.com/webhookx-io/webhookx), [Commits](https://github.com/webhookx-io/webhookx/commits/main)
- Vercel AI Gateway: generally available, one API for hundreds of models; close to OpenRouter and Cloudflare, tied to one platform's audience - [Vercel, search only](https://vercel.com/changelog/ai-gateway-is-now-generally-available)
- TrueFoundry AI Gateway: names itself a Representative Vendor in Gartner's 2025 Market Guide for AI Gateways - [Business Wire, search only](https://www.businesswire.com/news/home/20260220396246/en/CORRECTING-and-REPLACING-TrueFoundry-Recognized-as-a-Representative-Vendor-in-Gartner-Market-Guide-for-AI-Gateways). Its pages also claim a 2026 Magic Quadrant for AI Gateways and a Forrester Wave (Agentic Control Plane, Q4 2026) placement; neither could be confirmed at the analyst - [TrueFoundry, search only](https://www.truefoundry.com/de/forrester-wave-agentic-control-plane-2026)
- NeuralTrust: also claims Representative Vendor status in the same guide - [PR Newswire, search only](https://www.prnewswire.com/news-releases/neuraltrust-recognized-as-representative-vendor-by-gartner-market-guide-for-ai-gateways-302588987.html)

### Inferences
- No Leaders found for the 2026 API Management Magic Quadrant are missing from the list: IBM, Kong, WSO2, Boomi, Gravitee and Sensedia all claim Leader status and all are listed. Sources: [IBM](https://www.ibm.com/new/announcements/ibm-named-a-leader-in-the-2026-gartner-magic-quadrant-for-api-management), [Kong](https://konghq.com/blog/news/gartner-magic-quadrant-lifecycle-api-management-leader), [WSO2](https://www.globenewswire.com/news-release/2026/10/01/3373024/0/en/wso2-named-a-leader-in-2026-gartner-magic-quadrant-for-api-management.html), [Boomi](https://boomi.com/blog/gartner-magic-quadrant-apim-2026-boomi-leader/), [Gravitee](https://landing.gravitee.io/gartner-2026-magic-quadrant-for-api-management-gravitee), [Sensedia](https://www.sensedia.com/report/sensedia-leader-2026-gartner-magic-quadrant-api-management) (all search only).

### Gaps
- Not checked: Unkey (the guessed repository URL returned 404), Svix or Convoy status, Webhook Relay, ngrok, Lasso MCP Gateway, MLflow AI Gateway, grpc-gateway, HAProxy, Istio, Cilium, Solo.io products, Postman and SmartBear as API management vendors.
- Only 8 or so of the 17 vendors in the 2026 Magic Quadrant could be named, so another missing commercial vendor is possible.

## 3. Problems found in entries that are already listed

### Takeaway
Three listed entries changed name or owner. Not part of the brief, but useful for the maintainer.

### Cited Findings
- Envoy AI Gateway is now "Agent Router", an Agentic AI Foundation project; the repository moved to `theagentrouter/agent-router` and old links redirect; 2.6k stars - [GitHub, page read](https://github.com/envoyproxy/ai-gateway)
- Portkey was acquired by Palo Alto Networks, closed 2026-05-29 - [Palo Alto Networks, search only](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents). The repository is not archived, 13.6k stars, and announces a 2.0 release - [GitHub, page read](https://github.com/Portkey-AI/gateway)
- Ambassador Labs (Ambassador Edge Stack) joined Gravitee; documentation now sits on Gravitee's site with an end-of-life policy page - [Gravitee, search only](https://www.gravitee.io/blog/ambassador-labs-gravitee-what-our-acquisition-means-for-you), [EOL policy, search only](https://documentation.gravitee.io/edge-stack/end-of-life-policy)

### Inferences
- The Envoy AI Gateway entry needs a new name and link. The Ambassador Edge Stack link should be checked by hand.

### Gaps
- No end-of-life date for Edge Stack was found.
