# AI ContractGuard architecture

AI ContractGuard uses a layered, MVC-inspired REST API. FastAPI controllers handle HTTP requests, services coordinate use cases, and Pydantic response schemas define the JSON representation. `app/main.py` creates the FastAPI application and registers controllers.

| Package | Responsibility |
| --- | --- |
| `app/controllers` | Routing, HTTP request handling, dependency injection, and mapping application errors to HTTP responses. |
| `app/schemas` | Pydantic request and response models, including validation at the API boundary. |
| `app/services` | Contract ingestion, analysis, comparison, and draft generation workflows. Services coordinate persistence and provider calls. |
| `app/repositories` | Encapsulate queries and persistence operations using SQLAlchemy sessions. |
| `app/models` | SQLAlchemy ORM entities and relationships. |
| `app/database` | SQLAlchemy engine, declarative base, and session lifecycle once the database is approved. |
| `app/providers` | OpenAI, Gemini, and Ollama adapters that translate provider-specific requests, results, and errors into application types. |
| `app/core` | Application settings and shared infrastructure such as logging and application errors. |

Controllers call services for contract workflows. Services call repositories and provider adapters without depending on FastAPI request or response types. Repositories query ORM models and use the database session. When a use case needs multiple writes, the service coordinates their transaction. Provider calls and document parsing should occur outside database transactions.

## Document and AI workflows

- Ingestion will use PyMuPDF for PDFs and python-docx for DOCX files. Extracted text should retain stable references, such as a PDF page and text span or a DOCX heading and paragraph index.
- Analysis and comparison should preserve source references through processing so users can verify findings against the original text. Validate structured model results before exposing them through the API.
- Draft generation should track the template and inputs used, with missing details surfaced for review.
- Treat document text as untrusted input. Apply the approved data-handling rules before sending content to a provider. Keep provider choice explicit for each workflow.

## Infrastructure status

PostgreSQL and pgvector are pending approval. If approved, introduce the database driver and SQLAlchemy configuration with the first persistence feature, manage schema changes with Alembic, and add vector storage when a retrieval use case requires it.

`storage/` is reserved for local development files. The deployed storage backend, retention rules, and access controls are open decisions. `mobile/` is reserved for a future React Native and Expo client.

`GET /health` checks API process liveness and returns `status`, `app`, and `version`. The application name and version come from the same settings used for OpenAPI metadata. The endpoint requires no database, AI provider, or credentials.
