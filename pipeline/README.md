# Docker setup: Jupyter + pgcli + PostgreSQL + pgAdmin

## 1) Set environment

```bash
cd /workspaces/DEZoomcamp/pipeline
cp .env.example .env
```

You can edit `.env` if you want different ports/credentials.

## 2) Build and run

```bash
docker compose up -d --build
```

## 3) Open the tools

- JupyterLab: `http://localhost:8888` (token from `JUPYTER_TOKEN` in `.env`)
- pgAdmin: `http://localhost:5050` (login from `PGADMIN_DEFAULT_EMAIL` and `PGADMIN_DEFAULT_PASSWORD`)

## 4) Use pgcli from the workspace container

```bash
docker compose exec workspace pgcli -h postgres -p 5432 -U postgres -d ny_taxi
```

If you changed DB credentials in `.env`, use those values.

## 5) Register DB in pgAdmin

Create a new server with:

- Host name/address: `postgres`
- Port: `5432`
- Maintenance DB: `ny_taxi`
- Username: `postgres`
- Password: `postgres`

## 6) Stop

```bash
docker compose down
```

To remove DB volumes too:

```bash
docker compose down -v
```
