import os
import subprocess
import duckdb
from prefect import flow, task
from flows.ingest import ingest_data

@task(name="run-dbt", retries=1)
def run_dbt():
    os.makedirs("data/transformed", exist_ok=True)

    result = subprocess.run(
        ["dbt", "run", "--profiles-dir", "."],
        cwd="dbt_project",
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        error_output = result.stderr.strip() or result.stdout.strip() or "dbt run failed"
        raise Exception(error_output)

    print("✅ dbt run completado")


@task(name="verify-output")
def verify_output():
    con = duckdb.connect(
        "data/transformed/superstore.duckdb",
        read_only=True
    )

    count = con.execute(
        "SELECT COUNT(*) FROM analytics.fct_sales_summary"
    ).fetchone()[0]

    con.close()

    assert count > 0, "❌ La fact table está vacía"

    print(f"✅ Fact table OK: {count} filas")


@flow(name="Superstore Full Pipeline", log_prints=True)
def superstore_pipeline():
    ingest_data()
    run_dbt()
    verify_output()

    print("🚀 Pipeline completo: CSV → Parquet → DuckDB")


if __name__ == "__main__":
    superstore_pipeline()
