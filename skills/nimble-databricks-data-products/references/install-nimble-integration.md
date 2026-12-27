# Installing the Nimble × Databricks integration

Use this **only when the Phase 0 integration gate fails** — i.e.
`nimble_integration.tools.{nimble_search, nimble_extract, nimble_agent_run, nimble_agent_list, nimble_agent_describe}`
don't exist. Do not auto-install; walk the user through it (or point them at the cookbook) and stop
until it's done.

Authoritative source: **Nimble cookbook for Databricks** —
<https://github.com/Nimbleway/cookbook/tree/main/databricks>

## What it sets up
Querying live web search data directly from SQL via Nimble APIs and Extract Templates, with results landing as governed
Delta tables in Unity Catalog. It creates the `nimble_integration` catalog with a `tools` schema
holding five table functions: `nimble_search`, `nimble_extract`, `nimble_agent_list`,
`nimble_agent_describe`, `nimble_agent_run`.

## Prerequisites (call these out — they matter)
- A **serverless SQL warehouse** with **outbound networking enabled**: turn on the preview
  *"Enable networking for isolated workloads in Serverless SQL Warehouses"* and do a **cold restart**.
  This lets the warehouse make the outbound call to Nimble's API endpoint.
- Permission to create catalogs/schemas and `CREATE FUNCTION`.
- A Nimble API key: <https://online.nimbleway.com/account-settings/api-keys>
- Databricks CLI v0.205+ authenticated (`databricks auth login`).

## Steps

Send the user to the cookbook's own setup steps (link above). They run them in their own terminal:
store the API key in a Databricks secret scope named `nimble` (the key is typed into Databricks,
never into the chat), pick a serverless warehouse, then deploy the catalog and the table functions
with the cookbook's helper. Don't run these steps or clone the cookbook yourself; wait until the
user says it's done.

## Verify
```sql
SELECT count(*) AS n FROM nimble_integration.tools.nimble_search('AI agents news', 5);
SELECT length(content) FROM nimble_integration.tools.nimble_extract('https://www.nimbleway.com');
```
Both should return non-zero. Once verified, return to Phase 0 and continue.

## Optional — register with Genie
The cookbook includes `databricks/helpers/create_genie_space.py` to expose the five functions to a
Genie space. Not required for this skill's dashboard/app demos.
