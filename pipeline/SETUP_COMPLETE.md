# 🐳 DEZoomcamp Docker Setup - Complete Guide

## What's Been Set Up

Your Docker environment now includes:

- **Python 3.13** - Latest Python version with uv package manager
- **JupyterLab** - Interactive notebook environment
- **PostgreSQL 16** - Robust database for data storage
- **pgAdmin 8** - Web-based PostgreSQL management tool
- **pgcli** - Command-line PostgreSQL client with autocomplete
- **Linux (slim)** - Lightweight base image (Debian-based)

## Quick Start (30 seconds)

```bash
cd pipeline
./quickstart.sh
```

Or manually:
```bash
cd pipeline
docker-compose up -d
```

## Access Your Services

| Service | URL | Credentials |
|---------|-----|-------------|
| **JupyterLab** | http://localhost:8888 | Token: `dezoomcamp` |
| **pgAdmin** | http://localhost:5050 | `admin@local.dev` / `admin` |
| **PostgreSQL** | localhost:5432 | `postgres` / `postgres` |

## Using pgcli

### Option 1: Interactive Shell (Recommended)
```bash
./pgcli-connect.sh
```

Or specify parameters:
```bash
./pgcli-connect.sh dezoomcamp-workspace postgres ny_taxi
```

### Option 2: Direct Docker Command
```bash
docker exec -it dezoomcamp-workspace pgcli -h postgres -U postgres -d ny_taxi
```

### Option 3: From Host Machine
If pgcli is installed locally:
```bash
pgcli -h localhost -U postgres -d ny_taxi -p 5432
```

### Option 4: In Jupyter Notebooks
```python
import psycopg2
import pandas as pd
from sqlalchemy import create_engine

# Direct connection
conn = psycopg2.connect(
    host="postgres",
    database="ny_taxi",
    user="postgres",
    password="postgres"
)

# Or with SQLAlchemy (for pandas)
engine = create_engine('postgresql://postgres:postgres@postgres:5432/ny_taxi')
df = pd.read_sql("SELECT * FROM your_table", engine)
```

## Environment Configuration

Edit `pipeline/.env` to customize:

```dotenv
# Jupyter
JUPYTER_PORT=8888
JUPYTER_TOKEN=dezoomcamp
JUPYTER_PASSWORD=dezoomcamp

# PostgreSQL
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=ny_taxi
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

# pgAdmin
PGADMIN_PORT=5050
PGADMIN_DEFAULT_EMAIL=admin@local.dev
PGADMIN_DEFAULT_PASSWORD=admin

# Python
PYTHON_VERSION=3.13
```

After changing `.env`, rebuild:
```bash
docker-compose up -d --build
```

## Database Helper Tool

Test connections and manage your database:

```bash
# Test connection
python db_helper.py test

# List all tables
python db_helper.py tables

# Create a sample table
python db_helper.py create-sample

# Show help
python db_helper.py help
```

## Docker Compose Commands

### Start Services
```bash
docker-compose up -d          # Start in background
docker-compose up             # Start with logs
docker-compose up --build     # Rebuild images first
```

### Stop Services
```bash
docker-compose down           # Stop containers
docker-compose down -v        # Stop and remove volumes (deletes data!)
docker-compose restart        # Restart all services
```

### View Logs
```bash
docker-compose logs           # Show all logs
docker-compose logs -f        # Follow logs (Ctrl+C to exit)
docker-compose logs workspace # Logs for specific service
```

### Execute Commands
```bash
# Bash shell in container
docker exec -it dezoomcamp-workspace bash

# PostgreSQL prompt
docker exec -it dezoomcamp-postgres psql -U postgres -d ny_taxi

# Check container status
docker-compose ps

# View resource usage
docker stats
```

## File Structure

```
pipeline/
├── Dockerfile              # Docker image definition
├── docker-compose.yml      # Multi-container orchestration
├── .env                   # Environment variables
├── pyproject.toml         # Python dependencies
├── quickstart.sh          # Quick start helper script
├── pgcli-connect.sh       # pgcli connection helper
├── db_helper.py           # Database utility tool
├── DOCKER_SETUP.md        # Detailed setup guide
├── main.py                # Your Python code
└── notebooks/             # Store Jupyter notebooks here
    └── (created automatically)
```

## Add Custom Python Packages

### Option 1: Edit pyproject.toml (Recommended)
```toml
dependencies = [
    "jupyterlab>=4.4.0",
    "pgcli>=4.4.0",
    "pandas>=2.2.0",
    "sqlalchemy>=2.0.0",
    "your-package>=version",
]
```

Rebuild:
```bash
docker-compose build --no-cache workspace
docker-compose up -d
```

### Option 2: Install in Running Container
```bash
docker exec dezoomcamp-workspace pip install package-name
```
**Note:** This is temporary; changes are lost when container restarts.

## Persist Jupyter Notebooks

Create a `notebooks/` folder:
```bash
mkdir pipeline/notebooks
```

It's automatically mounted in the container in `docker-compose.yml`:
```yaml
volumes:
  - ./notebooks:/app/notebooks
```

Notebooks stored here persist after container restarts.

## Connect pgAdmin to PostgreSQL

1. Open pgAdmin: http://localhost:5050
2. Login with `admin@local.dev` / `admin`
3. **Create Server:**
   - Name: `ny_taxi`
   - Hostname: `postgres`
   - Port: `5432`
   - Username: `postgres`
   - Password: `postgres`
   - Save password: ✓

## Common Issues & Solutions

### Issue: Port Already in Use
```bash
# Find what's using the port
lsof -i :8888

# Change port in .env
JUPYTER_PORT=8889

# Rebuild and restart
docker-compose down
docker-compose up -d --build
```

### Issue: Cannot Connect to PostgreSQL
```bash
# Check if PostgreSQL is running
docker-compose ps

# View PostgreSQL logs
docker-compose logs postgres

# Wait for PostgreSQL to be ready (health check)
docker exec dezoomcamp-postgres pg_isready -U postgres
```

### Issue: JupyterLab Token Not Working
```bash
# Check the actual token in logs
docker-compose logs workspace | grep token

# Or use password instead (from .env)
# Password: dezoomcamp
```

### Issue: Docker Build Fails
```bash
# Clean build
docker-compose build --no-cache

# Check Docker resources
docker system df
docker system prune  # Clean unused resources
```

### Issue: Changes to Dockerfile Not Applied
```bash
# Rebuild explicitly
docker-compose build --no-cache workspace

# Then restart
docker-compose up -d workspace
```

## Production Considerations

For production deployment, consider:

1. **Security:**
   - Use strong passwords in `.env`
   - Never commit `.env` to version control
   - Use environment secrets management

2. **Performance:**
   - Add database backups
   - Configure PostgreSQL tuning
   - Set resource limits in docker-compose.yml
   - Use connection pooling (PgBouncer)

3. **Monitoring:**
   - Set up logging aggregation
   - Monitor container resource usage
   - Configure health checks (already included)

4. **Data:**
   - Regular backups of PostgreSQL volumes
   - Test restore procedures
   - Document data retention policies

## Example: Loading NYC Taxi Data

In a Jupyter cell:
```python
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('postgresql://postgres:postgres@postgres:5432/ny_taxi')

# Read CSV
df = pd.read_csv('ny_taxi_data.csv')

# Load to database
df.to_sql('taxi_data', engine, if_exists='replace', index=False)

print(f"Loaded {len(df)} rows")
```

Or using pgcli:
```sql
\i /path/to/ny_taxi_init.sql
```

## Additional Resources

- [Jupyter Documentation](https://jupyter.org/documentation)
- [pgcli Features](https://www.pgcli.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [pgAdmin Docs](https://www.pgadmin.org/docs/)
- [Docker Compose Reference](https://docs.docker.com/compose/reference/)

## Support

For issues:
1. Check `DOCKER_SETUP.md` for detailed troubleshooting
2. Review `docker-compose logs` for error messages
3. Verify `.env` configuration
4. Ensure Docker daemon is running
5. Check available disk space: `docker system df`

---

**Happy data engineering! 🎉**
