# Hawkview

A self-hosted monitor that checks whether websites are up, keeps their history and sends an alert when one goes down.

> Work in progress. Checks and history work today; alerts, the API and the status page are next.

## How it works

```
worker.py ──▶ check(url) ──▶ save(result) ──▶ PostgreSQL (checks table)
   ▲                                   │
   └──────────── wait 1 minute ◀───────┘
```

- **`check.py`** requests a URL once and returns a `CheckResult`: up or down, status code, response time and error. A site counts as up on a 2xx response, after following redirects. It never raises, so one broken site cannot stop the others.
- **`db.py`** stores each result in the `checks` table.
- **`worker.py`** checks every site in a loop. If PostgreSQL is down, it logs the error and keeps running, so only those checks are lost.

## Design decisions

- **The worker runs apart from the future API.** Restarting or updating the API will not stop the checks.
- **PostgreSQL rather than SQLite.** The worker and the API will write at the same time, and PostgreSQL handles concurrent writers well.
- **Failures are counted from the database, not in memory.** The outage logic will survive a worker restart.
- **One incident per outage.** The alert goes out when a site goes down and when it comes back, not on every failed check.

## Roadmap

- [x] Check a single URL
- [x] Store the history in PostgreSQL
- [ ] Detect outages after 3 failed checks in a row and alert on Telegram
- [ ] REST API with FastAPI
- [ ] Public status page in React
- [ ] Deployment, automated tests and CI with GitHub Actions

## Run it locally

Requires Python 3.12 or later and Docker.

1. Create a `.env` file in the project root with a password for the database:

   ```sh
   echo "POSTGRES_PASSWORD=choose-a-password" > .env
   ```

2. Start PostgreSQL and create the table:

   ```sh
   docker compose up -d
   docker compose exec -T db psql -U hawkview -d hawkview < backend/schema.sql
   ```

3. Install the project and start the worker:

   ```sh
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -e ".[dev]"
   python -m hawkview.worker
   ```

The sites to check are listed in `URLS` in `backend/hawkview/worker.py`.

## Tech stack

Python, httpx, psycopg 3, PostgreSQL 17 and Docker Compose.
