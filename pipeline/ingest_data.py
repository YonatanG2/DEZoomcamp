#!/usr/bin/env python

import click
import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm


DTYPE = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64",
}

PARSE_DATES = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime",
]


@click.command()
@click.option("--year", type=int, default=2021, show_default=True, help="Dataset year.")
@click.option("--month", "month_value", type=click.IntRange(1, 12), default=1, show_default=True, help="Dataset month.")
@click.option(
    "--chunk-size",
    type=int,
    default=100000,
    show_default=True,
    help="Rows per chunk to stream from CSV.",
)
@click.option(
    "--target-table",
    type=str,
    default="yellow_taxi_data",
    show_default=True,
    help="Destination table name in Postgres.",
)
@click.option(
    "--prefix",
    type=str,
    default="https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow",
    show_default=True,
    help="Base URL where yellow taxi files are hosted.",
)
@click.option(
    "--pg-user",
    type=str,
    required=True,
    help="Postgres username.",
)
@click.option(
    "--pg-password",
    type=str,
    required=True,
    help="Postgres password.",
)
@click.option(
    "--pg-host",
    type=str,
    required=True,
    help="Postgres host.",
)
@click.option(
    "--pg-port",
    type=int,
    required=True,
    help="Postgres port.",
)
@click.option(
    "--pg-db",
    type=str,
    required=True,
    help="Postgres database name.",
)
def run(
    year: int,
    month_value: int,
    chunk_size: int,
    target_table: str,
    prefix: str,
    pg_user: str,
    pg_password: str,
    pg_host: str,
    pg_port: int,
    pg_db: str,
) -> None:
    """Ingest NYC yellow taxi data from CSV into Postgres."""
    url = f"{prefix}/yellow_tripdata_{year}-{month_value:02d}.csv.gz"
    engine = create_engine(
        f"postgresql://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_db}"
    )

    df_iter = pd.read_csv(
        url,
        dtype=DTYPE,
        parse_dates=PARSE_DATES,
        iterator=True,
        chunksize=chunk_size,
    )

    first = True
    for df_chunk in tqdm(df_iter):
        if first:
            df_chunk.head(n=0).to_sql(name=target_table, con=engine, if_exists="replace")
            first = False
        df_chunk.to_sql(name=target_table, con=engine, if_exists="append")


if __name__ == "__main__":
    run()
