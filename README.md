# AI ContractGuard

AI ContractGuard is an AI-powered platform for contract analysis, risk identification, version comparison, and draft generation. The backend foundation is implemented. It includes environment-based settings, a liveness endpoint, and interactive API documentation. The contract workflows are planned.

## Run locally

Use Python 3.12. From the repository root in Windows PowerShell, create the virtual environment if needed, activate it, and install the dependencies.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation scripts, use `.\.venv\Scripts\python.exe` in place of `python` for the install, server, and test commands.

The settings default to `APP_NAME="AI ContractGuard"`, `APP_VERSION=0.1.0`, `APP_ENV=development`, and `DEBUG=false`. To override them locally, copy `.env.example` to `.env` and edit the values. Environment variables take precedence over `.env`.

If your shell already sets `DEBUG` to a non-boolean value, set `$env:DEBUG = 'false'` before starting the API or running tests.

Start the development server from the repository root.

```powershell
python -m uvicorn app.main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) or view the [OpenAPI document](http://127.0.0.1:8000/openapi.json). In a second terminal, check the health endpoint.

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

With the default settings, the endpoint returns HTTP 200 and `{"status":"ok","app":"AI ContractGuard","version":"0.1.0"}`.

## Development

```powershell
python -m pytest
python -m ruff check .
```

Use `storage/` for local working files and synthetic contracts for any fixtures committed to Git.

- [Architecture](ARCHITECTURE.md)
- [Requirements](REQUIREMENTS.md)
- [Project plan](PROJECT_PLAN.md)
- [Contributor instructions](AGENTS.md)
