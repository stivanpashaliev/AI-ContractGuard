# AI ContractGuard

AI ContractGuard is an AI-powered platform in its initial architecture phase. The planned capabilities are contract analysis, risk identification, version comparison, and draft generation. The FastAPI scaffold currently exposes a health endpoint and interactive API documentation.

## Run locally

Use Python 3.12. From the repository root in PowerShell, create a virtual environment if one does not already exist. Then install the dependencies and start the API.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

In another terminal, run `Invoke-RestMethod http://127.0.0.1:8000/health`. The endpoint returns HTTP 200 with `{"status":"ok"}`. Open the [interactive API docs](http://127.0.0.1:8000/docs) to inspect the endpoint.

The API starts without a database or AI credentials. `.env.example` lists reserved settings for future integrations. PostgreSQL and pgvector are pending approval.

## Development

```powershell
.\.venv\Scripts\python.exe -m ruff check --target-version py312 .
```

`tests/` is reserved for Pytest suites as features are implemented. Use `storage/` for local working files and synthetic contracts for any fixtures committed to Git.

- [Architecture](ARCHITECTURE.md)
- [Requirements](REQUIREMENTS.md)
- [Project plan](PROJECT_PLAN.md)
- [Contributor instructions](AGENTS.md)
