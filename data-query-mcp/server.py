"""Serveur MCP de requêtes analytiques sur un catalogue CSV."""
import csv
import os
import sqlite3
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("data-query-builder")
csv_path = Path(os.environ.get("CATALOG_CSV", Path(__file__).with_name("sample_data.csv")))


@mcp.tool()
def describe_schema() -> dict:
    """Décrire les colonnes du catalogue et leurs types SQLite."""
    return {"catalog": {"name": "TEXT", "region": "TEXT", "category": "TEXT",
                        "price": "REAL", "quantity": "INTEGER"}}


def read_policy(action, first, second, database, source):
    allowed = action in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ)
    if action == sqlite3.SQLITE_FUNCTION:
        allowed = second in {"min", "max", "avg", "sum", "count", "round", "lower", "upper"}
    return sqlite3.SQLITE_OK if allowed else sqlite3.SQLITE_DENY


@mcp.tool()
def run_query(sql: str) -> list[dict]:
    """Lire les 100 premières lignes d'une requête analytique sur catalog."""
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    try:
        connection.execute("CREATE TABLE catalog (name TEXT, region TEXT, category TEXT, price REAL, quantity INTEGER)")
        with csv_path.open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.DictReader(stream)
            connection.executemany("INSERT INTO catalog VALUES (?, ?, ?, ?, ?)",
                ((r["name"], r["region"], r["category"], float(r["price"]), int(r["quantity"])) for r in rows))
        connection.execute("PRAGMA query_only=ON")
        connection.set_authorizer(read_policy)
        remaining = iter(range(1000))
        connection.set_progress_handler(lambda: next(remaining, None) is None, 1000)
        return [dict(row) for row in connection.execute(sql).fetchmany(100)]
    finally:
        connection.close()


if __name__ == "__main__":
    mcp.run()
