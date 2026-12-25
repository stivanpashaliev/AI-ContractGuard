# AI ContractGuard project plan

| Phase | Deliverable | Exit criteria |
| --- | --- | --- |
| 0. Foundation | Python 3.12 scaffold, API liveness route, and architecture documents | A developer can start the API and get a successful response from `GET /health`. |
| 1. Ingestion and persistence | PDF and DOCX text extraction with stable source references | Synthetic PDF and DOCX contracts can be ingested. Invalid and unextractable inputs return clear errors. Persistence follows the approved database and storage decisions. |
| 2. Analysis and risk identification | Provider adapters, structured findings, and source references | An authorized user can analyze a contract. Returned findings match the API schema and point to source passages when evidence exists. Service tests use fake providers. |
| 3. Contract comparison | Comparison of two contract versions | Results identify additions, removals, and meaningful changes, with references to both versions where applicable. |
| 4. Contract generation | Template-based contract drafts | A draft reflects validated input and identifies fields that still need user review. |
| 5. Mobile client | React Native and Expo client | The client can authenticate and use the supported backend workflows through the documented API. |

## Decisions before implementation

- Approve the relational database and decide whether semantic retrieval warrants pgvector.
- Define access control, document storage, retention, and deletion before accepting real contracts.
- Define when cloud providers may receive contract data and which data must stay local.
- Agree on upload limits, scanned PDF support, and when workloads require background processing.
