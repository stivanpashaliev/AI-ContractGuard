# AI ContractGuard requirements

These are initial product requirements for review. The foundation milestone provides a running API with a liveness endpoint. `GET /health` returns HTTP 200 with `status` set to `ok` and the configured application name and version in `app` and `version`.

| ID | Functional requirement |
| --- | --- |
| FR-01 | Accept PDF and DOCX contracts, extract text, and retain references to its location in the original document. |
| FR-02 | Analyze a contract to summarize key terms and identify potential risks. Include a finding description and source references when evidence is available. |
| FR-03 | Compare two contract versions and report material additions, removals, and changes with supporting references where applicable. |
| FR-04 | Generate a contract draft from a template and validated user inputs. Flag unresolved fields for review. |
| FR-05 | Support OpenAI, Google Gemini, and local Ollama through provider adapters. Apply the approved data-handling rules when selecting a provider. |
| FR-06 | Expose supported workflows as a documented REST API for clients, including the future Expo application. |

| ID | Quality requirement |
| --- | --- |
| QR-01 | Validate upload type and size before processing, and return actionable errors for documents the system cannot extract. |
| QR-02 | Enforce authorization for contracts and derived artifacts before accepting real contract data. |
| QR-03 | Protect credentials and contract content in configuration, logs, test fixtures, and version control. |
| QR-04 | Validate AI results against the expected schema and surface missing or uncertain evidence for review. |
| QR-05 | Verify routine behavior using Pytest, synthetic contract fixtures, and fake providers. Check code with Ruff. |

Upload limits, OCR scope, data retention, provider eligibility, and service performance targets remain open.
