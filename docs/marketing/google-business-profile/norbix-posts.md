# NORBIX Google Business Profile Update drafts

Prepared 2026-09-29. Status: draft for editorial review. Nothing has been published or scheduled.

## Editorial rationale and prioritized order

Lead with the actual service offering, then demonstrate useful engineering thinking through six distinct educational posts. Intended readers are companies building SaaS and distributed systems, engineering leads coordinating delivery, and teams operating or maintaining software. Articles establish subjects the author discusses; they do not establish separate commercial services or client results.

Recommended sequence (priority, not a schedule):

1. Engineering support for systems that must work in production
2. Agree on the API before implementation
3. Make routine software delivery reusable
4. Give reliability a measurable target
5. Measure a slow Go service before changing it
6. Include operations in release readiness
7. Keep code cleanup small and scoped

## Repository findings

- README.md describes a personal SDLC/DevOps knowledge base by Norbert Jakubczak. The company connection comes from content/about.md: Norbix's identity, its NORBIX Google reviews link, explicit engineering services, and collaboration modes. “Software House NORBIX” is the requested profile label, not evidence of a larger agency team.
- Supported services: distributed systems, internal developer platforms, cloud-native SaaS, backend services, infrastructure, resilience, and observability. Stated strengths include Go, Python, TypeScript, AWS, Kubernetes, REST/gRPC API design, event-driven architecture, CI/CD, and production operations.
- English is established by hugo.toml and page content. The personal blog is practical and technically detailed; these drafts keep that practical tone while removing slogans, emojis, and unsupported outcome claims. No separate editorial guide or data directory was found.
- Visual identity: gold accents, navy dark-mode background, serif branding, and a gold Spartan avatar, established by hugo.toml, assets/css/extended/branding.css, assets/css/extended/navy-background.css, docs/specs/homepage-redesign.md, and docs/specs/consistent-gold-branding.md. Many article heroes are basketball photos, reflecting personal history rather than article topics.
- Structure: homepage at /, identity/services page at /about/, 38 article leaf bundles under content/posts/, listing at /posts/, and generated tag/category pages and feeds. No separate service or case-study collection was found. Documentation under docs/ is outside Hugo content.
- Canonicals use https://norbix.dev/ and default /posts/<bundle>/ paths; no custom permalink rule is configured. Hugo's inventory supplies the exact URLs.
- Eligibility cutoff: 2026-09-29. Although buildFuture = true, all 39 regular pages in Hugo's inventory are non-draft and dated before the cutoff. No selected source has hidden, expiry, or build-exclusion metadata. No explicit lastmod field appears in selected sources; dates below are publication metadata, not claimed update dates.
- content/posts/!TODO/ contains unfinished assets, not eligible articles. Markdown inside leaf bundles, including artificial-intelligence/interview_questions.md and test READMEs, is not an independent published page in Hugo's inventory.
- The older About page's availability claim is omitted. Educational posts are evergreen and do not portray older articles as recent news.

## Verification and limitations

A local Hugo v0.145.0 build using hugo --panicOnWarning with a temporary destination passed without warnings. The selected source paths, generated pages, canonical links, titles, and CSV/Markdown consistency are checked locally. Local output establishes build eligibility and permalink resolution, not live deployment or HTTP availability. The live Google profile and live website were not checked.

Copy uses source-backed conceptual material. Executable examples, tool versions, and broad claims elsewhere in articles were not independently validated. No metrics, guarantees, client engagements, testimonials, partnerships, or new service categories are inferred.

All images described below were visually inspected. The portrait is suitable for the introduction. No suitable topic image was identified among the reviewed assets for the other drafts, which are prepared without images. Several hero metadata fields name missing files (for example api-first-banner.jpg versus actual banner.jpg), so metadata alone must not be used to pick an upload asset. No images were generated or altered. Final upload cropping remains unverified because this task is draft-only.

## Complete drafts

Only the text inside each code block is the post body. Titles are internal identifiers. All posts are Updates with a Learn more button. Empty CSV image_path fields mean no image recommended; source_paths uses semicolons between files.

### 1. Engineering support for systems that must work in production

**Status:** draft for review. **Body length:** 65 words.

```text
Building a cloud-native product means connecting backend development, infrastructure, and production operations. NORBIX's Norbert Jakubczak helps companies design distributed systems, internal developer platforms, and SaaS solutions, with hands-on work across Go and Python services, AWS, and Kubernetes. His stated focus includes resilience and observability alongside system design. Learn more about his engineering expertise and ways to collaborate as a technology partner, individual contributor, or vendor.
```

**Button:** Learn more — https://norbix.dev/about/

**Image:** static/images/my_photo.jpg. Norbert at his workstation, identified by the About page; visually inspected, 1920 x 1080. Keep his face and raised hand inside the crop, with some workstation context. No text overlay needed; check the final upload crop.

**Supporting source(s):** content/about.md

**Source title:** About. **Published:** 2025-04-05T00:00:00Z. **Explicit update date:** not supplied.

**Topic / customer relevance:** Companies seeking backend, cloud, and production engineering support.

**Evidence limitation:** Self-described capabilities, not independently verified client results; the dated availability claim is omitted.

**Factual verification:** The introduction, What I Do, Core Expertise, and Work With Me sections support the listed capabilities and collaboration modes.

### 2. Agree on the API before implementation

**Status:** draft for review. **Body length:** 75 words.

```text
Before frontend and backend teams build an integration, agree on what the API will accept and return. An API contract gives developers and testers a shared reference for endpoints, payloads, and errors. Mock servers let frontend work and testing begin while backend implementation is still underway. This article on norbix.dev explains the API-first workflow, from reviewing the contract to generating clients and server stubs. Read the full guide to see how the pieces fit together.
```

**Button:** Learn more — https://norbix.dev/posts/api-first-approach/

**Image:** No suitable topic image identified in the reviewed repository assets. The inspected banner.jpg is a basketball photograph, unrelated to API contracts. Use without an image; the useful flow diagram is Mermaid source, not an existing standalone image.

**Supporting source(s):** content/posts/api-first-approach/index.md

**Source title:** API-First Approach: Design Before You Code. **Published:** 2025-09-25T09:00:00+02:00. **Explicit update date:** not supplied.

**Topic / customer relevance:** Teams coordinating frontend, backend, QA, and partner integrations.

**Evidence limitation:** Educational workflow, not a client case study; tool versions and examples were not validated.

**Factual verification:** What is API-First, How It Works, and the specification diagram support the contract, collaboration, mock-server, and code-generation statements.

### 3. Make routine software delivery reusable

**Status:** draft for review. **Body length:** 69 words.

```text
When several teams repeatedly assemble their own deployment pipelines and infrastructure, a shared internal platform can provide reusable ways to build, test, and deploy services. The useful starting point is a consistent path with templates, observability, and self-service workflows. NORBIX's stated work includes internal developer platforms. This article explains how platform engineering brings cloud infrastructure, automation, and developer experience together. Read it to explore what your teams could standardize.
```

**Button:** Learn more — https://norbix.dev/posts/platform-engineering/

**Image:** No suitable simple topic image identified. The inspected banner.jpg is a basketball photograph. The inspected cloud_native_chart.png is a dense maturity matrix: labels become small in a feed and cropping loses context. Use without an image.

**Supporting source(s):** content/posts/platform-engineering/index.md;content/about.md

**Source title:** Platform Engineering: The DevOps You Productize. **Published:** 2025-04-22T16:00:00+02:00. **Explicit update date:** not supplied.

**Topic / customer relevance:** Organizations repeating infrastructure and delivery work across teams.

**Evidence limitation:** No delivery-speed metrics or named engagements established; speculative AI maturity claims omitted.

**Factual verification:** What Is Platform Engineering, What Goes Into a Platform, and Golden Paths support the explanation; content/about.md explicitly lists building IDPs.

### 4. Give reliability a measurable target

**Status:** draft for review. **Body length:** 74 words.

```text
A reliability discussion becomes more useful when the team agrees on what to measure and what level of service to aim for. Service level indicators track measures such as latency and availability; service level objectives set their targets. Error budgets help teams decide when reliability work needs priority over further releases. This article on norbix.dev explains these ideas alongside observability and incident response. Read the guide for a practical starting point for reliability conversations.
```

**Button:** Learn more — https://norbix.dev/posts/site-reliability-engineering/

**Image:** No suitable topic image identified in reviewed assets. The inspected banner.jpg is a portrait-oriented basketball photograph and does not communicate reliability or observability. Use without an image.

**Supporting source(s):** content/posts/site-reliability-engineering/index.md

**Source title:** Engineering for Reliability: What SRE Is Really About. **Published:** 2025-04-22T12:00:00+02:00. **Explicit update date:** not supplied.

**Topic / customer relevance:** Teams operating customer-facing services and balancing change with reliability.

**Evidence limitation:** No uptime guarantee or achieved availability claim; source examples are illustrative.

**Factual verification:** SLIs, SLOs, and Error Budgets, Observability, and Incident Response support the definitions and release-priority takeaway.

### 5. Measure a slow Go service before changing it

**Status:** draft for review. **Body length:** 69 words.

```text
When a Go service slows down, collect evidence before deciding what to optimize. CPU profiles show where processing time goes, while memory profiles help identify allocation and retention patterns. Goroutine analysis and execution traces offer further clues about blocking and runtime behavior. The profiling guide on norbix.dev walks through these techniques and recommends comparing measurements before and after changes. Read the article to plan a more focused performance investigation.
```

**Button:** Learn more — https://norbix.dev/posts/profiling/

**Image:** No suitable topic image identified in reviewed assets. The inspected banner.jpg is a tall basketball action photo, not a performance visualization. Use without an image.

**Supporting source(s):** content/posts/profiling/index.md

**Source title:** Profiling Go Applications: CPU, Memory, and Concurrency Insights. **Published:** 2025-04-22T19:00:00+02:00. **Explicit update date:** not supplied.

**Topic / customer relevance:** Owners of Go backends experiencing latency or resource-use problems.

**Evidence limitation:** No quantified improvement or diagnostic service inferred; executable examples and tool UI details not revalidated.

**Factual verification:** CPU Profiling, Memory Profiling, Goroutines and Blocking, Execution Tracing, and Real-World Tips support each diagnostic statement.

### 6. Include operations in release readiness

**Status:** draft for review. **Body length:** 74 words.

```text
A release can pass functional tests and still leave important operational questions unanswered. Can the team detect a failure, restore a backup, and follow a usable runbook? Operational readiness testing covers these concerns alongside monitoring, logging, and disaster recovery. The testing strategy article on norbix.dev places this work within a broader approach that also includes unit, integration, and system tests. Read the guide to review which kinds of confidence your release process actually provides.
```

**Button:** Learn more — https://norbix.dev/posts/testing/

**Image:** No suitable topic image identified in reviewed assets. The inspected banner.png shows a basketball player holding a trophy, unrelated to release readiness. The pipeline diagram is Mermaid source, not an existing standalone image. Use without an image.

**Supporting source(s):** content/posts/testing/index.md

**Source title:** Testing Strategy in Modern DevOps. **Published:** 2026-02-21T17:30:00+02:00. **Explicit update date:** not supplied.

**Topic / customer relevance:** Product and engineering teams preparing to operate software after launch.

**Evidence limitation:** Educational checklist; does not establish testing engagements or compliance certification.

**Factual verification:** Operational Readiness Tests covers monitoring, logging, backup/restore, disaster recovery, and runbooks; separate sections cover unit, integration, and system tests.

### 7. Keep code cleanup small and scoped

**Status:** draft for review. **Body length:** 70 words.

```text
Improving an existing codebase can start with the code already being changed. Rename a confusing variable, remove dead code, or add a missing test while keeping the cleanup small and safe. The Boy Scout Rule article on norbix.dev explains this habit and its boundaries: avoid expanding a routine change into a risky refactor or a delivery delay. Read the article for practical examples of making maintenance part of everyday development.
```

**Button:** Learn more — https://norbix.dev/posts/boy-scout-rule/

**Image:** No suitable image identified for this post. The inspected banner.png is a basketball photograph. The inspected boy-scout-rule.png is a 481 x 480 campsite poster with third-party NimblePros branding and fine text; crop and legibility are unsuitable. Use without an image.

**Supporting source(s):** content/posts/boy-scout-rule/index.md

**Source title:** The Boy Scout Rule in Software Engineering: Leave It Better Than You Found It. **Published:** 2026-04-10T20:00:00+02:00. **Explicit update date:** not supplied.

**Topic / customer relevance:** Teams maintaining existing software while continuing feature delivery.

**Evidence limitation:** No guaranteed reduction in defects or cost; numerical time-saving rhetoric omitted.

**Factual verification:** What Counts as an Improvement, What It Is NOT, and How to Apply It support the examples and scope and risk boundaries.

## Rejected candidates

These published candidates were excluded editorially from this short series.

- **Demystifying Artificial Intelligence: AI, Machine Learning, and Deep Learning** — Broad AI overview; the About page does not establish an AI implementation service, and generic AI promotion is outside the brief. Source: content/posts/artificial-intelligence/index.md. Published: 2025-09-04T18:00:00+02:00; no explicit update date supplied. Canonical: https://norbix.dev/posts/artificial-intelligence/

- **Graph Theory Algorithms 4 Competitive Programming** — Competitive-programming focus is less directly useful for prospective clients than delivery and operational guidance. Source: content/posts/graph-theory-algorithms-4-competitive-programming/index.md. Published: 2025-04-19T15:34:33+02:00; no explicit update date supplied. Canonical: https://norbix.dev/posts/graph-theory-algorithms-4-competitive-programming/

- **Movement Patterns & Logical Thinking in Software Engineering** — Abstract movement metaphors offer a weaker immediate client takeaway than the selected practical guidance. Source: content/posts/movement-patterns-and-logical-thinking/index.md. Published: 2025-04-25T10:00:00+02:00; no explicit update date supplied. Canonical: https://norbix.dev/posts/movement-patterns-and-logical-thinking/

- **JSON Schema in Modern Microservices: Contract-First Validation Strategy** — Strong contract-validation topic, held back to avoid repeating API-first in this series; educational evidence, not a client case study. Source: content/posts/json-schema/index.md. Published: 2026-02-25T10:00:00+02:00; no explicit update date supplied. Canonical: https://norbix.dev/posts/json-schema/

- **Building SaaS Microservices in Go: REST, gRPC, GraphQL, and WebSocket APIs** — Relevant SaaS/API overview, held back because the introduction and API-first post already cover this area; no client outcomes established. Source: content/posts/saas-microservices/index.md. Published: 2025-04-22T21:00:00+02:00; no explicit update date supplied. Canonical: https://norbix.dev/posts/saas-microservices/

## Published-page inventory

All entries below are non-draft regular pages returned by Hugo and dated before the cutoff. Selected candidates and editorial rejections are evaluated above; remaining pages are reserve educational material, not additional service evidence.

| Source title | Source file | Publication date | Canonical URL |
|---|---|---|---|
| Best Practices for Software Development in Go | content/posts/best-practicies-4-software-development-in-go/index.md | 2025-04-08T19:10:10+02:00 | https://norbix.dev/posts/best-practicies-4-software-development-in-go/ |
| Keywords in Software Architecture | content/posts/keywords/index.md | 2025-04-13T14:44:44+02:00 | https://norbix.dev/posts/keywords/ |
| Diagrams: Mermaid Syntax Highlights | content/posts/diagrams/index.md | 2025-04-15T16:11:36+02:00 | https://norbix.dev/posts/diagrams/ |
| Breaking the Chain: Dependency Inversion, Interfaces, and Testable Go Code | content/posts/dependency-inversion-principle/index.md | 2025-04-14T18:00:00+02:00 | https://norbix.dev/posts/dependency-inversion-principle/ |
| GoF Design Patterns in Go: Practical Examples | content/posts/design-patterns/index.md | 2025-04-15T12:43:02+02:00 | https://norbix.dev/posts/design-patterns/ |
| DSA - Data Structures and Algorithms | content/posts/algorithms-and-data-structures/index.md | 2025-07-24T18:10:25+02:00 | https://norbix.dev/posts/algorithms-and-data-structures/ |
| Graph Theory Algorithms 4 Competitive Programming | content/posts/graph-theory-algorithms-4-competitive-programming/index.md | 2025-04-19T15:34:33+02:00 | https://norbix.dev/posts/graph-theory-algorithms-4-competitive-programming/ |
| Concurrency in Go | content/posts/concurrency-in-go/index.md | 2025-04-19T15:52:47+02:00 | https://norbix.dev/posts/concurrency-in-go/ |
| Demystifying Big-O Notation in Software Engineering | content/posts/big-o-notation/index.md | 2025-04-23T10:00:00+02:00 | https://norbix.dev/posts/big-o-notation/ |
| Debugging Go Code: Techniques, Tools, and IDE Support | content/posts/debugging/index.md | 2025-04-22T18:00:00+02:00 | https://norbix.dev/posts/debugging/ |
| Profiling Go Applications: CPU, Memory, and Concurrency Insights | content/posts/profiling/index.md | 2025-04-22T19:00:00+02:00 | https://norbix.dev/posts/profiling/ |
| Extreme Programming (XP): Engineering Excellence on Speed | content/posts/extreme-programming/index.md | 2025-04-22T20:00:00+02:00 | https://norbix.dev/posts/extreme-programming/ |
| DevOps Deployment | content/posts/devops-deployment/index.md | 2025-04-19T15:53:01+02:00 | https://norbix.dev/posts/devops-deployment/ |
| Engineering for Reliability: What SRE Is Really About | content/posts/site-reliability-engineering/index.md | 2025-04-22T12:00:00+02:00 | https://norbix.dev/posts/site-reliability-engineering/ |
| Platform Engineering: The DevOps You Productize | content/posts/platform-engineering/index.md | 2025-04-22T16:00:00+02:00 | https://norbix.dev/posts/platform-engineering/ |
| Building SaaS Microservices in Go: REST, gRPC, GraphQL, and WebSocket APIs | content/posts/saas-microservices/index.md | 2025-04-22T21:00:00+02:00 | https://norbix.dev/posts/saas-microservices/ |
| Understanding Databases: B-Trees, SQL, NoSQL, ACID, and Normalization | content/posts/databases/index.md | 2025-04-28T18:00:00+02:00 | https://norbix.dev/posts/databases/ |
| Movement Patterns & Logical Thinking in Software Engineering | content/posts/movement-patterns-and-logical-thinking/index.md | 2025-04-25T10:00:00+02:00 | https://norbix.dev/posts/movement-patterns-and-logical-thinking/ |
| The Generic Protocol Pattern in Go: Designing Extensible CLI Interfaces | content/posts/generic-protocol-pattern-in-go/index.md | 2025-06-24T12:00:00+02:00 | https://norbix.dev/posts/generic-protocol-pattern-in-go/ |
| Demystifying Artificial Intelligence: AI, Machine Learning, and Deep Learning | content/posts/artificial-intelligence/index.md | 2025-09-04T18:00:00+02:00 | https://norbix.dev/posts/artificial-intelligence/ |
| Architectural Patterns in Go: MVC, Hexagonal, CQRS, and Microservices | content/posts/architectural-patterns/index.md | 2025-09-06T12:00:00+02:00 | https://norbix.dev/posts/architectural-patterns/ |
| REST vs GraphQL vs WebSocket vs gRPC: API Styles and Contracts in Go | content/posts/api-styles-and-contracts/index.md | 2025-09-07T12:00:00+02:00 | https://norbix.dev/posts/api-styles-and-contracts/ |
| Concurrency in Python | content/posts/concurrency-in-python/index.md | 2025-09-09T16:00:00+02:00 | https://norbix.dev/posts/concurrency-in-python/ |
| Humble Consulting: How Curiosity Creates Real Business Value | content/posts/humble-consulting/index.md | 2025-09-17T10:00:00+02:00 | https://norbix.dev/posts/humble-consulting/ |
| Enterprise Integration Patterns in Go: Practical Examples | content/posts/integration-patterns/index.md | 2025-09-22T10:00:00+02:00 | https://norbix.dev/posts/integration-patterns/ |
| API-First Approach: Design Before You Code | content/posts/api-first-approach/index.md | 2025-09-25T09:00:00+02:00 | https://norbix.dev/posts/api-first-approach/ |
| Kubernetes Operators in Go | content/posts/kubernetes-operators-in-go/index.md | 2025-10-07T10:00:00+02:00 | https://norbix.dev/posts/kubernetes-operators-in-go/ |
| The Twelve-Factor App — Timeless Principles for Modern Software | content/posts/12-factor-app/index.md | 2025-11-03T00:00:00Z | https://norbix.dev/posts/12-factor-app/ |
| SBOM Generation for Security and Compliance | content/posts/sbom/index.md | 2025-11-05T00:00:00Z | https://norbix.dev/posts/sbom/ |
| WIP vs VIP in Load Balancing: Understanding Global vs Local Traffic Routing | content/posts/wip_vs_vip/index.md | 2025-11-26T10:00:00+02:00 | https://norbix.dev/posts/wip_vs_vip/ |
| Testing Strategy in Modern DevOps | content/posts/testing/index.md | 2026-02-21T17:30:00+02:00 | https://norbix.dev/posts/testing/ |
| JSON Schema in Modern Microservices: Contract-First Validation Strategy | content/posts/json-schema/index.md | 2026-02-25T10:00:00+02:00 | https://norbix.dev/posts/json-schema/ |
| Vanilla vs Frameworks in Software Engineering: Control, Speed, and Trade-offs | content/posts/vanilla/index.md | 2026-03-26T20:00:00+02:00 | https://norbix.dev/posts/vanilla/ |
| The Boy Scout Rule in Software Engineering: Leave It Better Than You Found It | content/posts/boy-scout-rule/index.md | 2026-04-10T20:00:00+02:00 | https://norbix.dev/posts/boy-scout-rule/ |
| API Modeling in Distributed Systems: REST, WebSocket, gRPC, and GraphQL | content/posts/api-modelling-in-distributed-systems/index.md | 2026-05-26T10:00:00+02:00 | https://norbix.dev/posts/api-modelling-in-distributed-systems/ |
| Proxy Demystified: API Gateways, Reverse Proxies, SSH Tunnels & Design Patterns | content/posts/proxy-demistified/index.md | 2026-07-11T10:00:00+02:00 | https://norbix.dev/posts/proxy-demistified/ |
| Google Style Guides — Writing Consistent, Readable, and Maintainable Code | content/posts/google-style-guides/index.md | 2026-08-13T20:15:00+02:00 | https://norbix.dev/posts/google-style-guides/ |
| Functional TypeScript in the Real World — From package.json to Runtime Contracts | content/posts/functional-typescript/index.md | 2026-09-07T10:20:00+02:00 | https://norbix.dev/posts/functional-typescript/ |
| About | content/about.md | 2025-04-05T00:00:00Z | https://norbix.dev/about/ |

