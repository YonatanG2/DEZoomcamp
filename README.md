# DEZoomcamp
Workshop Codespaces

🚀 Quick Start
cd pipeline
./quickstart.sh

📍 Access URLs
Service	URL	Login
JupyterLab	http://localhost:8888	dezoomcamp
pgAdmin	http://localhost:5050	admin@local.dev / admin

🔌 Connect to pgcli
# Easy way
./pgcli-connect.sh

# Direct Docker command
docker exec -it dezoomcamp-workspace pgcli -h postgres -U postgres -d ny_taxi

# From Jupyter notebook
import psycopg2
conn = psycopg2.connect(host="postgres", database="ny_taxi", user="postgres", password="postgres")


