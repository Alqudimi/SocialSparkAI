# SocialSparkAI

A full-stack social application prototype with separate `frontend/` and `backend/` components and shell scripts for starting the application and backend services. The project is structured for Python-backed service development with a browser client.

## Requirements

Install the dependencies listed in `requirements.txt` and install the frontend dependencies using the package manifest located under `frontend/` if present.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run locally

The repository includes startup scripts:

```bash
bash start_backend.sh
bash start_app.sh
```

If the scripts are not executable, run `chmod +x start_backend.sh start_app.sh` first. Review the scripts for ports and environment variables before starting both services.

## Repository layout

| Path | Responsibility |
| --- | --- |
| `backend/` | Server-side application and APIs |
| `frontend/` | Browser client |
| `requirements.txt` | Python dependencies |
| `start_backend.sh` | Backend startup helper |
| `start_app.sh` | Application startup helper |

## Configuration and security

Use environment variables for API keys and database credentials. The API uses an explicit CORS allowlist rather than a wildcard. For local development, the default origins are `http://localhost:5173` and `http://127.0.0.1:5173`; configure production origins as a comma-separated `CORS_ORIGINS` value, for example:

```bash
CORS_ORIGINS=https://app.example.com,https://admin.example.com
```

Trailing slashes and empty entries are normalized, and `*` is ignored so a permissive wildcard cannot be enabled accidentally while credentials are allowed. Restrict CORS and authentication settings before exposing the backend publicly.
