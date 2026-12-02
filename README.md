<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Renato Parente, Data Engineer: data platforms, backend APIs and governance on GCP and AWS" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://renato425636.github.io/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-renato425636.github.io-10353a?style=for-the-badge"></a>
  <a href="https://renato425636.github.io/blog/"><img alt="Blog" src="https://img.shields.io/badge/Blog-Engineering_notes-ad2f1c?style=for-the-badge"></a>
  <a href="https://linkedin.com/in/renato-assis-schiavon-parente"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Renato_Parente-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"></a>
  <a href="mailto:renatoassisparente@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-Contact-ad2f1c?style=for-the-badge&logo=gmail&logoColor=white"></a>
</p>

Data engineer with 5+ years designing and operating data platforms across GCP and AWS. I work on the layer between raw data and the people, services and AI agents that consume it: **platform architecture, backend APIs and microservices, event-driven ingestion, analytical modelling and governance by default**. Currently Data Engineer at Nio; previously Itaú Unibanco.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-impact-dark.svg">
  <img alt="Selected impact" src="assets/divider-impact-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/impact-dark.svg">
  <img alt="45 GCP projects on the PII governance framework; 5,000+ tables masked, tokenized and encrypted; ~99% less time to grant data access; 15+ teams sharing data without copies; ~92% faster processing after serverless migration" src="assets/impact-light.svg" width="100%">
</picture>

<sub>Outcomes from production work at Nio (GCP) and Itaú Unibanco (AWS). That code belongs to my employers and is not published here.</sub>

| Area | What I built |
|:--|:--|
| **Platform & security** | End-to-end PII framework: masking, tokenization, fine-grained IAM/RBAC and Cloud KMS encryption, adopted across 45 GCP projects |
| **Backend services** | Stateless, multi-tenant GraphQL APIs whose authorization layer is reused by several microservices; REST APIs with rate limiting and auditing |
| **Architecture** | Cross-sandbox sharing on BigQuery Analytics Hub; Knowledge Catalog as the context layer for a multi-agent AI architecture |
| **Modernisation** | Legacy pipelines migrated to serverless AWS (Glue, Athena, S3) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-architecture-dark.svg">
  <img alt="Architecture" src="assets/divider-architecture-light.svg" width="100%">
</picture>

How the reference repositories fit together: producers publish against a contract, the lakehouse keeps models idempotent, and every consumer, human or agent, goes through an access layer. A governance plane applies to every layer.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
  <img alt="Reference architecture: producers, ingestion with contracts and dead letters, lakehouse with dbt and BigQuery, access API and MCP catalog for consumers, under a governance plane" src="assets/architecture-light.svg" width="100%">
</picture>

<details open>
<summary><b>Backend: lifecycle of an access-grant request</b></summary>
<br>

From [data-access-api](https://github.com/Renato425636/data-access-api). Each step is a design decision: scopes before validation, idempotency before any write, and the IAM change applied only after the grant is recorded.

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant API as Access API
    participant S as Grant store
    participant IAM as Data platform IAM
    C->>API: POST /v1/grants · Bearer token · Idempotency-Key
    API->>API: verify token and grants:write scope
    API->>API: validate body against OpenAPI schema
    alt key already used with same body
        API-->>C: 201 replayed response (no duplicate grant)
    else key reused with different body
        API-->>C: 409 problem+json
    else new key
        API->>S: insert grant (expires_at, justification, audit)
        API->>IAM: apply role to group or service account
        API-->>C: 201 Created · Location · ETag · RateLimit
    end
```
</details>

<details open>
<summary><b>AI agents: how a query is made safe</b></summary>
<br>

From [agentic-data-catalog](https://github.com/Renato425636/agentic-data-catalog). Permissions are enforced on the parsed SQL, never in the prompt.

```mermaid
flowchart LR
    A[AI agent] -- run_sql --> P[Parse with sqlglot]
    P --> X[Expand SELECT *]
    X --> M{Masked column?}
    M -- in projection --> H[Replace with SHA-256]
    M -- in a filter --> R[Reject the query]
    M -- no --> L[Apply LIMIT 200]
    H --> L
    L --> W[(Warehouse)]
    W --> A
```
</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-work-dark.svg">
  <img alt="Reference work" src="assets/divider-work-light.svg" width="100%">
</picture>

Clean-room implementations of the patterns above, built with synthetic data so they can be read, run and reviewed. Each repository has CI, automated tests and a design-decisions section: context, decision, rejected alternatives and impact.

<p>
  <a href="https://github.com/Renato425636/gcp-data-governance-terraform"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-gcp-data-governance-terraform-dark.svg"><img alt="gcp-data-governance-terraform" src="assets/repo-gcp-data-governance-terraform-light.svg" width="49%"></picture></a>
  <a href="https://github.com/Renato425636/pii-guard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-pii-guard-dark.svg"><img alt="pii-guard" src="assets/repo-pii-guard-light.svg" width="49%"></picture></a>
  <a href="https://github.com/Renato425636/streaming-ingestion-reference"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-streaming-ingestion-reference-dark.svg"><img alt="streaming-ingestion-reference" src="assets/repo-streaming-ingestion-reference-light.svg" width="49%"></picture></a>
  <a href="https://github.com/Renato425636/dbt-lakehouse-template"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-dbt-lakehouse-template-dark.svg"><img alt="dbt-lakehouse-template" src="assets/repo-dbt-lakehouse-template-light.svg" width="49%"></picture></a>
  <a href="https://github.com/Renato425636/data-access-api"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-data-access-api-dark.svg"><img alt="data-access-api" src="assets/repo-data-access-api-light.svg" width="49%"></picture></a>
  <a href="https://github.com/Renato425636/agentic-data-catalog"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-agentic-data-catalog-dark.svg"><img alt="agentic-data-catalog" src="assets/repo-agentic-data-catalog-light.svg" width="49%"></picture></a>
</p>

📐 **[data-system-design](https://github.com/Renato425636/data-system-design)**: how I design data systems. Batch vs. streaming, BigQuery partitioning and clustering, idempotency, backfills, SLOs, data contracts, a worked case study and an ADR template.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-writing-dark.svg">
  <img alt="Writing" src="assets/divider-writing-light.svg" width="100%">
</picture>

Engineering notes on real data platform decisions, anonymized, in English and Portuguese:

- [1 billion requests in 2 days: what an incident taught me about protecting an API](https://renato425636.github.io/blog/um-bilhao-de-requisicoes/)
- [From 20 minutes to 10 seconds: data access through an API](https://renato425636.github.io/blog/acesso-por-api/)
- [Removing PII from analytical queries without slowing teams down](https://renato425636.github.io/blog/pii-nas-consultas/)
- [Sharing data across 15 teams without copying tables](https://renato425636.github.io/blog/compartilhar-sem-copiar/)
- [Migrating legacy pipelines to serverless without losing trust in the data](https://renato425636.github.io/blog/migracao-serverless/)
- [A data catalog as context for AI agents](https://renato425636.github.io/blog/catalogo-para-agentes/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-engineering-dark.svg">
  <img alt="Engineering practice" src="assets/divider-engineering-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/quality-gates-dark.svg">
  <img alt="CI quality gates on every pull request: lint and format, strict typing, unit and property tests, contract tests, infrastructure tests, merge" src="assets/quality-gates-light.svg" width="100%">
</picture>

| Principle | In practice |
|:--|:--|
| **Contracts at every boundary** | Event schemas, OpenAPI specs and dbt model contracts are written first and enforced in CI |
| **Safe to re-run** | Idempotency keys on APIs, `delete+insert` incremental models and replayable dead letters, so retries and backfills never duplicate data |
| **Governed by default** | Sensitivity is declared next to the schema; masking, encryption and access are applied by the platform |
| **Infrastructure as code** | Terraform modules with `terraform test`, tflint and checkov; tables owned by IaC, never created by a running job |
| **Decisions on record** | ADRs with the alternatives considered and why they were rejected |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-stack-dark.svg">
  <img alt="Toolbox" src="assets/divider-stack-light.svg" width="100%">
</picture>

<p align="center">
  <img alt="Python, PostgreSQL/SQL, GCP, AWS, Terraform, Docker, FastAPI, Kafka, GitHub Actions, Git, Linux" src="https://skillicons.dev/icons?i=python,postgres,gcp,aws,terraform,docker,fastapi,kafka,githubactions,git,linux&perline=11" height="48">
</p>

| Area | Tools |
|:--|:--|
| **Backend & APIs** | REST/GraphQL, FastAPI, OpenAPI 3.1, microservices, Docker |
| **Platform & infrastructure** | Terraform, CI/CD (GitHub Actions), IAM/RBAC, Cloud KMS, Cloud DLP |
| **Architecture** | Lakehouse, Data Mesh, self-service data platform, event-driven systems |
| **Data processing** | Python, SQL, Apache Spark (PySpark), Apache Beam, pandas, Databricks |
| **GCP** | BigQuery, Pub/Sub, Dataflow, Cloud Storage, Analytics Hub, Knowledge Catalog |
| **AWS** | Glue, Athena, S3, Redshift, EMR, Step Functions |
| **Orchestration & modelling** | Apache Airflow, dbt, Kafka |
| **Governance & quality** | Data catalog, PII masking, tokenization, data lineage, data quality, observability |

<details>
<summary><sub>Earlier studies</sub></summary>

[hephaestus-metric-forge](https://github.com/Renato425636/hephaestus-metric-forge) · [etl_dados_olist](https://github.com/Renato425636/etl_dados_olist) · [etl_dados_olist_optmization](https://github.com/Renato425636/etl_dados_olist_optmization) · [user_sessions](https://github.com/Renato425636/user_sessions) · [etl_pyspark_countries](https://github.com/Renato425636/etl_pyspark_countries)

</details>

<sub>Graphics generated by <a href="scripts/build_assets.py"><code>scripts/build_assets.py</code></a> from the portfolio design system; light and dark variants follow your GitHub theme.</sub>
