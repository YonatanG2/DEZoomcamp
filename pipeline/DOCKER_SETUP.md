# DEZoomcamp Docker Setup Guide

## Overview
This Docker setup includes:
- **JupyterLab** for notebook development
- **PostgreSQL** database
- **pgAdmin** for database management UI
- **pgcli** for command-line database interaction
- **Python 3.13** with all dependencies

## Quick Start

### 1. Start all services
```bash
cd pipeline
docker-compose up -d
```

### 2. Access Services

#### JupyterLab
- URL: `http://localhost:8888`
- Token: Check with `docker-compose logs workspace | grep token`
- Or use password from `.env` file: `dezoomcamp`

#### pgAdmin
- URL: `http://localhost:5050`
- Email: `admin@local.dev` (from `.env`)
- Password: `admin` (from `.env`)

#### PostgreSQL
- Host: `localhost` (from Docker host) or `postgres` (from containers)
- Port: `5432`
- Database: `ny_taxi`
- User: `postgres`
- Password: `postgres`

## Using pgcli in Docker

### Method 1: Interactive Shell
Connect to the workspace container and use pgcli interactively:

```bash
docker exec -it dezoomcamp-workspace /bin/bash
```

Then inside the container:
```bash
pgcli -h postgres -U postgres -d ny_taxi
```

Or with password:
```bash
PGPASSWORD=postgres pgcli -h postgres -U postgres -d ny_taxi
```

### Method 2: Direct Command
Run pgcli directly without entering the shell:

```bash
docker exec -it dezoomcamp-workspace pgcli -h postgres -U postgres -d ny_taxi
```

### Method 3: From Host (requires local pgcli)
If you have pgcli installed locally:

```bash
pgcli -h localhost -U postgres -d ny_taxi -p 5432
```

## Using from JupyterLab

Inside your Jupyter notebooks, you can connect to PostgreSQL:

```python
import psycopg2
from sqlalchemy import create_engine

# Using psycopg2
conn = psycopg2.connect(
    host="postgres",
    database="ny_taxi",
    user="postgres",
    password="postgres"
)

# Or using SQLAlchemy
engine = create_engine('postgresql://postgres:postgres@postgres:5432/ny_taxi')
df = pd.read_sql_query("SELECT * FROM your_table", engine)
```

## Environment Variables

Edit `.env` to customize:
- `JUPYTER_PORT`: JupyterLab port (default: 8888)
- `JUPYTER_TOKEN`: Access token
- `JUPYTER_PASSWORD`: Access password
- `POSTGRES_*`: Database credentials
- `PGADMIN_*`: pgAdmin credentials

## Useful Commands

```bash
# View logs
docker-compose logs -f workspace

# Stop all services
docker-compose down

# Remove volumes (WARNING: deletes data)
docker-compose down -v

# Rebuild images
docker-compose build --no-cache

# Connect to PostgreSQL shell from container
docker exec -it dezoomcamp-postgres psql -U postgres -d ny_taxi

# Check container status
docker-compose ps

# Execute command in workspace container
docker exec dezoomcamp-workspace python your_script.py
```

## Configuration

### Update pgcli Config
You can customize pgcli configuration. Inside the container, create `~/.config/pgcli/config`:

```bash
docker exec -it dezoomcamp-workspace /bin/bash
mkdir -p ~/.config/pgcli
# Create/edit the config file
```

### PostgreSQL Connection Pool
For production use, consider using connection pooling with PgBouncer.

## Troubleshooting

### Port Already in Use
```bash
# Find what's using the port
lsof -i :8888

# Use different port in .env
JUPYTER_PORT=8889
```

### Database Connection Refused
- Ensure PostgreSQL container is running: `docker-compose ps`
- Wait for PostgreSQL to be ready (health check runs automatically)
- Check credentials in `.env`

### JupyterLab Not Accessible
```bash
docker-compose logs workspace
# Check for errors and JWT token
```

### Cannot Connect pgcli
```bash
# Verify container is running
docker-compose ps

# Test PostgreSQL is responding
docker exec dezoomcamp-postgres pg_isready -U postgres
```

## Performance Tips

1. **Use notebooks folder**: Keep notebooks in `./notebooks` for persistence
2. **Data folder**: Place data files in `./data` for easy access
3. **Install additional packages**: Update `pyproject.toml` and rebuild
4. **PostgreSQL tuning**: Modify PostgreSQL container environment if needed

## Next Steps

1. Create notebooks in the `notebooks/` folder
2. Load data using `ingest_data.py` or Jupyter
3. Query data with pgcli or SQL cells in Jupyter
4. Use pgAdmin to manage databases visually
