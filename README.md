# NeuroX

NeuroX is a local-first, single-owner cognitive assistant backend. The implemented scope is an authenticated FastAPI API for goals, tasks, memory, conversations and reflections, using SQLite and Ollama. Autonomous agents and a frontend remain future work.

## Run locally

Python 3.12 recommended. Start Ollama separately and pull a model you want to use, e.g. `ollama pull qwen2.5:7b`.

```sh
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set NEUROX_API_KEY in .env to a random secret (at least 32 characters; generate with `python -c "import secrets; print(secrets.token_urlsafe(32))"`). Set the model and database settings if needed.

```sh
uvicorn app:app --host 127.0.0.1 --port 8000
```

Visit http://127.0.0.1:8000/docs. Pass your key in the X-API-Key header on protected endpoints and the configured NEUROX_USER_ID (default 1) as user_id. Example using a shell variable containing the key:

```sh
curl -H "X-API-Key: $NEUROX_API_KEY" 'http://127.0.0.1:8000/goals?user_id=1'
```

| Endpoint | Purpose |
| --- | --- |
| GET /health | Process liveness |
| GET /ready | Database availability (not model availability) |
| GET/POST /goals | List/create goals |
| PUT/DELETE /goals/{id} | Modify/delete goal |
| GET/POST /tasks | List/create tasks |
| GET/POST /memory | List/create memories |
| POST /chat | Model conversation |
| POST /reflections/generate | Model-assisted reflection |

## Tests

From backend: `pip install -r requirements-dev.txt && python -m pytest -q`. Tests isolate SQLite and mock model responses. Real Ollama deployments require an end-to-end smoke test with the chosen model.

## Container

Run from backend: `docker build -t neurox .`. Run with an env file containing your secret and a reachable Ollama address (a host or internal service address, not container localhost); mount a volume at /data for persistence. Bind the host port to 127.0.0.1 for local use. The example image runs as a non-root user. Keep the model server on a trusted network.

## Deployment boundaries

This is a single-owner service, not multi-tenant SaaS. Do not publish it directly to the internet. Use HTTPS through a trusted reverse proxy, rate limits, restricted CORS, a secret manager, protected backups and migration management before a shared or public deployment. The readiness check covers only the database. Model failures return 502 or 503 and do not store incomplete chat turns. No real account, personal dataset or API key is included.
