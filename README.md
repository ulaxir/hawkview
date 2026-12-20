# Palantir

A self-hosted monitor that checks whether websites are up, keeps their history and sends an alert when one goes down.

> Work in progress.

## Roadmap

- [ ] Check a single URL
- [ ] Store the history in PostgreSQL
- [ ] Detect outages and send alerts
- [ ] REST API
- [ ] Public status page
- [ ] Deployment and automated tests

## Development

Requires Python 3.12 or later.

```sh
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m palantir.check
```
