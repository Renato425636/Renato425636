# Renato Parente

**Senior Data Engineer** · data platforms on GCP and AWS · São Paulo, Brazil (UTC−3)

I build data platforms that are **governed by default**: personal data masked and tokenized, access granted through APIs instead of tickets, and a metadata catalog that people and AI agents can use without crossing permissions.

**[Portfolio](https://renato425636.github.io/)** · **[Design docs](https://github.com/Renato425636/data-system-design)** · **[LinkedIn](https://linkedin.com/in/renato-assis-schiavon-parente)** · renatoassisparente@gmail.com

---

### Work in production

Results from my roles at Nio (GCP) and Itaú Unibanco (AWS). The code belongs to my employers; these are the outcomes.

| Case | Impact |
|---|---|
| PII security and governance framework, delivered as internal REST/GraphQL APIs (masking, tokenization, IAM/RBAC, Cloud KMS) | adopted by **45 GCP projects** and **5,000+ tables**; ~200 ms responses |
| Self-service access-management service, stateless and multi-tenant | **~99% less time** to grant access per request |
| Cross-sandbox data sharing on BigQuery Analytics Hub with governance guardrails | **15+ teams** sharing data without copies |
| Knowledge Catalog as the context layer for a multi-agent AI architecture | agents find tables by metadata, lineage and semantics, within access rules |
| Migration of legacy pipelines to serverless AWS (Glue, Athena, S3) | **~43%** of the legacy pipelines; processing **~92% faster** |

### Reference implementations

Written from scratch with synthetic data, so the patterns can be read and run. Every repo has CI, tests and a design-decisions section.

| Repository | What it shows |
|---|---|
| [**gcp-data-governance-terraform**](https://github.com/Renato425636/gcp-data-governance-terraform) | Terraform modules: policy tags per sensitivity class, masking rules, one CMEK per domain, group-only access, scheduled DLP scans. Tested with `terraform test` and a mocked provider. |
| [**agentic-data-catalog**](https://github.com/Renato425636/agentic-data-catalog) | A metadata catalog served to AI agents over MCP. The SQL gateway masks or rejects columns on the parsed query, so `SELECT *` and aliases cannot leak PII. |
| [**data-access-api**](https://github.com/Renato425636/data-access-api) | Spec-first API design (OpenAPI 3.1): idempotency keys, cursor pagination, RFC 9457 errors, ETag/If-Match, OAuth scopes. Contract tests and Spectral house rules. |
| [**pii-guard**](https://github.com/Renato425636/pii-guard) | PII detection with Brazilian ids done right (CPF/CNPJ check digits), keyed tokenization, pandas, and a CLI that can gate CI. Property-based tests. |
| [**streaming-ingestion-reference**](https://github.com/Renato425636/streaming-ingestion-reference) | Pub/Sub → Beam → BigQuery: contract validation, dead-letter routing, event-time windows that revise on late data. |
| [**dbt-lakehouse-template**](https://github.com/Renato425636/dbt-lakehouse-template) | staging → intermediate → marts with enforced contracts and an idempotent incremental model; CI proves incremental equals full refresh. |
| [**data-system-design**](https://github.com/Renato425636/data-system-design) | How I design data systems: batch vs. streaming, BigQuery partitioning, idempotency, backfill, SLOs, data contracts, and a worked case study. |

### Earlier work

[hephaestus-metric-forge](https://github.com/Renato425636/hephaestus-metric-forge) (stateless metrics API, FastAPI + Polars) · PySpark studies: [etl_dados_olist](https://github.com/Renato425636/etl_dados_olist), [etl_dados_olist_optmization](https://github.com/Renato425636/etl_dados_olist_optmization), [user_sessions](https://github.com/Renato425636/user_sessions), [etl_pyspark_countries](https://github.com/Renato425636/etl_pyspark_countries)

### Stack

`Python` `SQL` `PySpark` `BigQuery` `Pub/Sub` `Dataflow / Beam` `Kafka` `dbt` `Airflow` `Databricks` `AWS Glue · Athena · S3 · Redshift` `Terraform` `Docker` `CI/CD` `FastAPI` `MCP`
