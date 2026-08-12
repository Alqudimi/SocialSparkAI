# Project documentation

## Architecture

SocialSparkAI separates browser code in `frontend/` from server code in `backend/`. Root scripts provide separate startup paths for the backend and the complete application, while `requirements.txt` defines Python dependencies.

## Local development

Install Python dependencies in a virtual environment, inspect the startup scripts for required environment variables and ports, then run the backend and application scripts in separate terminals. Install frontend dependencies if the frontend contains a package manifest.

## Security

Use explicit CORS origins, authenticate API requests, validate social content, apply rate limits, and keep AI/provider credentials on the server side.
