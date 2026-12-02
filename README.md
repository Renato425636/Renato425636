<h1>Renato Parente</h1>

<p>
  <strong>Senior Data Engineer</strong> · Data platforms, governance and security on GCP and AWS<br>
  São Paulo, Brazil · UTC−3 · open to remote and hybrid roles
</p>

<p>
  <a href="https://renato425636.github.io/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-renato425636.github.io-1f2328?style=flat-square"></a>
  <a href="https://linkedin.com/in/renato-assis-schiavon-parente"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Renato_Parente-0A66C2?style=flat-square&logo=linkedin&logoColor=white"></a>
  <a href="mailto:renatoassisparente@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-renatoassisparente%40gmail.com-555?style=flat-square&logo=gmail&logoColor=white"></a>
</p>

Data engineer with 5+ years designing and operating data platforms across GCP and AWS. I specialise in the layer between raw data and the people, services and AI agents that consume it: **governance and PII protection, self-service access, event-driven ingestion and analytical modelling**. Currently Data Engineer at Nio; previously Itaú Unibanco.

---

## Selected impact

Outcomes from production work. The code belongs to my employers, so it is not published here.

| Area | What I built | Result |
|:--|:--|:--|
| **Data governance & security** | End-to-end framework for PII masking, tokenization, fine-grained IAM/RBAC and Cloud KMS encryption, served through internal REST/GraphQL APIs | Adopted by **45 GCP projects** and **5,000+ tables**, with ~200 ms responses |
| **Self-service access** | Stateless, multi-tenant service that grants and revokes data access through an API | **~99% less time** to grant access per request |
| **Data sharing** | Cross-sandbox sharing on BigQuery Analytics Hub with governance guardrails | **15+ teams** sharing data without copies |
| **Data for AI** | Knowledge Catalog as the metadata and context layer for a multi-agent architecture | Agents find the right tables by metadata, lineage and semantics, within access rules |
| **Platform modernisation** | Migration of legacy pipelines to serverless AWS (Glue, Athena, S3) | **~43%** of legacy pipelines migrated; processing **~92% faster** |

---

## Open-source reference work

Clean-room implementations of the patterns above, built with synthetic data so they can be read, run and reviewed. Each repository includes CI, automated tests and a design-decisions section covering the context, the choice, the alternatives rejected and the impact.

**Governance and security**

| Repository | Summary |
|:--|:--|
| [gcp-data-governance-terraform](https://github.com/Renato425636/gcp-data-governance-terraform) | Terraform modules that make a BigQuery dataset governed by default: policy tags, masking rules, per-domain CMEK, group-only access and scheduled DLP scans. Tested with a mocked provider, tflint and checkov. |
| [pii-guard](https://github.com/Renato425636/pii-guard) | PII detection and masking library with Brazilian identifiers validated by check digits, keyed tokenization, pandas support and a CLI that gates CI. |

**Data platform**

| Repository | Summary |
|:--|:--|
| [streaming-ingestion-reference](https://github.com/Renato425636/streaming-ingestion-reference) | Pub/Sub → Apache Beam → BigQuery with contract validation, dead-letter routing and event-time windows that correct themselves on late data. Infrastructure in Terraform. |
| [dbt-lakehouse-template](https://github.com/Renato425636/dbt-lakehouse-template) | Staging → intermediate → marts with enforced model contracts, reconciliation tests and an incremental model that CI proves equivalent to a full refresh. |

**APIs and AI**

| Repository | Summary |
|:--|:--|
| [data-access-api](https://github.com/Renato425636/data-access-api) | Spec-first API design in OpenAPI 3.1: idempotency keys, cursor pagination, RFC 9457 errors, ETag/If-Match and OAuth scopes, with contract tests and Spectral rules. |
| [agentic-data-catalog](https://github.com/Renato425636/agentic-data-catalog) | Metadata catalog served to AI agents over MCP. A SQL gateway enforces column masking on the parsed query, so `SELECT *` and aliases cannot expose PII. |

**System design**

| Repository | Summary |
|:--|:--|
| [data-system-design](https://github.com/Renato425636/data-system-design) | Design notes on batch vs. streaming, BigQuery partitioning and clustering, idempotency, backfills, SLOs and data contracts, plus a worked case study and an ADR template. |

---

## How I work

- **Governed by default.** Sensitivity is declared next to the schema, and protection is applied by the platform, not left to each team.
- **Contracts at every boundary.** Event schemas, API specs and model contracts are written first and enforced in CI.
- **Safe to re-run.** Pipelines and APIs are idempotent, so retries and backfills never duplicate data.
- **Decisions on record.** Each significant choice is documented with the alternatives considered and why they were rejected.

---

## Technical skills

| Area | Tools |
|:--|:--|
| **Languages & processing** | Python, SQL, Apache Spark (PySpark), pandas, Databricks |
| **GCP** | BigQuery, Pub/Sub, Dataflow, Cloud Storage, Analytics Hub, Knowledge Catalog, Cloud KMS |
| **AWS** | Glue, Athena, S3, Redshift, EMR, Step Functions |
| **Streaming & orchestration** | Kafka, Pub/Sub, Apache Beam, Apache Airflow, dbt |
| **Governance** | IAM/RBAC, data catalog, PII masking, tokenization, data lineage, data quality, observability |
| **Engineering** | REST/GraphQL APIs, FastAPI, Terraform, Docker, CI/CD, Git |

<details>
<summary><sub>Earlier studies</sub></summary>

[hephaestus-metric-forge](https://github.com/Renato425636/hephaestus-metric-forge) · [etl_dados_olist](https://github.com/Renato425636/etl_dados_olist) · [etl_dados_olist_optmization](https://github.com/Renato425636/etl_dados_olist_optmization) · [user_sessions](https://github.com/Renato425636/user_sessions) · [etl_pyspark_countries](https://github.com/Renato425636/etl_pyspark_countries)

</details>
